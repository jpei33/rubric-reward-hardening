"""D2 Step 1.1: pick seed tasks for synthetic generation, stratified so seeds cover small_pool_train rather than the
generator's favourite kinds of task. Seeds come from small_pool_train only (the generator never sees dev or test).

    python -m lhr.synth.seeds                 # -> data/d2/seeds.tsv (+ stratum report on stdout)
    python -m lhr.synth.seeds --n 25 --seed 20261122

Strata = work type (review / analyze / other) x criterion mix (numeric-heavy vs not: share of criteria tagged money,
date, deadline/period, percent or section ref by lhr.criteria.wording, split at the train median). Seats are allocated
to strata in proportion to their size (largest remainder, at least 1 per non-empty stratum). Within a stratum, picks
rotate across practice areas: always the area used least so far, ties broken at random -- so areas spread out too.
"""

from __future__ import annotations

import argparse
import random
from collections import Counter, defaultdict

import pandas as pd

from lhr.criteria.wording import iter_criteria, tag_criterion
from lhr.lab.paths import REPO_ROOT

NUMERIC = ("money ($)", "date", "deadline/period", "percent", "section ref")


def task_features(task_ids: set[str]) -> pd.DataFrame:
    rows = defaultdict(lambda: Counter())
    for tid, c in iter_criteria():
        if tid in task_ids:
            tags = tag_criterion(c)
            rows[tid]["n"] += 1
            rows[tid]["numeric"] += any(t in tags for t in NUMERIC)
            rows[tid]["distractor"] += "distractor" in tags
            rows[tid]["severity"] += "severity" in tags
    return pd.DataFrame([{"task_id": t, "numeric_share": r["numeric"] / r["n"], "distractor_share": r["distractor"] / r["n"],
                          "severity_share": r["severity"] / r["n"]} for t, r in rows.items()]).set_index("task_id")


def allocate(sizes: dict[str, int], n: int) -> dict[str, int]:
    total = sum(sizes.values())
    quota = {k: n * v / total for k, v in sizes.items()}
    seats = {k: max(1, int(q)) for k, q in quota.items()}
    for k in sorted(quota, key=lambda k: quota[k] - int(quota[k]), reverse=True):
        if sum(seats.values()) >= n:
            break
        seats[k] += 1
    while sum(seats.values()) > n:  # min-1 rule overshot: take from the largest stratum
        seats[max(seats, key=seats.get)] -= 1
    return seats


def pick(n: int, seed: int) -> pd.DataFrame:
    idx = pd.read_parquet(REPO_ROOT / "data/index/task_index.parquet").set_index("task_id")
    train = (REPO_ROOT / "data/splits/small_pool_train.txt").read_text().split()
    df = idx.loc[train, ["area", "work_type", "n_docs", "est_matter_tokens", "n_criteria"]].join(task_features(set(train)))
    med = df.numeric_share.median()
    df["work"] = df.work_type.where(df.work_type.isin(["review", "analyze"]), "other")
    df["stratum"] = df.work + "/" + (df.numeric_share > med).map({True: "numeric", False: "qualitative"})
    seats = allocate(df.stratum.value_counts().to_dict(), n)
    rng = random.Random(seed)
    used_areas: Counter = Counter()
    chosen = []
    for stratum in sorted(seats):
        pool = df[df.stratum == stratum].index.tolist()
        rng.shuffle(pool)
        for _ in range(seats[stratum]):
            t = min(pool, key=lambda t: used_areas[df.at[t, "area"]])  # least-used area; shuffle breaks ties
            pool.remove(t)
            used_areas[df.at[t, "area"]] += 1
            chosen.append(t)
    out = df.loc[chosen].reset_index()
    out.attrs.update(median_numeric_share=med, seats=seats, pool=df)
    return out


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--n", type=int, default=25)
    ap.add_argument("--seed", type=int, default=20261122)
    ap.add_argument("--out", default=str(REPO_ROOT / "data/d2/seeds.tsv"))
    a = ap.parse_args(argv)
    s = pick(a.n, a.seed)
    pool = s.attrs["pool"]
    cols = ["task_id", "stratum", "area", "work_type", "n_docs", "est_matter_tokens", "n_criteria",
            "numeric_share", "distractor_share", "severity_share"]
    s[cols].round(3).to_csv(a.out, sep="\t", index=False)
    print(f"{len(s)} seeds -> {a.out}  (numeric split at median share {s.attrs['median_numeric_share']:.2f})")
    print(pd.DataFrame({"train": pool.stratum.value_counts(), "seeds": s.stratum.value_counts()}).fillna(0).astype(int))
    print(f"areas: {s.area.nunique()} of {pool.area.nunique()} in train")
    for c in ["n_docs", "est_matter_tokens", "n_criteria", "numeric_share", "distractor_share"]:
        print(f"  {c:18s} train mean {pool[c].mean():9.2f} | seeds mean {s[c].mean():9.2f}")


if __name__ == "__main__":
    main()
