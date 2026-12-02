"""Direction 1 short-version test: original vs full rewrite vs short version (original + <= 2 sentences).

    python -m lhr.analysis.d1_short   -> results/tables/d1_short.md

No API calls. Same out-of-sample answers and sampling as lhr.analysis.oos (tags oos_orig / oos_rw / oos_short), all 24
pre-registered rewrites. If the short version matches the full rewrite's agreement, the extra length was not needed.
"""

from __future__ import annotations

import pandas as pd

from lhr.analysis.oos import OOS, _side, read_list, task_of
from lhr.analysis.rewrite_eval import read_jsonl, summarize_side
from lhr.analysis.stats import paired_bootstrap_diff
from lhr.lab.paths import REPO_ROOT

RUN_LISTS = ["data/d1/oos/runs_tier0.txt", "results/runs_d1oos_kimi-k3.txt",
             "results/runs_d1oos-both_gpt-oss-120b.txt", "results/runs_d1oos-both_minimax-m3.txt"]
FORMS = {"orig": "oos_orig", "rw": "oos_rw", "short": "oos_short"}


def _ci(a, b) -> str:
    d, lo, hi = paired_bootstrap_diff(a, b)
    return f"{d * 100:+.1f} pts [{lo * 100:+.1f}, {hi * 100:+.1f}]"


def main() -> None:
    w = read_jsonl(OOS / "winners.jsonl")
    shorts = {(r["task"], r["id"]): r for r in read_jsonl(OOS / "shorts.jsonl") if r.get("short")}
    rows = []
    for r in sorted({x for f in RUN_LISTS for x in read_list(f)}):
        for x in w:
            if x["task"] != task_of(r) or (x["task"], x["id"]) not in shorts:
                continue
            s = {k: summarize_side(_side(r, x["id"], tag)) for k, tag in FORMS.items()}
            if any(v["n_j3"] < 3 for v in s.values()):
                continue
            row = {"run": r, "task": x["task"], "id": x["id"]}
            for k, v in s.items():
                row.update({f"split_{k}": v["split"], f"pass_{k}": v["pass_rate"],
                            f"t0_{k}": v["t0_unstable"] / v["t0_n"] if v["t0_n"] else 0.0,
                            f"t1_{k}": v["t1_unstable"] / v["t1_n"] if v["t1_n"] else 0.0})
            rows.append(row)
    df = pd.DataFrame(rows)
    L = ["# D1 short-version test: is the length needed?", ""]
    if df.empty:
        L.append("Not graded yet: FORMS=short bash scripts/d1_oos.sh grade <runs-file> (and write), for each run list.")
    else:
        lens = pd.DataFrame(shorts.values())
        L += [f"{len(df)} (answer, criterion) pairs, {df[['task', 'id']].drop_duplicates().shape[0]} criteria. Mean length: "
              f"original {lens.len_original.mean():.0f} chars, short {lens.len_short.mean():.0f}, full rewrite "
              f"{lens.len_rewrite.mean():.0f}.", "",
              "| metric | original | full rewrite | short version | short vs original | short vs full rewrite |",
              "|---|---|---|---|---|---|"]
        for m, name in [("split", "judges disagree"), ("t1", "same judge flips, T=1 (share of judges)"),
                        ("t0", "same judge flips, T=0 (share of judges)"), ("pass", "pass rate")]:
            L.append(f"| {name} | {df[f'{m}_orig'].mean():.1%} | {df[f'{m}_rw'].mean():.1%} | {df[f'{m}_short'].mean():.1%} | "
                     f"{_ci(df[f'{m}_orig'], df[f'{m}_short'])} | {_ci(df[f'{m}_rw'], df[f'{m}_short'])} |")
    out = REPO_ROOT / "results" / "tables" / "d1_short.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    print(f"-> {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
