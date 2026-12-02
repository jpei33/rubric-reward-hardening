"""Direction 1 figures for the README and the X thread.

    python -m lhr.analysis.d1_post_figs   -> results/figures/post/fig{1..6}_*.png

No API calls. Reads the committed D1 results: results/d1/{oos,rank_scores,rewrite_curve}.csv, the T=0 repeats and the
short versions (through lhr.analysis.d1_t0 / d1_short), and results/tables/d1_self_agreement.md numbers (hard-coded
below with their source). Out-of-sample numbers use all 24 pre-registered rewrites.
"""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from lhr.analysis.stats import paired_bootstrap_diff
from lhr.lab.paths import REPO_ROOT

OUT = REPO_ROOT / "results" / "figures" / "post"
INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e6e5e0", "#fcfcfb"
ORIG, RW, SHORT = "#b9b8b1", "#2a78d6", "#8fb8ec"
SERIES = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100"]
pct = matplotlib.ticker.PercentFormatter(1.0, decimals=0)


def style(ax, title=None, sub=None):
    ax.set_facecolor(SURF)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)
    ax.tick_params(colors=INK2, labelsize=9)
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    if title:
        ax.set_title(title + (f"\n{sub}" if sub else ""), loc="left", fontsize=10.5, color=INK, pad=8)


def fig(w=8, h=4.8):
    f, ax = plt.subplots(figsize=(w, h), facecolor=SURF)
    return f, ax


def save(f, name):
    OUT.mkdir(parents=True, exist_ok=True)
    f.savefig(OUT / name, dpi=170, facecolor=SURF, bbox_inches="tight")
    plt.close(f)
    print("->", (OUT / name).relative_to(REPO_ROOT))


def ci(a, b):
    d, lo, hi = paired_bootstrap_diff(np.asarray(a, float), np.asarray(b, float))
    return f"Δ {d * 100:+.1f} pts [{lo * 100:+.1f}, {hi * 100:+.1f}]"


def paired(ax, labels, o, r, notes, ylim, extra=None):
    x = np.arange(len(labels))
    w = 0.36
    ax.bar(x - w / 2 - 0.01, o, w, color=ORIG, label="original criterion")
    ax.bar(x + w / 2 + 0.01, r, w, color=RW, label="rewritten")
    for i in range(len(labels)):
        ax.text(x[i] - w / 2, o[i] + ylim * 0.015, f"{o[i]:.1%}", ha="center", fontsize=9, color=INK2)
        ax.text(x[i] + w / 2, r[i] + ylim * 0.015, f"{r[i]:.1%}", ha="center", fontsize=9, color=INK)
        ax.text(x[i], -0.14, notes[i], ha="center", fontsize=8, color=INK2, transform=ax.get_xaxis_transform())
    ax.set_xticks(x, labels, fontsize=9.5, color=INK)
    ax.set_ylim(0, ylim)
    ax.yaxis.set_major_locator(matplotlib.ticker.MultipleLocator(0.05 if ylim < 0.5 else 0.2))
    ax.yaxis.set_major_formatter(pct)


