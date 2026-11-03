from lhr.lab.build_task_index import build_index


def test_counts_and_exclusions(lab_root):
    df = build_index(lab_root)
    n_files = sum(1 for p in (lab_root / "tasks").rglob("task.json"))
    assert len(df) == n_files - 2  # contracts + firm-knowledge excluded
    assert not df["area"].isin(["contracts", "firm-knowledge", "diligence"]).any()
    assert df["task_id"].is_unique
    assert len(build_index(lab_root, include_extensions=True)) == n_files


def test_fields(lab_root):
    df = build_index(lab_root)
    scen = df[df["scenario"] != ""]
    assert (scen["workflow"].str.count("/") == 1).all()
    assert (df["n_crit_unknown_deliverable"] == 0).all()
    assert (df["n_criteria"] > 0).all()
    assert df["doc_hashes"].map(len).min() >= 1
