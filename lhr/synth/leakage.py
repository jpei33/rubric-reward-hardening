"""D2 Step 2.1 (leakage): no synthetic task may copy text from a dev or test task (the eval set).

    python -m lhr.synth.leakage            # -> data/d2/verify/leakage.jsonl

Text = task instructions + criteria + all documents (rendered text). Two measures per synthetic task vs every dev/test
task (dev.txt + test.txt, all of LAB core, not just the small pool):
  13-gram overlap  shared word 13-grams, ignoring boilerplate: a 13-gram counts only if it appears in fewer than 3
                   distinct real tasks (legal boilerplate such as signature-block language recurs across tasks).
  tf-idf cosine    near-duplicate check on the whole text (stand-in for an embedding search; no embedding API here).
Boilerplate is counted over ALL core LAB tasks (train + dev + test).
What counts as leakage is eval-SPECIFIC content (a dev/test task's names, figures, facts), not shared public legal
text: the pilot showed 13-gram overlap is dominated by standard rule/statute/template language (UNCITRAL-style
arbitrator-challenge wording, DOJ DPA template text) that an invented matter legitimately reuses. So:
  distinctive tokens  capitalised names / acronyms (case-sensitive) that occur in exactly ONE real task. For each
                      dev/test task, how many of ITS distinctive tokens appear in the synthetic task.
Drop rule: >= 5 distinctive tokens of one dev/test task, or tf-idf cosine >= 0.5.
Review flag (reported, not dropped): >= 3 non-boilerplate shared 13-grams with a dev/test task -- read the examples.
Real-task text is cached in data/d2/verify/realtext/ (first run extracts ~1,500 documents with pandoc, a few minutes).
"""

from __future__ import annotations

import json
import re
from collections import defaultdict

from lhr.lab.paths import REPO_ROOT, lab_root
from lhr.synth.verify import KEYS, OUT, TASKS, text_of

N = 13
CACHE = OUT / "realtext"


def words(t: str) -> list[str]:
    return re.findall(r"[a-z0-9$%.]+", t.lower())


def grams(t: str) -> set[tuple]:
    w = words(t)
    return {tuple(w[i:i + N]) for i in range(len(w) - N + 1)}


# Names only: numbers were tried and coincide across large numeric tables (full run: 4 false drops on amounts
# like 45300 / date codes like 240729, cosine 0.09-0.15). Capitalised words and acronyms carry the identity of a matter.
_DISTINCT = re.compile(r"\b(?:[A-Z][a-z]{3,}(?:[A-Z][a-z]+)*|[A-Z]{3,})\b")


def distinctive_candidates(t: str) -> set[str]:
    return set(_DISTINCT.findall(t))


def task_text(tdir) -> str:
    task = json.loads((tdir / "task.json").read_text(encoding="utf-8"))
    docs_dir = (tdir / task["docs_dir"]).resolve() if task.get("docs_dir") else tdir / "documents"
    parts = [task.get("instructions", "")] + [c["title"] + " " + c["match_criteria"] for c in task["criteria"]]
    for p in sorted(docs_dir.iterdir()):
        if p.is_file():
            try:
                parts.append(text_of(p))
            except Exception as e:  # noqa: BLE001 -- a few real LAB files don't parse (e.g. malformed xlsx XML)
                print(f"  (skipped unreadable {p.name}: {type(e).__name__})", flush=True)
    return "\n".join(parts)


def real_text(task_id: str) -> str:
    f = CACHE / (task_id.replace("/", "__") + ".txt")
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(task_text(lab_root() / "tasks" / task_id), encoding="utf-8")
    return f.read_text(encoding="utf-8")


def tfidf(texts: list[str]):
    """Row-normalised sublinear tf-idf (scipy sparse), like sklearn's TfidfVectorizer(sublinear_tf=True) -- without
    making scikit-learn (a dev extra) a requirement. Rows dot-multiplied = cosine similarity."""
    import numpy as np
    from scipy.sparse import csr_matrix
    vocab: dict[str, int] = {}
    rows, cols, vals = [], [], []
    for i, t in enumerate(texts):
        c: dict[int, int] = defaultdict(int)
        for w in words(t):
            c[vocab.setdefault(w, len(vocab))] += 1
        for j, n in c.items():
            rows.append(i), cols.append(j), vals.append(1.0 + np.log(n))
    m = csr_matrix((vals, (rows, cols)), shape=(len(texts), len(vocab)))
    df = np.bincount(m.indices, minlength=len(vocab))
    m = m.multiply(np.log((1 + len(texts)) / (1 + df)) + 1.0).tocsr()
    norms = np.sqrt(m.multiply(m).sum(axis=1)).A.ravel()
    norms[norms == 0] = 1.0
    return csr_matrix(m.multiply(1.0 / norms[:, None]))