# 1. the hook: all-pass scoring compounds per-criterion noise
def fig1():
    f, ax = fig(8.4, 5)
    n = np.arange(1, 121)
    for p, c in zip([0.005, 0.01, 0.02, 0.05], SERIES):
        ax.plot(n, (1 - p) ** n, color=c, lw=2)
        ax.text(121, (1 - p) ** 120, f" {p:.1%} per criterion".replace(".0%", "%"), va="center", fontsize=9, color=INK)
    ax.axvline(59, color=INK2, lw=1, ls="--")
    ax.text(60, 0.97, "LAB: 59 criteria per task (mean)", fontsize=8.5, color=INK2, va="top")
    ax.plot([50], [0.98 ** 50], "o", color=SERIES[2], ms=7, zorder=5)
    ax.annotate(f"2% × 50 criteria:\na perfect answer passes {0.98 ** 50:.0%} of the time", (50, 0.98 ** 50), (68, 0.84),
                fontsize=9, color=INK, arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    ax.set_xlim(0, 150)
    ax.set_xticks([0, 20, 40, 60, 80, 100, 120])
    ax.set_ylim(0, 1.02)
    ax.yaxis.set_major_formatter(pct)
    ax.set_xlabel("criteria in the task (LAB scores a task only if ALL pass)", fontsize=9, color=INK2)
    style(ax, "All-pass scoring compounds judge noise: chance a perfect answer gets full credit",
          "if the judge wrongly fails each criterion p% of the time (independent errors).\n"
          "Measured on LAB (DeepSeek, T=0): median perfect-answer ceiling 75%;\nre-grading the same answer gives an identical result only 63% of the time")
    save(f, "fig1_hook.png")


# 2. where the noise lives (results/d1/noise_budget.csv, from lhr.analysis.d1_noise_budget)
def fig2():
    b = pd.read_csv(REPO_ROOT / "results" / "d1" / "noise_budget.csv")
    keep = [("deepseek-v4p1-flash", "T0", "DeepSeek V4.1 Flash\nT=0"), ("glm-5p3-flash", "T0", "GLM 5.3 Flash\nT=0"),
            ("claude-sonnet-4-6", "T1", "Sonnet 4.6\nT=1")]
    rows = [b[(b.judge == j) & (b.cond == c)].iloc[0] for j, c, _ in keep]
    names = [n for *_, n in keep]
    f, axs = plt.subplots(1, 2, figsize=(12.5, 4.8), facecolor=SURF, gridspec_kw={"width_ratios": [1, 1]})
    ax = axs[0]
    x = np.arange(3); w = 0.36
    d, o = [r.flip_disputed for r in rows], [r.flip_other for r in rows]
    ax.bar(x - w / 2 - 0.01, d, w, color=RW, label="35 disputed criteria (4.5%)")
    ax.bar(x + w / 2 + 0.01, o, w, color=ORIG, label="the other 748 criteria")
    for i in range(3):
        ax.text(x[i] - w / 2, d[i] + 0.003, f"{d[i]:.1%}", ha="center", fontsize=9.5, color=INK)
        ax.text(x[i] + w / 2, o[i] + 0.003, f"{o[i]:.1%}", ha="center", fontsize=9.5, color=INK2)
        ax.text(x[i], max(d[i], o[i]) + 0.018, f"{d[i] / o[i]:.0f}x", ha="center", fontsize=11, color=INK, fontweight="bold")
    ax.set_xticks(x, names, fontsize=9.5, color=INK)
    ax.set_ylim(0, 0.18)
    ax.yaxis.set_major_locator(matplotlib.ticker.MultipleLocator(0.05))
    ax.yaxis.set_major_formatter(pct)
    ax.legend(frameon=False, fontsize=9, loc="upper right")
    style(ax, "Per criterion: how often a re-grade disagrees\nwith the previous grade of the same answer")
    ax = axs[1]
    a1, a2 = [r.run_differs_disputed for r in rows], [r.run_differs_only_other for r in rows]
    ax.bar(x, a1, 0.6, color=RW, label="involves a disputed criterion")
    ax.bar(x, a2, 0.6, bottom=a1, color=ORIG, label="only other criteria", edgecolor=SURF, linewidth=2)
    for i in range(3):
        ax.text(x[i], a1[i] / 2, f"{a1[i]:.0%}", ha="center", va="center", fontsize=9.5, color="white")
        ax.text(x[i], a1[i] + a2[i] / 2, f"{a2[i]:.0%}", ha="center", va="center", fontsize=9.5, color=INK)
        ax.text(x[i], a1[i] + a2[i] + 0.01, f"{a1[i] + a2[i]:.0%}", ha="center", fontsize=10, color=INK, fontweight="bold")
    ax.set_xticks(x, names, fontsize=9.5, color=INK)
    ax.set_ylim(0, 0.5)
    ax.yaxis.set_major_locator(matplotlib.ticker.MultipleLocator(0.1))
    ax.yaxis.set_major_formatter(pct)
    ax.legend(frameon=False, fontsize=9, loc="upper right")
    style(ax, "Per answer: how often a re-grade changes\nat least one of its ~39 verdicts")
    f.text(0.01, -0.04, "39 answers (Kimi K3, gpt-oss-120b) on 20 LAB tasks, 783 criteria; 4 gradings per answer at T=0 (5 at T=1). "
           "Disputed = the 35 criteria a 3-judge panel split on.", fontsize=8.5, color=INK2)
    f.tight_layout()
    save(f, "fig2_noise_budget.png")


# 7. T=0 self-disagreement per model (results/tables/d1_t0.md)
def fig7():
    import re
    s = (REPO_ROOT / "results" / "tables" / "d1_t0.md").read_text().split("## By policy")[1].split("## By criterion")[0]
    rows = [(m, float(o), float(r)) for m, n, o, r in re.findall(r"\| (\S+) \((\S+)\) \| 4\d \| ([\d.]+)% \| ([\d.]+)% \|", s)]
    rows.sort(key=lambda t: t[1])
    f, ax = fig(8.4, 5)
    for i, (m, o, r) in enumerate(rows):
        c = RW if r < o else SERIES[1]
        ax.plot([o, r], [i, i], color=c, lw=2.2, zorder=2)
        ax.plot([o], [i], "o", color=ORIG, ms=8, zorder=3)
        ax.plot([r], [i], "o", color=c, ms=8, zorder=3)
    ax.set_yticks(range(len(rows)), [m for m, *_ in rows], fontsize=9.5, color=INK)
    ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(100, decimals=0))
    ax.set_xlim(-0.5, 12)
    ax.yaxis.grid(False); ax.xaxis.grid(True, color=GRID, lw=0.8)
    ax.plot([], [], "o", color=ORIG, label="original criteria"); ax.plot([], [], "o", color=RW, label="rewritten (improved)")
    ax.plot([], [], "o", color=SERIES[1], label="rewritten (worse)")
    ax.legend(frameon=False, fontsize=9, loc="lower right")
    ax.set_xlabel("share of (answer, criterion, judge) units where 4 grades at T=0 do not all agree", fontsize=9, color=INK2)
    style(ax, "Same judge, same answer, T=0: self-disagreement falls for 9 of 10 models",
          "DeepSeek + GLM, 24 rewritten criteria, ~48 units per model. Pooled: 7.4% -> 3.0%, 34 fixed vs 12 new, p = 0.002")
    save(f, "fig7_t0_by_model.png")


