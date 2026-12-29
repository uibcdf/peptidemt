"""Data-only checks of the combined study report and its two replay stages."""

import json
from dataclasses import replace
from hashlib import sha256
from pathlib import Path

import pytest

from devtools import benchmark_comparison as comparison
from devtools import benchmark_report as tool
from devtools.benchmark_examples import example_files
from devtools.benchmark_independence import review_independence
from peptidemt import AssessmentSet

EVIDENCE = (
    Path(__file__).resolve().parents[2]
    / "devguide/evidence/benchmark_independence_example_2026_12_27.json"
)


def _json(data):
    return json.dumps(data, sort_keys=True).encode()


def _results(name, archive=False, **options):
    study, planned, saved = example_files(name)
    before = tool.benchmark_report(study, planned, **options)
    return tool.benchmark_report(
        study,
        planned,
        assessment=saved,
        expected_plan_bytes=_json(before),
        archive_costs=archive,
        **options,
    )


def test_plan_binds_both_reviews_without_calculating_statistics(monkeypatch):
    monkeypatch.setattr(comparison, "is_installed", lambda name: pytest.fail(name))
    study, planned, saved = example_files("ab")
    report = tool.benchmark_report(study, planned, evidence_bytes=EVIDENCE.read_bytes())
    assert report["schema"] == "peptidemt.dev.benchmark_report@1"
    assert report["stage"] == "plan"
    assert report["comparison"] == comparison.compare_panel(study, planned)
    assert "coverage" not in report["comparison"]
    assert report["independence"] == review_independence(
        study, planned, evidence_bytes=EVIDENCE.read_bytes()
    )
    assert report["independence"]["status"] == "ready_for_review"
    text = tool.render_markdown(report)
    assert "Ready for review" in text and "requires scientific review" in text
    assert "share a group" in text and "Planned comparison" in text
    assert "Recorded costs" not in text and "entry-rules" not in text
    with pytest.raises(ValueError, match="plan cannot contain"):
        tool.benchmark_report(study, saved)


@pytest.mark.parametrize(
    "name,mode", [("ab", False), ("ab", True), ("xy", False), ("costs", True)]
)
def test_combination_is_lossless_and_costs_are_counted_once(name, mode):
    study, planned, saved = example_files(name)
    r = _results(name, all_pairs=mode)
    assert r["stage"] == "results" and "historical_costs" not in r
    assert r["independence"] == review_independence(study, planned)
    assert r["design"]["question"] == json.loads(study)["question"]
    digest = comparison.compare_panel(study, planned, all_pairs=mode)["plan_sha256"]
    assert r["comparison"] == comparison.compare_panel(
        study, saved, expected_plan_sha256=digest, all_pairs=mode, include_costs=True
    )
    coverage = r["comparison"]["coverage"]
    assert coverage["declarations_sha256"] == r["independence"]["declarations_sha256"]
    assert coverage["source_sha256"] == sha256(saved).hexdigest()
    assert r["independence"]["planned_file_sha256"] == sha256(planned).hexdigest()
    assert "requires scientific review" in tool.render_markdown(r)


def test_worked_example_reproduces_the_retained_markdown():
    pytest.importorskip("sklearn.metrics")
    example = EVIDENCE.with_name("benchmark_report_example_2026_12_27.md")
    result = _results("costs", archive=True, all_pairs=True)
    assert tool.render_markdown(result).encode() == example.read_bytes()


def test_archive_is_pinned_and_cannot_fill_missing_costs(tmp_path, monkeypatch):
    r = _results("xy", archive=True)
    appendix = r.pop("historical_costs")
    assert r == _results("xy")
    assert (
        r["comparison"]["coverage"]["costs"]["totals"]["recorded_wall_seconds_sum"]
        is None
    )
    assert appendix["scope"] == "separate_retrospective_audit"
    assert appendix["report"]["totals"]["sum_then_round_seconds"] == "21.46"
    text = tool.render_markdown({**r, "historical_costs": appendix})
    study, history = text.split("## Appendix")
    assert "Unavailable" in study and "21.46" not in study
    assert "21.46" in history and "BaggingCPP follow-up" in history
    changed = tmp_path / "archive.json"
    changed.write_bytes(tool._ARCHIVE.read_bytes() + b" ")
    monkeypatch.setattr(tool, "_ARCHIVE", changed)
    with pytest.raises(ValueError, match="differs from D78"):
        _results("xy", archive=True)


def test_incomplete_conflict_and_backend_absence_remain_visible(monkeypatch):
    monkeypatch.setattr(comparison, "is_installed", lambda name: False)
    r = _results("costs", all_pairs=True)
    t = tool.render_markdown(r)
    assert r["independence"]["status"] == "conflict"
    assert "No labelled observation" in t and "scikit learn unavailable" in t
    assert "Prior use among included observations | Notes and exclusions" in t
    assert "| C tuning (1) |" in t and "| C unknown (1) |" in t
    assert "3.75 s (partial)" in t and "32 MiB" in t
    assert r["comparison"]["coverage"]["costs"]["totals"]["reused_links"] == 8
    assert "no paired negative" in tool.render_markdown(_results("xy"))
    assert _results("ab")["independence"]["status"] == "incomplete"


