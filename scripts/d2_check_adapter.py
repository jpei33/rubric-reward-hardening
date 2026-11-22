"""Offline check of lhr/rl/policy_adapter.py's render -> parse path. Spends nothing (no sampling); needs the
Nemotron tokenizer from Hugging Face and LAB's venv with tinker-cookbook (scripts/d2_setup_lab_venv.sh).

Run from external/harvey-labs (LAB's python, so lab_core imports):
    uv run --no-sync python ../../scripts/d2_check_adapter.py

Checks:
 1. A LAB-shaped conversation (system + tools, user, assistant with reasoning + tool call, tool result) renders.
 2. A hand-written Nemotron XML reply parses into a tool call with the right name and JSON arguments, reasoning
    goes to reasoning_content, and a string argument whose text looks like JSON ("123") stays a string.
 3. Reasoning from earlier turns is kept in the prompt (no nudge = one user message) and collapsed after a
    later user message (nudge), as NOTES 2026-11-21 says.
 4. Reasoning-off profile ends the prompt with <think></think>.
"""

import json
import runpy
import sys
from pathlib import Path

ADAPTER = Path(__file__).resolve().parents[1] / "lhr" / "rl" / "policy_adapter.py"
ns = runpy.run_path(str(ADAPTER))
TinkerAdapter = ns["TinkerAdapter"]

TOOLS = [{"name": "write_file", "description": "Write a file.",
          "parameters": {"type": "object", "properties": {"path": {"type": "string"}, "content": {"type": "string"}},
                         "required": ["path", "content"]}}]


def make(profile):
    a = TinkerAdapter.__new__(TinkerAdapter)  # skip __init__: no Tinker client, no network to Tinker
    a.base_model, a.renderer_name, a.context = ns["PROFILES"][profile]
    tok = ns["get_tokenizer"](a.base_model)
    a.renderer = ns["renderers"].get_renderer(a.renderer_name, tok, model_name=a.base_model)
    a._tool_names, a.stats = {}, {"coerced_args": 0}
    return a, tok


def decode(a, tok, msgs):
    return tok.decode(a.renderer.build_generation_prompt(a._to_renderer_messages(msgs, TOOLS)).to_ints())


def main():
    a, tok = make("tinker-nemotron-think")
    conv = [{"role": "system", "content": "You are a lawyer."}, {"role": "user", "content": "Draft the memo."},
            {"role": "assistant", "content": "", "reasoning_content": "SECRET-REASONING-1",
             "tool_calls": [{"id": "c1", "type": "function",
                             "function": {"name": "write_file", "arguments": json.dumps({"path": "a.txt", "content": "x"})}}]},
            {"role": "tool", "tool_call_id": "c1", "name": "write_file", "content": "ok"}]
    text = decode(a, tok, conv)
    assert "<function=write_file>" in text and "write_file" in text.split("<tools>")[1], "tools/tool call not rendered"
    assert "SECRET-REASONING-1" in text, "reasoning dropped although there was no later user message"
    print("1+3a ok: renders; earlier reasoning kept within an episode")

    nudged = [*conv, {"role": "user", "content": "Continue."}]
    assert "SECRET-REASONING-1" not in decode(a, tok, nudged), "expected reasoning collapsed before a nudge"
    print("3b ok: reasoning before a nudge (user message) is collapsed, as documented")

    reply = ("Let me save it.</think>I'll write the file.\n<tool_call>\n<function=write_file>\n<parameter=path>\n"
             "memo.docx\n</parameter>\n<parameter=content>\n123\n</parameter>\n</function>\n</tool_call>\n")
    toks = tok.encode(reply, add_special_tokens=False) + [tok.convert_tokens_to_ids("<|im_end|>")]
    parsed, term = a.renderer.parse_response(toks)
    calls = parsed.get("tool_calls") or []
    assert term.is_clean and len(calls) == 1 and calls[0].function.name == "write_file", (term, parsed)
    args = json.loads(a._coerce_args("write_file", calls[0].function.arguments, TOOLS))
    assert args == {"path": "memo.docx", "content": "123"}, args
    th = ns["_text_and_thinking"](parsed["content"])
    assert "Let me save it." in th[1], th
    print("2 ok: XML tool call parsed; reasoning separated; '123' kept as a string after coercion")

    b, tok2 = make("tinker-nemotron-nothink")
    assert decode(b, tok2, conv[:2]).rstrip().endswith("<think></think>"), "reasoning-off suffix missing"
    print("4 ok: reasoning-off prompt ends with <think></think>")
    print("ALL OK")


if __name__ == "__main__":
    sys.exit(main())
