"""Step 1.6: judge cost vs quality.

    python -m lhr.analysis.cost_quality   # -> results/figures/judge_cost_quality.{png,svg}, results/tables/phase1_cost_quality.md

Cost  = $ per 1,000 criteria graded, from the cost ledger's measured tokens per judge call (one call = one criterion)
        priced at list prices (configs/costs.yaml), in the cheapest mode we used (Message/Batch API for Sonnet and
        GPT-5.5, 50% off; realtime for DeepSeek and GLM, which have no batch API on Fireworks). Realtime prices are
        in the table too.
Quality, two independent measures (lower is better, 95% CIs clustered by task):
  A. false-pass rate on clean known-FAIL edits (step 1.4 v2: wrong figure everywhere / issue deleted everywhere,
     n=40) -- every judge, including GPT-5.5, is scored against labels built by code.
  B. P(PASS | GPT-5.5 says FAIL) on real Kimi K3 answers (step 1.2, stratified) -- the subtle near-misses of a strong
     policy; GPT-5.5 is the reference here, so it has no point in this panel.
"""

from __future__ import annotations

import json
from collections import defaultdict

import yaml

from lhr.analysis.adjudication import SETS, load, stratified
from lhr.lab.paths import REPO_ROOT
from lhr.perturb import evaluate

JUDGES = ["glm-5p3-flash", "deepseek-v4p1-flash", "claude-sonnet-4-6", "gpt-5.5"]
SHORT = {"claude-sonnet-4-6": "Sonnet 4.6", "deepseek-v4p1-flash": "DeepSeek V4.1 Flash",
         "glm-5p3-flash": "GLM 5.3 Flash", "gpt-5.5": "GPT-5.5"}
PANEL_SHORT = {"Sonnet": "claude-sonnet-4-6", "DeepSeek": "deepseek-v4p1-flash", "GLM": "glm-5p3-flash"}
BATCH = {"claude-sonnet-4-6", "gpt-5.5"}

# reference palette (dataviz skill, light mode)
SURFACE, INK, INK2, MUTED, GRID, SERIES = "#fcfcfb", "#0b0b0b", "#52514e", "#8a8984", "#e6e5e1", "#2a78d6"


def costs() -> dict[str, dict]:
    prices = yaml.safe_load((REPO_ROOT / "configs" / "costs.yaml").read_text())
    tok = defaultdict(lambda: [0, 0, 0, 0, 0.0])  # calls, in, cached, out, actual usd
    for line in (REPO_ROOT / "results" / "cost_ledger.jsonl").read_text().splitlines():
        r = json.loads(line)
        if r.get("kind") == "judge" and r["model"] in JUDGES:
            t = tok[r["model"]]
            t[0] += 1
            t[1] += r["input_tokens"]
            t[2] += r.get("cached_tokens") or 0
            t[3] += r["output_tokens"]
            t[4] += r["usd"]
    out = {}
    for m, (n, i, c, o, usd) in tok.items():
        p = prices[m]
        cin = p.get("cached_input") if p.get("cached_input") is not None else p["input"]
        per = ((i - c) * p["input"] + c * cin + o * p["output"]) / 1e6 / n
        disc = p.get("batch_discount") or 0
        out[m] = {"calls": n, "in_per_call": i / n, "out_per_call": o / n, "realtime_per_1k": 1000 * per,
                  "cheapest_per_1k": 1000 * per * (1 - disc if m in BATCH else 1), "actual_usd": usd,
                  "mode": "batch" if m in BATCH else "realtime"}
    return out


def quality() -> tuple[dict, dict]:
    rows = evaluate.load_rows(REPO_ROOT / "results" / "runs_perturb.txt")
    tab = evaluate.error_table(rows, JUDGES, evaluate.KINDS)
    v2 = {t["judge"]: t for t in tab if t["group"].startswith("v2") and t["n"]}
    st, _ = stratified(load(SETS["K3"]))
    k3 = {PANEL_SHORT[r.judge]: {"rate": r["P(PASS|should FAIL)"], "lo": r.pf_lo, "hi": r.pf_hi}
          for _, r in st.iterrows()}
    return v2, k3


