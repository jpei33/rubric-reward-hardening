import json

import pytest

from lhr.lab import run_batch as rb


def _done(root, rel):
    d = root / rel
    d.mkdir(parents=True)
    (d / "metrics.json").write_text(json.dumps({"input_tokens": 1, "output_tokens": 1}))


def test_existing_runs(tmp_path):
    task, model = "area/wf/scenario-01", "kimi-k3"
    assert rb.existing_runs(task, model, "phase1", tmp_path) == (None, 1)
    (tmp_path / task / "kimi-k3" / "phase1-a1").mkdir(parents=True)  # crashed attempt, no metrics
    assert rb.existing_runs(task, model, "phase1", tmp_path) == (None, 2)
    _done(tmp_path, f"{task}/kimi-k3/phase1-a2")
    done, nxt = rb.existing_runs(task, model, "phase1", tmp_path)
    assert done == f"{task}/kimi-k3/phase1-a2" and nxt == 3


def test_pilot_run_with_lab_default_name_counts(tmp_path):
    _done(tmp_path, "area/wf/kimi-k3/20261104-133043")
    assert rb.existing_runs("area/wf", "kimi-k3", "phase1", tmp_path)[0] == "area/wf/kimi-k3/20261104-133043"


def test_fireworks_path_model_slug():
    assert rb.run_id_for("a/b", "accounts/fireworks/models/kimi-k3", "phase1", 2) == "a/b/kimi-k3/phase1-a2"


def test_test_split_guard(monkeypatch):
    monkeypatch.setattr(rb, "read_split", lambda name: ["t/secret"])
    with pytest.raises(SystemExit):
        rb.guard_test_split(["a/b", "t/secret"], final=False)
    rb.guard_test_split(["a/b"], final=False)


def test_lab_root_rejects_missing_dir(tmp_path, monkeypatch):
    from lhr.lab import paths
    monkeypatch.setenv("LAB_ROOT", str(tmp_path / "nope~"))
    with pytest.raises(FileNotFoundError, match="shell environment"):
        paths.lab_root()
    (tmp_path / "lab" / "lab_core").mkdir(parents=True)
    monkeypatch.setenv("LAB_ROOT", str(tmp_path / "lab"))
    assert paths.lab_root() == tmp_path / "lab"


def test_harness_cmd_plain_and_launcher():
    plain = rb.harness_cmd("kimi-k3", "a/b", "a/b/kimi-k3/phase1-a1", 200, [])
    assert plain[:5] == ["uv", "run", "python", "-m", "lab_core.harness.run"] and "--run-id" in plain
    patched = rb.harness_cmd("kimi-k3", "a/b", "a/b/kimi-k3/phase1-a1", 200, [], skip_cgroup="cpu")
    assert patched[:4] == ["uv", "run", "python", "-c"] and patched[5:] == plain[5:]
    assert "lhr" not in patched[4]  # launcher must run under LAB's python without this repo installed


def test_launcher_patches_lab_sandbox(monkeypatch):
    sb = pytest.importorskip("lab_core.sandbox.sandbox")
    import runpy
    monkeypatch.setenv("LHR_SKIP_CGROUP", "cpu")
    monkeypatch.setattr(runpy, "run_module", lambda *a, **k: None)  # don't actually run the harness
    orig = sb._cgroup_controller_available
    try:
        exec(rb._LAB_LAUNCHER, {})
        assert sb._cgroup_controller_available("cpu") is False
    finally:
        sb._cgroup_controller_available = orig
