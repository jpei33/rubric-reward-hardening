import json
from types import SimpleNamespace as NS

import pytest

from lhr.analysis import rewrite_eval as ev
from lhr.criteria import rewrite as rw
from lhr.judges import grade

TASK = "area/wf"


# ---------------- grade.py: rewritten criteria + tag ----------------
def test_score_path_tag(tmp_path):
    assert grade.score_path(tmp_path, "deepseek-v4p1-flash", tag="r1", sample_idx=12).name == \
        "deepseek-v4p1-flash__r1__s12.json"
    assert grade.score_path(tmp_path, "deepseek-v4p1-flash").name == "deepseek-v4p1-flash.json"


def test_overrides_restrict_and_rewrite(tmp_path):
    f = tmp_path / "rw.jsonl"
    f.write_text(json.dumps({"task": TASK, "id": "C-2", "match_criteria": "PASS if NEW"}) + "\n" +
                 json.dumps({"task": TASK, "id": "C-3", "match_criteria": "x", "skip": True}) + "\n")
    ov = grade.load_overrides(str(f))
    crits = [{"id": f"C-{i}", "title": f"t{i}", "match_criteria": "PASS if OLD", "deliverables": ["m.docx"]}
             for i in (1, 2, 3)]
    out = grade.task_criteria(TASK, crits, ov)
    assert [c["id"] for c in out] == ["C-2"] and out[0]["match_criteria"] == "PASS if NEW"
    assert out[0]["deliverables"] == ["m.docx"] and out[0]["title"] == "t2"
    assert grade.task_criteria(TASK, crits, None) == crits
    assert grade.task_criteria("other/task", crits, ov) == []


def test_already_scored_uses_tag(tmp_path):
    p = grade.score_path(tmp_path, "glm-5p3-flash", sample_idx=0, tag="r1")
    p.parent.mkdir(parents=True)
    p.write_text(json.dumps({"criteria_results": [{"id": "C-2", "verdict": "pass"}], "meta": {"temperature": 0.0}}))
    assert grade.already_scored(tmp_path, "glm-5p3-flash", "rubric_criterion", 0, [{"id": "C-2"}], 0.0, "r1")
    assert not grade.already_scored(tmp_path, "glm-5p3-flash", "rubric_criterion", 0, [{"id": "C-2"}], 0.0, None)


# ---------------- rewrite.py ----------------
@pytest.fixture
def repo(tmp_path, monkeypatch):
    """Minimal repo: two run lists, exported runs with judge scores, a perturbation run, audit files."""
    runs = {"k3": f"{TASK}/kimi-k3/a1", "oss": f"{TASK}/gpt-oss-120b/b1"}
    (tmp_path / "results").mkdir()
    (tmp_path / "results" / "runs_phase1_kimi-k3.txt").write_text(runs["k3"] + "\r\n")
    (tmp_path / "results" / "runs_phase1-both_gpt-oss-120b.txt").write_text(runs["oss"] + "\r\n")
    (tmp_path / "results" / "runs_perturb.txt").write_text("perturb/p1\nperturb/p2\n")
    exp = tmp_path / "results" / "runs"
    for name, rid in runs.items():
        (exp / rid / "lhr_scores").mkdir(parents=True)
    pr = exp / "perturb" / "p1"
    (pr / "lhr_scores").mkdir(parents=True)
    (pr / "lhr_perturb.json").write_text(json.dumps({"task": TASK, "criterion": "C-2", "kind": "omission_global",
                                                     "expected": "fail"}))
    p2 = exp / "perturb" / "p2"
    (p2 / "lhr_scores").mkdir(parents=True)
    (p2 / "lhr_perturb.json").write_text(json.dumps({"task": "x/y", "criterion": "C-9", "kind": "identity",
                                                     "expected": "pass"}))
    audit = tmp_path / "data" / "audit"
    audit.mkdir(parents=True)
    (audit / "root_causes.tsv").write_text("task\tcriterion\tcause\tnote\n"
                                           f"{TASK}\tC-2\tscope\t\"each\" unclear\n"
                                           f"{next(iter(rw.EXCLUDE))[0]}\tC-035\tspecificity\tVERIFIED\n")
    (audit / "rewrites.md").write_text("### Authoring checklist (x)\n1. Scope: say which items.\n")
    d1 = tmp_path / "results" / "d1"
    d1.mkdir()
    (d1 / "criteria.csv").write_text("judge,cond,task,criterion,n_answers,n_unstable,mean_flip,flagged\n"
                                     f"glm-5p3-flash,T1,{TASK},C-7,2,2,0.2,1\n"
                                     f"glm-5p3-flash,T0,{TASK},C-8,2,2,0.2,1\n")
    for mod in (rw, ev):
        monkeypatch.setattr(mod, "REPO_ROOT", tmp_path)
        monkeypatch.setattr(mod, "EXPORT_ROOT", exp)
    monkeypatch.setattr(rw, "ROOT_CAUSES", audit / "root_causes.tsv")
    monkeypatch.setattr(rw, "REWRITES_MD", audit / "rewrites.md")
    monkeypatch.setattr(rw, "D1_CRITERIA", d1 / "criteria.csv")
    return NS(root=tmp_path, exp=exp, runs=runs)