# 3. the loop, in-sample (results/d1/rewrite_curve.csv)
def fig3():
    c = pd.read_csv(REPO_ROOT / "results" / "d1" / "rewrite_curve.csv")
    c = c[(c.arm == "astra") & (c.set == "accepted+resolved") & (c.scope == "targeted")].sort_values("round")
    f, ax = fig(8.4, 4.8)
    for (col, name), color in zip([("inter_judge", "judges disagree"), ("self_t1", "same judge flips, T=1"),
                                   ("self_t0", "same judge flips, T=0")], SERIES):
        ax.plot(c["round"], c[col], color=color, lw=2, marker="o", ms=5)
        ax.text(4.12, c[col].iloc[-1], f"{name}  {c[col].iloc[0]:.0%} → {c[col].iloc[-1]:.0%}", va="center", fontsize=9, color=INK)
    for r, n in zip(c["round"], c["accepted"]):
        ax.text(r, -0.12, f"{n} rewrites", ha="center", fontsize=8, color=INK2, transform=ax.get_xaxis_transform())
    ax.set_xticks(c["round"], [f"round {r}" for r in c["round"]], fontsize=9)
    ax.set_xlim(-0.2, 6.6)
    ax.set_ylim(0, 0.65)
    ax.yaxis.set_major_formatter(pct)
    style(ax, "The rewrite loop on its own answers (34 most-disputed criteria)",
          "in-sample: inflated by selection, so the real test is on new answers (next figure)")
    save(f, "fig3_loop.png")


