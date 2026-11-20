"""Direction 1, step D1.2: did the rewritten criteria get more reliable without changing what they measure?

    python -m lhr.analysis.rewrite_eval --round 1
      -> results/tables/d1_rewrite_round1.md, data/d1/round1/decisions.jsonl, data/d1/round1/eval.csv
    python -m lhr.analysis.rewrite_eval --round 1 --arm astra      # another rewriter arm (tag r1astra)
      -> results/tables/d1_rewrite_round1_astra.md, data/d1/round1/decisions_astra.jsonl, ...

No API calls. For every rewritten criterion, "before" and "after" are graded the same way on the same answers:
  * cross-judge (J3): DeepSeek s0 (T=0), GLM s0 (T=0), Sonnet s0 (default sampling)
  * T=0 repeats: DeepSeek and GLM s0-s3 (self-disagreement as LAB grades)
  * T=1 repeats: DeepSeek and GLM s11-s15
"after" files carry the round tag (<judge>__r<N>[__s<k>].json, written by scripts/d1_rewrite_round.sh).

Three outcomes per rewritten criterion:
  ACCEPTED  every guardrail holds and the checker found the same meaning (a pure clarification).
  RESOLVED  every guardrail holds, and the only substantive change settles the DISPUTED point by choosing a reading.
            Kept out of the "accepted" curve until the rubric author signs off; listed with the reading it chose and
            whether that reading matches what most judges already did ("direction").
  REJECTED  otherwise; the original criterion is kept, and the next round retries it with the reasons as feedback.
Guardrails:
  1. reliability : cross-judge splits, T=0 and T=1 unstable (answer, judge) pairs each do not increase, and their
                   sum decreases. Nothing measurable to fix (all 0 before) -> not accepted ("no measurable gain").
                   (T=0 counts only where both sides have >= 3 T=0 gradings.)
  2. anchors     : answers the original graded unanimously and stably (all J3 + all T=1 samples agree) keep the same
                   J3-majority verdict.
  3. sensitivity : perturbation runs for this criterion keep their verdict where the original majority matched the
                   expected label (planted errors still FAIL, paraphrases still PASS). n/a if there are none.
  4. discrimination: if the original separated the two answers clearly (pass-rate gap >= 0.5), the gap stays >= 0.25.
  5. meaning     : the independent checker found no substantive change (ACCEPTED), or changes only on the disputed
                   point (RESOLVED). Any change outside it rejects the rewrite.
Direction (RESOLVED only): on answers the original split on, does the rewrite's verdict match the majority of ALL
original grades (J3 + T=0 + T=1)? "with majority" = it codified what most judges already did.
Control for regression to the mean: the criteria were SELECTED because judges split on them (Phase 1 grades), so
re-grading even the unchanged text splits less often. The report shows the split rate of the ORIGINAL text on fresh,
independent repeats (DeepSeek s1, GLM s1, Sonnet s11 from D1.1) next to the rewrite's; the rewrite's effect is the
gap between those two, not between the selection grades and the rewrite.
Best-of-N rounds (--variants N): each criterion has N rewrites, each graded under tag r<N><arm>_v<k>. The winner is
the variant that passes every guardrail (accepted over resolved, then the largest drop in splits + flips, then the
smallest pass-rate shift). Winners are written to confirm[_arm].jsonl.
Confirmation (--confirm, after `d1_rewrite_round.sh --confirm`): winners are re-graded on FRESH repeats (T=0 s4-s7,
T=1 s16-s20, J3 = DeepSeek s4 / GLM s4 / Sonnet s1, tag <tag>_conf) and must pass guardrails 1, 2 and 4 again.
Trying N rewrites and keeping the best one selects for judge noise; only confirmed winners count in the curve.
--write-confirm writes confirm[_arm].jsonl for an earlier round's winners, so they can be confirmed too.
GPT-5.5 (if graded with --gpt55) is reported only: agreement with the J3 majority before vs after.
"""

from __future__ import annotations

import argparse
import json
from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd

from lhr.analysis.stats import paired_bootstrap_diff
from lhr.lab.paths import EXPORT_ROOT, REPO_ROOT