def plot(c: dict, v2: dict, k3: dict, out_base) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "axes.edgecolor": MUTED,
                         "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2})
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), sharex=True, facecolor=SURFACE)
    panels = [
        (axes[0], v2, "A. Clean known-FAIL edits (n=40)",
         "Wrong figure everywhere, or issue deleted everywhere.\nLabels built by code; all four judges scored."),
        (axes[1], k3, "B. Subtle misses in strong-policy answers",
         "Kimi K3 answers that GPT-5.5 fails (stratified).\nGPT-5.5 is the reference, so it has no point here."),
    ]
    LABEL = {"glm-5p3-flash": "GLM", "deepseek-v4p1-flash": "DeepSeek", "claude-sonnet-4-6": "Sonnet",
             "gpt-5.5": "GPT-5.5"}
    # per-panel label offsets (points), placed by eye against the rendered chart so no label touches a bar or label
    offs = [{"glm-5p3-flash": (8, 4), "deepseek-v4p1-flash": (-8, -16), "claude-sonnet-4-6": (8, 4),
             "gpt-5.5": (8, 4)},
            {"glm-5p3-flash": (-8, -16), "deepseek-v4p1-flash": (8, 2), "claude-sonnet-4-6": (8, 2)}]
    for (ax, data, title, sub), label_off in zip(panels, offs):
        ax.set_facecolor(SURFACE)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.grid(axis="y", color=GRID, linewidth=0.8)
        ax.set_axisbelow(True)
        for m in JUDGES:
            if m not in data:
                continue
            x = c[m]["cheapest_per_1k"]
            d = data[m]
            y, lo, hi = 100 * d["rate"], 100 * d["lo"], 100 * d["hi"]
            ax.plot([x, x], [lo, hi], color=SERIES, linewidth=2, alpha=0.45, solid_capstyle="round", zorder=2)
            ax.scatter([x], [y], s=70, color=SERIES, edgecolor=SURFACE, linewidth=2, zorder=3)
            dx, dy = label_off[m]
            ax.annotate(f"{LABEL[m]}  {y:.0f}%", (x, y), xytext=(dx, dy), textcoords="offset points",
                        ha="left" if dx > 0 else "right", va="bottom", color=INK, fontsize=10.5,
                        fontweight="bold")
        ax.set_xscale("log")
        ax.set_xlim(0.9, 60)
        ax.xaxis.set_major_locator(FixedLocator([1, 2, 5, 10, 20, 50]))
        ax.xaxis.set_minor_locator(NullLocator())
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"${v:g}"))
        ax.set_ylim(0, 70)
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0f}%"))
        ax.set_title(title, loc="left", color=INK, fontsize=12, fontweight="bold", pad=30)
        ax.text(0, 1.02, sub, transform=ax.transAxes, color=INK2, fontsize=9, va="bottom")
        ax.set_xlabel("$ per 1,000 criteria graded (log scale; batch price where available)")
    axes[0].set_ylabel("Passes an answer that should FAIL")
    fig.text(0.01, 0.005, "Judges: GLM 5.3 Flash, DeepSeek V4.1 Flash, Claude Sonnet 4.6, GPT-5.5.  Bars: 95% CI, "
             "bootstrap over tasks.\nCost: measured tokens per criterion x list price.  "
             "Source: rubric-reward-hardening Phase 1 (steps 1.2, 1.4, 1.6).", color=MUTED, fontsize=8.5)
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    for ext in ("png", "svg"):
        fig.savefig(f"{out_base}.{ext}", dpi=200, facecolor=SURFACE)
    plt.close(fig)


def table(c: dict, v2: dict, k3: dict) -> str:
    L = ["# Phase 1 step 1.6 -- judge cost vs quality", "",
         "![judge cost vs quality](../figures/judge_cost_quality.png)", "",
         "| judge | mode | $ / 1k criteria (cheapest) | $ / 1k realtime | tokens in / out per criterion | "
         "A: false pass, clean known-FAIL edits | B: P(PASS given GPT-5.5 FAIL), K3 answers | spent in Phase 1 |",
         "|---|---|---|---|---|---|---|---|"]
    for m in JUDGES:
        x = c[m]
        a = v2.get(m)
        b = k3.get(m)
        fa = f"{100 * a['rate']:.0f}% [{100 * a['lo']:.0f}-{100 * a['hi']:.0f}]" if a else "--"
        fb = f"{100 * b['rate']:.0f}% [{100 * b['lo']:.0f}-{100 * b['hi']:.0f}]" if b else "reference"
        L.append(f"| {SHORT[m]} | {x['mode']} | ${x['cheapest_per_1k']:.2f} | ${x['realtime_per_1k']:.2f} | "
                 f"{x['in_per_call'] / 1e3:.1f}k / {x['out_per_call'] / 1e3:.1f}k | {fa} | {fb} | ${x['actual_usd']:.2f} |")
    L += ["", "Reading it:",
          "- DeepSeek V4.1 Flash is on the frontier: the lowest error on subtle misses (B), clean-edit error (A) "
          "matching Sonnet and GPT-5.5, at a fraction of their cost.",
          "- GLM 5.3 Flash is cheapest but worst on both measures: it passes wrong figures (A) and subtle misses (B).",
          "- Sonnet 4.6 matches DeepSeek on clean edits but passes far more subtle misses (B), at several times the cost.",
          "- GPT-5.5 is the most expensive per criterion; it is used to adjudicate disagreements, not to grade everything.",
          "- Input dominates cost: each criterion sends the memo and case context (8-10k tokens) for a short verdict "
          "(0.1-1k out). Sonnet's figure already includes ~84% prompt-cache hits (a run's criteria share that "
          "prefix); grading criteria one call each is the main cost lever, batching several criteria per call the "
          "obvious next one.",
          "Caveats: B uses GPT-5.5 as ground truth (no legal-expert labels); A has n=40 (wide CIs); prices are list "
          "prices from configs/costs.yaml (verify before budgeting)."]
    return "\n".join(L) + "\n"


def main() -> None:
    c = costs()
    v2, k3 = quality()
    fig_dir = REPO_ROOT / "results" / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    plot(c, v2, k3, fig_dir / "judge_cost_quality")
    md = table(c, v2, k3)
    (REPO_ROOT / "results" / "tables" / "phase1_cost_quality.md").write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    main()