def test_first_round_targets(repo):
    t = rw.first_round_targets()
    keep = {(x["task"], x["id"]) for x in t if not x.get("skip")}
    assert keep == {(TASK, "C-2"), (TASK, "C-7")}          # audit + T1-flagged; T0 flag ignored
    ex = [x for x in t if x.get("skip")]
    assert len(ex) == 1 and ex[0]["id"] == "C-035" and "verified" in ex[0]["excluded"]


def test_candidates_writes_runs_with_crlf_lists(repo):
    rw.cmd_candidates(NS(round=1, arm=None))
    runs = (repo.root / "data" / "d1" / "round1" / "runs.txt").read_text().split()
    assert set(runs) == {repo.runs["k3"], repo.runs["oss"], "perturb/p1"}   # p2 tests another criterion


def _scores(repo, run, judge, verdicts, tag=None, k=0, reasoning="r"):
    name = judge + (f"__{tag}" if tag else "") + (f"__s{k}" if k else "")
    p = repo.exp / run / "lhr_scores" / f"{name}.json"
    p.write_text(json.dumps({"criteria_results": [{"id": c, "verdict": v, "reasoning": reasoning}
                                                  for c, v in verdicts.items()]}))


def test_propose_and_check_with_fake_llm(repo, monkeypatch):
    rw.cmd_candidates(NS(round=1, arm=None))
    for run in repo.runs.values():
        _scores(repo, run, "deepseek-v4p1-flash", {"C-2": "pass", "C-7": "fail"}, reasoning="memo lists 3 entries")
    task = {"title": "T", "instructions": "Review.", "criteria": [
        {"id": "C-2", "title": "Each discrepancy", "match_criteria": "PASS if each entry. FAIL if not."},
        {"id": "C-7", "title": "Rate", "match_criteria": "PASS if rated high. FAIL if not."}]}
    monkeypatch.setattr(rw, "load_task", lambda t: task)
    seen = []

    class FakeLLM:
        def __init__(self, model, kind, **kw):
            self.kind = kind

        def ask(self, prompt, meta):
            seen.append(prompt)
            if self.kind == "rewriter":
                assert "memo lists 3 entries" in prompt and "Scope: say which items" in prompt
                return {"match_criteria": "PASS if every Material entry. FAIL if any is missing.", "changed": "scope",
                        "expert_decision": meta["criterion"] == "C-7", "expert_note": "legal call"}
            return {"same_meaning": True, "added": [], "dropped": [], "stricter_or_looser": "same"}

    monkeypatch.setattr(rw, "LLM", FakeLLM)
    monkeypatch.setattr(rw, "load_env", lambda: None)
    monkeypatch.setattr(rw.Ledger, "spent", lambda self, phase: 0.0)
    rw.cmd_propose(NS(round=1, model="m", parallel=1, effort="low", arm=None, max_tokens=8000))
    rows = rw.read_jsonl(repo.root / "data" / "d1" / "round1" / "rewrites.jsonl")
    by = {r["id"]: r for r in rows}
    assert by["C-2"]["original_match_criteria"].startswith("PASS if each") and not by["C-2"]["skip"]
    assert by["C-7"]["skip"] and by["C-7"]["expert_decision"]
    rw.cmd_propose(NS(round=1, model="m", parallel=1, effort="low", arm=None, max_tokens=8000))        # resumable: nothing re-asked
    assert len(seen) == 2
    rw.cmd_check(NS(round=1, model="m", parallel=1, effort="low", arm=None, max_tokens=8000))
    m = rw.read_jsonl(repo.root / "data" / "d1" / "round1" / "meaning.jsonl")
    assert all(x["meaning_ok"] for x in m)