J3 = ["deepseek-v4p1-flash", "glm-5p3-flash", "claude-sonnet-4-6"]
OPEN = ["deepseek-v4p1-flash", "glm-5p3-flash"]
T0_IDX = [0, 1, 2, 3]
FRESH = {"deepseek-v4p1-flash": 1, "glm-5p3-flash": 1, "claude-sonnet-4-6": 11}  # independent repeats (D1.1)
T1_IDX = [11, 12, 13, 14, 15]
HELD_OUT = "gpt-5.5"
# which sample index each grade comes from
ORIGINAL = {"j3": {"deepseek-v4p1-flash": 0, "glm-5p3-flash": 0, "claude-sonnet-4-6": 0},
            "t0": [0, 1, 2, 3], "t1": [11, 12, 13, 14, 15]}
CONFIRM = {"j3": {"deepseek-v4p1-flash": 4, "glm-5p3-flash": 4, "claude-sonnet-4-6": 1},
           "t0": [4, 5, 6, 7], "t1": [16, 17, 18, 19, 20]}
GAP_CLEAR, GAP_KEEP = 0.5, 0.25


def read_jsonl(p: Path) -> list[dict]:
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()] if p.exists() else []


@lru_cache(maxsize=None)
def _file_verdicts(path: str) -> dict[str, str]:
    p = Path(path)
    if not p.exists():
        return {}
    return {c["id"]: c["verdict"] for c in json.loads(p.read_text(encoding="utf-8")).get("criteria_results", [])
            if c.get("verdict") in ("pass", "fail")}


def verdict(root: Path, run: str, judge: str, cid: str, tag: str | None = None, k: int = 0) -> str | None:
    name = judge + (f"__{tag}" if tag else "") + (f"__s{k}" if k else "")
    return _file_verdicts(str(root / run / "lhr_scores" / f"{name}.json")).get(cid)


def majority(vs: list[str | None]) -> str | None:
    vs = [v for v in vs if v]
    if not vs:
        return None
    p = sum(v == "pass" for v in vs)
    return "pass" if p * 2 > len(vs) else "fail" if p * 2 < len(vs) else "tie"


def side(root: Path, run: str, cid: str, tag: str | None, smp: dict | None = None) -> dict:
    """All grades of one (run, criterion) for one side (before: tag None; after: tag rN)."""
    smp = smp or ORIGINAL
    j3 = {j: verdict(root, run, j, cid, tag, smp["j3"][j]) for j in J3}
    t0 = {j: [verdict(root, run, j, cid, tag, k) for k in smp["t0"]] for j in OPEN}
    t1 = {j: [verdict(root, run, j, cid, tag, k) for k in smp["t1"]] for j in OPEN}
    return {"j3": j3, "t0": t0, "t1": t1}


def summarize_side(s: dict) -> dict:
    j3 = [v for v in s["j3"].values() if v]
    t1_unstable = sum(len({v for v in vs if v}) > 1 for vs in s["t1"].values() if sum(v is not None for v in vs) >= 4)
    t0_ok = [vs for vs in s["t0"].values() if sum(v is not None for v in vs) >= 3]
    t0_unstable = sum(len({v for v in vs if v}) > 1 for vs in t0_ok)
    all_v = j3 + [v for vs in s["t1"].values() for v in vs if v]
    return {"j3_list": j3, "t_list": [v for vs in [*s["t0"].values(), *s["t1"].values()] for v in vs if v],
            "n_j3": len(j3), "split": int(len(set(j3)) > 1) if len(j3) == 3 else None,
            "t1_unstable": t1_unstable, "t1_n": sum(sum(v is not None for v in vs) >= 4 for vs in s["t1"].values()),
            "t0_unstable": t0_unstable, "t0_n": len(t0_ok), "maj": majority(j3),
            "pass_rate": (sum(v == "pass" for v in all_v) / len(all_v)) if all_v else None,
            "stable_unanimous": (len(j3) == 3 and len(set(all_v)) == 1)}


