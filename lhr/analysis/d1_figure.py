"""Direction 1 summary figure (2x2): the loop's curve, out-of-sample stability, held-out judge, model ranking.

    python -m lhr.analysis.d1_figure   -> results/figures/d1_summary.png

No API calls. Reads results/d1/rewrite_curve.csv (lhr.analysis.rewrite_loop_summary) and results/d1/oos.csv
(lhr.analysis.oos report). Out-of-sample panels use the PRE-REGISTERED set (all 24 rewrites, incl. the one
reverted after the test), so they are not flattered by that post-hoc choice.
"""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from lhr.analysis.stats import paired_bootstrap_diff
from lhr.lab.paths import REPO_ROOT

INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e6e5e0", "#fcfcfb"
ORIG, RW = "#b9b8b1", "#2a78d6"                         # original text = neutral, rewrite = series-1 blue
SERIES = ["#2a78d6", "#eb6834", "#1baf7a"]              # fixed categorical order
POLICIES = [("minimax-m3 (d1oos-both)", "MiniMax M3"), ("kimi-k3 (d1oos)", "Kimi K3"),
            ("gpt-oss-120b (d1oos-both)", "gpt-oss-120b")]


def _style(ax, title):
    ax.set_facecolor(SURF)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)
    ax.tick_params(colors=INK2, labelsize=9)
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.set_title(title, loc="left", fontsize=11, color=INK, fontweight="bold", pad=10)


def _pct(ax):
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))


def _paired_bars(ax, labels, orig, rw, notes):
    x = range(len(labels))
    w = 0.36
    ax.bar([i - w / 2 - 0.01 for i in x], orig, w, color=ORIG, label="original wording")
    ax.bar([i + w / 2 + 0.01 for i in x], rw, w, color=RW, label="rewritten")
    for i, (o, r, n) in enumerate(zip(orig, rw, notes)):
        ax.text(i - w / 2, o + 0.012, f"{o:.0%}", ha="center", fontsize=8.5, color=INK2)
        ax.text(i + w / 2, r + 0.012, f"{r:.0%}", ha="center", fontsize=8.5, color=INK)
        ax.text(i, -0.12, n, ha="center", fontsize=7.5, color=INK2, transform=ax.get_xaxis_transform())
    ax.set_xticks(list(x), labels, fontsize=9, color=INK)
    _pct(ax)