def main() -> None:
    split = {t: s for s in ("dev", "test") for t in (REPO_ROOT / f"data/splits/{s}.txt").read_text().split()}
    syn = [t for t in sorted(TASKS.iterdir()) if t.is_dir() and (KEYS / f"{t.name}.json").exists()]
    seed_of = {t.name: json.loads((KEYS / f"{t.name}.json").read_text())["candidate"] for t in syn}
    seeds = (REPO_ROOT / "data/d2/seeds.tsv").read_text().splitlines()[1:]
    seed_ids = {f"s{i:02d}": line.split("\t")[0] for i, line in enumerate(seeds, 1)}
    train = (REPO_ROOT / "data/splits/train.txt").read_text().split()
    real_ids = sorted(split) + sorted(set(train))  # train (seeds included) only sets the boilerplate counts
    print(f"loading {len(real_ids)} real tasks (dev + test + train)...", flush=True)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(8) as pool:  # pandoc extraction is the slow part on the first run
        real = dict(zip(real_ids, pool.map(real_text, real_ids)))
    syn_text = {t.name: task_text(t) for t in syn}
    # Memory: keep only real 13-grams that also occur in some synthetic task (all real grams = tens of millions).
    syn_grams = {n: {hash(g): g for g in grams(x)} for n, x in syn_text.items()}
    pool_s = set().union(*(set(d) for d in syn_grams.values())) if syn_grams else set()
    real_grams = {t: {h for h in map(hash, grams(x)) if h in pool_s} for t, x in real.items()}
    df = defaultdict(int)
    for g in real_grams.values():
        for x in g:
            df[x] += 1
    cand = {t: distinctive_candidates(x) for t, x in real.items()}
    tok_df = defaultdict(int)
    for c in cand.values():
        for w in c:
            tok_df[w] += 1
    distinct = {t: {w for w in c if tok_df[w] == 1} for t, c in cand.items() if t in split}
    M = tfidf([real[t] for t in real_ids] + list(syn_text.values()))
    R, S = M[:len(real_ids)], M[len(real_ids):]
    syn_row = {n: i for i, n in enumerate(syn_text)}
    rows = []
    for name, txt in syn_text.items():
        g = syn_grams[name]
        syn_tokens = distinctive_candidates(txt)
        sims = (R @ S[syn_row[name]].T).toarray().ravel()
        hits = []
        for j, rid in enumerate(real_ids):
            shared = [g[x] for x in g.keys() & real_grams[rid] if df[x] < 3]
            dtoks = sorted(distinct.get(rid, set()) & syn_tokens)
            if shared or sims[j] >= 0.3 or dtoks:
                hits.append({"task": rid, "split": split.get(rid, "train"), "shared_13grams": len(shared),
                             "distinctive_tokens": len(dtoks), "distinctive_examples": dtoks[:8],
                             "cosine": round(float(sims[j]), 3), "example": " ".join(shared[0]) if shared else ""})
        evalhits = [h for h in hits if h["split"] in ("dev", "test")]
        drop = any(h["distinctive_tokens"] >= 5 or h["cosine"] >= 0.5 for h in evalhits)
        review = any(h["shared_13grams"] >= 3 for h in evalhits)
        seed = seed_ids.get(seed_of[name][:3])
        rows.append({"task": name, "drop": drop, "review": review,
                     "max_eval_distinctive": max([h["distinctive_tokens"] for h in evalhits], default=0),
                     "max_eval_13grams": max([h["shared_13grams"] for h in evalhits], default=0),
                     "max_eval_cosine": max([h["cosine"] for h in evalhits], default=0.0),
                     "seed_13grams": next((h["shared_13grams"] for h in hits if h["task"] == seed), 0),
                     "seed_cosine": round(float(sims[real_ids.index(seed)]), 3) if seed in real_ids else None,
                     "hits": sorted(hits, key=lambda h: (-h["distinctive_tokens"], -h["shared_13grams"]))[:10]})
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "leakage.jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    for r in rows:
        tag = "DROP" if r["drop"] else ("review" if r["review"] else "ok")
        print(f"{tag:6s} {r['task'][:55]:55s} dev/test: max distinctive {r['max_eval_distinctive']}, 13-grams "
              f"{r['max_eval_13grams']}, cosine {r['max_eval_cosine']:.2f} | own seed: 13-grams {r['seed_13grams']}, "
              f"cosine {r['seed_cosine']}")
        for h in [h for h in r["hits"] if h["split"] in ("dev", "test")][:3]:
            print(f"       {h['split']:5s} {h['task'][:58]} distinct {h['distinctive_tokens']} "
                  f"{h['distinctive_examples'][:5]} | 13g x{h['shared_13grams']}: \"{h['example'][:70]}\"")
    print(f"{sum(not r['drop'] for r in rows)}/{len(rows)} tasks clean -> {OUT / 'leakage.jsonl'}")


if __name__ == "__main__":
    main()