def evaluate_criterion(root: Path, rw: dict, runs: list[str], tag: str, meaning: dict | None,
                       smp: dict | None = None) -> dict:
    cid = rw["id"]
    base = [r for r in runs if not r.startswith("perturb/") and "/".join(r.split("/")[:-2]) == rw["task"]]
    pert = []
    for r in runs:
        if r.startswith("perturb/"):
            p = root / r / "lhr_perturb.json"
            if p.exists():
                d = json.loads(p.read_text(encoding="utf-8"))
                if d["task"] == rw["task"] and d["criterion"] == cid:
                    pert.append((r, d))
    reasons, rows = [], []
    for r in base:
        b, a = summarize_side(side(root, r, cid, None)), summarize_side(side(root, r, cid, tag, smp))
        rows.append({"run": r, "policy": r.split("/")[-2], "b": b, "a": a})
    graded = [x for x in rows if x["a"]["n_j3"] == 3 and x["b"]["n_j3"] == 3]
    out = {"task": rw["task"], "id": cid, "n_answers": len(graded), "match_criteria": rw["match_criteria"],
           "original_match_criteria": rw.get("original_match_criteria"), "changed": rw.get("changed", "")}
    if not graded:
        return {**out, "status": "rejected", "accepted": False, "resolved": False,
                "reasons": ["not graded yet (missing before or after J3 grades)"]}
    xb = sum(x["b"]["split"] for x in graded)
    xa = sum(x["a"]["split"] for x in graded)
    tb = sum(x["b"]["t1_unstable"] for x in graded)
    ta = sum(x["a"]["t1_unstable"] for x in graded)
    both0 = [x for x in graded if x["a"]["t0_n"] and x["b"]["t0_n"]]
    zb = sum(x["b"]["t0_unstable"] for x in both0)
    za = sum(x["a"]["t0_unstable"] for x in both0)
    out.update(xj_before=xb, xj_after=xa, t1_before=tb, t1_after=ta, t0_before=zb, t0_after=za)
    fresh = [[verdict(root, x["run"], j, cid, None, k) for j, k in FRESH.items()] for x in graded]
    fresh = [f for f in fresh if all(f)]
    out.update(xj_fresh=sum(len(set(f)) > 1 for f in fresh), n_fresh=len(fresh))
    # 1. reliability
    if xb + tb + zb == 0:
        reasons.append("no measurable gain: no cross-judge split or self-disagreement before")
    elif not (xa <= xb and ta <= tb and za <= zb and xa + ta + za < xb + tb + zb):
        reasons.append(f"reliability not improved (splits {xb}->{xa}, T=0 unstable {zb}->{za}, "
                       f"T=1 unstable {tb}->{ta})")
    # 2. anchors
    broken = [x["policy"] for x in graded if x["b"]["stable_unanimous"] and x["a"]["maj"] != x["b"]["maj"]]
    out["anchors"] = sum(x["b"]["stable_unanimous"] for x in graded)
    if broken:
        reasons.append(f"changed a clear verdict on {', '.join(broken)}")
    # 3. sensitivity
    sens = []
    for r, d in pert:
        bm = majority(list(side(root, r, cid, None)["j3"].values()))
        am = majority(list(side(root, r, cid, tag, smp)["j3"].values()))
        if am is None:
            continue
        sens.append((d["kind"], d["expected"], bm, am))
        if bm == d["expected"] and am != d["expected"]:
            reasons.append(f"perturbation {d['kind']} now {am}, expected {d['expected']}")
    out["perturbations"] = len(sens)
    # 4. discrimination
    by = {x["policy"]: x for x in graded}
    if len(by) >= 2:
        pb = [by[p]["b"]["pass_rate"] for p in sorted(by)]
        pa = [by[p]["a"]["pass_rate"] for p in sorted(by)]
        gb, ga = abs(pb[0] - pb[1]), abs(pa[0] - pa[1])
        out.update(gap_before=round(gb, 2), gap_after=round(ga, 2))
        if gb >= GAP_CLEAR and ga < GAP_KEEP:
            reasons.append(f"lost discrimination between answers (gap {gb:.2f}->{ga:.2f})")
    out["pass_before"] = float(np.mean([x["b"]["pass_rate"] for x in graded]))
    out["pass_after"] = float(np.mean([x["a"]["pass_rate"] for x in graded]))
    # 5. meaning
    resolved = False
    if meaning is None or meaning.get("error"):
        reasons.append("meaning not checked")
    elif meaning.get("meaning_class") == "resolved":
        resolved = True
    elif not meaning.get("meaning_ok"):
        bits = [f"added {meaning['added']}" if meaning.get("added") else "",
                f"dropped {meaning['dropped']}" if meaning.get("dropped") else "",
                f"{meaning.get('stricter_or_looser')}" if meaning.get("stricter_or_looser") not in (None, "same") else ""]
        reasons.append("meaning changed: " + "; ".join(b for b in bits if b) if any(bits) else "meaning changed")
    # held-out judge (report only)
    agree_b = agree_a = n_b = n_a = 0
    for x in graded:
        hb, ha = verdict(root, x["run"], HELD_OUT, cid), verdict(root, x["run"], HELD_OUT, cid, tag)
        if hb and x["b"]["maj"] in ("pass", "fail"):
            n_b += 1; agree_b += hb == x["b"]["maj"]
        if ha and x["a"]["maj"] in ("pass", "fail"):
            n_a += 1; agree_a += ha == x["a"]["maj"]
    out.update(heldout_n_before=n_b, heldout_agree_before=agree_b, heldout_n_after=n_a, heldout_agree_after=agree_a)
    if meaning:
        out.update(meaning_class=meaning.get("meaning_class"), chosen_reading=meaning.get("chosen_reading", ""),
                   disputed_point=meaning.get("disputed_point", ""),
                   outside_changes=meaning.get("changes_outside_disputed_point") or [])
    # direction of a resolution: did it side with the judges' prior majority on the answers they split on?
    contested = [x for x in graded if x["b"]["split"] or x["b"]["t1_unstable"] or x["b"].get("t0_unstable")]
    with_m = against = 0
    for x in contested:
        allb = [v for v in [*x["b"]["j3_list"], *x["b"]["t_list"]] if v]
        mb = majority(allb)
        ma = x["a"]["maj"]
        if mb in ("pass", "fail") and ma in ("pass", "fail"):
            with_m += ma == mb
            against += ma != mb
    out["direction"] = ("n/a" if not with_m + against else "with majority" if against == 0 else
                        "against majority" if with_m == 0 else "mixed")
    status = "rejected" if reasons else ("resolved" if resolved else "accepted")
    return {**out, "status": status, "accepted": status == "accepted", "resolved": status == "resolved",
            "reasons": reasons}


