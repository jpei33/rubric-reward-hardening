from lhr.criteria.wording import tag_criterion


def t(title, mc=""):
    return set(tag_criterion({"title": title, "match_criteria": mc}))


def test_tags():
    assert "money ($)" in t("Identifies the $458M purchase price")
    assert "date" in t("Notes the outside date of March 15, 2026")
    assert {"severity", "rated X or lower"} <= t("Severity: Art. 25(4) error rated Minor or lower")
    assert "section ref" in t("Cites Section 9.2 of the MSA")
    assert "negative (does not)" in t("Does not characterize the clause as a change of control")
    assert t("Explains party consent requirement") == set()
