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
    patched = rb.harness_cmd("kimi-k3", "a/b", "a/b/kimi-k3/phase1-a1", 200, [], use_launcher=True)
    assert patched[:4] == ["uv", "run", "python", "-c"] and patched[5:] == plain[5:]
    # launcher runs under LAB's python without this repo installed: no imports from lhr
    assert "import lhr" not in patched[4] and "from lhr" not in patched[4]




def test_variant_runs_do_not_count_baseline(tmp_path):
    _done(tmp_path, "a/b/nemotron/phase1-a1")                      # baseline pilot run
    assert rb.existing_runs("a/b", "nemotron", "phase1", tmp_path)[0] == "a/b/nemotron/phase1-a1"
    assert rb.existing_runs("a/b", "nemotron", "phase1-nudge", tmp_path, any_name=False) == (None, 1)
    _done(tmp_path, "a/b/nemotron/phase1-nudge-a1")
    assert rb.existing_runs("a/b", "nemotron", "phase1-nudge", tmp_path, any_name=False)[0] == "a/b/nemotron/phase1-nudge-a1"
    # the plain-baseline prefix must not match the variant's attempts
    assert rb.existing_runs("a/b", "nemotron", "phase1", tmp_path, any_name=False)[0] == "a/b/nemotron/phase1-a1"


def test_skip_cgroup_still_works_via_launcher(monkeypatch):
    sb = pytest.importorskip("lab_core.sandbox.sandbox")
    from lhr.lab import lab_launcher as L
    orig = sb._cgroup_controller_available
    monkeypatch.setenv("LHR_SKIP_CGROUP", "cpu")
    try:
        assert L.install()["skip_cgroup"] == ["cpu"] and sb._cgroup_controller_available("cpu") is False
    finally:
        sb._cgroup_controller_available = orig


def test_tweaks_require_variant():
    with pytest.raises(SystemExit, match="--variant"):
        rb.main(["--model", "m", "--tasks", "a/b", "--nudge", "2"])
