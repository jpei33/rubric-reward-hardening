"""Exact token chains from the Tinker adapter's trace, for on-policy distillation (D2 RKLD, 2026-11-28).

Pure python (no tinker / torch), so lhr/distill/rkld.py loads it by path inside LAB's venv and the unit tests run
anywhere. Trace format (lhr/rl/policy_adapter.py, LHR_TINKER_TRACE_DIR): one JSON line per model call,
    {"delta": [...]} or {"full": [...]},  "sample": [...],  "logprobs": [...] | null
"delta" = new prompt tokens appended to the previous call's prompt + sample (tool results, template tokens).
"full"  = the prompt was NOT an extension of the previous one: first call, or the history was re-rendered differently
          (a nudge makes earlier reasoning "historical" and the renderer strips it; a re-rendered tool call differs
          from the sampled tokens). That starts a new chain.

A chain is one token sequence the student actually conditioned on, with the sampled spans marked. Training on a chain
is exact: every sampled token is scored in the context it was sampled in, and the teacher sees the same tokens.
"""

from __future__ import annotations

import gzip
import json
from dataclasses import dataclass, field


@dataclass
class Chain:
    tokens: list[int] = field(default_factory=list)
    sampled: list[int] = field(default_factory=list)       # 1 where the token was sampled by the student
    logprobs: list[float] = field(default_factory=list)    # student's sampling logprob there, 0.0 elsewhere
    calls: list[int] = field(default_factory=list)         # adapter call indices in this chain
    missing_logprobs: bool = False

    def add(self, toks: list[int], sampled: bool, lps: list[float] | None = None) -> None:
        self.tokens += toks
        self.sampled += [int(sampled)] * len(toks)
        if sampled and lps is not None and len(lps) == len(toks):
            self.logprobs += [float(x) for x in lps]
        else:
            if sampled:
                self.missing_logprobs = True
            self.logprobs += [0.0] * len(toks)

    @property
    def n_sampled(self) -> int:
        return sum(self.sampled)

    def training_arrays(self) -> dict:
        """Next-token form: inputs = tokens[:-1], target t = tokens[t+1]; mask / old logprob aligned with targets."""
        return {"inputs": self.tokens[:-1], "targets": self.tokens[1:], "mask": self.sampled[1:],
                "old_logprobs": self.logprobs[1:]}


def load_trace(path) -> list[dict]:
    with gzip.open(path, "rt", encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def build_chains(records: list[dict]) -> list[Chain]:
    chains: list[Chain] = []
    cur: Chain | None = None
    for r in records:
        if "full" in r or cur is None:
            if cur is not None:
                chains.append(cur)
            cur = Chain()
            cur.add(r.get("full", r.get("delta", [])), sampled=False)
        else:
            cur.add(r["delta"], sampled=False)
        cur.add(r["sample"], sampled=True, lps=r.get("logprobs"))
        cur.calls.append(r.get("call", -1))
    if cur is not None:
        chains.append(cur)
    return chains


def rkld_advantages(teacher_lp: list[float], old_lp: list[float], mask: list[int], coef: float = 1.0,
                    discount: float = 0.0) -> tuple[list[float], float, int]:
    """Per-token advantage = coef * (teacher logprob - student logprob) on sampled tokens (= -reverse KL estimate).
    discount > 0 adds the discounted sum of later tokens' advantages (credit an early token for a later collapse).
    Returns (advantages, sum of reverse KL over sampled tokens, number of sampled tokens)."""
    assert len(teacher_lp) == len(old_lp) == len(mask), (len(teacher_lp), len(old_lp), len(mask))
    adv = [coef * (t - s) if m else 0.0 for t, s, m in zip(teacher_lp, old_lp, mask)]
    kl = sum((s - t) for t, s, m in zip(teacher_lp, old_lp, mask) if m)
    n = sum(mask)
    if discount > 0:
        acc, out = 0.0, [0.0] * len(adv)
        for i in range(len(adv) - 1, -1, -1):
            acc = adv[i] + discount * acc if mask[i] else discount * acc
            out[i] = acc if mask[i] else 0.0
        adv = out
    return adv, kl, n


def chains_for_run(messages: list[dict], trace_dir) -> tuple[list[Chain], list[str]]:
    """All chains of one LAB run (its assistant messages name the trace ids); a run normally has exactly one trace."""
    from pathlib import Path
    ids = []
    for m in messages:
        t = (m.get("_lhr") or {}).get("trace") if m.get("role") == "assistant" else None
        if t and t not in ids:
            ids.append(t)
    chains = []
    for t in ids:
        p = Path(trace_dir) / f"{t}.jsonl.gz"
        if p.exists():
            chains += build_chains(load_trace(p))
    return chains, ids


def rubric_reward(score: dict) -> float | None:
    """Criteria pass fraction from an lhr_scores file. Judge errors are left out (None if nothing was graded), except
    an unreadable deliverable (e.g. a corrupt .docx: "deliverable read error"), which is the agent's failure -> fail."""
    cr = score.get("criteria_results") or []
    cr = [dict(c, verdict="fail") if c.get("verdict") == "error" and "deliverable read error" in (c.get("reasoning") or "")
          else c for c in cr]
    graded = [c for c in cr if c.get("verdict") in ("pass", "fail")]
    if not graded:
        return None
    return sum(c["verdict"] == "pass" for c in graded) / len(graded)


def group_advantages(rewards: dict[str, float | None], task_of) -> dict[str, float]:
    """Run-level advantage = reward - mean reward of the same task's runs this step (GRPO-style baseline, no std
    scaling). Runs without a reward, or whose task has fewer than 2 rewarded runs, get 0 (no rubric signal)."""
    groups: dict[str, list[str]] = {}
    for rid, r in rewards.items():
        if r is not None:
            groups.setdefault(task_of(rid), []).append(rid)
    adv = {rid: 0.0 for rid in rewards}
    for rids in groups.values():
        if len(rids) < 2:
            continue
        m = sum(rewards[r] for r in rids) / len(rids)
        for r in rids:
            adv[r] = rewards[r] - m
    return adv