def main() -> None:
    curve = pd.read_csv(REPO_ROOT / "results" / "d1" / "rewrite_curve.csv")
    c = curve[(curve.arm == "astra") & (curve.set == "accepted+resolved") & (curve.scope == "targeted")].sort_values("round")
    df = pd.read_csv(REPO_ROOT / "results" / "d1" / "oos.csv")           # all 24 (pre-registered)

    fig, axs = plt.subplots(2, 2, figsize=(12, 8.6), facecolor=SURF)
    fig.subplots_adjust(hspace=0.55, wspace=0.22, top=0.86, bottom=0.09, left=0.06, right=0.98)
    fig.suptitle("Rewriting ambiguous LAB criteria: judges disagree less, on new answers too, without reordering models",
                 x=0.06, ha="left", fontsize=13, color=INK, fontweight="bold")
    fig.text(0.06, 0.915, "Harvey LAB (public, lab-core v1.3.0), 34 high-disagreement criteria, rewriter GPT-6 Astra; "
             "panel judges DeepSeek V4.1 Flash, GLM 5.3 Flash, Claude Sonnet 4.6", fontsize=9, color=INK2)

    # (a) the loop
    ax = axs[0, 0]
    _style(ax, "a. Rewrite loop, on the answers it tuned on (34 criteria)")
    for (col, name), color in zip([("inter_judge", "judges disagree"), ("self_t1", "same judge flips, T=1"),
                                   ("self_t0", "same judge flips, T=0")], SERIES):
        ax.plot(c["round"], c[col], color=color, lw=2, marker="o", ms=5)
        ax.text(4.12, c[col].iloc[-1], f"{name}  {c[col].iloc[0]:.0%}→{c[col].iloc[-1]:.0%}", va="center",
                fontsize=8.5, color=INK)
    for r, n in zip(c["round"], c["accepted"]):
        ax.text(r, -0.13, f"{n} in use", ha="center", fontsize=7.5, color=INK2, transform=ax.get_xaxis_transform())
    ax.set_xticks(c["round"], [f"round {r}" for r in c["round"]], fontsize=9)
    ax.set_xlim(-0.2, 6.3)
    ax.set_ylim(0, 0.65)
    _pct(ax)
    ax.text(1.4, 0.64, "in-sample: inflated by selection (a fresh re-grade of\nthe original text still splits 24/45 times)",
            fontsize=7.5, color=INK2, va="top")

    # (b) out of sample
    ax = axs[0, 1]
    _style(ax, f"b. Out of sample: {df.run.nunique()} new answers from 3 models, {len(df)} pairs")
    t0o, t0r = (df.t0_orig / df.t0_n.where(df.t0_n > 0)).fillna(0), (df.t0_rw / df.t0_n.where(df.t0_n > 0)).fillna(0)
    t1o, t1r = (df.t1_orig / df.t1_n.where(df.t1_n > 0)).fillna(0), (df.t1_rw / df.t1_n.where(df.t1_n > 0)).fillna(0)
    rows = [("judges disagree", df.split_orig.mean(), df.split_rw.mean(), df.split_orig, df.split_rw),
            ("same judge flips, T=1", df.t1_orig.sum() / df.t1_n.sum(), df.t1_rw.sum() / df.t1_n.sum(), t1o, t1r),
            ("same judge flips, T=0", df.t0_orig.sum() / df.t0_n.sum(), df.t0_rw.sum() / df.t0_n.sum(), t0o, t0r)]
    notes = []
    for _, _, _, a, b in rows:
        d, lo, hi = paired_bootstrap_diff(a, b)
        notes.append(f"Δ {d * 100:+.1f} pts [{lo * 100:+.1f}, {hi * 100:+.1f}]")
    _paired_bars(ax, [r[0] for r in rows], [r[1] for r in rows], [r[2] for r in rows], notes)
    ax.set_ylim(0, 0.22)
    ax.set_yticks([0, 0.05, 0.10, 0.15, 0.20])
    ax.legend(frameon=False, fontsize=8.5, loc="upper right", labelcolor=INK)

    # (c) held-out judge
    ax = axs[1, 0]
    g = df.dropna(subset=["g_orig", "g_rw"])
    _style(ax, "c. Held-out judge GPT-5.5 (never in the loop or its guardrails)")
    ao, ar = (g.g_orig == g.maj_orig).astype(float), (g.g_rw == g.maj_rw).astype(float)
    go, gr = (g.g_orig == "pass").astype(float), (g.g_rw == "pass").astype(float)
    rows = [("agrees with panel majority", ao, ar), ("all 4 judges agree", g.u4_orig, g.u4_rw),
            ("GPT-5.5 pass rate", go, gr)]
    notes = []
    for _, a, b in rows:
        d, lo, hi = paired_bootstrap_diff(a, b)
        notes.append(f"Δ {d * 100:+.1f} pts [{lo * 100:+.1f}, {hi * 100:+.1f}]")
    _paired_bars(ax, [r[0] for r in rows], [r[1].mean() for r in rows], [r[2].mean() for r in rows], notes)
    ax.set_ylim(0, 1.12)

    # (d) ranking
    ax = axs[1, 1]
    _style(ax, "d. Model ranking on these criteria (panel pass rate)")
    big = df[df.policy.isin([p for p, _ in POLICIES])].groupby("policy")[["pass_orig", "pass_rw"]].mean()
    _paired_bars(ax, [n for _, n in POLICIES], [big.loc[p, "pass_orig"] for p, _ in POLICIES],
                 [big.loc[p, "pass_rw"] for p, _ in POLICIES], ["", "order unchanged (Kendall τ = 1.00)", ""])
    ax.set_ylim(0, 1.12)

    out = REPO_ROOT / "results" / "figures" / "d1_summary.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=160, facecolor=SURF)
    print(f"-> {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
