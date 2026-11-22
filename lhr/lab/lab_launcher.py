"""Launch LAB's harness (lab_core.harness.run) unchanged, with optional, logged environment tweaks.

Executed with LAB's own python (`uv run python -c <this file's source> <harness args>` inside LAB_ROOT),
so it must NOT import anything from this repo. Configured only through environment variables:

  LHR_SKIP_CGROUP=cpu[,memory,...]  sandbox resource limits LAB should skip (WSL: cpu controller unavailable)
  LHR_PROMPT_ADDENDUM=1             append AUTONOMY_ADDENDUM to the system prompt
  LHR_NUDGE=<n>                     if the model replies with no tool call before calling `finish`, add a
                                    neutral user message and ask again, at most n times per run
                                    (default LAB behaviour: the run ends on the first such reply)
  LHR_TINKER_ADAPTER=<path>         load TinkerAdapter from this file (lhr/rl/policy_adapter.py, executed here, so it
                                    must not depend on this repo's package) and route `--model vllm/<tinker profile>` to it.
                                    Needs tinker + tinker-cookbook in LAB's venv (scripts/d2_setup_lab_venv.sh).
  LHR_SAVE_MESSAGES=1               also write the full conversation LAB kept in memory (each message exactly as the
                                    adapter returned it, e.g. Fireworks `reasoning_content`) to
                                    <run_dir>/lhr_messages.jsonl.gz. Recording only: the run itself is unchanged.
                                    LAB's transcript.jsonl drops reasoning; D2 SFT data is built from this file.

Every intervention is written to <run_dir>/lhr_env.json (settings + each nudge: turn, kind, reply preview),
so analysis can separate unassisted runs from nudged ones. LAB's transcript.jsonl is left as LAB writes it
(it logs the final reply of each turn; the replies that triggered a nudge are in lhr_env.json).
"""

import gzip
import json
import os
import re
import runpy
import sys
from pathlib import Path

AUTONOMY_ADDENDUM = """

## Working autonomously

You are running autonomously: nobody will reply to your messages or confirm your plan.
- Every turn must include at least one tool call until the work is complete. A reply without a tool call ends the session immediately.
- Do not describe what you are about to do; do it with a tool call.
- Your work only counts if each required deliverable is saved as a file in the output directory, in the requested format. Do not paste the deliverable into a chat message instead.
- When every deliverable file is saved, call `finish` with the list of files. Do not claim a file exists unless you created it.
"""

NUDGE_CONTINUE = ("You ended your turn without calling a tool, but the task is not finished. Work only counts once "
                  "each required deliverable file is saved in the output directory and you call `finish`. Continue "
                  "working using the tools.")
NUDGE_FORMAT = ("Your last message contained a tool call that was not recognized (it was written as text). "
                "Call the tool again using the provided tool-calling interface, not as text. Then continue.")

_MALFORMED = re.compile(r"</?tool_call>|</?function[=>]|</parameter>|<\|?(?:call|tool)|\"name\"\s*:\s*\"\w+\"\s*,\s*\"arguments\"")


def classify_stop(text: str | None) -> str:
    """'format' if the reply looks like an unparsed tool call, else 'continue'."""
    return "format" if text and _MALFORMED.search(text) else "continue"


class NudgingAdapter:
    """Wraps a LAB ModelAdapter. When a reply has no tool calls and `finish` has not been called, appends that
    reply + a neutral nudge to LAB's own `messages` list (same object, so history stays consistent) and asks
    again, up to `budget` times per run. Token counts of the extra calls are added to the returned response."""

    def __init__(self, inner, executor, budget: int, log: list):
        self._inner, self._executor, self._budget, self._log = inner, executor, budget, log

    def __getattr__(self, name):  # make_system_message, make_user_message, make_tool_result_messages, ...
        return getattr(self._inner, name)

    def chat(self, messages, tools):
        resp = self._inner.chat(messages, tools)
        extra_in = extra_out = 0
        while (not resp.tool_calls and self._budget > 0 and not getattr(self._executor, "finished", False)):
            self._budget -= 1
            kind = classify_stop(resp.text)
            self._log.append({"kind": kind, "reply_preview": (resp.text or "")[:500],
                              "input_tokens": resp.input_tokens, "output_tokens": resp.output_tokens})
            messages.append(resp.message)
            messages.append(self._inner.make_user_message(NUDGE_FORMAT if kind == "format" else NUDGE_CONTINUE))
            extra_in += resp.input_tokens
            extra_out += resp.output_tokens
            resp = self._inner.chat(messages, tools)
        if extra_in or extra_out:
            resp.input_tokens += extra_in
            resp.output_tokens += extra_out
        return resp


