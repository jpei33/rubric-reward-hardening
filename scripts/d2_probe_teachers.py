"""D2 Step 0.3: one tool-calling request per teacher (< $0.05 total) through the same APIs LAB's adapters use.
    uv run python scripts/d2_probe_teachers.py
K3  (Fireworks chat completions, LAB FireworksAdapter, reasoning_effort null as in Phase 1): does the response carry
    per-turn reasoning (`reasoning_content`, or <think> in content)? Arm A needs it.
Astra (OpenAI Responses API, LAB OpenAIAdapter): does `gpt-6-astra` answer with a function_call item? Arm C needs it.
"""
import json
import os

import openai

from lhr.env import load_env

load_env()
TOOL = {"name": "read", "description": "Read a document from the matter folder.",
        "parameters": {"type": "object", "properties": {"file_path": {"type": "string"}}, "required": ["file_path"]}}
TASK = ("The matter folder has term-sheet.docx and credit-agreement.docx. Check whether the credit agreement's "
        "interest margin matches the term sheet. Start by reading the documents you need.")

fw = openai.OpenAI(api_key=os.environ["FIREWORKS_API_KEY"], base_url="https://api.fireworks.ai/inference/v1")
r = fw.chat.completions.create(model="accounts/fireworks/models/kimi-k3", messages=[{"role": "user", "content": TASK}],
                               tools=[{"type": "function", "function": TOOL}], max_tokens=4096, temperature=0.0)
m = r.choices[0].message.model_dump(exclude_none=True)
rc = m.get("reasoning_content") or ""
print("K3 keys:", sorted(m), "| finish:", r.choices[0].finish_reason, "| usage:", r.usage.prompt_tokens, r.usage.completion_tokens)
print(f"K3 reasoning_content: {len(rc)} chars | <think> in content: {'<think>' in (m.get('content') or '')}")
print("K3 reasoning preview:", rc[:300].replace("\n", " "))
print("K3 tool_calls:", [(t["function"]["name"], t["function"]["arguments"]) for t in m.get("tool_calls", [])])

oa = openai.OpenAI(api_key=os.environ["OPENAI_API_KEY"])
r2 = oa.responses.create(model="gpt-6-astra", input=[{"role": "user", "content": TASK}],
                         tools=[{"type": "function", **TOOL}], max_output_tokens=4096)
print("\nAstra output item types:", [it.type for it in r2.output], "| usage:", r2.usage.input_tokens, r2.usage.output_tokens)
for it in r2.output:
    if it.type == "function_call":
        print("Astra function_call:", it.name, it.arguments)
    if it.type == "reasoning":
        print("Astra reasoning item: summary parts", len(getattr(it, "summary", []) or []),
              "| encrypted:", bool(getattr(it, "encrypted_content", None)), "(not used: arm C is no-CoT)")
