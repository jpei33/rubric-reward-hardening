import gzip
import json

from lhr.lab import export_runs as ex
from lhr.lab import paths


def _lab_run(root):
    rd = root / "area" / "wf" / "kimi-k3" / "phase1-a1"
    (rd / "output").mkdir(parents=True)
    (rd / "workspace").mkdir()
    (rd / "config.json").write_text(json.dumps({"task": "area/wf"}))
    (rd / "metrics.json").write_text(json.dumps({"input_tokens": 1, "output_tokens": 1}))
    (rd / "output" / "memo.docx").write_bytes(b"PK fake docx")
    (rd / "workspace" / "scratch.txt").write_text("tmp")
    (rd / "report.html").write_text("<html>")
    (rd / "scores_claude-sonnet-4-6.json").write_text("{}")
    (rd / "lhr_scores").mkdir()
    (rd / "lhr_scores" / "glm-5p3-flash.json").write_text("{}")
    (rd / "transcript.jsonl").write_text('{"turn": 1}\n')
    (rd / "lhr_env.json").write_text('{"nudges_used": 1}')
    return rd


def test_export_selects_and_is_idempotent(tmp_path):
    src = _lab_run(tmp_path / "lab")
    dst = tmp_path / "out" / "area" / "wf" / "kimi-k3" / "phase1-a1"
    r = ex.export_run(src, dst)
    files = sorted(str(p.relative_to(dst)) for p in dst.rglob("*") if p.is_file())
    assert files == ["config.json", "lhr_env.json", "lhr_scores/glm-5p3-flash.json", "metrics.json", "output/memo.docx",
                     "scores_claude-sonnet-4-6.json", "transcript.jsonl.gz"]
    assert r["changed"] == 7
    assert gzip.open(dst / "transcript.jsonl.gz", "rt").read() == '{"turn": 1}\n'
    assert ex.export_run(src, dst)["changed"] == 0                 # nothing new
    (src / "lhr_scores" / "glm-5p3-flash.json").write_text('{"x": 1}')
    assert ex.export_run(src, dst)["changed"] == 1                 # only the changed file


def test_skips_incomplete_and_large(tmp_path):
    src = _lab_run(tmp_path / "lab")
    (src / "output" / "big.bin").write_bytes(b"0" * 2_000_000)
    r = ex.export_run(src, tmp_path / "o", max_mb=1.0)
    assert r["skipped_large"] == ["output/big.bin"]
    (src / "metrics.json").unlink()
    assert ex.export_run(src, tmp_path / "o2")["status"].startswith("skipped")


def test_run_dir_prefers_export(tmp_path, monkeypatch):
    monkeypatch.setattr(paths, "EXPORT_ROOT", tmp_path / "exp")
    monkeypatch.setattr(paths, "lab_root", lambda: tmp_path / "lab")
    rid = "area/wf/kimi-k3/phase1-a1"
    assert paths.run_dir(rid) == tmp_path / "lab" / "results" / rid
    (tmp_path / "exp" / rid).mkdir(parents=True)
    (tmp_path / "exp" / rid / "metrics.json").write_text("{}")
    assert paths.run_dir(rid) == tmp_path / "exp" / rid
    (tmp_path / "exp" / rid / "transcript.jsonl.gz").write_bytes(gzip.compress(b"line\n"))
    assert paths.open_transcript(tmp_path / "exp" / rid).read() == "line\n"