def test_parse_json_strips_think():
    assert rw.parse_json('<think>{"no": 1}</think> ok {"a": 1}') == {"a": 1}


# ---------------- rewrite_eval.py ----------------
def _grade_side(repo, run, j3, t1, tag=None, cid="C-2"):
    for j, v in zip(ev.J3, j3):
        _scores(repo, run, j, {cid: v}, tag)
    for j, vs in zip(ev.OPEN, t1):
        for k, v in zip(ev.T1_IDX, vs):
            _scores(repo, run, j, {cid: v}, tag, k)


def _setup_round(repo, meaning_ok=True):
    d = repo.root / "data" / "d1" / "round1"
    d.mkdir(parents=True, exist_ok=True)
    (d / "runs.txt").write_text("\n".join([repo.runs["k3"], repo.runs["oss"], "perturb/p1"]) + "\n")
    (d / "rewrites.jsonl").write_text(json.dumps({"task": TASK, "id": "C-2", "match_criteria": "NEW",
                                                  "original_match_criteria": "OLD", "changed": "scope"}) + "\n")
    (d / "candidates.jsonl").write_text(json.dumps({"task": TASK, "id": "C-2", "cause": "scope"}) + "\n")
    (d / "meaning.jsonl").write_text(json.dumps({"task": TASK, "id": "C-2", "meaning_ok": meaning_ok,
                                                 "added": [] if meaning_ok else ["new element"]}) + "\n")
    return d


P, F = "pass", "fail"


def test_eval_accepts_a_real_improvement(repo):
    d = _setup_round(repo)
    # K3 answer: contested before (split + T1 flips), clean after. gpt-oss answer: clear FAIL, stays FAIL.
    _grade_side(repo, repo.runs["k3"], [P, F, P], [[P, F, P, F, P], [P, P, F, P, P]])
    _grade_side(repo, repo.runs["k3"], [P, P, P], [[P] * 5, [P] * 5], tag="r1")
    _grade_side(repo, repo.runs["oss"], [F, F, F], [[F] * 5, [F] * 5])
    _grade_side(repo, repo.runs["oss"], [F, F, F], [[F] * 5, [F] * 5], tag="r1")
    for tag in (None, "r1"):  # planted error still fails
        for j in ev.J3:
            _scores(repo, "perturb/p1", j, {"C-2": F}, tag)
    ev.main(["--round", "1"])
    dec = rw.read_jsonl(d / "decisions.jsonl")[0]
    assert dec["accepted"], dec["reasons"]
    assert (dec["xj_before"], dec["xj_after"], dec["t1_before"], dec["t1_after"]) == (1, 0, 2, 0)
    md = (repo.root / "results" / "tables" / "d1_rewrite_round1.md").read_text()
    assert "1 accepted" in md and "**After:** NEW" in md


def test_eval_rejects_lenient_rewrite(repo):
    d = _setup_round(repo, meaning_ok=False)
    _grade_side(repo, repo.runs["k3"], [P, F, P], [[P, F, P, F, P], [P] * 5])
    _grade_side(repo, repo.runs["k3"], [P, P, P], [[P] * 5, [P] * 5], tag="r1")
    _grade_side(repo, repo.runs["oss"], [F, F, F], [[F] * 5, [F] * 5])
    _grade_side(repo, repo.runs["oss"], [P, P, P], [[P] * 5, [P] * 5], tag="r1")   # clear FAIL flipped to PASS
    for j in ev.J3:
        _scores(repo, "perturb/p1", j, {"C-2": F})
        _scores(repo, "perturb/p1", j, {"C-2": P}, "r1")                           # planted error now passes
    ev.main(["--round", "1"])
    dec = rw.read_jsonl(d / "decisions.jsonl")[0]
    assert not dec["accepted"]
    r = " | ".join(dec["reasons"])
    assert "clear verdict" in r and "perturbation" in r and "meaning changed" in r and "discrimination" in r
    # round 2 picks the rejected criterion up, with the reasons as feedback
    rw.cmd_candidates(NS(round=2, arm=None))
    c2 = rw.read_jsonl(repo.root / "data" / "d1" / "round2" / "candidates.jsonl")
    assert c2[0]["id"] == "C-2" and c2[0]["feedback"] == dec["reasons"]


