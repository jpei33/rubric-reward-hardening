import pandas as pd
import pytest

from lhr.analysis import adjudication as A


def _row(run, cid, s, d, g, gpt=None, samp=False):
    v = {"Sonnet": s, "DeepSeek": d, "GLM": g}
    return {"run": run, "criterion": cid, "title": "", **v, "GPT-5.5": gpt, "complete": True,
            "disagree": len(set(v.values())) > 1, "in_sample": samp}


def test_stratified_and_conditional():
    rows = []
    for r in ("r1", "r2"):
        rows += [_row(r, f"u{i}", "pass", "pass", "pass", "pass" if i == 0 else None, samp=i == 0) for i in range(8)]
        rows += [_row(r, "f0", "fail", "fail", "fail", "fail", samp=True)]
        rows.append(_row(r, "d1", "fail", "fail", "pass", "fail"))      # GLM false pass
    df = pd.DataFrame(rows)
    # GLM: 2 false passes out of 20 criteria; should-fail criteria = f0 + d1 per run = 4
    tot, fp, ff = A._stratified(df, "GLM")
    assert fp == pytest.approx(2 / 20) and ff == 0 and tot == pytest.approx(2 / 20)
    pf, fpass = A._conditional(df, "GLM")
    assert pf == pytest.approx(2 / 4) and fpass == 0
    assert A._conditional(df, "DeepSeek")[0] == 0