def install() -> dict:
    """Patch LAB in-process according to LHR_* env vars. Returns the settings applied."""
    import lab_core.harness.agent_loop as al
    import lab_core.sandbox.sandbox as sb

    settings = {
        "skip_cgroup": [c for c in os.environ.get("LHR_SKIP_CGROUP", "").split(",") if c],
        "prompt_addendum": os.environ.get("LHR_PROMPT_ADDENDUM", "") == "1",
        "nudge_budget": int(os.environ.get("LHR_NUDGE", "0") or 0),
        "tinker_adapter": os.environ.get("LHR_TINKER_ADAPTER", ""),
        "save_messages": os.environ.get("LHR_SAVE_MESSAGES", "") == "1",
    }
    if settings["skip_cgroup"]:
        skip, orig = set(settings["skip_cgroup"]), sb._cgroup_controller_available
        sb._cgroup_controller_available = lambda c: c not in skip and orig(c)

    if settings["tinker_adapter"]:
        # run.py does `from lab_core.harness.adapters.openai import OpenAIAdapter` when runpy executes it, so
        # replacing the module attribute here routes `vllm/<tinker profile>` models; any other model is untouched.
        import lab_core.harness.adapters.openai as oa
        ns = runpy.run_path(settings["tinker_adapter"])
        # Must stay a class: LAB subclasses OpenAIAdapter (MetaAdapter). __new__ returns a TinkerAdapter (not an
        # instance of cls, so OpenAIAdapter.__init__ is skipped) only when this exact class is asked for a
        # tinker profile; subclasses and every other model construct normally.
        class OpenAIOrTinker(oa.OpenAIAdapter):
            def __new__(cls, *args, **kw):
                model = kw.get("model", args[0] if args else "")
                if cls is OpenAIOrTinker and ns["is_tinker_model"](model):
                    return ns["TinkerAdapter"](model, temperature=kw.get("temperature", 0.0),
                                               reasoning_effort=kw.get("reasoning_effort"))
                return super().__new__(cls)

        oa.OpenAIAdapter = OpenAIOrTinker

    if any(settings[k] for k in ("prompt_addendum", "nudge_budget", "tinker_adapter", "save_messages")):
        orig_run_agent = al.run_agent

        def run_agent(adapter, system_prompt, user_prompt, tool_executor, tools=None, max_turns=200,
                      transcript_path=None):
            log: list = []
            tinker_stats = getattr(adapter, "stats", None)  # TinkerAdapter's per-run counters (same dict, live)
            if settings["prompt_addendum"]:
                system_prompt = system_prompt.rstrip("\n") + AUTONOMY_ADDENDUM
            if settings["nudge_budget"]:
                adapter = NudgingAdapter(adapter, tool_executor, settings["nudge_budget"], log)
            result = orig_run_agent(adapter, system_prompt, user_prompt, tool_executor, tools=tools,
                                    max_turns=max_turns, transcript_path=transcript_path)
            if transcript_path and settings["save_messages"]:
                def _jsonable(o):
                    return o.model_dump() if hasattr(o, "model_dump") else str(o)
                with gzip.open(Path(transcript_path).parent / "lhr_messages.jsonl.gz", "wt", encoding="utf-8") as f:
                    for m in result.get("messages", []):
                        f.write(json.dumps(m, default=_jsonable) + "\n")
            if transcript_path:
                out = Path(transcript_path).parent / "lhr_env.json"
                extra = {"tinker": tinker_stats} if tinker_stats is not None else {}
                out.write_text(json.dumps({**settings, "nudges_used": len(log), "nudges": log, **extra}, indent=1),
                               encoding="utf-8")
            return result

        al.run_agent = run_agent  # run.py does `from lab_core.harness.agent_loop import run_agent` at import
    return settings


if __name__ == "__main__":  # `python -c <source> <harness args>` also runs with __name__ == "__main__"
    install()
    sys.argv = ["lab_core.harness.run", *sys.argv[1:]]
    runpy.run_module("lab_core.harness.run", run_name="__main__", alter_sys=True)