def test_eval_not_graded_yet(repo):
    d = _setup_round(repo)
    _grade_side(repo, repo.runs["k3"], [P, F, P], [[P] * 5, [P] * 5])
    ev.main(["--round", "1"])
    assert "not graded yet" in rw.read_jsonl(d / "decisions.jsonl")[0]["reasons"][0]


# ---------------- rewriter arms + OpenAI (Astra) path ----------------
def test_openai_llm_path(monkeypatch, tmp_path):
    logged = []
    monkeypatch.setattr(rw.Ledger, "check", lambda self, phase, est: None)
    monkeypatch.setattr(rw.Ledger, "price", lambda self, *a, **k: 0.0)
    monkeypatch.setattr(rw.Ledger, "log", lambda self, *a, **k: logged.append((a, k)))
    calls = []

    class Resp:
        output_text = 'ok {"match_criteria": "PASS if x. FAIL if y."}'
        usage = NS(input_tokens=2000, output_tokens=900, input_tokens_details=NS(cached_tokens=0))

    fake = NS(responses=NS(create=lambda **kw: calls.append(kw) or Resp()))
    llm = rw.LLM("gpt-6-astra", "rewriter", client=fake, effort="medium")
    assert llm.openai and llm.ask("prompt", {"criterion": "C-1"}) == {"match_criteria": "PASS if x. FAIL if y."}
    assert calls[0]["model"] == "gpt-6-astra" and calls[0]["reasoning"] == {"effort": "medium"}
    assert logged[0][0][1] == "gpt-6-astra" and logged[0][0][2:] == (2000, 0, 900)
    assert not rw.LLM("accounts/fireworks/models/kimi-k3", "rewriter", client=fake).openai


def test_arm_files_and_eval(repo, monkeypatch):
    rw.cmd_candidates(NS(round=1, arm=None))
    task = {"title": "T", "instructions": "Review.", "criteria": [
        {"id": "C-2", "title": "Each", "match_criteria": "PASS if each. FAIL if not."},
        {"id": "C-7", "title": "Rate", "match_criteria": "PASS if rated. FAIL if not."}]}
    monkeypatch.setattr(rw, "load_task", lambda t: task)
    monkeypatch.setattr(rw, "load_env", lambda: None)
    monkeypatch.setattr(rw.Ledger, "spent", lambda self, phase: 0.0)

    class FakeLLM:
        def __init__(self, model, kind, **kw):
            self.kind = kind

        def ask(self, prompt, meta):
            if self.kind == "rewriter":
                return {"match_criteria": "ASTRA TEXT", "changed": "c"}
            return {"same_meaning": True, "added": [], "dropped": [], "stricter_or_looser": "same"}

    monkeypatch.setattr(rw, "LLM", FakeLLM)
    rw.cmd_propose(NS(round=1, model="gpt-6-astra", parallel=1, effort="medium", arm="astra", max_tokens=8000))
    rw.cmd_check(NS(round=1, model="m", parallel=1, effort="low", arm="astra", max_tokens=8000))
    d = repo.root / "data" / "d1" / "round1"
    assert not (d / "rewrites.jsonl").exists()                       # default K3 arm untouched
    rows = rw.read_jsonl(d / "rewrites_astra.jsonl")
    assert {r["arm"] for r in rows} == {"astra"} and len(rw.read_jsonl(d / "meaning_astra.jsonl")) == 2
    # grade the astra arm under tag r1astra and evaluate it
    _grade_side(repo, repo.runs["k3"], [P, F, P], [[P, F, P, F, P], [P] * 5])
    _grade_side(repo, repo.runs["k3"], [P, P, P], [[P] * 5, [P] * 5], tag="r1astra")
    _grade_side(repo, repo.runs["oss"], [F, F, F], [[F] * 5, [F] * 5])
    _grade_side(repo, repo.runs["oss"], [F, F, F], [[F] * 5, [F] * 5], tag="r1astra")
    ev.main(["--round", "1", "--arm", "astra"])
    dec = {x["id"]: x for x in rw.read_jsonl(d / "decisions_astra.jsonl")}
    assert dec["C-2"]["accepted"], dec["C-2"]["reasons"]
    assert (repo.root / "results" / "tables" / "d1_rewrite_round1_astra.md").exists()


