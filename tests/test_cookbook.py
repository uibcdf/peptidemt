"""Keep the cookbook's example list in sync with the checkout."""

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_cookbook_lists_the_scripts_and_notebooks_that_ship_in_examples():
    examples = ROOT / "examples"
    files = {
        path.relative_to(examples).as_posix()
        for path in examples.rglob("*")
        if path.is_file()
        and path.suffix in {".py", ".ipynb"}
        and not any(part.startswith(".") for part in path.relative_to(examples).parts)
    }
    index = (ROOT / "docs/content/showcase/index.md").read_text(encoding="utf-8")
    listed = set(re.findall(r"`([\w./-]+\.(?:py|ipynb))`", index))
    assert files == listed


def test_candidate_evidence_example_runs_offline_in_a_fresh_process(tmp_path):
    cmd = [sys.executable, "-B", "-I", str(ROOT / "examples/candidate_evidence.py")]
    text = subprocess.check_output(cmd, cwd=tmp_path, text=True)
    assert "input-0 ACD · estimate 0.8 · 0 poses" in text
    assert "input-1 ACD · estimate 0.7 · 2 poses" in text
    assert "input-2 (missing sequence) · estimate unavailable" in text
    assert "reported <2 for a sample with tag blue" in text
    assert "Pose 0 declared B · reported · A" in text
    assert "Pose 1 declared A · unevaluated" in text
    result = json.loads(subprocess.check_output([*cmd, "--json"], cwd=tmp_path))
    first, second, last = result["candidates"]
    assert first["sequence_evidence"] is last["sequence_evidence"] is None
    assert second["sequence_evidence"]["match_scope"] == "sequence_only"
    assert second["chemistry"] == {}
    context = second["runs"]["saved-poses"]["pose_context"]
    assert context["target_requirement"]["site"] == "A"
    assert [p["region_observations"][0]["regions"] for p in context["poses"]] == [
        ["A"],
        None,
    ]
    assert "selected" not in result and not any(tmp_path.iterdir())