def render(r: int | str, dec: list[dict], skipped: list[dict], excluded: list[dict]) -> str:
    g = [d for d in dec if d.get("n_answers")]
    acc = [d for d in g if d["accepted"]]
    res = [d for d in g if d.get("resolved")]
    L = [f"# D1.2 round {r} -- rewritten criteria", "",
         f"{len(dec)} rewrites graded: {len(acc)} accepted (pure clarification), {len(res)} resolved (settle the "
         f"disputed point; need the rubric author's sign-off), {len(g) - len(acc) - len(res)} rejected; "
         f"{len(skipped)} returned as expert decisions (not graded); {len(excluded)} verified rubric errors excluded.",
         "Before and after use the same answers and the same judges/sampling (see module docstring).", ""]

    def agg(rows, name):
        if not rows:
            return []
        xb, xa = sum(d["xj_before"] for d in rows), sum(d["xj_after"] for d in rows)
        tb, ta = sum(d["t1_before"] for d in rows), sum(d["t1_after"] for d in rows)
        n = sum(d["n_answers"] for d in rows)
        per_b = [d["xj_before"] / d["n_answers"] for d in rows]
        per_a = [d["xj_after"] / d["n_answers"] for d in rows]
        m, lo, hi = paired_bootstrap_diff(per_b, per_a, n_boot=5000) if len(rows) > 1 else (np.nan,) * 3
        pb = np.mean([d["pass_before"] for d in rows])
        pa = np.mean([d["pass_after"] for d in rows])
        nf = sum(d.get("n_fresh", 0) for d in rows)
        xf = sum(d.get("xj_fresh", 0) for d in rows)
        fr = f"{xf} ({xf / nf:.0%})" if nf else "n/a"
        return [f"| {name} | {len(rows)} | {n} | {xb} ({xb / n:.0%}) | {fr} | {xa} ({xa / n:.0%}) | "
                f"{m:+.0%} [{lo:+.0%}, {hi:+.0%}] | {tb} | {ta} | {pb:.0%} | {pa:.0%} |"]

    L += ["## Summary", "",
          "| set | criteria | answers | cross-judge splits: selection grades | original, fresh re-grade (control) |"
          " rewrite | change per criterion vs selection [95% CI] | T=1 unstable before | after | pass rate before | after |",
          "|---|---|---|---|---|---|---|---|---|---|---|", *agg(g, "all graded"), *agg(acc, "accepted"),
          *agg(acc + res, "accepted + resolved"), "",
          "Selection grades = the Phase 1 grades the criteria were chosen on (biased upward). The control column re-grades "
          "the ORIGINAL text with independent repeats: compare the rewrite against it, not against the selection grades.",
          "Pass rate = share of PASS over all J3 and T=1 grades: a large shift means the rewrite changed difficulty.",
          ""]
    ho = [d for d in g if d.get("heldout_n_after")]
    if ho:
        nb, ab = sum(d["heldout_n_before"] for d in ho), sum(d["heldout_agree_before"] for d in ho)
        na, aa = sum(d["heldout_n_after"] for d in ho), sum(d["heldout_agree_after"] for d in ho)
        L += [f"Held-out judge GPT-5.5 agrees with the J3 majority: before {ab}/{nb}"
              f"{f' ({ab / nb:.0%})' if nb else ''}, after {aa}/{na} ({aa / na:.0%}).", ""]
    from collections import Counter
    why = Counter(x.split(":")[0].split(" (")[0] for d in g if d["status"] == "rejected" for x in d["reasons"])
    if why:
        L += ["## Why rewrites were rejected", "", "| guardrail | criteria |", "|---|---|",
              *[f"| {k} | {v} |" for k, v in why.most_common()], ""]
    L += ["## Per criterion", "",
          "| task | criterion | splits | T=0 unstable | T=1 unstable | pass rate | gap | decision |",
          "|---|---|---|---|---|---|---|---|"]
    order = {"accepted": 0, "resolved": 1, "rejected": 2}
    for d in sorted(g, key=lambda d: (order[d["status"]], d["task"], d["id"])):
        gap = f"{d['gap_before']:.2f}->{d['gap_after']:.2f}" if "gap_before" in d else ""
        L.append(f"| {d['task'].split('/')[-1][:40]} | {d['id']} | {d['xj_before']}->{d['xj_after']} | "
                 f"{d.get('t0_before', 0)}->{d.get('t0_after', 0)} | {d['t1_before']}->{d['t1_after']} | {d['pass_before']:.0%}->{d['pass_after']:.0%} | {gap} | "
                 f"{'ACCEPT' if d['accepted'] else 'RESOLVED (' + d.get('direction', '') + ')' if d.get('resolved') else 'reject: ' + '; '.join(d['reasons'])[:120]} |")
    if res:
        L += ["", "## Resolved: needs the rubric author's sign-off", "",
              "Each settles the point graders disputed by choosing a reading. 'with majority' = the chosen reading "
              "gives the verdict most original grades already gave on the answers they split on.", ""]
        for d in res:
            L += [f"### {d['task'].split('/')[-1]} {d['id']} ({d.get('direction')})", "",
                  f"*Disputed:* {d.get('disputed_point', '')}", "", f"*Chosen reading:* {d.get('chosen_reading', '')}",
                  "", f"**Before:** {d['original_match_criteria']}", "", f"**After:** {d['match_criteria']}", ""]
    if skipped:
        L += ["", "## Expert decisions (not graded; need a lawyer)", ""]
        L += [f"- {s['task'].split('/')[-1]} {s['id']}: {s.get('expert_note', '')[:200]}" for s in skipped]
    if excluded:
        L += ["", "## Verified rubric errors (reported separately, not reworded)", ""]
        L += [f"- {e['task'].split('/')[-1]} {e['id']}: {e['excluded']}" for e in excluded]
    acc_rows = [d for d in g if d["accepted"]]
    if acc_rows:
        L += ["", "## Accepted rewrites", ""]
        for d in acc_rows:
            L += [f"### {d['task'].split('/')[-1]} {d['id']}", "", f"*Clarified:* {d['changed']}", "",
                  f"**Before:** {d['original_match_criteria']}", "", f"**After:** {d['match_criteria']}", ""]
    return "\n".join(L) + "\n"


