"""LAB ModelAdapter that samples from a Tinker sampling client (base weights or a LoRA checkpoint).

D2 Step 0.2 (docs/d2_plan.html). Loaded by lhr/lab/lab_launcher.py inside LAB's own python, so this file imports
nothing from `lhr` -- only lab_core, tinker and tinker_cookbook (install the last two into LAB's venv, see
scripts/d2_setup_lab_venv.sh).

Selected by model name: `vllm/<profile>[--<tag>]`, e.g. `vllm/tinker-nemotron-think`, `vllm/tinker-nemotron-nothink`,
`vllm/tinker-nemotron-think--d2A`. The profile fixes base model + renderer (so reasoning on/off can't drift from the
run name); `--<tag>` only labels a trained checkpoint, whose path comes from LHR_TINKER_MODEL_PATH (tinker://...).

Conventions
- LAB keeps the conversation as OpenAI-style dicts (JSON-serialisable; it writes them to the run dir). Assistant
  dicts carry the model's reasoning in `reasoning_content` and the sampled token count / parse status under `_lhr`.
  Each call converts the dicts to tinker_cookbook Messages and renders them with the profile's renderer -- the same
  renderer used for parsing, and the one Step 5 uses to build SFT data, so train and eval formats match.
- Tool calls are parsed by the renderer (Nemotron: Qwen3.5-style XML). A call the renderer can't parse is kept as
  text in the reply, so lab_launcher's nudge classifier sees it and the model sees its own mistake in history.
- Prompt + generation must fit the context window; otherwise this raises an error containing
  "context_length_exceeded", which LAB's agent loop records as finish_reason=context_overflow.
- Per-run counters (calls, parse failures, unparsed tool calls, truncations, coerced args) are in `self.stats`;
  lab_launcher writes them to <run_dir>/lhr_env.json under "tinker".
"""

from __future__ import annotations

import gzip
import json
import os
import time
import uuid

import tinker
from lab_core.harness.adapters.base import ModelAdapter, ModelResponse, ToolCall
from tinker_cookbook import renderers
from tinker_cookbook.tokenizer_utils import get_tokenizer

NEMOTRON = "nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16"
ULTRA = "nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16"  # D2 RKLD teacher candidate (2026-11-28)

# profile -> (Tinker base model, renderer name, context window). 64K row: see configs/costs.yaml.
PROFILES: dict[str, tuple[str, str, int]] = {
    "tinker-nemotron-think": (NEMOTRON, "nemotron3_ultra", 65_536),
    "tinker-nemotron-nothink": (NEMOTRON, "nemotron3_ultra_disable_thinking", 65_536),
    # 256K rows (Gate 0, 2026-11-21: 7/10 runs on 64K hit context_overflow, banking tasks at turn 3-5 after one
    # multi-document read of ~72K tokens). Same prefill/sample price; training 0.80 vs 0.44 $/1M.
    "tinker-nemotron256-think": (NEMOTRON + ":peft:262144", "nemotron3_ultra", 262_144),
    "tinker-nemotron256-nothink": (NEMOTRON + ":peft:262144", "nemotron3_ultra_disable_thinking", 262_144),
    # Nemotron 3 Ultra as a LAB agent (is it a teacher worth distilling from?). Same renderer family as the student.
    "tinker-ultra256-think": (ULTRA + ":peft:262144", "nemotron3_ultra", 262_144),
    "tinker-ultra256-nothink": (ULTRA + ":peft:262144", "nemotron3_ultra_disable_thinking", 262_144),
}

BOOL_STRINGS = {"True": True, "False": False, "true": True, "false": False}
_MAX_RETRIES = 6
_MIN_GEN_TOKENS = 1_024  # less room than this left in the context -> treat as overflow


def is_tinker_model(model_id: str) -> bool:
    return model_id.split("--", 1)[0] in PROFILES


def _text_and_thinking(content) -> tuple[str, str]:
    if isinstance(content, str):
        return content, ""
    text = "".join(p.get("text", "") for p in content if p.get("type") == "text")
    thinking = "".join(p.get("thinking", "") for p in content if p.get("type") == "thinking")
    return text, thinking


def is_thinking_renderer(name: str) -> bool:
    return "disable_thinking" not in name