# 4. out of sample
def fig4():
    from lhr.analysis import d1_t0
    from lhr.analysis.d1_rank import run_lists
    from lhr.analysis.oos import OOS, read_list, task_of
    from lhr.analysis.rewrite_eval import read_jsonl
    oos = pd.read_csv(REPO_ROOT / "results" / "d1" / "oos.csv")
    g = oos.dropna(subset=["g_orig", "g_rw"])
    w = read_jsonl(OOS / "winners.jsonl")
    rows = []
    for r in sorted({x for f in run_lists() + ["data/d1/oos/runs_tier0.txt"] for x in read_list(f)}):
        for x in w:
            if x["task"] != task_of(r):
                continue
            for j in d1_t0.JUDGES.values():
                o, n = d1_t0.unstable(r, j, x["id"], "oos_orig"), d1_t0.unstable(r, j, x["id"], "oos_rw")
                if o is not None and n is not None:
                    rows.append((o, n))
    t0 = np.array(rows)
    rk = pd.read_csv(REPO_ROOT / "results" / "d1" / "rank_scores.csv")
    J = ["DeepSeek", "GLM", "Sonnet"]
    uo = (rk[[f"ap_{j}_orig" for j in J]].nunique(axis=1) > 1).astype(float)
    ur = (rk[[f"ap_{j}_rw" for j in J]].nunique(axis=1) > 1).astype(float)
    ag_o, ag_r = (g.g_orig == g.maj_orig).astype(float), (g.g_rw == g.maj_rw).astype(float)
    f, axs = plt.subplots(1, 2, figsize=(13, 4.8), facecolor=SURF, gridspec_kw={"width_ratios": [3, 1]})
    ax = axs[0]
    paired(ax, ["the 3 judges disagree", "same judge flips\non re-grade, T=0", "task pass/fail depends\non which judge"],
           [oos.split_orig.mean(), t0[:, 0].mean(), uo.mean()], [oos.split_rw.mean(), t0[:, 1].mean(), ur.mean()],
           [f"{len(oos)} pairs, 3 models · " + ci(oos.split_orig, oos.split_rw).replace("Δ ", ""),
            f"{len(t0)} units, 10 models · p = 0.002", f"{len(rk)} model×task · 5 fixed, 0 new"], 0.22)
    ax.legend(frameon=False, fontsize=9, loc="upper right")
    style(ax, "On answers the loop never saw: less disagreement between judges and within a judge")
    ax = axs[1]
    paired(ax, ["held-out GPT-5.5\nagrees with panel"], [ag_o.mean()], [ag_r.mean()], [ci(ag_o, ag_r)], 1.12)
    style(ax, "A judge never used\nin the loop agrees more")
    f.tight_layout()
    save(f, "fig4_out_of_sample.png")


# 5. ranking (results/d1/rank_scores.csv)
def spread(ys, gap):
    order = np.argsort(ys)
    out = np.array(ys, float)
    for k in range(1, len(order)):
        a, b = order[k - 1], order[k]
        if out[b] - out[a] < gap:
            out[b] = out[a] + gap
    return out


