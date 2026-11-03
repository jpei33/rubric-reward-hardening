import pytest

from lhr.checks.normalize import (canon_date, canon_money, canon_section, find_dates, find_durations_all,
                                  find_money, find_percent)


@pytest.mark.parametrize("s,v", [
    ("$458M", 458e6), ("$458 million", 458e6), ("$458,000,000", 458e6), ("458 million dollars", 458e6),
    ("USD 1.2 billion", 1.2e9), ("$1.2bn", 1.2e9), ("$750k", 750e3), ("$12,500", 12500.0),
    ("$180M revenue", 180e6), ("US$ 3.5 million", 3.5e6),
])
def test_money(s, v):
    assert canon_money(s) == pytest.approx(v)


def test_money_ignores_plain_numbers():
    assert find_money("Section 9.2 requires 30 days") == []


@pytest.mark.parametrize("s,v", [("12.5%", 12.5), ("12.5 percent", 12.5), ("40 per cent", 40.0)])
def test_percent(s, v):
    assert find_percent(s) == [v]


@pytest.mark.parametrize("s,v", [
    ("March 15, 2026", "2026-03-15"), ("Mar. 15, 2026", "2026-03-15"), ("15 March 2026", "2026-03-15"),
    ("March 15th, 2026", "2026-03-15"), ("2026-03-15", "2026-03-15"), ("3/15/2026", "2026-03-15"),
    ("September 1, 2025", "2025-09-01"), ("Sept. 1, 2025", "2025-09-01"), ("June 2027", "2027-06"),
])
def test_dates(s, v):
    assert canon_date(s) == v


def test_dates_no_double_count():
    assert find_dates("Closing on March 15, 2026 and outside date June 30, 2026") == ["2026-03-15", "2026-06-30"]


@pytest.mark.parametrize("s,v", [
    ("thirty (30) days", (30, "day")), ("30 days", (30, "day")), ("ten business days", (10, "business_day")),
    ("12 months", (12, "month")), ("two years", (2, "year")),
])
def test_durations(s, v):
    assert v in find_durations_all(s)


@pytest.mark.parametrize("s,v", [("§ 9.2", "9.2"), ("Section 9.2(a)", "9.2(a)"), ("Sec. 4.1", "4.1"), ("§§12.3", "12.3")])
def test_sections(s, v):
    assert canon_section(s) == v
