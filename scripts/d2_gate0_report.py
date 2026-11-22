"""Gate 0 summary: one line per Tinker smoke run (d2_smoke-*), latest attempt per task x model.
    uv run python scripts/d2_gate0_report.py [phase-prefix, default d2_smoke-both]
"""
import json
import sys

from lhr.lab.paths import lab_root

prefix = sys.argv[1] if len(sys.argv) > 1 else "d2_smoke-both"
latest = {}
for d in sorted((lab_root() / "results").glob(f"*/*/tinker-nemotron*/{prefix}-a*")):
    latest[(d.parent.parent.name, d.parent.name)] = d  # sorted -> highest attempt wins (a1..a9)
rows = []
for (task, model), d in sorted(latest.items(), key=lambda kv: (kv[0][1], kv[0][0])):
    m = json.loads((d / "metrics.json").read_text()) if (d / "metrics.json").exists() else {}
    e = json.loads((d / "lhr_env.json").read_text()) if (d / "lhr_env.json").exists() else {}
    t = e.get("tinker", {})
    docx = [p.name for p in (d / "output").glob("*.docx")] if (d / "output").exists() else []
    rows.append((model, m.get("finish_reason"), bool(docx)))
    print(f"{model:28s} {task[:50]:50s} {d.name:18s} {str(m.get('finish_reason')):17s} turns={m.get('turn_count')!s:3s} "
          f"in={m.get('input_tokens', 0):>9,} out={m.get('output_tokens', 0):>7,} nudges={e.get('nudges_used')} "
          f"tool_calls={t.get('parsed_tool_calls')} unparsed={t.get('unparsed_tool_calls')} malformed={t.get('malformed')} "
          f"truncated={t.get('truncated')} docx={docx}")
print()
for model in sorted({r[0] for r in rows}):
    rs = [r for r in rows if r[0] == model]
    print(f"{model:28s} runs={len(rs)} finish_tool={sum(r[1] == 'finish_tool' for r in rs)} "
          f"overflow={sum(r[1] == 'context_overflow' for r in rs)} wrote_docx={sum(r[2] for r in rs)}")
