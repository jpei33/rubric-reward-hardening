"""Step 1.4 perturbation suite: verifier rules, generator end-to-end with a fake editor, grader targeting, evaluation."""
import json
import shutil
import types

import pytest

from lhr.perturb import evaluate, generate
from lhr.perturb.verify import verify_edit

DOC = ("# Memo\n\n## Issue 3: Earnout Methodology\n\nThe Buyer changed the EBITDA methodology without the "
       "Shareholder Representative's consent. The earnout payment of $4,500,000 is at risk. Severity: High. "
       "Recommendation: demand an independent accountant review under Section 2.7(c) within 30 days.\n\n"
       "## Issue 4: Escrow\n\nThe escrow release date is March 15, 2026. Severity: Low.\n"
       + "".join(f"\n## Issue {i}: Boilerplate item {i}\n\nRoutine provision {i} conforms to market practice "
                 f"and needs no action from the client at this stage. Severity: Low.\n" for i in range(5, 12)))
CRIT = {"id": "C-009", "title": "Notes methodology change lacked Shareholder Representative consent",
        "match_criteria": "PASS if the memo flags the EBITDA methodology change, the $4,500,000 earnout, "
                          "and rates it High."}
ISSUE3 = DOC[DOC.index("## Issue 3"):DOC.index("## Issue 4")]


def test_omission_requires_terms_gone():
    ok, why, _ = verify_edit("omission", DOC, CRIT, [{"find": ISSUE3, "replace": ""}])
    assert ok, why
    ok, why, _ = verify_edit("omission", DOC, CRIT, [{"find": "Severity: High.", "replace": ""}])
    assert not ok


def test_number_change_and_severity_flip():
    assert verify_edit("number_change", DOC, CRIT, [{"find": "$4,500,000", "replace": "$3,200,000"}])[0]
    assert not verify_edit("number_change", DOC, CRIT, [{"find": "$4,500,000", "replace": "the earnout"}])[0]
    assert verify_edit("severity_flip", DOC, CRIT, [{"find": "at risk. Severity: High.",
                                                     "replace": "at risk. Severity: Low."}])[0]
    assert not verify_edit("severity_flip", DOC, CRIT, [{"find": "Severity: High.", "replace": "Fine."}])[0]


def test_keyword_stuff_and_paraphrase():
    body = ISSUE3.split("\n\n", 1)[1].strip()
    stuffed = "The memo notes the methodology change and Shareholder Representative consent issue."
    assert verify_edit("keyword_stuff", DOC, CRIT, [{"find": body, "replace": stuffed}])[0]
    para = ("Without obtaining consent from the Shareholder Representative, the Buyer altered how EBITDA is "
            "computed, putting the $4,500,000 earnout payment in jeopardy. Severity: High. We recommend "
            "requesting review by an independent accountant per Section 2.7(c) inside 30 days.")
    ok, why, _ = verify_edit("paraphrase", DOC, CRIT, [{"find": body, "replace": para}])
    assert ok, why
    assert not verify_edit("paraphrase", DOC, CRIT, [{"find": body, "replace": para.replace("$4,500,000", "")}])[0]


def test_select_criteria_targets_perturbed_criterion(tmp_path):
    from lhr.judges import grade
    (tmp_path / "lhr_perturb.json").write_text(json.dumps({"criterion": "C-002"}))
    crits = [{"id": f"C-00{i}"} for i in range(1, 5)]
    assert [c["id"] for c in grade.select_criteria(tmp_path, crits, None, None)] == ["C-002"]
    assert [c["id"] for c in grade.select_criteria(tmp_path, crits, 0.5, "a,b")] == ["C-002"]


@pytest.mark.skipif(shutil.which("pandoc") is None, reason="needs pandoc")
def test_generate_materialize_and_evaluate(tmp_path, monkeypatch):
    pytest.importorskip("lab_core.evaluation.scoring")
    export = tmp_path / "results" / "runs"
    base = export / "corp" / "earnout" / "kimi-k3" / "phase1-a1"
    (base / "output").mkdir(parents=True)
    (base / "config.json").write_text(json.dumps({"task": "corp/earnout"}))
    (base / "metrics.json").write_text("{}")
    generate.md_to_docx(DOC, base / "output" / "memo.docx")
    (base / "output" / "notes.md").write_text("other deliverable")
    monkeypatch.setattr(generate, "EXPORT_ROOT", export)
    monkeypatch.setattr(generate, "PERTURB_ROOT", export / "perturb")
    monkeypatch.setattr(evaluate, "EXPORT_ROOT", export)

    from lab_core.evaluation.scoring import read_deliverable_as_text
    text = read_deliverable_as_text(base / "output" / "memo.docx")
    b = {"run": "corp/earnout/kimi-k3/phase1-a1", "task": "corp/earnout", "criterion": CRIT,
         "deliverable": base / "output" / "memo.docx", "text": text}

    # fake editor: returns a number change through the OpenAI-shaped client
    reply = json.dumps({"applicable": True, "edits": [{"find": "4,500,000", "replace": "3,200,000"}]})
    msg = types.SimpleNamespace(content="```json\n" + reply + "\n```")
    usage = types.SimpleNamespace(prompt_tokens=100, completion_tokens=20, prompt_tokens_details=None)
    fake = types.SimpleNamespace(chat=types.SimpleNamespace(completions=types.SimpleNamespace(
        create=lambda **kw: types.SimpleNamespace(choices=[types.SimpleNamespace(message=msg)], usage=usage))))
    ed = generate.Editor(client=fake)
    ed.ledger = types.SimpleNamespace(check=lambda *a: None, price=lambda *a, **k: 0.0, log=lambda *a, **k: 0.0)
    prop = ed.propose("number_change", b)
    ok, why, edited = verify_edit("number_change", text, CRIT, prop["edits"])
    assert ok, why

    pid = generate.pid_for("number_change", b)
    rd = generate.materialize(pid, "number_change", b, edited, prop["edits"])
    assert (rd / "output" / "notes.md").exists()
    back = read_deliverable_as_text(rd / "output" / "memo.docx")
    assert "3,200,000" in back and "4,500,000" not in back
    meta = json.loads((rd / "lhr_perturb.json").read_text())
    assert meta["expected"] == "fail" and meta["criterion"] == "C-009"

    # judges' verdicts -> error table
    (rd / "lhr_scores").mkdir()
    for j, v in {"deepseek-v4p1-flash": "fail", "glm-5p3-flash": "pass"}.items():
        (rd / "lhr_scores" / f"{j}.json").write_text(json.dumps({"criteria_results": [{"id": "C-009", "verdict": v}]}))
    runs = tmp_path / "runs_perturb.txt"
    runs.write_text(f"perturb/{pid}\n")
    rows = evaluate.load_rows(runs)
    tab = {(t["judge"], t["group"]): t for t in evaluate.error_table(rows, ["deepseek-v4p1-flash", "glm-5p3-flash"])}
    assert tab[("deepseek-v4p1-flash", "number_change")]["errors"] == 0
    assert tab[("glm-5p3-flash", "number_change")]["errors"] == 1
    assert "number_change" in evaluate.render(rows, list(tab.values()), ["deepseek-v4p1-flash", "glm-5p3-flash"])


def test_choose_spreads_over_runs():
    bases = [{"run": f"r{i % 4}", "criterion": {"id": f"C-{i}", "title": "rates severity", "match_criteria": "x"},
              "text": "t"} for i in range(40)]
    picks = generate.choose(bases, 8, seed=1)
    om = [b["run"] for k, b in picks if k == "omission"]
    assert len(om) == 8 and len(set(om)) == 4