def to_renderer_messages(renderer, messages: list[dict], tools: list[dict], thinking: bool = False) -> list[dict]:
    """LAB conversation dicts + LAB tool schemas -> tinker_cookbook Messages (tools in the system prefix).
    Used at eval (TinkerAdapter) and by Step 5 (lhr/sft/render.py) so train and eval formats are identical.

    thinking=True (reasoning-on renderers): every assistant turn carries a thinking part, empty if the model did not
    reason. The generation prompt pre-fills "<think>\n", so a turn sampled without reasoning is "<think>\n</think>...";
    rendering it with an empty ThinkingPart reproduces exactly those tokens, whereas a turn without a thinking part
    renders as "<think></think>" (2026-11-25: 8 K3 turns, mostly the final finish(), broke the train == eval check)."""
    out: list[dict] = []
    system = ""
    for m in messages:
        role = m["role"]
        if role == "system":
            system = (system + "\n\n" + m["content"]) if system else m["content"]
        elif role == "user":
            out.append({"role": "user", "content": m["content"]})
        elif role == "tool":
            tm = {"role": "tool", "content": m["content"], "tool_call_id": m["tool_call_id"]}
            if m.get("name"):
                tm["name"] = m["name"]
            out.append(tm)
        elif role == "assistant":
            text, reasoning = m.get("content") or "", m.get("reasoning_content") or ""
            content = ([renderers.ThinkingPart(type="thinking", thinking=reasoning),
                        renderers.TextPart(type="text", text=text)] if (reasoning or thinking) else text)
            am = {"role": "assistant", "content": content}
            if m.get("tool_calls"):
                am["tool_calls"] = [
                    renderers.ToolCall(id=tc["id"], function=renderers.ToolCall.FunctionBody(
                        name=tc["function"]["name"], arguments=tc["function"]["arguments"]))
                    for tc in m["tool_calls"]]
            out.append(am)
        else:
            raise ValueError(f"unexpected role {role!r}")
    prefix = renderer.create_conversation_prefix_with_tools(
        [{"name": t["name"], "description": t["description"], "parameters": t["parameters"]} for t in tools],
        system_prompt=system)
    return [*prefix, *out]


