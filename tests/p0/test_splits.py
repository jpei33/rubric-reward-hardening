import yaml
import pandas as pd

from lhr.lab.build_task_index import build_index
from lhr.lab.make_splits import assign_splits, leak_groups, write_splits

CFG = {"seed": 7, "fractions": {"train": 0.6, "dev": 0.2, "test": 0.2},
       "small_pool": {"max_criteria": 6, "max_deliverables": 1}}


def test_no_leak(lab_root):
    df = build_index(lab_root)
    split = assign_splits(df, CFG["fractions"], CFG["seed"])
    df = df.assign(split=df["task_id"].map(split))
    assert df["split"].notna().all()
    # no workflow spans two splits
    assert (df.groupby("workflow")["split"].nunique() == 1).all()
    # no document hash spans two splits
    ex = df[["split", "doc_hashes"]].explode("doc_hashes")
    assert (ex.groupby("doc_hashes")["split"].nunique() == 1).all()


def test_cross_workflow_doc_merged(lab_root):
    df = build_index(lab_root)
    g = leak_groups(df)
    assert g["tax/wf-x1"] == g["corporate-ma/wf-x2"]


def test_deterministic_and_balanced(lab_root, tmp_path):
    df = build_index(lab_root)
    m1 = write_splits(df, CFG, tmp_path / "a")
    m2 = write_splits(df, CFG, tmp_path / "b")
    assert m1["files"] == m2["files"]
    c = m1["counts"]
    assert c["train"] + c["dev"] + c["test"] == len(df)
    assert c["train"] > c["dev"] > 0 and c["test"] > 0
    assert c["small_pool_train"] <= c["train"]


def test_different_seed_changes_assignment(lab_root):
    df = build_index(lab_root)
    a = assign_splits(df, CFG["fractions"], 1)
    b = assign_splits(df, CFG["fractions"], 2)
    assert (a != b).any()