def _gain(d: dict) -> int:
    return (d.get("xj_before", 0) + d.get("t0_before", 0) + d.get("t1_before", 0)
            - d.get("xj_after", 0) - d.get("t0_after", 0) - d.get("t1_after", 0))


def pick_winner(variants: list[dict]) -> dict:
    """Best of N for one criterion: passing variants first (accepted > resolved), then biggest reliability gain,
    then smallest pass-rate shift, then 'with majority'. All variants failing -> the closest one, with every
    variant's reasons, so the next round gets the full feedback."""
    rank = {"accepted": 0, "resolved": 1, "rejected": 2}
    best = sorted(variants, key=lambda d: (rank[d["status"]], -_gain(d),
                                           abs(d.get("pass_after", 0) - d.get("pass_before", 0)),
                                           d.get("direction") != "with majority"))[0]
    out = dict(best)
    out["variants"] = [{"variant": d["variant"], "status": d["status"], "gain": _gain(d), "reasons": d["reasons"]}
                       for d in variants]
    if best["status"] == "rejected":
        out["reasons"] = [f"v{d['variant']}: {r}" for d in variants for r in d["reasons"]]
    return out


def write_confirm(d: Path, sfx: str, dec: list[dict]) -> Path:
    rows = [{"task": x["task"], "id": x["id"], "match_criteria": x["match_criteria"], "title": x.get("title"),
             "variant": x.get("variant"), "from_tag": x.get("tag")}
            for x in dec if x.get("accepted") or x.get("resolved")]
    p = d / f"confirm{sfx}.jsonl"
    p.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    return p