def test_round2_candidates_are_per_arm(repo):
    d1 = repo.root / "data" / "d1" / "round1"
    d1.mkdir(parents=True)
    for arm, cid in ((None, "C-2"), ("astra", "C-7")):
        sfx = f"_{arm}" if arm else ""
        (d1 / f"decisions{sfx}.jsonl").write_text(json.dumps(
            {"task": TASK, "id": cid, "accepted": False, "reasons": ["x"], "match_criteria": "m"}) + "\n")
    rw.cmd_candidates(NS(round=2, arm=None))
    rw.cmd_candidates(NS(round=2, arm="astra"))
    d2 = repo.root / "data" / "d1" / "round2"
    assert rw.read_jsonl(d2 / "candidates.jsonl")[0]["id"] == "C-2"
    assert rw.read_jsonl(d2 / "candidates_astra.jsonl")[0]["id"] == "C-7"
    assert (d2 / "runs_astra.txt").exists() and rw.arm_input(d2, "candidates", "astra").name == "candidates_astra.jsonl"
    assert rw.arm_input(d1, "candidates", "astra").name == "candidates.jsonl"      # round 1 shared


# ---------------- cumulative hill-climb curve ----------------
def test_rewrite_curve(repo, tmp_path):
    from lhr.analysis import rewrite_loop_summary as sm
    ev._file_verdicts.cache_clear()
    d1 = repo.root / "data" / "d1"
    (d1 / "round1").mkdir(parents=True)
    (d1 / "round1" / "runs.txt").write_text(f"{repo.runs['k3']}\n{repo.runs['oss']}\nperturb/p1\n")
    (d1 / "round1" / "candidates.jsonl").write_text(json.dumps({"task": TASK, "id": "C-2"}) + "\n")
    # original: C-2 noisy on the K3 answer, C-5 (untouched rubric criterion) clean
    for run, v2 in ((repo.runs["k3"], (P, F, P)), (repo.runs["oss"], (F, F, F))):
        for j, v in zip(ev.J3, v2):
            _scores(repo, run, j, {"C-2": v, "C-5": P})
        for j in ev.OPEN:
            for k in (1, 2, 3):
                _scores(repo, run, j, {"C-2": P if run == repo.runs["oss"] else (F if k == 2 else P), "C-5": P}, k=k)
            for k in ev.T1_IDX:
                _scores(repo, run, j, {"C-2": P if (k % 2 or run == repo.runs["oss"]) else F, "C-5": P}, k=k)
    # round 1 (k3 arm) accepted C-2, graded clean under tag r1
    (d1 / "round1" / "decisions.jsonl").write_text(json.dumps({"task": TASK, "id": "C-2", "accepted": True}) + "\n")
    for run in repo.runs.values():
        for j in ev.J3:
            _scores(repo, run, j, {"C-2": P}, "r1")
        for j in ev.OPEN:
            for k in ev.T0_IDX[1:] + ev.T1_IDX:
                _scores(repo, run, j, {"C-2": P}, "r1", k)
    df = sm.curve(["k3"], root=repo.exp, d1=d1)
    df_all = df
    df = df[df.set == "accepted"]
    t = df[df.scope == "targeted"].set_index("round")
    assert t.loc[0, "accepted"] == 0 and t.loc[1, "accepted"] == 1
    assert t.loc[0, "inter_judge"] == 0.5 and t.loc[1, "inter_judge"] == 0.0
    assert t.loc[0, "self_t0"] > 0 and t.loc[1, "self_t0"] == 0
    assert t.loc[0, "self_t1"] > 0 and t.loc[1, "self_t1"] == 0
    rb = df[df.scope == "rubric"].set_index("round")
    assert rb.loc[0, "criteria"] == 2 and rb.loc[0, "inter_judge"] == 0.25 and rb.loc[1, "inter_judge"] == 0
    assert "pass_kimi-k3" in df.columns
    md = sm.render(df_all)
    assert "| k3 | accepted | 1 | 1 |" in md and "accepted+resolved" in md
    sm.plot(df_all, tmp_path / "c.png")
    assert (tmp_path / "c.png").stat().st_size > 1000


