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


# 2. where the noise lives (results/tables/d1_self_agreement.md, section 3, T=1 pooled)
def fig2():
    f, ax = fig(8.4, 4.6)
    groups = [("answer where the 3 judges\nsplit (6.7% of pairs)", 0.294, "all other\npairs", 0.009),
              ("one of the 35 most-disputed\ncriteria (4.6% of pairs)", 0.229, "all other\npairs", 0.018)]
    x = 0
    ticks, labels = [], []
    for g, v1, h, v2 in groups:
        ax.bar(x, v1, 0.7, color=RW)
        ax.bar(x + 0.8, v2, 0.7, color=ORIG)
        ax.text(x, v1 + 0.006, f"{v1:.1%}", ha="center", fontsize=9.5, color=INK)
        ax.text(x + 0.8, v2 + 0.006, f"{v2:.1%}", ha="center", fontsize=9.5, color=INK2)
        ax.text(x + 0.4, v1 + 0.04, f"{v1 / v2:.0f}x", ha="center", fontsize=12, color=INK, fontweight="bold")
        ticks += [x, x + 0.8]
        labels += [g, h]
        x += 2.3
    ax.set_xticks(ticks, labels, fontsize=8.5, color=INK)
    ax.set_ylim(0, 0.38)
    ax.yaxis.set_major_formatter(pct)
    share = 0.067 * 0.294 / (0.067 * 0.294 + 0.933 * 0.009)
    style(ax, "A judge flipping its own verdict is not random:\nit happens where judges disagree with each other",
          f"share of (criterion, answer) pairs a judge grades inconsistently on re-grading.\nThe 6.7% of pairs where judges split hold {share:.0%} of all self-flips")
    save(f, "fig2_concentration.png")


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


def main() -> None:
    for fn in (fig1, fig2, fig3, fig4, fig5, fig6):
        fn()


if __name__ == "__main__":
    main()
