"""D2 Step 4: filter the teacher runs and select SFT trajectories (plan: docs/d2_plan.html, Step 4).

    python -m lhr.sft.select checks      # 4.1 + 4.2 free checks for every run   -> data/d2/select/checks.jsonl
    python -m lhr.sft.select runs        # all teacher runs, one list for grading -> data/d2/select/runs.txt
    python -m lhr.sft.select disputes    # 4.3 disputed criteria + reliability    -> data/d2/select/disputed.jsonl
    python -m lhr.sft.select select      # 4.4 scores, threshold, keep/drop       -> data/d2/selection.jsonl
    python -m lhr.sft.select report      # tables from the files above (no API calls)
Grading and criterion fixes run between these steps: scripts/d2_select.sh has the full order. Settings: configs/d2.yaml.

4.1 finish (free): deliverable present, opens, has text; run ended with finish() -- or with a closing message, if
    accept_no_tool_calls -- ; tool errors counted; estimated student-context size under the limit.
4.2 grounding (free, programmatic):
    read_before_claim  every planted issue's evidence quote(s) appear in some tool output before the last write to the
                       deliverable (8-word shingles; short quotes must appear whole). Hint copies list the issues, so
                       this is what shows the teacher actually read the support for each finding.
    hint_leak          the review note leaking: in the deliverable (hard drop) and in K3's visible reasoning (record or
                       drop, per config) -- the student will see the plain task, so reasoning that cites "the note"
                       or "ISSUE_007" would teach it to refer to something it never received.
    grounding          figures in the deliverable not found in the documents (directly, or as a sum/difference/ratio of
                       two document figures at the precision written) and quotes not found in the documents. Recorded;
                       drops only if grounding_drop.
4.3 scores: Sonnet x2 (selection), DeepSeek x1 (dispute finder). A criterion is disputed on a task when it is
    disputed on every arm's run of that task (Sonnet samples split, or agree with each other against DeepSeek).
4.4 selection score = mean Sonnet criteria pass over the 2 samples (rewritten criteria use their r1 verdicts; dropped
    criteria are excluded). keep = all checks pass and score >= threshold; with both_arms, a task survives only if
    every arm keeps its run.
"""

from __future__ import annotations

import argparse
import bisect
import itertools
import json
import re
import statistics
from functools import lru_cache
from pathlib import Path

import yaml

from lhr.lab.paths import REPO_ROOT, run_dir
from lhr.sft.trajectory import Step, call_text, load_messages, steps

D2 = REPO_ROOT / "data" / "d2"
SEL = D2 / "select"
TASKS, KEYS = D2 / "tasks", D2 / "answer_keys"
CHECKS, RUNS, DISPUTED = SEL / "checks.jsonl", SEL / "runs.txt", SEL / "disputed.jsonl"
SELECTION = D2 / "selection.jsonl"


def cfg() -> dict:
    return yaml.safe_load((REPO_ROOT / "configs" / "d2.yaml").read_text(encoding="utf-8"))["select"]


def arm_runs(c: dict | None = None) -> list[tuple[str, str]]:
    """[(arm, run_id)] in arm order; each run list holds one run per task (the latest attempt)."""
    c = c or cfg()
    out = []
    for arm, lst in c["arms"].items():
        out += [(arm, r) for r in (REPO_ROOT / lst).read_text(encoding="utf-8").split() if r.strip()]
    return out


def task_name(run_id: str) -> str:
    """'d2-synth-hinted/<task>/<model>/<attempt>' -> '<task>'"""
    return run_id.split("/")[1]


def write_jsonl(p: Path, rows: list[dict]) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")


