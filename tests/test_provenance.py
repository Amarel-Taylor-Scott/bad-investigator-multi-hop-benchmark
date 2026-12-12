"""Software guardrails tested against copies of the actual release, never extra cases."""

import importlib.util
import json
from pathlib import Path
import shutil
import pytest

source = Path(__file__).resolve().parents[1] / "evidence"
spec = importlib.util.spec_from_file_location("source_guard", source / "verify.py")
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)


@pytest.fixture
def copy(tmp_path):
    return shutil.copytree(
        source, tmp_path / "evidence", ignore=shutil.ignore_patterns("__pycache__")
    )


def test_registered_scope():
    result = guard.verify()
    assert result["worker_outcomes"] == result["private_cases"] == 0


def test_missing_file_blocks_release(copy):
    (copy / "observed_scores.csv").unlink()
    with pytest.raises(ValueError, match="digest mismatch"):
        guard.verify(copy)


def test_unregistered_file_blocks_release(copy):
    shutil.copy(source.parent / "archive_counts.json", copy)
    with pytest.raises(ValueError, match="unknown path"):
        guard.verify(copy)


def test_mixed_sources_block_release(copy):
    p = copy / "registry.json"
    x = json.loads(p.read_bytes())
    x["pins"]["observed_scores.csv"] = x["pins"]["published_pairs.csv"]
    p.write_text(json.dumps(x))
    with pytest.raises(ValueError, match="digest mismatch"):
        guard.verify(copy)


def test_no_promotion_to_holdout(copy):
    p = copy / "registry.json"
    x = json.loads(p.read_bytes())
    x["holdout_eligible"] = True
    p.write_text(json.dumps(x))
    with pytest.raises(ValueError, match="scope mismatch"):
        guard.verify(copy)


def test_no_indirect_files(copy):
    f = copy / "published_pairs.csv"
    f.unlink()
    f.symlink_to(source / f.name)
    with pytest.raises(ValueError, match="unknown path"):
        guard.verify(copy)