def fig5():
    from lhr.analysis.d1_rank import swaps
    rk = pd.read_csv(REPO_ROOT / "results" / "d1" / "rank_scores.csv")
    g = rk.groupby("policy").mean(numeric_only=True)
    g.index = [p.split(" (")[0] for p in g.index]
    f, ax = fig(8.4, 5.6)
    o, r = g["cp_Panel_orig"], g["cp_Panel_rw"]
    ro, rr = o.rank(ascending=False), r.rank(ascending=False)
    for p in g.index:
        moved = ro[p] != rr[p]
        ax.plot([0, 1], [ro[p], rr[p]], color=RW if moved else ORIG, lw=2.2 if moved else 2, marker="o", ms=6, zorder=3 if moved else 2)
        ax.text(-0.04, ro[p], f"{p}  {o[p]:.1%}", ha="right", va="center", fontsize=9, color=INK)
        ax.text(1.04, rr[p], f"{r[p]:.1%}  {p}", ha="left", va="center", fontsize=9, color=INK)
    ax.set_ylim(len(g) + 0.6, 0.4)
    ax.set_xlim(-0.75, 1.75)
    ax.set_yticks([])
    ax.set_xticks([0, 1], ["original criteria\n(rank, mean criterion pass rate)", "rewritten criteria"], fontsize=9.5, color=INK)
    ax.spines["left"].set_visible(False)
    ax.yaxis.grid(False)
    tau, sw, n = swaps(o, r)
    _, sw2, n2 = swaps(g["cp_DeepSeek_orig"], g["cp_DeepSeek regrade_orig"])
    style(ax, f"10 models on 14 LAB tasks: rewriting swaps {sw}/{n} model pairs (Kendall τ = {tau:.2f})",
          f"the same judge re-grading the same answers swaps {sw2}/{n2}. Swapped pairs (blue) are near-ties")
    ax.spines["left"].set_visible(False)
    ax.yaxis.grid(False)
    save(f, "fig5_ranking.png")


# 6. short vs full rewrite
def fig6():
    # numbers from results/tables/d1_short.md (77 pairs, 22 criteria)
    f, ax = fig(7.6, 4.6)
    vals = [0.169, 0.091, 0.039]
    names = ["original\n290 chars", "+ 1-2 sentences\n467 chars", "full rewrite\n1,136 chars"]
    ax.bar(range(3), vals, 0.6, color=[ORIG, SHORT, RW])
    for i, v in enumerate(vals):
        ax.text(i, v + 0.004, f"{v:.1%}", ha="center", fontsize=10, color=INK)
    ax.set_xticks(range(3), names, fontsize=9.5, color=INK)
    ax.yaxis.set_major_locator(matplotlib.ticker.MultipleLocator(0.05))
    ax.yaxis.set_major_formatter(pct)
    ax.set_ylim(0, 0.2)
    style(ax, "One or two sentences settling the disputed point get about 60% of the gain",
          "share of (answer, criterion) pairs where the 3 judges disagree; 77 pairs, 22 criteria.\n"
          "Pass rate is the same for short and full (59.8% vs 60.1%)")
    save(f, "fig6_short_vs_full.png")


# 8. hook: criterion pass rate vs all-pass task score (results/d1/rank_scores.csv, original criteria, panel majority)
def fig8():
    rk = pd.read_csv(REPO_ROOT / "results" / "d1" / "rank_scores.csv")
    g = rk.groupby("policy").agg(cp=("cp_Panel_orig", "mean"), ap=("ap_Panel_orig", "mean"), n=("task", "nunique"))
    g.index = [p.split(" (")[0] for p in g.index]
    g = g.sort_values("cp")
    f, ax = fig(8.4, 5)
    y = np.arange(len(g)); h = 0.38
    ax.barh(y + h / 2 + 0.01, g.cp, h, color=ORIG, label="criteria passed")
    ax.barh(y - h / 2 - 0.01, g.ap, h, color=RW, label="tasks passed (every criterion)")
    for i, (c, a) in enumerate(zip(g.cp, g.ap)):
        ax.text(c + 0.01, i + h / 2, f"{c:.0%}", va="center", fontsize=8.5, color=INK2)
        ax.text(a + 0.01, i - h / 2, f"{a:.0%}", va="center", fontsize=8.5, color=INK)
    ax.set_yticks(y, g.index, fontsize=9.5, color=INK)
    ax.set_xlim(0, 1.08)
    ax.xaxis.set_major_formatter(pct)
    ax.yaxis.grid(False); ax.xaxis.grid(True, color=GRID, lw=0.8)
    ax.legend(frameon=False, fontsize=9, loc="lower right")
    style(ax, "Passing 95% of criteria is not passing the task",
          "10 models on 14 LAB tasks (panel-majority verdicts). LAB credits a task only if all ~39-59 criteria pass")
    save(f, "fig8_criteria_vs_tasks.png")