def test_plan_check_precedes_reading_any_saved_assessment(tmp_path):
    study, planned, _ = example_files("ab")
    data = EVIDENCE.read_bytes()
    before = tool.benchmark_report(study, planned, evidence_bytes=data)
    kwargs = {
        "expected_plan_bytes": _json(before),
        "assessment": tmp_path / "absent.json",
    }
    for change in (None, data + b" "):
        with pytest.raises(ValueError, match="plan report .*independence"):
            tool.benchmark_report(study, planned, evidence_bytes=change, **kwargs)
    with pytest.raises(ValueError, match="plan report .*comparison"):
        tool.benchmark_report(
            study, planned, evidence_bytes=data, all_pairs=True, **kwargs
        )
    with pytest.raises(ValueError, match="Evidence does not match"):
        tool.benchmark_report(study, planned + b" ", evidence_bytes=data, **kwargs)
    with pytest.raises(ValueError, match="plan report"):
        tool.benchmark_report(*example_files("xy")[:2], **kwargs)
    with pytest.raises(ValueError, match="plan report"):
        tool.benchmark_report(
            study,
            planned,
            assessment=b"unreadable",
            expected_plan_bytes=_json(before["comparison"]),
        )


def test_changed_results_or_review_break_whole_report_verification():
    study, planned, saved = example_files("ab")
    before = _json(tool.benchmark_report(study, planned))
    report = _results("ab")
    options = dict(assessment=saved, expected_plan_bytes=before)
    assert (
        tool.benchmark_report(
            study, planned, expected_report_bytes=_json(report), **options
        )
        == report
    )
    for key in ("independence", "comparison", "limitations", "stage", "design"):
        with pytest.raises(ValueError, match="benchmark report .*" + key):
            tool.benchmark_report(
                study,
                planned,
                expected_report_bytes=_json({**report, key: None}),
                **options,
            )
    with pytest.raises(ValueError, match="comparison"):
        tool.benchmark_report(
            study,
            planned,
            assessment=saved + b" ",
            expected_plan_bytes=before,
            expected_report_bytes=_json(report),
        )
    with pytest.raises(ValueError, match="Unknown run"):
        tool.benchmark_report(
            study,
            planned,
            assessment=example_files("xy")[2],
            expected_plan_bytes=before,
        )
    snapshot = AssessmentSet.from_json(saved)
    a, b = snapshot.runs
    revised = replace(b, provenance=replace(b.provenance, bundle_id="B-new"))
    changed = replace(snapshot, runs=(a, revised)).to_json().encode()
    with pytest.raises(ValueError, match="declarations"):
        tool.benchmark_report(
            study, planned, assessment=changed, expected_plan_bytes=before
        )


def test_markdown_escapes_study_text_and_omits_private_fields():
    raw, planned, saved = example_files("ab")
    study = json.loads(raw)
    study["context"] = "Before | after\n## <b> [link](file) `name`"
    study["references"]["P1"]["basis"] = "private explanation"
    study = _json(study)
    snap = AssessmentSet.from_json(saved)
    a, b = snap.runs
    changed = replace(snap, runs=(replace(a, operation_failure="private failure"), b))
    plan = tool.benchmark_report(study, planned)
    result = tool.benchmark_report(
        study,
        planned,
        assessment=changed.to_json().encode(),
        expected_plan_bytes=_json(plan),
    )
    text = tool.render_markdown(result)
    assert "private" not in text and b"private" not in _json(result)
    assert "<b>" not in text and "\n## <b>" not in text and "[link](file)" not in text
    assert r"Before \| after" in text and "&lt;b&gt;" in text
    assert "With failures 1" in text


def test_cli_saved_replay_and_no_output_on_mismatch(tmp_path, capsys):
    study, planned, saved = example_files("costs")
    for name, data in (("study", study), ("planned", planned), ("saved", saved)):
        (tmp_path / name).write_bytes(data)
    common = [
        "--study",
        str(tmp_path / "study"),
        "--planned",
        str(tmp_path / "planned"),
        "--all-pairs",
    ]
    tool.main([*common, "--plan", "--json"])
    plan = tmp_path / "plan.json"
    plan.write_text(capsys.readouterr().out)
    replay = [
        *common,
        "--plan-report",
        str(plan),
        "--assessment",
        str(tmp_path / "saved"),
    ]
    tool.main([*replay, "--json"])
    report = tmp_path / "report.json"
    report.write_text(capsys.readouterr().out)
    tool.main(["--example", "--verify-report", str(report)])
    text = capsys.readouterr().out
    assert text.startswith("# Benchmark results") and "Recorded costs" in text
    tool.main([*replay, "--verify-report", str(report), "--json"])
    assert capsys.readouterr().out == report.read_text()
    with pytest.raises(SystemExit, match="2"):
        tool.main([*replay, "--verify-report", str(report), "--archive-costs"])
    captured = capsys.readouterr()
    assert not captured.out and "historical_costs" in captured.err


@pytest.mark.parametrize(
    "args",
    [
        [],
        ["--example", "--study", "other"],
        ["--example", "--plan", "--archive-costs"],
        ["--study", "study", "--planned", "empty", "--assessment", "saved"],
        ["--planned", "plan", "--study", "study", "--plan", "--assessment", "saved"],
        ["--example", "--snapshot", "unpaired"],
    ],
)
def test_cli_rejects_missing_or_mixed_inputs(args, capsys):
    with pytest.raises(SystemExit, match="2"):
        tool.main(args)
    assert not capsys.readouterr().out


def test_require_both_inputs_and_explicit_flags():
    study, planned, saved = example_files("xy")
    for kwargs in (dict(assessment=saved), dict(expected_plan_bytes=b"{}")):
        with pytest.raises(ValueError, match="together"):
            tool.benchmark_report(study, planned, **kwargs)
    with pytest.raises(TypeError, match="archive_costs"):
        tool.benchmark_report(study, planned, archive_costs="true")