def read_jsonl(p: Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


# ---------------------------------------------------------------------------------------------------------------
# text helpers
_WORD = re.compile(r"[a-z0-9]+")


def words(t: str) -> list[str]:
    return _WORD.findall((t or "").lower().replace("\\", ""))


def shingles(ws: list[str], n: int = 8) -> set[str]:
    return {" ".join(ws[i:i + n]) for i in range(len(ws) - n + 1)}


@lru_cache(maxsize=None)
def doc_text(task: str) -> str:
    from lhr.synth.verify import text_of
    return "\n".join(text_of(p) for p in sorted((TASKS / task / "documents").iterdir()))


@lru_cache(maxsize=None)
def answer_key(task: str) -> dict:
    return json.loads((KEYS / f"{task}.json").read_text(encoding="utf-8"))["spec"]


@lru_cache(maxsize=None)
def plain_task(task: str) -> dict:
    return json.loads((TASKS / task / "task.json").read_text(encoding="utf-8"))


def deliverable_names(task: str) -> list[str]:
    d = plain_task(task).get("deliverables") or {}
    names = list(d) if isinstance(d, dict) else [x if isinstance(x, str) else x.get("name", "") for x in d]
    names += [n for c in plain_task(task)["criteria"] for n in c.get("deliverables") or []]
    return sorted({Path(n).name for n in names if n})


# ---------------------------------------------------------------------------------------------------------------
# 4.1 finish checks
_ERR = re.compile(r"(?im)^\s*(?:stderr:\s*)?(?:error\b|traceback \(most recent call last\))|no such file or directory|"
                  r"command not found|exit code[: ]+[1-9]")


def is_tool_error(s: Step) -> bool:
    return s.kind == "result" and bool(_ERR.search((s.text or "")[:600]))


def deliverable_check(rd: Path, task: str, min_chars: int) -> dict:
    from lhr.synth.verify import text_of
    out = {"expected": deliverable_names(task), "found": [], "chars": 0, "error": None, "text": ""}
    texts = []
    for name in out["expected"]:
        p = next((q for q in (rd / "output").rglob(name)), None) if (rd / "output").exists() else None
        if p is None:
            continue
        out["found"].append(name)
        try:
            texts.append(text_of(p))
        except Exception as e:  # noqa: BLE001 -- a corrupt file is a finding, not a crash
            out["error"] = f"{name}: {type(e).__name__}: {str(e)[:120]}"
    out["text"] = "\n".join(texts)
    out["chars"] = len(out["text"])
    out["ok"] = bool(out["found"]) and len(out["found"]) == len(out["expected"]) and not out["error"] \
        and out["chars"] >= min_chars
    return out


def context_estimate(S: list[Step], task: str, chars_per_token: float, with_reasoning: bool) -> int:
    """Student-visible conversation (plain instructions instead of the hinted ones), in estimated tokens."""
    n = len(plain_task(task)["instructions"])
    for s in S:
        if s.kind == "system":
            n += len(s.text)
        elif s.kind == "assistant":
            n += len(s.text) + (len(s.reasoning) if with_reasoning else 0)
        elif s.kind == "call":
            n += len(s.name) + len(json.dumps(s.args, ensure_ascii=False))
        elif s.kind == "result":
            n += len(s.text)
    return int(n / chars_per_token)


# ---------------------------------------------------------------------------------------------------------------
# 4.2 read-before-claim
_WRITE_HINT = re.compile(r"\.save\(|pandoc|soffice|libreoffice|generate_from_md|docx|openpyxl|>\s*\S*output/", re.I)


def last_write_index(S: list[Step], names: list[str]) -> int | None:
    """Index of the last call that writes (or builds) the deliverable: a write/edit call, or any call naming output/
    or a deliverable file together with a build/save command."""
    idx = None
    for i, s in enumerate(S):
        if s.kind != "call" or s.name in ("read", "glob", "grep", "finish"):
            continue
        t = call_text(s)
        hits_out = "output/" in t or any(n in t for n in names)
        if (s.name in ("write", "edit") and hits_out) or (hits_out and _WRITE_HINT.search(t)):
            idx = i
    return idx


def evidence_seen(quote: str, seen_sh: set[str], seen_joined: str) -> bool:
    ws = words(quote)
    if not ws:
        return True
    if len(ws) < 8:
        return " ".join(ws) in seen_joined
    return bool(shingles(ws) & seen_sh)


def read_before_claim(S: list[Step], task: str, cutoff: int | None) -> dict:
    end = len(S) if cutoff is None else cutoff
    seen_texts = [" ".join(words(s.text)) for s in S[:end] if s.kind == "result"]
    seen_joined = "\n".join(seen_texts)
    seen_sh: set[str] = set()
    for t in seen_texts:
        seen_sh |= shingles(t.split())
    missing = []
    for it in answer_key(task)["issues"]:
        for doc, q in ((it["document"], it.get("evidence_quote")), (it.get("second_document"), it.get("second_evidence_quote"))):
            if q and not evidence_seen(q, seen_sh, seen_joined):
                missing.append({"issue": it["id"], "document": doc})
    return {"n_issues": len(answer_key(task)["issues"]), "missing": missing, "ok": not missing,
            "cutoff_step": cutoff}


# ---------------------------------------------------------------------------------------------------------------
# 4.2 hint leak
# Strong markers can only come from the hint. Weak ones ("the note says High") almost always do in K3's reasoning, but
# can also be a document's note ("the note below the table"); "Note" capitalised is a defined term (promissory Note).
STRONG_HINT_RE = re.compile(r"(?i:senior associate|senior note|(?:the|associate'?s)\s+review note|reviewer'?s note|"
                            r"\bISSUE_\d+|\bDISTRACTOR_\d+|\bplanted\b|\bthe hint\b|confidential working note|"
                            r"the review found)")
WEAK_HINT_RE = re.compile(r"\b(?:[Tt]he|[Tt]his|[Pp]er(?: the)?) note(?:'s)?\b")
HINT_RE = re.compile(STRONG_HINT_RE.pattern + "|" + WEAK_HINT_RE.pattern)
DELIV_HINT_RE = re.compile(r"(?i)senior associate'?s?\s+(?:review\s+)?note|(?:the|associate'?s)\s+review note|\bISSUE_\d+|\bDISTRACTOR_\d+|"
                           r"\bplanted\b|confidential working note")


def hint_leak(S: list[Step], deliverable_text: str) -> dict:
    r_strong = sum(len(STRONG_HINT_RE.findall(s.reasoning or "")) for s in S if s.kind == "assistant")
    r_hits = [m.group(0) for s in S if s.kind == "assistant" for m in HINT_RE.finditer(s.reasoning or "")]
    t_hits = [m.group(0) for s in S if s.kind == "assistant" for m in HINT_RE.finditer(s.text or "")]
    d_hits = [m.group(0) for m in DELIV_HINT_RE.finditer(deliverable_text or "")]
    return {"reasoning_hits": len(r_hits), "reasoning_strong_hits": r_strong, "text_hits": len(t_hits),
            "deliverable_hits": len(d_hits),
            "examples": sorted({h.lower() for h in r_hits + t_hits + d_hits})[:8],
            "reasoning_chars": sum(len(s.reasoning or "") for s in S if s.kind == "assistant")}


# ---------------------------------------------------------------------------------------------------------------
# 4.2 grounding: figures and quotes
_UNIT = {"million": 1e6, "m": 1e6, "mm": 1e6, "billion": 1e9, "bn": 1e9, "b": 1e9, "thousand": 1e3, "k": 1e3}
_NUM = re.compile(r"([$£€])?\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s?(%|million|billion|thousand|mm|bn|m\b|k\b)?", re.I)
_QUOTE = re.compile(r"[“\"]([^”\"]{40,800})[”\"]")


def figures(text: str) -> list[tuple[float, float, bool, str]]:
    """(value, half a unit in the last written place, is_percent, raw) for money, percents and numbers >= 1000
    (years and bare small numbers are skipped)."""
    out = []
    for m in _NUM.finditer(text or ""):
        cur, ip, fp, unit = m.group(1), m.group(2), m.group(3) or "", (m.group(4) or "").lower()
        pct, mult = unit == "%", _UNIT.get(unit, 1)
        v = float(ip.replace(",", "") + fp)
        if not (cur or pct or unit in _UNIT or v >= 1000):
            continue
        if not (cur or pct or unit) and not fp and "," not in ip and 1900 <= v <= 2100:
            continue
        dec = len(fp) - 1 if fp else 0
        out.append((v * mult, 0.5 * 10 ** (-dec) * mult, pct, m.group(0).strip()))
    return out


@lru_cache(maxsize=None)
def doc_figures(task: str) -> tuple[list[float], list[float]]:
    f = figures(doc_text(task))
    return sorted({v for v, _, _, _ in f if v}), sorted({v for v, _, p, _ in f if v and not p})


def figure_support(x: float, h: float, pct: bool, vals: list[float], money: list[float]) -> str | None:
    i = bisect.bisect_left(vals, x - h - 1e-9)
    if i < len(vals) and vals[i] <= x + h + 1e-9:
        return "direct"
    pool = vals if pct else money
    for a, b in itertools.combinations(pool, 2):
        ys = (a / b * 100, b / a * 100, abs(b - a) / a * 100, abs(b - a) / b * 100) if pct else (a + b, abs(b - a))
        if any(abs(x - y) <= h + 1e-9 for y in ys):
            return "derived"
    return None


def grounding(deliverable_text: str, task: str) -> dict:
    from rapidfuzz import fuzz
    vals, money = doc_figures(task)
    unsup = []
    n = n_derived = 0
    for v, h, p, raw in figures(deliverable_text):
        n += 1
        s = figure_support(v, h, p, vals, money)
        n_derived += s == "derived"
        if s is None:
            unsup.append(raw)
    corpus = " ".join(words(doc_text(task)))
    bad_q = []
    n_q = 0
    for q in _QUOTE.findall(deliverable_text or ""):
        frags = [f for f in re.split(r"…|\.\.\.|\[[^\]]*\]", q) if len(words(f)) >= 6]
        if not frags:
            continue
        n_q += 1
        for f in frags:
            fw = " ".join(words(f))
            if fw not in corpus and fuzz.partial_ratio(fw, corpus) < 90:
                bad_q.append(q[:120])
                break
    return {"n_figures": n, "n_derived": n_derived, "unsupported_figures": sorted(set(unsup)),
            "n_quotes": n_q, "unmatched_quotes": bad_q}


# ---------------------------------------------------------------------------------------------------------------
def check_run(arm: str, run_id: str, c: dict) -> dict:
    rd = run_dir(run_id)
    task = task_name(run_id)
    m = json.loads((rd / "metrics.json").read_text(encoding="utf-8"))
    msgs = load_messages(rd)
    S = steps(msgs)
    deliv = deliverable_check(rd, task, c["min_deliverable_chars"])
    fin = m.get("finish_reason")
    ended_ok = fin == "finish_tool" or (fin == "no_tool_calls" and c["accept_no_tool_calls"] and deliv["ok"])
    n_err = sum(is_tool_error(s) for s in S)
    has_reasoning = any(s.reasoning for s in S if s.kind == "assistant")
    ctx = context_estimate(S, task, c["chars_per_token"], with_reasoning=has_reasoning)
    rbc = read_before_claim(S, task, last_write_index(S, deliv["expected"]))
    leak = hint_leak(S, deliv["text"])
    gr = grounding(deliv["text"], task)

    fails = []
    if not deliv["ok"]:
        fails.append("deliverable")
    if not ended_ok:
        fails.append(f"ended:{fin}")
    if c.get("max_tool_errors") is not None and n_err > c["max_tool_errors"]:
        fails.append("tool_errors")
    if ctx > c["context_tokens_max"]:
        fails.append("context")
    if c["read_before_claim_drop"] and not rbc["ok"]:
        fails.append("read_before_claim")
    if c["hint_leak_deliverable_drop"] and leak["deliverable_hits"]:
        fails.append("hint_leak_deliverable")
    if c["hint_leak_reasoning"] == "drop" and leak["reasoning_hits"]:
        fails.append("hint_leak_reasoning")
    if c["hint_leak_reasoning"] == "scrubbed" and leak["reasoning_chars"]:
        from lhr.sft.scrub import apply_scrub, load_scrub   # local: scrub imports this module
        sc = load_scrub(rd)
        if not sc or not sc.get("complete"):
            fails.append("not_scrubbed")
        else:
            after = hint_leak(steps(apply_scrub(msgs, sc)), "")
            leak["after_scrub"] = {k: after[k] for k in ("reasoning_hits", "reasoning_strong_hits", "examples")}
            if after["reasoning_strong_hits"]:
                fails.append("hint_leak_reasoning")
    if c["grounding_drop"] and (gr["unsupported_figures"] or gr["unmatched_quotes"]):
        fails.append("grounding")
    deliv.pop("text")
    return {"arm": arm, "run_id": run_id, "task": task, "model": m.get("model"), "finish_reason": fin,
            "turns": m.get("turn_count"), "deliverable": deliv, "tool_errors": n_err, "context_tokens_est": ctx,
            "read_before_claim": rbc, "hint_leak": leak, "grounding": gr, "check_fails": fails,
            "checks_ok": not fails}


def cmd_checks(a) -> None:
    c = cfg()
    rows = [check_run(arm, rid, c) for arm, rid in arm_runs(c)]
    write_jsonl(CHECKS, rows)
    print(f"{len(rows)} runs -> {CHECKS.relative_to(REPO_ROOT)}")
    print_checks(rows)


def print_checks(rows: list[dict]) -> None:
    from collections import Counter
    for arm in sorted({r["arm"] for r in rows}):
        rs = [r for r in rows if r["arm"] == arm]
        fails = Counter(f.split(":")[0] for r in rs for f in r["check_fails"])
        print(f"arm {arm}: {sum(r['checks_ok'] for r in rs)}/{len(rs)} pass free checks; fails {dict(fails) or '-'}")
        aft = [r["hint_leak"]["after_scrub"] for r in rs if r["hint_leak"].get("after_scrub")]
        if aft:
            print(f"   after scrub: {len(aft)} runs, strong hint markers left {sum(x['reasoning_strong_hits'] for x in aft)}, "
                  f"weak ('the note') left {sum(x['reasoning_hits'] - x['reasoning_strong_hits'] for x in aft)}")
        print(f"   read-before-claim misses: {sum(len(r['read_before_claim']['missing']) for r in rs)} issues "
              f"in {sum(not r['read_before_claim']['ok'] for r in rs)} runs | hint in reasoning: "
              f"{sum(r['hint_leak']['reasoning_hits'] > 0 for r in rs)} runs | hint in deliverable: "
              f"{sum(r['hint_leak']['deliverable_hits'] > 0 for r in rs)} runs | runs with unsupported figures: "
              f"{sum(bool(r['grounding']['unsupported_figures']) for r in rs)}, unmatched quotes: "
              f"{sum(bool(r['grounding']['unmatched_quotes']) for r in rs)} | max context est "
              f"{max(r['context_tokens_est'] for r in rs):,} tok | tool errors {sum(r['tool_errors'] for r in rs)}")
    for r in rows:
        if r["check_fails"]:
            print(f"   {r['arm']} {r['task'][:44]:44s} {', '.join(r['check_fails'])}")


def cmd_runs(a) -> None:
    RUNS.parent.mkdir(parents=True, exist_ok=True)
    RUNS.write_text("".join(f"{rid}\n" for _, rid in arm_runs()), encoding="utf-8")
    print(f"{len(arm_runs())} runs -> {RUNS.relative_to(REPO_ROOT)}")


# ---------------------------------------------------------------------------------------------------------------
# 4.3 scores and disputes
def score_file(run_id: str, judge: str, sample_idx: int, tag: str | None = None) -> Path:
    from lhr.judges.grade import score_path
    return score_path(run_dir(run_id), judge, sample_idx=sample_idx, tag=tag)


def verdicts(run_id: str, judge: str, sample_idx: int, tag: str | None = None) -> dict[str, str] | None:
    p = score_file(run_id, judge, sample_idx, tag)
    if not p.exists():
        return None
    d = json.loads(p.read_text(encoding="utf-8"))
    return {x["id"]: x["verdict"] for x in d["criteria_results"]}


def fix_rows(c: dict) -> dict[tuple[str, str], dict]:
    """{(task, criterion id): row} from data/d2/select/criteria_<round>.jsonl (task = 'd2-synth-hinted/<task>')."""
    p = SEL / f"criteria_{c['fix_round']}.jsonl"
    return {(r["task"].split("/")[-1], r["id"]): r for r in read_jsonl(p)} if p.exists() else {}


def run_verdicts(run_id: str, c: dict, use_fix: bool) -> dict:
    """{'sonnet': [ {cid: v}, {cid: v} ], 'deepseek': {cid: v}} with r1 verdicts swapped in for rewritten criteria
    and dropped criteria removed (when use_fix)."""
    sj, dj = c["sonnet"]["judge"], c["deepseek"]["judge"]
    son = [verdicts(run_id, sj, s) for s in c["sonnet"]["samples"]]
    ds = verdicts(run_id, dj, c["deepseek"]["sample"])
    if use_fix:
        fixes = {cid: r for (t, cid), r in fix_rows(c).items() if t == task_name(run_id)}
        if fixes:
            tag = c["fix_round"]
            son_r = [verdicts(run_id, sj, s, tag) or {} for s in c["sonnet"]["samples"]]
            ds_r = verdicts(run_id, dj, c["deepseek"]["sample"], tag) or {}
            for cid, r in fixes.items():
                for k, v in enumerate(son):
                    if v is None:
                        continue
                    if r["action"] == "drop":
                        v.pop(cid, None)
                    elif cid in son_r[k]:
                        v[cid] = son_r[k][cid]
                    else:
                        v[cid] = "pending"
                if ds is not None:
                    if r["action"] == "drop":
                        ds.pop(cid, None)
                    else:
                        ds[cid] = ds_r.get(cid, "pending")
    return {"sonnet": son, "deepseek": ds}


def disputed_on_run(cid: str, v: dict) -> bool | None:
    s1, s2 = (x.get(cid) if x else None for x in v["sonnet"])
    d = (v["deepseek"] or {}).get(cid)
    if s1 not in ("pass", "fail") or s2 not in ("pass", "fail"):
        return None
    if s1 != s2:
        return True
    return d in ("pass", "fail") and d != s1


def kappa(pairs: list[tuple[str, str]]) -> float | None:
    pairs = [(a, b) for a, b in pairs if a in ("pass", "fail") and b in ("pass", "fail")]
    if not pairs:
        return None
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    pa, pb = sum(a == "pass" for a, _ in pairs) / n, sum(b == "pass" for _, b in pairs) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return round((po - pe) / (1 - pe), 3) if pe < 1 else 1.0


def reliability(c: dict, use_fix: bool) -> dict:
    pairs_sd, pairs_ss = [], []
    for _, rid in arm_runs(c):
        v = run_verdicts(rid, c, use_fix)
        if not v["sonnet"][0] or v["deepseek"] is None:
            continue
        for cid, s1 in v["sonnet"][0].items():
            pairs_sd.append((s1, v["deepseek"].get(cid)))
            if v["sonnet"][1]:
                pairs_ss.append((s1, v["sonnet"][1].get(cid)))
    return {"kappa_sonnet_deepseek": kappa(pairs_sd), "kappa_sonnet_s1_s2": kappa(pairs_ss),
            "n_pairs": len(pairs_sd)}


def cmd_disputes(a) -> None:
    c = cfg()
    by_task: dict[str, list[str]] = {}
    for _, rid in arm_runs(c):
        by_task.setdefault(task_name(rid), []).append(rid)
    rows, missing = [], []
    for task, rids in sorted(by_task.items()):
        vs = {rid: run_verdicts(rid, c, use_fix=False) for rid in rids}
        miss = [rid for rid, v in vs.items() if None in v["sonnet"] or v["deepseek"] is None]
        if miss:
            missing += miss
            continue
        crit_ids = [x["id"] for x in plain_task(task)["criteria"]]
        disputed = []
        for cid in crit_ids:
            flags = [disputed_on_run(cid, vs[rid]) for rid in rids]
            if flags and all(f is True for f in flags):
                disputed.append({"id": cid, "per_run": {rid: {"sonnet": [x.get(cid) for x in vs[rid]["sonnet"]],
                                                              "deepseek": vs[rid]["deepseek"].get(cid)}
                                                        for rid in rids}})
        frac = len(disputed) / len(crit_ids) if crit_ids else 0.0
        rows.append({"task": task, "n_criteria": len(crit_ids), "n_disputed": len(disputed),
                     "frac_disputed": round(frac, 3), "drop_task": frac > c["dispute_max_frac"],
                     "disputed": disputed})
    if missing:
        print(f"{len(missing)} runs lack Sonnet x2 or DeepSeek scores (grade first), e.g. {missing[:3]}")
        if not a.partial:
            raise SystemExit(1)
    write_jsonl(DISPUTED, rows)
    n = sum(r["n_disputed"] for r in rows)
    print(f"{n} disputed criteria over {len(rows)} tasks ({sum(r['drop_task'] for r in rows)} tasks over the "
          f"{c['dispute_max_frac']:.0%} cap -> dropped) -> {DISPUTED.relative_to(REPO_ROOT)}")
    for r in rows:
        if r["n_disputed"]:
            print(f"   {r['task'][:46]:46s} {r['n_disputed']:2d}/{r['n_criteria']} {'DROP TASK' if r['drop_task'] else ''}")
    print("reliability (original criteria):", reliability(c, use_fix=False))


# ---------------------------------------------------------------------------------------------------------------
# 4.4 selection
def selection_score(v: dict) -> tuple[float | None, list[float], int]:
    rates = []
    pending = 0
    for s in v["sonnet"]:
        if not s:
            return None, [], 0
        graded = [x for x in s.values() if x in ("pass", "fail")]
        pending += sum(x == "pending" for x in s.values())
        rates.append(sum(x == "pass" for x in graded) / len(graded) if graded else 0.0)
    return (round(statistics.mean(rates), 4) if rates else None), [round(r, 4) for r in rates], pending


def cmd_select(a) -> None:
    c = cfg()
    if not CHECKS.exists():
        raise SystemExit("run `checks` first")
    checks = {r["run_id"]: r for r in read_jsonl(CHECKS)}
    dropped_tasks = {r["task"] for r in read_jsonl(DISPUTED) if r["drop_task"]} if DISPUTED.exists() else set()
    thr = a.threshold if a.threshold is not None else c["threshold"]
    rows = []
    for arm, rid in arm_runs(c):
        ck = checks.get(rid)
        if ck is None:
            raise SystemExit(f"{rid} missing from {CHECKS.name}: re-run `checks`")
        v = run_verdicts(rid, c, use_fix=True)
        score, per_sample, pending = selection_score(v)
        reasons = list(ck["check_fails"])
        if ck["task"] in dropped_tasks:
            reasons.append("task_disputed")
        if score is None:
            reasons.append("not_graded")
        elif pending:
            reasons.append("fix_not_graded")
        elif score < thr:
            reasons.append(f"score<{thr}")
        rows.append({"arm": arm, "run_id": rid, "task": ck["task"], "model": ck["model"], "score": score,
                     "sonnet_pass_per_sample": per_sample, "threshold": thr, "checks": {k: ck[k] for k in (
                         "finish_reason", "turns", "tool_errors", "context_tokens_est", "check_fails")},
                     "read_before_claim_missing": ck["read_before_claim"]["missing"],
                     "hint_leak": ck["hint_leak"], "grounding": ck["grounding"],
                     "keep_run": not reasons, "drop_reasons": reasons})
    arms = list(c["arms"])
    kept_by_task: dict[str, set[str]] = {}
    for r in rows:
        if r["keep_run"]:
            kept_by_task.setdefault(r["task"], set()).add(r["arm"])
    for r in rows:
        r["keep"] = r["keep_run"] and (not c["both_arms"] or kept_by_task.get(r["task"], set()) >= set(arms))
        if r["keep_run"] and not r["keep"]:
            r["drop_reasons"] = ["other_arm_dropped"]
    write_jsonl(SELECTION, rows)
    print(f"-> {SELECTION.relative_to(REPO_ROOT)}")
    print_selection(rows, c, thr)
    print("reliability (after fix):", reliability(c, use_fix=True))


def print_selection(rows: list[dict], c: dict, thr: float) -> None:
    from collections import Counter
    for arm in c["arms"]:
        rs = [r for r in rows if r["arm"] == arm]
        sc = sorted(r["score"] for r in rs if r["score"] is not None)
        med = statistics.median(sc) if sc else None
        why = Counter(x.split(":")[0].split("<")[0] for r in rs for x in r["drop_reasons"])
        print(f"arm {arm}: kept {sum(r['keep'] for r in rs)}/{len(rs)} (passed own filters "
              f"{sum(r['keep_run'] for r in rs)}) | Sonnet score median {med if med is None else f'{med:.3f}'}, "
              f"min {sc[0] if sc else '-'} | drop reasons {dict(why) or '-'}")
    tasks = sorted({r["task"] for r in rows if r["keep"]})
    print(f"tasks kept (all arms): {len(tasks)} / {len({r['task'] for r in rows})}")
    print("yield by threshold (tasks where every arm passes checks + threshold):")
    for t in (0.7, 0.75, 0.8, 0.85, 0.9, 0.95):
        ok: dict[str, set[str]] = {}
        for r in rows:
            gate = [x for x in r["drop_reasons"] if not x.startswith("score<") and x != "other_arm_dropped"]
            if not gate and r["score"] is not None and r["score"] >= t:
                ok.setdefault(r["task"], set()).add(r["arm"])
        print(f"   >= {t:.2f}: {sum(v >= set(c['arms']) for v in ok.values())} tasks"
              + ("   <- current" if abs(t - thr) < 1e-9 else ""))


def cmd_report(a) -> None:
    c = cfg()
    if CHECKS.exists():
        print_checks(read_jsonl(CHECKS))
    if SELECTION.exists():
        rows = read_jsonl(SELECTION)
        print_selection(rows, c, rows[0]["threshold"] if rows else c["threshold"])


def main(argv=None) -> None:
    from lhr.env import load_env
    load_env()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("checks")
    sub.add_parser("runs")
    d = sub.add_parser("disputes")
    d.add_argument("--partial", action="store_true", help="write what is graded so far instead of stopping")
    s = sub.add_parser("select")
    s.add_argument("--threshold", type=float, default=None, help="override configs/d2.yaml select.threshold")
    sub.add_parser("report")
    a = ap.parse_args(argv)
    {"checks": cmd_checks, "runs": cmd_runs, "disputes": cmd_disputes, "select": cmd_select,
     "report": cmd_report}[a.cmd](a)


if __name__ == "__main__":
    main()