def confirm(root: Path, d: Path, sfx: str, tag: str, runs: list[str]) -> list[dict]:
    """Re-check winners on fresh repeats (guardrails 1, 2, 4; same text, so meaning carries over)."""
    dec = read_jsonl(d / f"decisions{sfx}.jsonl")
    out = []
    for x in dec:
        if not (x.get("accepted") or x.get("resolved")):
            out.append(x)
            continue
        c = evaluate_criterion(root, {"task": x["task"], "id": x["id"], "match_criteria": x["match_criteria"]},
                               runs, f"{tag}_conf", {"meaning_ok": True, "meaning_class": "same"}, CONFIRM)
        reasons = list(c["reasons"])
        x.update(confirmed=not reasons and c.get("n_answers", 0) > 0, confirm_reasons=reasons,
                 confirm_xj=c.get("xj_after"), confirm_t0=c.get("t0_after"), confirm_t1=c.get("t1_after"),
                 confirm_tag=f"{tag}_conf")
        out.append(x)
    return out


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--round", type=int, default=1)
    ap.add_argument("--root", default=None, help="exported runs root (default results/runs)")
    ap.add_argument("--arm", default=None, help="rewriter arm, e.g. astra (default: the K3 arm)")
    ap.add_argument("--variants", type=int, default=0, help="best-of-N round: evaluate variants 1..N, keep the best")
    ap.add_argument("--confirm", action="store_true", help="check this round's winners on their fresh re-grades")
    ap.add_argument("--write-confirm", action="store_true", help="only write confirm[_arm].jsonl for this round")
    a = ap.parse_args(argv)
    root = Path(a.root) if a.root else EXPORT_ROOT
    d = REPO_ROOT / "data" / "d1" / f"round{a.round}"
    sfx = f"_{a.arm}" if a.arm else ""
    tag = f"r{a.round}{a.arm or ''}"
    runs_f = d / f"runs{sfx}.txt" if (d / f"runs{sfx}.txt").exists() else d / "runs.txt"
    cand_f = d / f"candidates{sfx}.jsonl" if (d / f"candidates{sfx}.jsonl").exists() else d / "candidates.jsonl"
    runs = [x for x in runs_f.read_text(encoding="utf-8").split() if x.strip()]
    if a.write_confirm:
        p = write_confirm(d, sfx, read_jsonl(d / f"decisions{sfx}.jsonl"))
        print(f"-> {p.relative_to(REPO_ROOT)} ({len(read_jsonl(p))} winners); next: "
              f"bash scripts/d1_rewrite_round.sh --round {a.round}{' --arm ' + a.arm if a.arm else ''} --confirm")
        return
    if a.confirm:
        dec = confirm(root, d, sfx, tag, runs)
        (d / f"decisions{sfx}.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in dec),
                                                 encoding="utf-8")
        w = [x for x in dec if x.get("accepted") or x.get("resolved")]
        ok = [x for x in w if x.get("confirmed")]
        L = [f"# D1.2 round {a.round}{' (' + a.arm + ')' if a.arm else ''} -- confirmation on fresh repeats", "",
             f"{len(ok)} of {len(w)} winners confirmed (guardrails 1, 2, 4 hold again on independent re-grades).", "",
             "| task | criterion | splits | T=0 unstable | T=1 unstable | confirmed |", "|---|---|---|---|---|---|"]
        for x in w:
            L.append(f"| {x['task'].split('/')[-1][:40]} | {x['id']} | {x.get('confirm_xj')} | {x.get('confirm_t0')} | "
                     f"{x.get('confirm_t1')} | {'yes' if x.get('confirmed') else 'NO: ' + '; '.join(x.get('confirm_reasons') or ['no fresh grades'])[:100]} |")
        out = REPO_ROOT / "results" / "tables" / f"d1_rewrite_round{a.round}{sfx}_confirm.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("\n".join(L) + "\n", encoding="utf-8")
        print("\n".join(L))
        print(f"-> {out.relative_to(REPO_ROOT)}, {(d / f'decisions{sfx}.jsonl').relative_to(REPO_ROOT)}")
        return
    rewrites = read_jsonl(d / f"rewrites{sfx}.jsonl")
    meaning = {(m["task"], m["id"], m.get("variant", 1)): m for m in read_jsonl(d / f"meaning{sfx}.jsonl")}
    excluded = [c for c in read_jsonl(cand_f) if c.get("excluded")]
    skipped_all = [r for r in rewrites if r.get("skip")]
    if a.variants:
        by: dict[tuple[str, str], list[dict]] = {}
        for rw in rewrites:
            if rw.get("skip"):
                continue
            v = rw.get("variant", 1)
            e = evaluate_criterion(root, rw, runs, f"{tag}_v{v}", meaning.get((rw["task"], rw["id"], v)))
            e.update(variant=v, tag=f"{tag}_v{v}", title=rw.get("title"))
            by.setdefault((rw["task"], rw["id"]), []).append(e)
        dec = [pick_winner(vs) for vs in by.values()]
        graded_keys = set(by)
        skipped = [s for s in skipped_all if (s["task"], s["id"]) not in graded_keys]
        skipped = list({(s["task"], s["id"]): s for s in skipped}.values())
    else:
        skipped = skipped_all
        dec = [dict(evaluate_criterion(root, rw, runs, tag, meaning.get((rw["task"], rw["id"], rw.get("variant", 1)))),
                    tag=tag, title=rw.get("title"))
               for rw in rewrites if not rw.get("skip")]
    cause = {(c["task"], c["id"]): (c.get("cause", ""), c.get("note", "")) for c in read_jsonl(cand_f)}
    for x in dec:
        x["cause"], x["note"] = cause.get((x["task"], x["id"]), ("", ""))
    for s in skipped:
        dec_s = {"task": s["task"], "id": s["id"], "accepted": False, "expert_decision": True,
                 "reasons": ["expert decision"], "match_criteria": s["match_criteria"]}
        dec.append(dec_s)
    (d / f"decisions{sfx}.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in dec), encoding="utf-8")
    graded = [x for x in dec if not x.get("expert_decision")]
    pd.DataFrame([{k: v for k, v in x.items() if k not in ("match_criteria", "original_match_criteria", "variants")}
                  for x in graded]).to_csv(d / f"eval{sfx}.csv", index=False)
    md = render(f"{a.round}{' (' + a.arm + ' rewriter)' if a.arm else ''}{f', best of {a.variants}' if a.variants else ''}",
                graded, skipped, excluded)
    out = REPO_ROOT / "results" / "tables" / f"d1_rewrite_round{a.round}{sfx}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md, encoding="utf-8")
    if a.variants:
        p = write_confirm(d, sfx, dec)
        print(f"winners -> {p.relative_to(REPO_ROOT)}: confirm them with "
              f"bash scripts/d1_rewrite_round.sh --round {a.round}{' --arm ' + a.arm if a.arm else ''} --confirm")
    print(md[:5000])
    print(f"-> {out.relative_to(REPO_ROOT)}, {(d / f'decisions{sfx}.jsonl').relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