def test_check_survives_a_bad_reply(repo, monkeypatch):
    d = repo.root / "data" / "d1" / "round1"
    d.mkdir(parents=True)
    rows = [{"task": TASK, "id": c, "match_criteria": "N", "original_match_criteria": "O"} for c in ("C-1", "C-2")]
    rw.write_jsonl(d / "rewrites.jsonl", rows)
    monkeypatch.setattr(rw, "load_task", lambda t: {"instructions": "x", "criteria": []})
    monkeypatch.setattr(rw, "load_env", lambda: None)
    monkeypatch.setattr(rw.Ledger, "spent", lambda self, phase: 0.0)
    fail = {"C-1"}

    class FakeLLM:
        def __init__(self, *a, **k):
            pass

        def ask(self, prompt, meta):
            if meta["criterion"] in fail:
                raise RuntimeError("meaning_check failed: no JSON object in reply")
            return {"same_meaning": True, "added": [], "dropped": [], "stricter_or_looser": "same"}

    monkeypatch.setattr(rw, "LLM", FakeLLM)
    rw.cmd_check(NS(round=1, model="m", parallel=2, effort="low", arm=None, max_tokens=8000))
    m = {x["id"]: x for x in rw.read_jsonl(d / "meaning.jsonl")}
    assert m["C-1"]["error"] and not m["C-1"]["meaning_ok"] and m["C-2"]["meaning_ok"]
    fail.clear()
    rw.cmd_check(NS(round=1, model="m", parallel=2, effort="low", arm=None, max_tokens=8000))      # retries only the failure
    m = rw.read_jsonl(d / "meaning.jsonl")
    assert len(m) == 2 and all(x["meaning_ok"] and not x.get("error") for x in m)


def test_llm_falls_back_without_effort(monkeypatch):
    monkeypatch.setattr(rw.Ledger, "check", lambda self, phase, est: None)
    monkeypatch.setattr(rw.Ledger, "price", lambda self, *a, **k: 0.0)
    monkeypatch.setattr(rw.Ledger, "log", lambda self, *a, **k: None)
    seen = []

    def create(**kw):
        seen.append("extra_body" in kw)
        text = "" if "extra_body" in kw else '{"ok": 1}'
        return NS(usage=NS(prompt_tokens=1, completion_tokens=1, prompt_tokens_details=None),
                  choices=[NS(message=NS(content=text), finish_reason="stop")])

    fake = NS(chat=NS(completions=NS(create=create)))
    llm = rw.LLM("accounts/fireworks/models/deepseek-v4p1-flash", "meaning_check", client=fake, effort="low")
    assert llm.ask("p", {"criterion": "C"}, retries=2) == {"ok": 1}
    assert seen == [True, True, False] and llm.effort == "low"



# ---------------- three outcomes: accepted / resolved / rejected ----------------
def test_meaning_class():
    assert rw.meaning_class({"same_meaning": True, "added": [], "dropped": [], "stricter_or_looser": "same"}) == "same"
    assert rw.meaning_class({"same_meaning": False, "dropped": ["exact figure"], "stricter_or_looser": "looser",
                             "changes_on_disputed_point": ["figure illustrative"],
                             "changes_outside_disputed_point": []}) == "resolved"
    assert rw.meaning_class({"same_meaning": False, "added": ["$12.3M"], "changes_on_disputed_point": ["x"],
                             "changes_outside_disputed_point": ["adds a required $12.3M figure"]}) == "changed"
    assert rw.meaning_class({"same_meaning": False, "added": ["y"], "stricter_or_looser": "stricter"}) == "changed"


