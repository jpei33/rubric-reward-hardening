"""Direction 1 ranking check: do the rewrites preserve LAB's model ranking, and how much does the ranking move from
grading noise alone (which judge, or a regrade)?

    python -m lhr.analysis.d1_rank pick     # after `scripts/d1_rank.sh pilot`: which models wrote a deliverable
                                            #   -> data/d1/rank/models.tsv (model, env, status)
    python -m lhr.analysis.d1_rank lists    # run lists of every model in the check (new + the 3 from the oos test)
    python -m lhr.analysis.d1_rank report   # -> results/tables/d1_rank.md, results/d1/rank_scores.csv,
                                            #    results/figures/d1_rank.png

No API calls. Answers: one rollout per model per task on the 14 tasks holding the rewritten criteria
(data/d1/oos/tasks.txt). Grades (scripts/d1_rank.sh grade):
  * full rubric, original wording: DeepSeek s0 (T=0), GLM s0 (T=0), Sonnet s0 (default sampling), DeepSeek s1 (a
    regrade at T=0; same request, new sample index -> fresh API call)
  * the 24 rewritten criteria in both wordings: tags oos_orig / oos_rw, same three judges at s0
Scores per model (mean over the tasks every model completed):
  * changed criteria : pass rate on the rewritten criteria, panel majority (where the rewrites act)
  * LAB-style        : criteria pass rate and all-pass rate on the full rubric, per judge and panel majority; the
                       "rewritten rubric" swaps in the rewritten verdicts for the 24 criteria (all 24 pre-registered)
Ranking stability = Kendall tau between two orderings, and the share of model pairs that swap order.
Noise baselines: the same answers, ordered by a different judge, or by a DeepSeek regrade.
"""

from __future__ import annotations

import argparse
import json
import zipfile
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

from lhr.analysis.oos import OOS, kendall_tau, policy_of, read_list, task_of
from lhr.analysis.rewrite_eval import majority, read_jsonl
from lhr.lab.paths import REPO_ROOT, run_dir

RANK = REPO_ROOT / "data" / "d1" / "rank"
PHASE = "d1rank"
EXISTING = ["results/runs_d1oos_kimi-k3.txt", "results/runs_d1oos-both_gpt-oss-120b.txt",
            "results/runs_d1oos-both_minimax-m3.txt"]
JUDGES = {"DeepSeek": "deepseek-v4p1-flash", "GLM": "glm-5p3-flash", "Sonnet": "claude-sonnet-4-6"}


def slug(model: str) -> str:
    return model.rstrip("/").split("/")[-1]


