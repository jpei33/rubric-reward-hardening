from lhr.criteria.audit import flags


def _c(mc):
    return {"title": "t", "match_criteria": mc}


def test_flags_detect_patterns():
    assert flags(_c("PASS if each discrepancy entry includes both (a) X and (b) Y. FAIL if not."))["quantifier"]
    assert flags(_c("PASS if each discrepancy entry includes both (a) X and (b) Y. FAIL if not."))["multi_element"]
    assert flags(_c("PASS if the memo identifies that ISRA is likely triggered. FAIL if not."))["strong_conclusion"]
    assert flags(_c("PASS if the memo explains the impact on debt capacity. FAIL if not."))["relational"]
    plain = flags(_c("PASS if the memo identifies the 30-day notice period. FAIL if not identified."))
    assert not plain["any_pattern"]


def test_fail_clause_words_do_not_trigger():
    # patterns are read from the PASS clause only
    assert not flags(_c("PASS if the memo flags the cap. FAIL if it compares the wrong documents."))["relational"]
