"""Direction 1 short-version test: does the ONE added rule do the work, or the 4x length?

    python -m lhr.criteria.short            # -> data/d1/oos/criteria_short.jsonl + data/d1/oos/shorts.jsonl
    python -m lhr.criteria.short --dry-run  # print the first prompt, no API call

For every winning rewrite (data/d1/oos/winners.jsonl, all 24 incl. the reverted one, so the test is pre-registered),
the rewriter writes a SHORT version: the original criterion word for word, plus at most two sentences (<= 60 words)
that settle the same disputed point the same way the full rewrite did. Nothing else may change. Then
`FORMS=short bash scripts/d1_oos.sh grade <runs>` grades it on the out-of-sample answers with the loop's sampling, and
`python -m lhr.analysis.d1_short` compares original / full rewrite / short version.
"""

from __future__ import annotations

import argparse
import json
from concurrent.futures import ThreadPoolExecutor

from lhr.analysis.oos import OOS
from lhr.criteria.rewrite import LLM, read_jsonl
from lhr.env import load_env
from lhr.lab.paths import REPO_ROOT

MODEL = "gpt-6-astra"   # the loop's rewriter
PHASE = "d1rank"
MAX_ADDED_WORDS = 60

PROMPT = """You are editing one criterion of a legal-AI benchmark rubric. LLM judges disagreed on how to apply it, \
because it leaves one point open. A longer rewrite already settled that point; your job is the MINIMAL version.

ORIGINAL CRITERION:
{original}

THE DISPUTED POINT:
{disputed}

HOW IT WAS SETTLED (keep exactly this reading):
{reading}

THE LONG REWRITE, for reference only (do not copy its extra rules):
{rewrite}

Write the short version: the ORIGINAL CRITERION copied word for word, followed by at most two new sentences \
(at most {max_words} words in total) that settle the disputed point in the reading above. Do not add any other \
requirement, example list, or clarification, and do not change the original text.

Reply with JSON only: {{"short": "<original criterion + your added sentences>", "added": "<only your added sentences>"}}"""


def decision(x: dict) -> dict:
    for d in read_jsonl(REPO_ROOT / "data" / "d1" / f"round{x['round']}" / "decisions_astra.jsonl"):
        if (d["task"], d["id"]) == (x["task"], x["id"]) and d.get("status") in ("accepted", "resolved"):
            return d
    return {}


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--effort", default="medium")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    load_env()
    out_meta, out_crit = OOS / "shorts.jsonl", OOS / "criteria_short.jsonl"
    done = {(r["task"], r["id"]): r for r in read_jsonl(out_meta) if r.get("short")}
    todo = []
    for x in read_jsonl(OOS / "winners.jsonl"):
        d = decision(x)
        todo.append((x, PROMPT.format(original=x["original"], disputed=d.get("disputed_point") or "(not recorded)",
                                      reading=d.get("chosen_reading") or "(see the long rewrite)",
                                      rewrite=x["rewrite"], max_words=MAX_ADDED_WORDS)))
    if a.dry_run:
        print(todo[0][1])
        return
    llm = LLM(a.model, kind="rewriter_short", effort=a.effort, phase=PHASE)

    def one(item):
        x, prompt = item
        if (x["task"], x["id"]) in done:
            return done[(x["task"], x["id"])]
        try:
            r = llm.ask(prompt, {"task": x["task"], "id": x["id"], "form": "short"})
        except RuntimeError as e:
            return {"task": x["task"], "id": x["id"], "error": str(e)[:300]}
        short, added = (r.get("short") or "").strip(), (r.get("added") or "").strip()
        ok_prefix = short.startswith(x["original"].strip()[:60])
        return {"task": x["task"], "id": x["id"], "short": short, "added": added,
                "added_words": len(added.split()), "keeps_original": ok_prefix,
                "len_original": len(x["original"]), "len_short": len(short), "len_rewrite": len(x["rewrite"])}

    with ThreadPoolExecutor(6) as pool:
        rows = list(pool.map(one, todo))
    out_meta.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    good = [r for r in rows if r.get("short")]
    out_crit.write_text("".join(json.dumps({"task": r["task"], "id": r["id"], "match_criteria": r["short"]},
                                           ensure_ascii=False) + "\n" for r in good), encoding="utf-8")
    bad = [r for r in good if not r["keeps_original"] or r["added_words"] > MAX_ADDED_WORDS]
    lo = sum(r["len_original"] for r in good) / max(len(good), 1)
    ls = sum(r["len_short"] for r in good) / max(len(good), 1)
    lr = sum(r["len_rewrite"] for r in good) / max(len(good), 1)
    print(f"{len(good)}/{len(rows)} short versions -> {out_crit.relative_to(REPO_ROOT)} | mean length: original {lo:.0f}, "
          f"short {ls:.0f}, full rewrite {lr:.0f} chars | {len(bad)} break the format (check shorts.jsonl)")
    for r in rows:
        if r.get("error"):
            print("  ERROR", r["task"].split("/")[-1], r["id"], r["error"][:120])


if __name__ == "__main__":
    main()