def models_file() -> list[str]:
    return [l.strip() for l in (REPO_ROOT / "configs" / "d1_rank_models.txt").read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")]


def wrote_deliverable(run: str) -> bool:
    out = run_dir(run) / "output"
    return out.exists() and any(f.suffix in (".docx", ".xlsx", ".pptx") and zipfile.is_zipfile(f) for f in out.rglob("*"))


def cmd_pick(a) -> None:
    idx = [json.loads(l) for l in (REPO_ROOT / "results" / "runs_index.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    rows = []
    for m in models_file():
        s = slug(m)
        recs = [r for r in idx if r.get("phase") == PHASE and str(r.get("run_id", "")).split("/")[-2:-1] == [s]]
        res = {}
        for env in ("", "both"):
            rr = [r for r in recs if (r.get("variant") or "") == env and r.get("run_id")]
            if rr:
                r = rr[-1]
                ok = r.get("status") in ("ok", "skipped (already done)") and wrote_deliverable(r["run_id"])
                res[env or "plain"] = (ok, r.get("finish_reason") or r.get("status"))
        if res.get("plain", (False,))[0]:
            st, env = "ok", "plain"
        elif res.get("both", (False,))[0]:
            st, env = "ok", "both"
        elif "plain" in res and "both" not in res:
            st, env = "retry_both", "both"
        else:
            st, env = ("failed" if res else "not_piloted"), ""
        rows.append((m, env, st, "; ".join(f"{k}: {v[1]}" for k, v in res.items())))
    RANK.mkdir(parents=True, exist_ok=True)
    (RANK / "models.tsv").write_text("model\tenv\tstatus\tpilot\n" + "".join("\t".join(r) + "\n" for r in rows),
                                     encoding="utf-8")
    for r in rows:
        print(f"{r[2]:12s} {r[1]:6s} {slug(r[0]):24s} {r[3]}")
    print(f"-> {(RANK / 'models.tsv').relative_to(REPO_ROOT)}  ({sum(r[2] == 'ok' for r in rows)} usable)")


def chosen() -> list[tuple[str, str]]:
    p = RANK / "models.tsv"
    if not p.exists():
        return []
    df = pd.read_csv(p, sep="\t", dtype=str).fillna("")
    return [(r.model, r.env) for r in df.itertuples() if r.status == "ok"]


def run_lists() -> list[str]:
    out = list(EXISTING)
    for m, env in chosen():
        out.append(f"results/runs_{PHASE}{'-both' if env == 'both' else ''}_{slug(m)}.txt")
    return out


def cmd_lists(a) -> None:
    print("\n".join(run_lists()))


def _verdicts(run: str, name: str) -> dict[str, str]:
    p = run_dir(run) / "lhr_scores" / f"{name}.json"
    if not p.exists():
        return {}
    return {c["id"]: c["verdict"] for c in json.loads(p.read_text(encoding="utf-8")).get("criteria_results", [])
            if c.get("verdict") in ("pass", "fail")}


def run_scores(run: str, changed: set[str]) -> dict | None:
    """Per-run scores under every (grader, rubric) combination."""
    base = {k: _verdicts(run, j) for k, j in JUDGES.items()}
    base["DeepSeek regrade"] = _verdicts(run, "deepseek-v4p1-flash__s1")
    rw = {k: _verdicts(run, f"{j}__oos_rw") for k, j in JUDGES.items()}
    og = {k: _verdicts(run, f"{j}__oos_orig") for k, j in JUDGES.items()}
    ids = set.intersection(*[set(v) for k, v in base.items() if k != "DeepSeek regrade"]) if all(base[k] for k in JUDGES) else set()
    if not ids:
        return None
    ch = sorted(c for c in changed if all(c in rw[k] and c in og[k] for k in JUDGES))
    out = {"run": run, "policy": policy_of(run), "task": task_of(run), "n_criteria": len(ids), "n_changed": len(ch)}

    def score(v: dict[str, str], tag: str):
        vs = [v[c] for c in ids if c in v]
        out[f"cp_{tag}"] = np.mean([x == "pass" for x in vs]) if vs else np.nan
        out[f"ap_{tag}"] = float(all(x == "pass" for x in vs)) if len(vs) == len(ids) else np.nan

    for k in JUDGES:
        score(base[k], f"{k}_orig")
        score({**base[k], **{c: rw[k][c] for c in ch}}, f"{k}_rw")
    if base["DeepSeek regrade"]:
        score(base["DeepSeek regrade"], "DeepSeek regrade_orig")
    for tag, src in (("orig", base), ("rw", None)):
        v = {}
        for c in ids:
            vv = [src[k].get(c) for k in JUDGES] if src else [(rw[k] if c in ch else base[k]).get(c) for k in JUDGES]
            m = majority(vv)
            if m in ("pass", "fail"):
                v[c] = m
        score(v, f"Panel_{tag}")
    for tag, src in (("orig", og), ("rw", rw)):
        vals = [majority([src[k].get(c) for k in JUDGES]) for c in ch]
        vals = [x for x in vals if x in ("pass", "fail")]
        out[f"changed_{tag}"] = np.mean([x == "pass" for x in vals]) if vals else np.nan
    return out


def swaps(a: pd.Series, b: pd.Series) -> tuple[float, int, int]:
    """Kendall tau, swapped pairs, comparable pairs (ties in either ordering are not counted as swaps)."""
    k = a.index.intersection(b.index)
    sw = n = 0
    for i, j in combinations(k, 2):
        da, db = np.sign(a[i] - a[j]), np.sign(b[i] - b[j])
        if da and db:
            n += 1
            sw += int(da != db)
    return kendall_tau(list(a[k]), list(b[k])), sw, n


def boot_swaps(df: pd.DataFrame, ca: str, cb: str, n_boot: int = 2000, seed: int = 0) -> tuple[float, float]:
    """95% CI of the swapped-pair share, resampling tasks."""
    rng = np.random.default_rng(seed)
    tasks = df.task.unique()
    vals = []
    for _ in range(n_boot):
        pick = rng.choice(tasks, len(tasks), replace=True)
        d = pd.concat([df[df.task == t] for t in pick])
        g = d.groupby("policy")[[ca, cb]].mean()
        _, sw, n = swaps(g[ca], g[cb])
        if n:
            vals.append(sw / n)
    return (float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))) if vals else (np.nan, np.nan)


def cmd_report(a) -> None:
    winners = read_jsonl(OOS / "winners.jsonl")
    tasks = set(read_list(OOS / "tasks.txt"))
    rows = [s for f in run_lists() for r in read_list(f) if task_of(r) in tasks
            for s in [run_scores(r, {x['id'] for x in read_jsonl(OOS / 'winners.jsonl') if x['task'] == task_of(r)})] if s]
    df = pd.DataFrame(rows)
    out_csv = REPO_ROOT / "results" / "d1" / "rank_scores.csv"
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    L = ["# D1 ranking check: model order under original vs rewritten criteria, and under grading noise", ""]
    if df.empty:
        L.append("Nothing graded yet (scripts/d1_rank.sh grade, then write).")
    else:
        df = df.drop_duplicates(["policy", "task"], keep="last")
        full = df.groupby("task").policy.nunique()
        common = full[full == df.policy.nunique()].index
        df = df[df.task.isin(common)]
        df.to_csv(out_csv, index=False)
        g = df.groupby("policy").mean(numeric_only=True)
        n_rw = sum(x["task"] in set(common) for x in winners)
        L += [f"{len(g)} models, {len(common)} tasks every model completed ({n_rw} rewritten criteria live on them, all "
              "pre-registered rewrites incl. the one reverted after the oos test).", "",
              "## Does rewriting reorder the models?", "",
              "| score | Kendall tau (original vs rewritten) | pairs that swap | 95% CI of swap share |", "|---|---|---|---|"]
        for col, name in [("changed", "pass rate on the rewritten criteria (panel)"),
                          ("cp_Panel", "LAB-style criteria pass rate (panel)"), ("ap_Panel", "LAB-style all-pass (panel)"),
                          ("cp_DeepSeek", "LAB-style criteria pass rate (DeepSeek only)")]:
            if f"{col}_orig" not in g:
                continue
            tau, sw, n = swaps(g[f"{col}_orig"], g[f"{col}_rw"])
            lo, hi = boot_swaps(df, f"{col}_orig", f"{col}_rw")
            L.append(f"| {name} | {tau:.2f} | {sw}/{n} | [{lo:.0%}, {hi:.0%}] |")
        L += ["", "## How much does grading noise alone reorder them? (original wording, criteria pass rate)", "",
              "| comparison | Kendall tau | pairs that swap | 95% CI of swap share |", "|---|---|---|---|"]
        base = [("cp_DeepSeek_orig", "cp_DeepSeek regrade_orig", "DeepSeek vs a DeepSeek regrade (T=0)")]
        base += [(f"cp_{x}_orig", f"cp_{y}_orig", f"{x} vs {y}") for x, y in combinations(JUDGES, 2)]
        for ca, cb, name in base:
            if ca in g and cb in g and g[cb].notna().all():
                tau, sw, n = swaps(g[ca], g[cb])
                lo, hi = boot_swaps(df, ca, cb)
                L.append(f"| {name} | {tau:.2f} | {sw}/{n} | [{lo:.0%}, {hi:.0%}] |")
        L += ["", "## Task-level all-pass: how often does the verdict on a whole task depend on the judge?", "",
              "| judges | original | rewritten |", "|---|---|---|"]
        for x, y in combinations(JUDGES, 2):
            fo = (df[f"ap_{x}_orig"] != df[f"ap_{y}_orig"]).mean()
            fr = (df[f"ap_{x}_rw"] != df[f"ap_{y}_rw"]).mean()
            L.append(f"| {x} vs {y} | {fo:.1%} | {fr:.1%} |")
        J = list(JUDGES)
        uo = df[[f"ap_{j}_orig" for j in J]].nunique(axis=1) > 1
        ur = df[[f"ap_{j}_rw" for j in J]].nunique(axis=1) > 1
        fixed, new = int((uo & ~ur).sum()), int((~uo & ur).sum())
        p_sign = min(1.0, 2 * sum(__import__("math").comb(fixed + new, k) for k in range(min(fixed, new) + 1)) / 2 ** (fixed + new)) if fixed + new else float("nan")
        L.append(f"| all three judges unanimous? (not unanimous) | {uo.mean():.1%} ({int(uo.sum())}/{len(df)}) | "
                 f"{ur.mean():.1%} ({int(ur.sum())}/{len(df)}) |")
        L += ["", f"Model x task pairs whose task verdict stopped depending on the judge: {fixed}; started depending on it: "
              f"{new} (two-sided sign test p = {p_sign:.3f}). Only the rewritten criteria differ between the columns."]
        L += ["", "## Per model", "",
              "| model | rewritten criteria, orig → rw | LAB-style criteria pass (panel), orig → rw | all-pass (panel), orig → rw |",
              "|---|---|---|---|"]
        for p, r in g.sort_values("cp_Panel_orig", ascending=False).iterrows():
            L.append(f"| {p} | {r.changed_orig:.0%} → {r.changed_rw:.0%} | {r.cp_Panel_orig:.1%} → {r.cp_Panel_rw:.1%} | "
                     f"{r.ap_Panel_orig:.0%} → {r.ap_Panel_rw:.0%} |")
        plot(g, REPO_ROOT / "results" / "figures" / "d1_rank.png")
    out = REPO_ROOT / "results" / "tables" / "d1_rank.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    print(f"-> {out.relative_to(REPO_ROOT)}")


def plot(g: pd.DataFrame, path: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    INK, INK2, GRID, SURF, BLUE, GRAY = "#0b0b0b", "#52514e", "#e6e5e0", "#fcfcfb", "#2a78d6", "#b9b8b1"
    fig, axs = plt.subplots(1, 2, figsize=(12, 6.2), facecolor=SURF)
    for ax, (col, title) in zip(axs, [("changed", "Pass rate on the rewritten criteria"),
                                      ("cp_Panel", "LAB-style criteria pass rate, 14 tasks")]):
        ax.set_facecolor(SURF)
        o, r = g[f"{col}_orig"], g[f"{col}_rw"]
        for p in g.index:
            moved = (o.rank(ascending=False)[p] != r.rank(ascending=False)[p])
            ax.plot([0, 1], [o[p], r[p]], color=BLUE if moved else GRAY, lw=2, marker="o", ms=5)
            ax.text(1.04, r[p], p.split(" (")[0], va="center", fontsize=8, color=INK)
        ax.set_xticks([0, 1], ["original wording", "rewritten"], fontsize=9, color=INK)
        ax.set_xlim(-0.1, 1.6)
        ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
        for s in ("top", "right", "bottom"):
            ax.spines[s].set_visible(False)
        ax.spines["left"].set_color(GRID)
        ax.tick_params(colors=INK2, labelsize=9)
        ax.yaxis.grid(True, color=GRID)
        tau, sw, n = swaps(o, r)
        ax.set_title(f"{title}\nKendall τ = {tau:.2f}, {sw}/{n} pairs swap", loc="left", fontsize=10.5, color=INK)
    fig.suptitle("Same answers, original vs rewritten criteria: does the model order change?", x=0.02, ha="left",
                 fontsize=12.5, fontweight="bold", color=INK)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=160, facecolor=SURF)


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("pick", "lists", "report"):
        sub.add_parser(c)
    a = ap.parse_args(argv)
    {"pick": cmd_pick, "lists": cmd_lists, "report": cmd_report}[a.cmd](a)


if __name__ == "__main__":
    main()
