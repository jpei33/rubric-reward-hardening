"""Leak-safe train/dev/test splits for LAB.

Usage:
    python -m lhr.lab.make_splits [--index data/index/task_index.parquet] [--config configs/splits.yaml]

Split unit = "leak group": tasks in the same workflow (scenario-NN variants share documents),
merged with any other task that shares an identical document (SHA-1) via union-find.
Whole groups are assigned to a split, stratified by practice area, deterministically by seed.

Also writes data/splits/small_pool_<split>.txt: tasks that pass the small-policy difficulty filter.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

SPLITS = ("train", "dev", "test")


class _UF:
    def __init__(self, items):
        self.p = {x: x for x in items}

    def find(self, x):
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[max(ra, rb)] = min(ra, rb)


def leak_groups(index: pd.DataFrame) -> pd.Series:
    """Return a Series task_id -> group_id."""
    uf = _UF(index["task_id"])
    for _, g in index.groupby("workflow"):
        ids = list(g["task_id"])
        for t in ids[1:]:
            uf.union(ids[0], t)
    first_owner: dict[str, str] = {}
    for tid, hashes in zip(index["task_id"], index["doc_hashes"]):
        for h in hashes:
            if h in first_owner:
                uf.union(first_owner[h], tid)
            else:
                first_owner[h] = tid
    return pd.Series({t: uf.find(t) for t in index["task_id"]}, name="group")


def _stable_rank(key: str, seed: int) -> str:
    return hashlib.sha256(f"{seed}:{key}".encode()).hexdigest()


def assign_splits(index: pd.DataFrame, fractions: dict[str, float], seed: int) -> pd.Series:
    groups = leak_groups(index)
    df = index.assign(group=index["task_id"].map(groups))
    # a group's area = the most common area among its tasks (groups rarely cross areas)
    g_area = df.groupby("group")["area"].agg(lambda s: s.value_counts().index[0])
    g_size = df.groupby("group").size()
    assignment: dict[str, str] = {}
    fr = np.array([fractions[s] for s in SPLITS], dtype=float)
    fr = fr / fr.sum()
    for area in sorted(g_area.unique()):
        gs = sorted(g_area[g_area == area].index, key=lambda g: _stable_rank(g, seed))
        # greedy by task count: give each group to the split furthest below its target share
        counts = np.zeros(len(SPLITS))
        for g in gs:
            total = counts.sum() + g_size[g]
            deficit = fr * total - counts
            k = int(np.argmax(deficit))
            assignment[g] = SPLITS[k]
            counts[k] += g_size[g]
    return df["group"].map(assignment).set_axis(df["task_id"]).rename("split")


def small_pool_mask(index: pd.DataFrame, flt: dict) -> pd.Series:
    m = pd.Series(True, index=index.index)
    if "max_criteria" in flt:
        m &= index["n_criteria"] <= flt["max_criteria"]
    if "max_matter_tokens" in flt:
        m &= index["est_matter_tokens"] <= flt["max_matter_tokens"]
    if "max_deliverables" in flt:
        m &= index["n_deliverables"] <= flt["max_deliverables"]
    if flt.get("require_criteria_deliverables", False):
        m &= index["n_crit_no_deliverables"] == 0
    return m


def write_splits(index: pd.DataFrame, cfg: dict, out_dir: Path) -> dict:
    split = assign_splits(index, cfg["fractions"], cfg["seed"])
    index = index.assign(split=index["task_id"].map(split))
    pool = small_pool_mask(index, cfg.get("small_pool", {}))
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = {"seed": cfg["seed"], "fractions": cfg["fractions"], "small_pool": cfg.get("small_pool", {}),
                "files": {}, "counts": {}}
    for s in SPLITS:
        for name, mask in ((s, index["split"] == s), (f"small_pool_{s}", (index["split"] == s) & pool)):
            ids = sorted(index.loc[mask, "task_id"])
            text = "\n".join(ids) + ("\n" if ids else "")
            p = out_dir / f"{name}.txt"
            p.write_text(text, encoding="utf-8")
            manifest["files"][p.name] = hashlib.sha256(text.encode()).hexdigest()
            manifest["counts"][name] = len(ids)
    manifest["n_groups"] = int(leak_groups(index).nunique())
    (out_dir / "split_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


def pool_report(index: pd.DataFrame) -> str:
    """Size of the small-policy pool under a grid of thresholds, to pick configs/splits.yaml values."""
    rows = []
    one = index["n_deliverables"] <= 1
    for mc in (30, 35, 40, 45, 50, 60):
        for mt in (50_000, 60_000, 75_000, 100_000):
            m = one & (index["n_criteria"] <= mc) & (index["est_matter_tokens"] <= mt)
            rows.append({"max_criteria": mc, "max_matter_tokens": mt, "n_tasks": int(m.sum()),
                         "mean_criteria": round(float(index.loc[m, "n_criteria"].mean()), 1) if m.any() else None})
    t = pd.DataFrame(rows).pivot(index="max_criteria", columns="max_matter_tokens", values="n_tasks")
    return "tasks with 1 deliverable, by max_criteria (rows) x max_matter_tokens (cols):\n" + t.to_string()


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--index", default="data/index/task_index.parquet")
    ap.add_argument("--config", default="configs/splits.yaml")
    ap.add_argument("--out-dir", default="data/splits")
    ap.add_argument("--pool-report", action="store_true", help="print pool size under threshold grid and exit")
    a = ap.parse_args(argv)
    if a.pool_report:
        print(pool_report(pd.read_parquet(a.index)))
        return
    cfg = yaml.safe_load(Path(a.config).read_text())
    m = write_splits(pd.read_parquet(a.index), cfg, Path(a.out_dir))
    print(json.dumps(m["counts"], indent=2), f"\n{m['n_groups']} leak groups")


if __name__ == "__main__":
    main()