class TinkerAdapter(ModelAdapter):
    def __init__(self, model: str, temperature: float = 0.0, reasoning_effort: str | None = None,
                 max_tokens: int | None = None):
        super().__init__(model, temperature, reasoning_effort)
        profile = model.split("--", 1)[0]
        if profile not in PROFILES:
            raise ValueError(f"unknown Tinker profile {profile!r}; known: {sorted(PROFILES)}")
        self.base_model, self.renderer_name, self.context = PROFILES[profile]
        self.model_path = os.environ.get("LHR_TINKER_MODEL_PATH") or None
        if "--" in model and not self.model_path:
            raise ValueError(f"{model!r} names a trained checkpoint: set LHR_TINKER_MODEL_PATH")
        if "--" not in model and self.model_path:
            raise ValueError(f"LHR_TINKER_MODEL_PATH is set but {model!r} is a base profile: add --<tag> to the name")
        self.max_tokens = max_tokens or int(os.environ.get("LHR_TINKER_MAX_TOKENS", "16384"))
        tokenizer = get_tokenizer(self.base_model.split(":", 1)[0])
        self.renderer = renderers.get_renderer(self.renderer_name, tokenizer, model_name=self.base_model.split(":", 1)[0])
        service = tinker.ServiceClient()
        self.client = (service.create_sampling_client(model_path=self.model_path) if self.model_path
                       else service.create_sampling_client(base_model=self.base_model))
        self._tool_names: dict[str, str] = {}
        # Exact token trace for on-policy training (D2 RKLD, lhr/distill/rkld.py): LHR_TINKER_TRACE_DIR=<dir> ->
        # <dir>/<trace_id>.jsonl.gz, one line per call: the prompt as a delta on the previous call's prompt+sample
        # ("delta") or whole ("full") when it isn't an extension of it, then the sampled tokens and their logprobs.
        # Each assistant message carries {"trace": trace_id, "call": i} under _lhr so a run maps to its trace.
        self.trace_dir = os.environ.get("LHR_TINKER_TRACE_DIR") or None
        self.trace_id = uuid.uuid4().hex if self.trace_dir else None
        self._seq: list[int] | None = None
        self._last_sample: list[int] = []
        self._rendered_prev: list[int] | None = None
        self.stats = {"base_model": self.base_model, "renderer": self.renderer_name, "model_path": self.model_path,
                      "temperature": temperature, "max_tokens": self.max_tokens, "calls": 0,
                      "malformed": 0, "truncated": 0, "unparsed_tool_calls": 0, "parsed_tool_calls": 0,
                      "coerced_args": 0, "overflow": 0,
                      "trace": self.trace_id, "trace_resets": 0}

    # ---- LAB dicts -> tinker_cookbook Messages ------------------------------------------------------------------
    def _to_renderer_messages(self, messages: list[dict], tools: list[dict]) -> list[dict]:
        return to_renderer_messages(self.renderer, messages, tools, thinking=is_thinking_renderer(self.renderer_name))

    def _coerce_args(self, name: str, arguments: str, tools: list[dict]) -> str:
        """The XML parser json.loads every parameter value, so a string argument whose text is valid JSON
        ("123", "true", "[1]") comes back typed. Turn those back into strings where the tool schema says string.
        And the reverse for booleans: Python-style "True"/"False" (the template's own rendering) -> bool."""
        schema = next((t["parameters"] for t in tools if t["name"] == name), None)
        if not schema:
            return arguments
        try:
            args = json.loads(arguments)
        except json.JSONDecodeError:
            return arguments
        props, changed = schema.get("properties", {}), False
        for k, v in list(args.items()):
            typ = props.get(k, {}).get("type")
            if typ == "string" and not isinstance(v, str):
                args[k] = v if v is None else (json.dumps(v) if isinstance(v, (dict, list)) else str(v))
                changed = True
            elif typ == "boolean" and isinstance(v, str) and v.strip() in BOOL_STRINGS:
                # Nemotron's template writes scalar args with |string -> Python "True"/"False", which the XML parser
                # cannot json-decode, so it returns the STRING "False" (truthy). Read it as the boolean it means.
                args[k] = BOOL_STRINGS[v.strip()]
                changed = True
        if changed:
            self.stats["coerced_args"] += 1
            return json.dumps(args)
        return arguments

    # ---- ModelAdapter ---------------------------------------------------------------------------------------------
    def chat(self, messages: list[dict], tools: list[dict]) -> ModelResponse:
        prompt = self.renderer.build_generation_prompt(self._to_renderer_messages(messages, tools))
        if self.trace_dir:
            prompt = self._splice(prompt)
        n_prompt = prompt.length
        room = self.context - n_prompt
        if room < _MIN_GEN_TOKENS:
            self.stats["overflow"] += 1
            raise RuntimeError(f"context_length_exceeded: prompt {n_prompt} tokens, context {self.context}")
        max_tokens = min(self.max_tokens, room)
        params = tinker.SamplingParams(max_tokens=max_tokens, temperature=self.temperature,
                                       stop=self.renderer.get_stop_sequences())
        last_error = None
        for attempt in range(_MAX_RETRIES):
            try:
                result = self.client.sample(prompt, num_samples=1, sampling_params=params).result()
                break
            except Exception as e:  # noqa: BLE001 -- network / server errors; Tinker raises several types
                last_error = e
                time.sleep(min(60, 10 * (attempt + 1)))
        else:
            raise last_error  # type: ignore[misc]

        tokens = list(result.sequences[0].tokens)
        if self.trace_dir:
            self._record_trace(prompt.to_ints(), tokens, result.sequences[0].logprobs)
        parsed, termination = self.renderer.parse_response(tokens)
        text, thinking = _text_and_thinking(parsed.get("content", ""))
        self.stats["calls"] += 1
        truncated = len(tokens) >= max_tokens
        self.stats["truncated"] += int(truncated)
        self.stats["malformed"] += int(not termination.is_clean)

        unparsed = parsed.get("unparsed_tool_calls") or []
        if unparsed:  # keep them visible: LAB's history, the transcript and the nudge classifier all see the text
            self.stats["unparsed_tool_calls"] += len(unparsed)
            text = "\n".join([text, *(u.raw_text for u in unparsed)]).strip()

        lab_calls, msg_calls = [], []
        for tc in parsed.get("tool_calls") or []:
            cid = tc.id or f"call_{uuid.uuid4().hex[:16]}"
            args = self._coerce_args(tc.function.name, tc.function.arguments or "{}", tools)
            self._tool_names[cid] = tc.function.name
            lab_calls.append(ToolCall(id=cid, name=tc.function.name, arguments=args))
            msg_calls.append({"id": cid, "type": "function", "function": {"name": tc.function.name, "arguments": args}})
        self.stats["parsed_tool_calls"] += len(lab_calls)

        message: dict = {"role": "assistant", "content": text}
        if thinking:
            message["reasoning_content"] = thinking
        if msg_calls:
            message["tool_calls"] = msg_calls
        message["_lhr"] = {"prompt_tokens": n_prompt, "sample_tokens": len(tokens),
                           "termination": str(termination.value), "unparsed": len(unparsed)}
        if self.trace_dir:
            message["_lhr"].update({"trace": self.trace_id, "call": self.stats["calls"] - 1})
        finish = "length" if truncated else ("tool_calls" if lab_calls else "stop")
        return ModelResponse(message=message, tool_calls=lab_calls, text=text, input_tokens=n_prompt,
                             output_tokens=len(tokens), finish_reason=finish)

    def _splice(self, prompt):
        """Training rollouts only (trace mode): keep every earlier turn exactly as it was sampled.
        Re-rendering a parsed assistant turn sometimes tokenizes whitespace differently from what was sampled (one
        "\\n\\n" token vs two "\\n" tokens before a tool call; 2026-11-29 smoke test: 21 of 37 calls, always +-1 token).
        Then each turn would start a new chain and the teacher would re-score the whole history (~8x the cost).
        Fix, as a serving engine with exact KV reuse would: if the new rendered prompt extends the previous rendered
        prompt, the part after it is <re-rendered last turn><end-of-turn><new tool results + generation prefix>;
        use previous prompt (as actually used) + the sampled tokens + that new tail. Replayed on the smoke traces:
        35/35 later calls chain, 0 resets. Anything else (history re-rendered differently, e.g. a nudge strips
        earlier reasoning) falls back to the plain rendered prompt = a new chain. Eval runs (no trace dir) unchanged."""
        ids = prompt.to_ints()
        R, last = self._rendered_prev, self._last_sample
        self._rendered_prev = ids
        if R is None or not last or self._seq is None or len(ids) <= len(R) or ids[:len(R)] != R:
            return prompt
        end = last[-1]
        e = next((i for i in range(len(R), len(ids)) if ids[i] == end), None)
        if e is None or abs((e + 1 - len(R)) - len(last)) > 8:
            return prompt
        self.stats["spliced"] = self.stats.get("spliced", 0) + 1
        return tinker.ModelInput.from_ints(self._seq + ids[e + 1:])

    def _record_trace(self, prompt_ids: list[int], tokens: list[int], logprobs) -> None:
        prev = self._seq
        if prev is not None and len(prompt_ids) >= len(prev) and prompt_ids[:len(prev)] == prev:
            rec = {"delta": prompt_ids[len(prev):]}
        else:
            rec = {"full": prompt_ids}
            if prev is not None:
                self.stats["trace_resets"] += 1
        rec.update({"call": self.stats["calls"], "sample": tokens,
                    "logprobs": None if logprobs is None else [round(float(x), 5) for x in logprobs]})
        self._seq = prompt_ids + tokens
        self._last_sample = tokens
        os.makedirs(self.trace_dir, exist_ok=True)
        with gzip.open(os.path.join(self.trace_dir, f"{self.trace_id}.jsonl.gz"), "at", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")

    def make_tool_result_messages(self, results: list[tuple[str, str]]) -> list[dict]:
        return [{"role": "tool", "tool_call_id": cid, "name": self._tool_names.get(cid, ""), "content": res}
                for cid, res in results]

    def make_system_message(self, content: str) -> dict:
        return {"role": "system", "content": content}

    def make_user_message(self, content: str) -> dict:
        return {"role": "user", "content": content}
