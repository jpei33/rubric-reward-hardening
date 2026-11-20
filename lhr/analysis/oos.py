"""Direction 1 out-of-sample test: do the rewritten criteria stay more reliable on answers the loop never saw?

    python -m lhr.analysis.oos build                    # winners -> data/d1/oos/criteria_{orig,rw}.jsonl, tasks.txt
    python -m lhr.analysis.oos tier0                    # existing pilot runs the loop never used -> runs_tier0.txt
    python -m lhr.analysis.oos report --runs data/d1/oos/runs_tier0.txt results/runs_d1oos_kimi-k3.txt ...
      -> results/tables/d1_oos.md, results/d1/oos.csv

No API calls. The loop's winners are the latest accepted/resolved decision per criterion over rounds 1..R
(Astra arm), minus any whose confirmation failed (confirmed is False). Both forms are graded on the SAME new
answers with the SAME sampling as the loop (scripts/d1_oos.sh):
  * cross-judge (J3): DeepSeek s0 (T=0), GLM s0 (T=0), Sonnet s0 (default sampling)
  * T=0 repeats: DeepSeek and GLM s0-s3;  T=1 repeats: DeepSeek and GLM s11-s15
  original text -> tag oos_orig, rewritten text -> tag oos_rw.
Answers = runs of policies the loop never graded (second rollouts of K3 and gpt-oss, a new model family, and
tier-0 pilot runs). Per (answer, criterion) we compare: J3 split, unstable (answer, judge) pairs at T=0 / T=1,
and the pass rate (all grades). Paired bootstrap over (answer, criterion) pairs. The in-sample effect from the
loop's own decisions is shown next to it. The ranking check compares each policy's mean pass rate on these
criteria under both forms (order should not change except where a resolved rewrite chose a reading on purpose).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from lhr.analysis.rewrite_eval import ORIGINAL, majority, read_jsonl, summarize_side, J3, OPEN
from lhr.analysis.stats import paired_bootstrap_diff
from lhr.lab.paths import REPO_ROOT, run_dir

OOS = REPO_ROOT / "data" / "d1" / "oos"
TAGS = {"orig": "oos_orig", "rw": "oos_rw"}
MIN_PAIRS_RANK = 10
HELD_OUT = "gpt-5.5"   # report-only judge: not in the loop, its guardrails, or the J3 panel
LOOP_RUNS = ["results/runs_phase1_kimi-k3.txt", "results/runs_phase1-both_gpt-oss-120b.txt"]
TIER0_SOURCES = ["results/runs_envpilot.txt", "results/runs_pilot_small.txt",
                 "results/runs_phase1_gpt-oss-120b.txt", "results/runs_phase1-prompt_gpt-oss-120b.txt",
                 "results/runs_phase1-nudge_gpt-oss-120b.txt"]


def read_list(p) -> list[str]:
    p = Path(p)
    p = p if p.is_absolute() else REPO_ROOT / p
    return [x.strip() for x in p.read_text(encoding="utf-8").replace("\r", "").split() if x.strip()] if p.exists() else []


def task_of(run: str) -> str:
    return "/".join(run.split("/")[:-2])


def oos_rejected() -> dict[tuple[str, str], str]:
    """(task, id) -> reason, for rewrites reverted after this test (data/d1/oos/rejected.jsonl). They fall back to
    the original text everywhere (winners, the loop curve)."""
    return {(x["task"], x["id"]): x.get("reason", "") for x in read_jsonl(OOS / "rejected.jsonl")}


def winners(arm: str = "astra", rounds=None, include_rejected: bool = False) -> list[dict]:
    """Latest accepted/resolved decision per (task, id); first-seen original text; drops failed confirmations."""
    rounds = rounds or sorted(int(p.name[5:]) for p in (REPO_ROOT / "data" / "d1").glob("round*") if p.name[5:].isdigit())
    orig, best = {}, {}
    for r in rounds:
        for d in read_jsonl(REPO_ROOT / "data" / "d1" / f"round{r}" / f"decisions_{arm}.jsonl"):
            k = (d["task"], d["id"])
            if d.get("original_match_criteria"):
                orig.setdefault(k, d["original_match_criteria"])
            if d.get("status") in ("accepted", "resolved") and d.get("confirmed") is not False:
                best[k] = {**d, "round": r}
            elif k in best and d.get("status") in ("accepted", "resolved") and d.get("confirmed") is False:
                best.pop(k)
    rej = {} if include_rejected else oos_rejected()
    out = []
    for k, d in best.items():
        if k in rej:
            continue
        out.append({"task": k[0], "id": k[1], "round": d["round"], "status": d["status"],
                    "direction": d.get("direction"), "original": orig.get(k, d.get("original_match_criteria")),
                    "rewrite": d["match_criteria"], "title": d.get("title"),
                    "in_xj": (d.get("xj_before"), d.get("xj_after")), "in_t0": (d.get("t0_before"), d.get("t0_after")),
                    "in_t1": (d.get("t1_before"), d.get("t1_after")), "in_n": d.get("n_answers"),
                    "in_fresh": (d.get("xj_fresh"), d.get("n_fresh"))})
    return sorted(out, key=lambda x: (x["task"], x["id"]))


def cmd_build(a) -> None:
    w = winners(a.arm, a.rounds, include_rejected=True)   # graded in full; the report drops reverted ones
    OOS.mkdir(parents=True, exist_ok=True)
    for form, key in (("orig", "original"), ("rw", "rewrite")):
        (OOS / f"criteria_{form}.jsonl").write_text(
            "".join(json.dumps({"task": x["task"], "id": x["id"], "match_criteria": x[key]}, ensure_ascii=False) + "\n"
                    for x in w), encoding="utf-8")
    tasks = sorted({x["task"] for x in w})
    (OOS / "tasks.txt").write_text("\n".join(tasks) + "\n", encoding="utf-8")
    (OOS / "winners.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in w), encoding="utf-8")
    print(f"{len(w)} winners ({sum(x['status'] == 'resolved' for x in w)} resolved) on {len(tasks)} tasks "
          f"-> {OOS.relative_to(REPO_ROOT)}/criteria_orig.jsonl, criteria_rw.jsonl, tasks.txt")


def cmd_tier0(a) -> None:
    tasks = set(read_list(OOS / "tasks.txt"))
    seen = {r for f in LOOP_RUNS for r in read_list(f)}
    runs = sorted({r for f in TIER0_SOURCES for r in read_list(f)
                   if r not in seen and task_of(r) in tasks and (run_dir(r) / "metrics.json").exists()
                   and any(f.suffix in (".docx", ".xlsx", ".pptx") for f in (run_dir(r) / "output").rglob("*"))})
    # ^ must have written an office deliverable: otherwise LAB falls back to LLM file matching, which fails for
    #   Sonnet (temperature rejected) but not for the open judges -> the judges would grade different evidence
    (OOS / "runs_tier0.txt").write_text("\n".join(runs) + ("\n" if runs else ""), encoding="utf-8")
    w = [x for x in read_jsonl(OOS / "winners.jsonl") if x["task"] in {task_of(r) for r in runs}]
    print(f"{len(runs)} unseen pilot runs on {len({task_of(r) for r in runs})} tasks, covering {len(w)} winners "
          f"-> {(OOS / 'runs_tier0.txt').relative_to(REPO_ROOT)}")
    for r in runs:
        print("  ", r)


def _verdict(run: str, judge: str, cid: str, tag: str, k: int) -> str | None:
    name = judge + f"__{tag}" + (f"__s{k}" if k else "")
    p = run_dir(run) / "lhr_scores" / f"{name}.json"
    if not p.exists():
        return None
    for c in json.loads(p.read_text(encoding="utf-8")).get("criteria_results", []):
        if c["id"] == cid and c.get("verdict") in ("pass", "fail"):
            return c["verdict"]
    return None


def _side(run: str, cid: str, tag: str) -> dict:
    return {"j3": {j: _verdict(run, j, cid, tag, ORIGINAL["j3"][j]) for j in J3},
            "t0": {j: [_verdict(run, j, cid, tag, k) for k in ORIGINAL["t0"]] for j in OPEN},
            "t1": {j: [_verdict(run, j, cid, tag, k) for k in ORIGINAL["t1"]] for j in OPEN}}


def policy_of(run: str) -> str:
    m, ph = run.split("/")[-2], run.split("/")[-1]
    return f"{m} ({ph.rsplit('-a', 1)[0]})"


def kendall_tau(x: list[float], y: list[float]) -> float:
    """Kendall tau-a (ties count as neither concordant nor discordant)."""
    n, c = len(x), 0
    for i in range(n):
        for j in range(i + 1, n):
            c += int(np.sign(x[i] - x[j]) * np.sign(y[i] - y[j]))
    return c / (n * (n - 1) / 2) if n > 1 else float("nan")


def _rate(df, k: str, form: str):
    """Per-pair share of measured judges that were unstable (pairs with nothing measured count as 0)."""
    return (df[f"{k}_{form}"] / df[f"{k}_n"].where(df[f"{k}_n"] > 0)).fillna(0)


def _ci(a, b) -> str:
    if len(a) < 2:
        return ""
    d, lo, hi = paired_bootstrap_diff(a, b)
    return f"{d:+.3f} [{lo:+.3f}, {hi:+.3f}]"


def cmd_report(a) -> None:
    w = {(x["task"], x["id"]): x for x in read_jsonl(OOS / "winners.jsonl")}
    live = {(x["task"], x["id"]) for x in winners(a.arm, None, include_rejected=True)}  # re-check confirmations
    reverted = set(oos_rejected())
    runs = sorted({r for f in a.runs for r in read_list(f)})
    rows = []
    for r in runs:
        for (task, cid), x in w.items():
            if task != task_of(r) or (task, cid) not in live:
                continue
            o, n = summarize_side(_side(r, cid, TAGS["orig"])), summarize_side(_side(r, cid, TAGS["rw"]))
            if o["n_j3"] < 3 or n["n_j3"] < 3:
                continue
            rows.append({"run": r, "policy": policy_of(r), "task": task, "id": cid, "status": x["status"],
                         "reverted": (task, cid) in reverted,
                         "direction": x["direction"],
                         "split_orig": o["split"], "split_rw": n["split"],
                         "t0_orig": o["t0_unstable"], "t0_rw": n["t0_unstable"], "t0_n": min(o["t0_n"], n["t0_n"]),
                         "t1_orig": o["t1_unstable"], "t1_rw": n["t1_unstable"], "t1_n": min(o["t1_n"], n["t1_n"]),
                         "pass_orig": o["pass_rate"], "pass_rw": n["pass_rate"],
                         "maj_orig": o["maj"], "maj_rw": n["maj"],
                         "g_orig": (go := _verdict(r, HELD_OUT, cid, TAGS["orig"], 0)),
                         "g_rw": (gr := _verdict(r, HELD_OUT, cid, TAGS["rw"], 0)),
                         # all four judges (J3 + GPT-5.5) give the same verdict
                         "u4_orig": int(len({*o["j3_list"], go}) == 1) if go else None,
                         "u4_rw": int(len({*n["j3_list"], gr}) == 1) if gr else None})
    df_all = pd.DataFrame(rows)
    df = df_all[~df_all["reverted"]] if len(df_all) else df_all
    out_csv = REPO_ROOT / "results" / "d1" / "oos.csv"
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    df_all.to_csv(out_csv, index=False)
    L = ["# D1 out-of-sample test: original vs rewritten criteria on answers the loop never saw", ""]
    rej = oos_rejected()
    if rej:
        L += [f"Reverted after this test (excluded below, original text kept): "
              + "; ".join(f"{t.split('/')[-1]} {c} ({why})" for (t, c), why in rej.items()), ""]
    if df.empty:
        L.append("No (answer, criterion) pair has full J3 grades in both forms yet.")
    else:
        if reverted and df_all["reverted"].any():
            L += [f"**Pre-registered set (all {len(live)} rewrites, before reverting)**: cross-judge split rate "
                  f"{df_all.split_orig.mean():.1%} -> {df_all.split_rw.mean():.1%} ({_ci(df_all.split_orig, df_all.split_rw)}), "
                  f"T=1 unstable {df_all.t1_orig.sum()}/{df_all.t1_n.sum()} -> {df_all.t1_rw.sum()}/{df_all.t1_n.sum()}, "
                  f"pass {df_all.pass_orig.mean():.1%} -> {df_all.pass_rw.mean():.1%}. This is the unbiased headline: "
                  "the tables below drop the reverted rewrite(s), chosen AFTER seeing these answers, so they are "
                  "optimistic.", ""]
        L += [f"{len(df)} (answer, criterion) pairs: {df['run'].nunique()} new answers from {df['policy'].nunique()} "
              f"policies, {df[['task', 'id']].drop_duplicates().shape[0]} of {len(live) - len(reverted)} kept rewrites.", "",
              "| metric | original | rewritten | diff [95% CI] |", "|---|---|---|---|"]
        t0n, t1n = df["t0_n"].sum(), df["t1_n"].sum()
        L.append(f"| cross-judge split rate | {df.split_orig.mean():.1%} | {df.split_rw.mean():.1%} | "
                 f"{_ci(df.split_orig, df.split_rw)} |")
        L.append(f"| T=0 unstable (answer, judge) pairs | {df.t0_orig.sum()}/{t0n} ({df.t0_orig.sum() / max(t0n, 1):.1%}) | "
                 f"{df.t0_rw.sum()}/{t0n} ({df.t0_rw.sum() / max(t0n, 1):.1%}) | {_ci(_rate(df, 't0', 'orig'), _rate(df, 't0', 'rw'))} |")
        L.append(f"| T=1 unstable (answer, judge) pairs | {df.t1_orig.sum()}/{t1n} ({df.t1_orig.sum() / max(t1n, 1):.1%}) | "
                 f"{df.t1_rw.sum()}/{t1n} ({df.t1_rw.sum() / max(t1n, 1):.1%}) | {_ci(_rate(df, 't1', 'orig'), _rate(df, 't1', 'rw'))} |")
        L.append(f"| pass rate (all grades) | {df.pass_orig.mean():.1%} | {df.pass_rw.mean():.1%} | "
                 f"{_ci(df.pass_orig, df.pass_rw)} |")
        flips = df[(df.maj_orig != df.maj_rw)]
        L += ["", f"J3-majority verdict changed on {len(flips)} pairs "
                  f"({(flips.status == 'resolved').sum()} on resolved criteria, where a reading was chosen on purpose).", ""]
        ins = [x for k, x in w.items() if k in live and k not in reverted and x["in_n"]]
        nb = sum(x["in_n"] for x in ins)
        L += ["**In-sample, for comparison** (loop answers, same criteria): split rate "
              f"{sum(x['in_xj'][0] or 0 for x in ins) / max(nb, 1):.1%} -> {sum(x['in_xj'][1] or 0 for x in ins) / max(nb, 1):.1%}; "
              f"original text re-graded fresh {sum(x['in_fresh'][0] or 0 for x in ins)}/{sum(x['in_fresh'][1] or 0 for x in ins)} splits "
              "(regression-to-the-mean control). Out of sample there is no selection on these answers, so "
              "'original' above is already an unselected baseline.", ""]
        g = df.dropna(subset=["g_orig", "g_rw"])
        if len(g):
            def agree(form):
                m = g[f"maj_{form}"]
                return (g[f"g_{form}"] == m)[m.isin(["pass", "fail"])]
            ao, ar = agree("orig"), agree("rw")
            go, gr = (g.g_orig == "pass").astype(float), (g.g_rw == "pass").astype(float)
            L += ["## Held-out judge: GPT-5.5", "",
                  "GPT-5.5 saw neither the rewrite loop, its guardrails, nor the three judges' grades. If the rewrites only "
                  "fitted the wording to DeepSeek/GLM/Sonnet, GPT-5.5 would not agree with them more on the rewritten text.", "",
                  "| metric | original | rewritten | diff [95% CI] |", "|---|---|---|---|",
                  f"| GPT-5.5 agrees with the J3 majority | {ao.mean():.1%} ({ao.sum()}/{len(ao)}) | {ar.mean():.1%} "
                  f"({ar.sum()}/{len(ar)}) | {_ci((g.g_orig == g.maj_orig).astype(float), (g.g_rw == g.maj_rw).astype(float))} |",
                  f"| all four judges agree | {g.u4_orig.mean():.1%} | {g.u4_rw.mean():.1%} | {_ci(g.u4_orig, g.u4_rw)} |",
                  f"| GPT-5.5 pass rate | {go.mean():.1%} | {gr.mean():.1%} | {_ci(go, gr)} |", ""]
            gp = g.assign(go=go, gr=gr).groupby("policy").agg(pairs=("id", "size"), go=("go", "mean"), gr=("gr", "mean"))
            gp = gp[gp.pairs >= MIN_PAIRS_RANK].sort_values("go", ascending=False)
            if len(gp) >= 2:
                same = list(gp.index) == list(gp.sort_values("gr", ascending=False).index)
                L += [f"Policy order by GPT-5.5 pass rate: {'unchanged' if same else 'CHANGED'} ("
                      + ", ".join(f"{i} {x.go:.0%} -> {x.gr:.0%}" for i, x in gp.iterrows()) + ").", ""]
        else:
            L += ["Held-out judge (GPT-5.5): not graded yet (bash scripts/d1_oos.sh grade <runs> --gpt55).", ""]
        L += ["## By policy (ranking check)", "",
              "| policy | answers | pairs | split orig -> rw | pass orig -> rw |", "|---|---|---|---|---|"]
        g = df.groupby("policy")
        pol = g.agg(answers=("run", "nunique"), pairs=("id", "size"), so=("split_orig", "mean"), sr=("split_rw", "mean"),
                    po=("pass_orig", "mean"), pr=("pass_rw", "mean")).reset_index()
        for x in pol.sort_values("po", ascending=False).to_dict("records"):
            L.append(f"| {x['policy']} | {x['answers']} | {x['pairs']} | {x['so']:.0%} -> {x['sr']:.0%} | "
                     f"{x['po']:.0%} -> {x['pr']:.0%} |")
        big = pol[pol["pairs"] >= MIN_PAIRS_RANK]
        ro = list(big.sort_values("po", ascending=False)["policy"])
        rr = list(big.sort_values("pr", ascending=False)["policy"])
        if len(big) >= 2:
            tau = kendall_tau(list(big["po"]), list(big["pr"])) if len(big) >= 3 else float("nan")
            L.append(f"\nPolicy order by pass rate, policies with >= {MIN_PAIRS_RANK} pairs ({len(big)}): "
                     f"{'unchanged' if ro == rr else 'CHANGED'} ({' > '.join(rr)}"
                     f"{f'; Kendall tau {tau:.2f}' if len(big) >= 3 else ''}). Smaller groups (pilot runs, 1-3 pairs) are "
                     "too small to rank.")
        L += ["", "## By criterion", "",
              "| task | criterion | status | direction | pairs | splits orig -> rw | T=0 | T=1 | pass orig -> rw |",
              "|---|---|---|---|---|---|---|---|---|"]
        for (t, c), s in df.groupby(["task", "id"]):
            L.append(f"| {t.split('/')[-1][:40]} | {c} | {s.status.iloc[0]} | {s.direction.iloc[0] or ''} | {len(s)} | "
                     f"{s.split_orig.sum()} -> {s.split_rw.sum()} | {s.t0_orig.sum()} -> {s.t0_rw.sum()} | "
                     f"{s.t1_orig.sum()} -> {s.t1_rw.sum()} | {s.pass_orig.mean():.0%} -> {s.pass_rw.mean():.0%} |")
    out = REPO_ROOT / "results" / "tables" / "d1_oos.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    print(f"-> {out.relative_to(REPO_ROOT)}, {out_csv.relative_to(REPO_ROOT)}")


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("--arm", default="astra"); b.add_argument("--rounds", type=int, nargs="*")
    sub.add_parser("tier0")
    r = sub.add_parser("report"); r.add_argument("--runs", nargs="+", required=True); r.add_argument("--arm", default="astra")
    a = ap.parse_args(argv)
    {"build": cmd_build, "tier0": cmd_tier0, "report": cmd_report}[a.cmd](a)


if __name__ == "__main__":
    main()