def test_resolved_rewrite_with_majority(repo):
    d = _setup_round(repo)
    (d / "meaning.jsonl").write_text(json.dumps({"task": TASK, "id": "C-2", "meaning_ok": False,
                                                 "meaning_class": "resolved", "chosen_reading": "minor entries count",
                                                 "disputed_point": "scope: do minor entries count"}) + "\n")
    # K3 answer: originally mostly PASS but split; the rewrite makes it a clean PASS (with the majority)
    _grade_side(repo, repo.runs["k3"], [P, F, P], [[P, P, P, F, P], [P, P, F, P, P]])
    _grade_side(repo, repo.runs["k3"], [P, P, P], [[P] * 5, [P] * 5], tag="r1")
    _grade_side(repo, repo.runs["oss"], [F, F, F], [[F] * 5, [F] * 5])
    _grade_side(repo, repo.runs["oss"], [F, F, F], [[F] * 5, [F] * 5], tag="r1")
    ev.main(["--round", "1"])
    dec = rw.read_jsonl(d / "decisions.jsonl")[0]
    assert dec["status"] == "resolved" and not dec["accepted"] and dec["direction"] == "with majority"
    md = (repo.root / "results" / "tables" / "d1_rewrite_round1.md").read_text()
    assert "1 resolved" in md and "needs the rubric author" in md and "minor entries count" in md
    # resolved criteria wait for sign-off: round 2 does not retry them
    rw.cmd_candidates(NS(round=2, arm=None))
    assert rw.read_jsonl(repo.root / "data" / "d1" / "round2" / "candidates.jsonl") == []


def test_check_v2_classifies_and_redoes_v1(repo, monkeypatch):
    d = repo.root / "data" / "d1" / "round1"
    d.mkdir(parents=True)
    rw.write_jsonl(d / "candidates.jsonl", [{"task": TASK, "id": "C-1", "cause": "scope", "note": "each entry?"}])
    rw.write_jsonl(d / "rewrites.jsonl", [{"task": TASK, "id": "C-1", "match_criteria": "N",
                                           "original_match_criteria": "O", "resolution": {"picks_side": True}}])
    rw.write_jsonl(d / "meaning.jsonl", [{"task": TASK, "id": "C-1", "meaning_ok": False}])   # v1 row: redone
    monkeypatch.setattr(rw, "load_task", lambda t: {"instructions": "x", "criteria": []})
    monkeypatch.setattr(rw, "load_env", lambda: None)
    monkeypatch.setattr(rw.Ledger, "spent", lambda self, phase: 0.0)
    prompts = []

    class FakeLLM:
        def __init__(self, *a, **k):
            pass

        def ask(self, prompt, meta):
            prompts.append(prompt)
            return {"same_meaning": False, "dropped": ["every entry"], "stricter_or_looser": "looser",
                    "changes_on_disputed_point": ["threshold"], "changes_outside_disputed_point": [],
                    "chosen_reading": "material entries only"}

    monkeypatch.setattr(rw, "LLM", FakeLLM)
    rw.cmd_check(NS(round=1, model="m", parallel=1, effort="low", arm=None, max_tokens=8000))
    m = rw.read_jsonl(d / "meaning.jsonl")
    assert len(m) == 1 and m[0]["meaning_class"] == "resolved" and m[0]["checker_version"] == rw.CHECKER_VERSION
    assert "scope: each entry?" in prompts[0] and "picks_side" in prompts[0]


def test_rewrite_prompt_has_tally():
    ev_ = [{"answer": "kimi-k3", "judge": "j1", "verdict": "pass", "reasoning": "r"},
           {"answer": "kimi-k3", "judge": "j2", "verdict": "fail", "reasoning": "r"},
           {"answer": "gpt-oss-120b", "judge": "j1", "verdict": "fail", "reasoning": "r"}]
    assert rw.vote_tally(ev_) == "gpt-oss-120b: 0 PASS / 1 FAIL; kimi-k3: 1 PASS / 1 FAIL"


