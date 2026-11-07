from lhr.criteria.wording import split_clauses, structure, tag_criterion


def t(title, mc=""):
    return set(tag_criterion({"title": title, "match_criteria": mc}))


def test_wording_tags():
    assert "money ($)" in t("Identifies the $458M purchase price")
    assert "date" in t("Notes the outside date of March 15, 2026")
    assert "section ref" in t("Cites Section 9.2 of the MSA")
    assert t("Explains party consent requirement") == set()


def test_clauses():
    p, f = split_clauses("PASS if the memo rates X as Critical. FAIL if rated Medium or lower.")
    assert "Critical" in p and "Medium" in f


def test_c025_shape_is_exposed():
    # pilot C-025: low-rating pass, no omission guard -> exposed
    s = structure({"match_criteria": "PASS if the report rates the Article 25(4) cross-reference error as Minor or "
                                     "low severity. FAIL if it is rated Critical or Significant."})
    assert s["low_rating_pass"] and not s["omission_guard"] and s["exposed"]


def test_c038_shape_is_guarded():
    s = structure({"match_criteria": "PASS if the memo rates the unpermitted compressor as Critical or High severity. "
                                     "FAIL if it is rated as Medium or lower, or if no severity rating is assigned to this issue."})
    assert not s["low_rating_pass"] and s["omission_guard"] and not s["exposed"]


def test_negative_pass_without_guard():
    s = structure({"match_criteria": "PASS if the memo does not characterize the clause as a change of control. "
                                     "FAIL if it treats it as a change of control."})
    assert s["negative_pass"] and s["exposed"]


def test_fail_does_not_is_guard_not_negative():
    s = structure({"match_criteria": "PASS if the memo identifies the $45M fee. FAIL if it does not identify the fee."})
    assert s["omission_guard"] and not s["negative_pass"] and not s["exposed"]