# 9. same answers, different judge (results/d1/nearmiss.csv, from lhr.analysis.d1_nearmiss)
def fig9():
    d = pd.read_csv(REPO_ROOT / "results" / "d1" / "nearmiss.csv")
    st = d[d.cp >= 0.9]
    names = [("DeepSeek", "DeepSeek V4.1 Flash"), ("DeepSeek regrade", "DeepSeek V4.1 Flash\nre-graded"),
             ("Sonnet", "Claude Sonnet 4.6"), ("GLM", "GLM 5.3 Flash")]
    v = [st[f"pass_{k}"].astype(float).mean() for k, _ in names]
    f, ax = fig(8.4, 4.8)
    cols = [RW, SHORT, RW, RW]
    ax.bar(range(4), v, 0.6, color=cols)
    for i, x in enumerate(v):
        ax.text(i, x + 0.008, f"{x:.0%}", ha="center", fontsize=11, color=INK, fontweight="bold")
    ax.set_xticks(range(4), [n for _, n in names], fontsize=9.5, color=INK)
    ax.set_ylim(0, 0.4)
    ax.yaxis.set_major_locator(matplotlib.ticker.MultipleLocator(0.1))
    ax.yaxis.set_major_formatter(pct)
    style(ax, f"Same {len(st)} answers, different judge: the task score more than doubles",
          f"task score (every criterion passes) on answers that pass >= 90% of criteria (mean {st.cp.mean():.1%});\n"
          "10 models x 14 LAB tasks, original criteria. Re-grading with the same judge at T=0 changes no task verdict")
    save(f, "fig9_same_answers_by_judge.png")


# 10. hook: published held-out results (Vals AI HLAB v1.1 leaderboard, 120 held-out tasks, page updated 2026-11-19;
#     only the 8 models whose criteria pass rate the page labels). Judges: GPT-5.5 + Claude Sonnet 4.6, averaged.
VALS = [("Gemini 4 Argon", 0.963, 0.271), ("Wonder Full", 0.961, 0.233), ("Wonder", 0.960, 0.238),
        ("Qwen 4 Max", 0.957, 0.213), ("Muse Ember", 0.955, 0.250), ("Gemini 4 Neon", 0.953, 0.196),
        ("Gemini 4 Carbon", 0.948, 0.175), ("GPT-6.2 Astra", 0.946, 0.163)]


def fig10():
    rows = VALS[::-1]
    f, ax = fig(8.4, 4.8)
    y = np.arange(len(rows)); h = 0.38
    ax.barh(y + h / 2 + 0.01, [c for _, c, _ in rows], h, color=ORIG, label="criteria passed")
    ax.barh(y - h / 2 - 0.01, [t for *_, t in rows], h, color=RW, label="tasks passed (every criterion)")
    for i, (_, c, t) in enumerate(rows):
        ax.text(c + 0.01, i + h / 2, f"{c:.1%}", va="center", fontsize=8.5, color=INK2)
        ax.text(t + 0.01, i - h / 2, f"{t:.1%}", va="center", fontsize=8.5, color=INK, fontweight="bold")
    ax.set_yticks(y, [n for n, *_ in rows], fontsize=9.5, color=INK)
    ax.set_xlim(0, 1.1)
    ax.xaxis.set_major_formatter(pct)
    ax.yaxis.grid(False); ax.xaxis.grid(True, color=GRID, lw=0.8)
    ax.legend(frameon=False, fontsize=9, loc="upper center", bbox_to_anchor=(0.45, -0.07), ncol=2)
    style(ax, "Frontier models pass ~95% of LAB criteria but ~16-27% of tasks",
          "Vals AI Harvey LAB leaderboard (v1.1, 120 held-out tasks, as of 2026-11-19); judges GPT-5.5 + Claude Sonnet 4.6.\n"
          "The 8 models whose criteria pass rate the leaderboard reports")
    save(f, "fig10_vals_leaderboard.png")


def main() -> None:
    for fn in (fig2, fig3, fig4, fig5, fig6, fig7, fig8, fig9, fig10):
        fn()


if __name__ == "__main__":
    main()