# ---------------- best-of-N round with confirmation ----------------
def test_best_of_n_and_confirmation(repo, monkeypatch):
    d = repo.root / "data" / "d1" / "round4"
    d.mkdir(parents=True)
    (d / "runs.txt").write_text(f"{repo.runs['k3']}\n{repo.runs['oss']}\n")
    (d / "candidates.jsonl").write_text(json.dumps({"task": TASK, "id": "C-2"}) + "\n")
    rw.write_jsonl(d / "rewrites.jsonl", [{"task": TASK, "id": "C-2", "variant": v, "match_criteria": f"V{v}",
                                           "original_match_criteria": "O"} for v in (1, 2, 3)])
    rw.write_jsonl(d / "meaning.jsonl", [{"task": TASK, "id": "C-2", "variant": v, "meaning_ok": True,
                                          "meaning_class": "same"} for v in (1, 2, 3)])
    # original: K3 answer contested, gpt-oss clear FAIL
    _grade_side(repo, repo.runs["k3"], [P, F, P], [[P, F, P, F, P], [P, P, F, P, P]])
    _grade_side(repo, repo.runs["oss"], [F, F, F], [[F] * 5, [F] * 5])
    # v1 still noisy, v2 clean, v3 clean but kills discrimination (gpt-oss now passes)
    _grade_side(repo, repo.runs["k3"], [P, F, P], [[P, F, P, P, P], [P] * 5], tag="r4_v1")
    _grade_side(repo, repo.runs["oss"], [F, F, F], [[F] * 5, [F] * 5], tag="r4_v1")
    _grade_side(repo, repo.runs["k3"], [P, P, P], [[P] * 5, [P] * 5], tag="r4_v2")
    _grade_side(repo, repo.runs["oss"], [F, F, F], [[F] * 5, [F] * 5], tag="r4_v2")
    _grade_side(repo, repo.runs["k3"], [P, P, P], [[P] * 5, [P] * 5], tag="r4_v3")
    _grade_side(repo, repo.runs["oss"], [P, P, P], [[P] * 5, [P] * 5], tag="r4_v3")
    ev._file_verdicts.cache_clear()
    ev.main(["--round", "4", "--variants", "3"])
    dec = rw.read_jsonl(d / "decisions.jsonl")[0]
    assert dec["accepted"] and dec["variant"] == 2 and dec["tag"] == "r4_v2"
    assert {v["variant"]: v["status"] for v in dec["variants"]} == {1: "accepted", 2: "accepted", 3: "rejected"}
    conf = rw.read_jsonl(d / "confirm.jsonl")
    assert conf == [{"task": TASK, "id": "C-2", "match_criteria": "V2", "title": None, "variant": 2, "from_tag": "r4_v2"}]
    # fresh repeats: the K3 answer flips again -> the win was luck, not confirmed
    for run, j3, t in ((repo.runs["k3"], [P, F, P], [P, F, P, F, P]), (repo.runs["oss"], [F, F, F], [F] * 5)):
        for j, v in zip(ev.J3, j3):
            _scores(repo, run, j, {"C-2": v}, "r4_conf", ev.CONFIRM["j3"][j])
        for j in ev.OPEN:
            for k, v in zip(ev.CONFIRM["t0"] + ev.CONFIRM["t1"], [P, F, P, P] + t):
                _scores(repo, run, j, {"C-2": v}, "r4_conf", k)
    ev._file_verdicts.cache_clear()
    ev.main(["--round", "4", "--confirm"])
    dec = rw.read_jsonl(d / "decisions.jsonl")[0]
    assert dec["confirmed"] is False and "reliability not improved" in dec["confirm_reasons"][0]
    # the curve drops an unconfirmed winner
    from lhr.analysis import rewrite_loop_summary as sm
    assert sm.accepted_by_round("k3", repo.root / "data" / "d1", 4) == {}


def test_unresolved_targets_include_experts(repo):
    d1 = repo.root / "data" / "d1"
    for r in (1, 2):
        (d1 / f"round{r}").mkdir(parents=True)
    rw.write_jsonl(d1 / "round1" / "candidates.jsonl", [{"task": TASK, "id": c} for c in ("C-1", "C-2", "C-3")])
    rw.write_jsonl(d1 / "round1" / "decisions.jsonl", [
        {"task": TASK, "id": "C-1", "resolved": True, "accepted": False, "reasons": []},
        {"task": TASK, "id": "C-2", "expert_decision": True, "accepted": False, "reasons": ["expert decision"],
         "match_criteria": "E"},
        {"task": TASK, "id": "C-3", "accepted": False, "reasons": ["lost discrimination"], "match_criteria": "R1"}])
    rw.write_jsonl(d1 / "round2" / "decisions.jsonl", [
        {"task": TASK, "id": "C-3", "accepted": False, "reasons": ["meaning changed"], "match_criteria": "R2"}])
    t = {x["id"]: x for x in rw.unresolved_targets(3)}
    assert set(t) == {"C-2", "C-3"}
    assert "most judges" in t["C-2"]["feedback"][0]
    assert t["C-3"]["feedback"] == ["round 1: lost discrimination", "round 2: meaning changed"]
    assert t["C-3"]["previous_rewrite"] == "R2"
