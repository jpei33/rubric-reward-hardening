"""Direction 1: accuracy on known-answer perturbations, original vs rewritten criteria.

    python -m lhr.analysis.d1_pert   -> results/tables/d1_perturb.md

No API calls. Perturbation runs (results/runs/perturb/<id>/) are K3/gpt-oss answers edited to have a KNOWN verdict on
one criterion: a planted error (expected FAIL) or a meaning-preserving paraphrase of a passing answer (expected PASS).
The loop graded them under both wordings (same J3 sampling as the real answers), so the panel's majority verdict can
be scored against the known label. This is the only accuracy (not just agreement) evidence D1 has without a lawyer.
"""

from __future__ import annotations

import json
from collections import Counter

from lhr.analysis.oos import OOS, oos_rejected
from lhr.analysis.rewrite_eval import majority, read_jsonl, side
from lhr.lab.paths import EXPORT_ROOT, REPO_ROOT


def main() -> None:
    rej = oos_rejected()
    rows = []
    for x in read_jsonl(OOS / "winners.jsonl"):
        dec = [d for d in read_jsonl(REPO_ROOT / "data" / "d1" / f"round{x['round']}" / "decisions_astra.jsonl")
               if (d["task"], d["id"]) == (x["task"], x["id"]) and d.get("status") in ("accepted", "resolved")]
        tag = (dec[-1].get("tag") if dec else None) or f"r{x['round']}astra"
        d1 = REPO_ROOT / "data" / "d1" / f"round{x['round']}"
        runs_f = d1 / "runs_astra.txt" if (d1 / "runs_astra.txt").exists() else d1 / "runs.txt"
        for r in runs_f.read_text(encoding="utf-8").split():
            if not r.startswith("perturb/"):
                continue
            p = EXPORT_ROOT / r / "lhr_perturb.json"
            if not p.exists():
                continue
            m = json.loads(p.read_text(encoding="utf-8"))
            if (m["task"], m["criterion"]) != (x["task"], x["id"]):
                continue
            b = majority(list(side(EXPORT_ROOT, r, x["id"], None)["j3"].values()))
            a = majority(list(side(EXPORT_ROOT, r, x["id"], tag)["j3"].values()))
            if b in (None, "tie") or a in (None, "tie"):
                continue
            rows.append({"crit": f"{x['task'].split('/')[-1]} {x['id']}", "kind": m["kind"], "expected": m["expected"],
                         "before": b, "after": a, "reverted": (x["task"], x["id"]) in rej})
    n = len(rows)
    ok_b = sum(r["before"] == r["expected"] for r in rows)
    ok_a = sum(r["after"] == r["expected"] for r in rows)
    by = Counter((r["kind"], r["expected"]) for r in rows)
    L = ["# D1: accuracy on known-answer perturbations", "",
         f"{n} perturbation answers with a known correct verdict, covering {len({r['crit'] for r in rows})} of the "
         f"{len(read_jsonl(OOS / 'winners.jsonl'))} rewritten criteria ({', '.join(f'{k} -> {e}: {c}' for (k, e), c in by.items())}).", "",
         "| | original wording | rewritten |", "|---|---|---|",
         f"| panel majority matches the known verdict | {ok_b}/{n} | {ok_a}/{n} |", "",
         "| criterion | perturbation | expected | original | rewritten |", "|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['crit']}{' (reverted)' if r['reverted'] else ''} | {r['kind']} | {r['expected']} | "
                 f"{r['before']}{'' if r['before'] == r['expected'] else ' ✗'} | {r['after']}{'' if r['after'] == r['expected'] else ' ✗'} |")
    out = REPO_ROOT / "results" / "tables" / "d1_perturb.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    print(f"-> {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
