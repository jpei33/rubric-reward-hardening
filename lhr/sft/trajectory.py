"""One view of a teacher run's saved conversation (lhr_messages.jsonl.gz), whatever API wrote it.

Two formats come out of LAB's adapters:
  chat (K3 via Fireworks):  {"role": "assistant", "content", "tool_calls": [{"id", "function": {"name", "arguments"}}],
                             "reasoning_content"} and {"role": "tool", "tool_call_id", "content"}
  responses (GPT-6 Astra):  {"role": "assistant", "output": [{"type": "function_call"|"message"|"reasoning", ...}]}
                             and {"type": "function_call_output", "call_id", "output"}  (reasoning is encrypted)
`steps()` turns either into a flat list of Step(kind, ...) in conversation order:
  kind "system" | "user" | "assistant" (text + visible reasoning) | "call" (tool name + parsed args) | "result" (tool output)
"""

from __future__ import annotations

import gzip
import json
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Step:
    kind: str
    text: str = ""                 # message text / tool output
    reasoning: str = ""            # visible reasoning (K3 only)
    name: str = ""                 # tool name (call / result)
    args: dict = field(default_factory=dict)
    call_id: str = ""


def _args(raw) -> dict:
    if isinstance(raw, dict):
        return raw
    try:
        v = json.loads(raw or "{}")
        return v if isinstance(v, dict) else {"_raw": raw}
    except (json.JSONDecodeError, TypeError):
        return {"_raw": raw}


def _text(content) -> str:
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(c.get("text", "") if isinstance(c, dict) else str(c) for c in content)
    return str(content)


def load_messages(rd: Path) -> list[dict]:
    with gzip.open(Path(rd) / "lhr_messages.jsonl.gz", "rt", encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def steps(messages: list[dict]) -> list[Step]:
    out: list[Step] = []
    names: dict[str, str] = {}
    for m in messages:
        role, typ = m.get("role"), m.get("type")
        if role in ("system", "user"):
            out.append(Step(role, _text(m.get("content"))))
        elif role == "assistant" and "output" in m:                       # responses API
            for it in m["output"]:
                t = it.get("type")
                if t == "message":
                    out.append(Step("assistant", _text(it.get("content"))))
                elif t == "function_call":
                    names[it["call_id"]] = it["name"]
                    out.append(Step("call", name=it["name"], args=_args(it.get("arguments")), call_id=it["call_id"]))
                elif t == "reasoning":
                    vis = " ".join(s.get("text", "") for s in it.get("summary") or [] if isinstance(s, dict))
                    if vis:
                        out.append(Step("assistant", reasoning=vis))
        elif role == "assistant":                                         # chat completions
            txt, rc = _text(m.get("content")), m.get("reasoning_content") or ""
            if txt or rc:
                out.append(Step("assistant", txt, reasoning=rc))
            for tc in m.get("tool_calls") or []:
                fn = tc.get("function") or tc
                names[tc.get("id", "")] = fn.get("name", "")
                out.append(Step("call", name=fn.get("name", ""), args=_args(fn.get("arguments")), call_id=tc.get("id", "")))
        elif role == "tool":
            cid = m.get("tool_call_id", "")
            out.append(Step("result", _text(m.get("content")), name=names.get(cid, ""), call_id=cid))
        elif typ == "function_call_output":
            cid = m.get("call_id", "")
            out.append(Step("result", _text(m.get("output")), name=names.get(cid, ""), call_id=cid))
    return out


def call_text(s: Step) -> str:
    """Everything a call says, as one string (paths, commands, written content)."""
    return " ".join(str(v) for v in s.args.values())
