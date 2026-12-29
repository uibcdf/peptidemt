"""Exercise the coverage audit with invented, saved assessments only."""

import json
from dataclasses import replace
from hashlib import sha256

import pytest

from devtools.assessment_coverage import assessment_coverage, example_assessment, main
from peptidemt import (
    AssessmentSet,
    OutputDefinition,
    ProviderRow,
    compose_assessments,
)


@pytest.fixture
def snapshot():
    return AssessmentSet.from_json(example_assessment()[0])


def test_overlap_with_repeats_reordered_rows_and_different_gaps(snapshot):
    raw, fields = example_assessment()
    report = assessment_coverage(raw, fields=fields)
    assert report["source_sha256"] == sha256(raw).hexdigest()
    assert report["occurrences"] == report["passed_any"] == 6
    assert report["requested_all"] == 5
    assert report["passed_all"] == 2
    assert [s["passed"] for s in report["runs"].values()] == [4, 4, 4]
    assert report["pairs"] == [
        {"runs": ["X", "Y"], "requested_both": 5, "passed_both": 3},
        {"runs": ["X", "Z"], "requested_both": 5, "passed_both": 3},
        {"runs": ["Y", "Z"], "requested_both": 6, "passed_both": 2},
    ]
    assert report["declared_sequences"] == {
        "input-0": "incomplete",
        "input-1": "incomplete",
    }
    records = report["records"]
    assert list(records) == [item.token for item in snapshot.inputs]
    assert records["input-0"]["X"]["row_indices"] == [3]
    assert records["input-0"]["X"]["passes_checks"]  # zero is a value
    assert records["input-5"]["X"]["issues"] == ["not_requested"]
    assert records["input-4"]["X"]["issues"] == ["reported_failure"]
    assert records["input-5"]["Y"]["issues"] == ["missing_provider_row"]
    assert records["input-3"]["Y"]["status"] == "abstained"
    assert report["runs"]["Y"]["status_counts"] == {"abstained": 1}
    assert records["input-2"]["Z"]["row_indices"] == [2, 3]
    assert records["input-4"]["Z"]["issues"] == ["missing_provider_row"]
    assert report["runs"]["Z"]["issue_counts"] == {
        "duplicate_provider_rows": 1,
        "missing_provider_row": 1,
    }
    assert report["runs"]["Z"]["provider_rows"] == 6
    assert report["runs"]["Z"]["returned"] == 5
    assert report == assessment_coverage(snapshot.to_json().encode(), fields=fields)


def test_only_named_fields_and_runs_contribute(snapshot):
    x, y, _ = snapshot.runs
    other = OutputDefinition("other", "extra", "Other field")
    profile = replace(
        snapshot.profiles[0], outputs=(*snapshot.profiles[0].outputs, other)
    )
    y = replace(
        y,
        rows=(
            ProviderRow("input-0", {"raw": None, "extra": 0}),
            ProviderRow("input-1", {"raw": 0, "extra": "invalid"}),
            ProviderRow("input-2", {"raw": 1}),
            ProviderRow("input-3", {"raw": 1, "extra": 2}),
        ),
    )
    combined = compose_assessments(
        [
            (replace(snapshot, profiles=(profile,)), ("X", "Z")),
            (replace(snapshot, profiles=(profile,), runs=(y,)), ("Y",)),
        ],
        snapshot_id="combined",
    )
    raw = combined.to_json().encode()
    report = assessment_coverage(raw, fields=[("Y", "other"), ("X", "value")])
    assert list(report["runs"]) == ["Y", "X"]
    assert report["runs"]["Y"]["issue_counts"] == {
        "missing_native_field": 1,
        "invalid_numeric_value": 1,
        "missing_provider_row": 2,
    }
    assert list(report["declared_sequences"]) == ["input-0", "input-3"]
    report = assessment_coverage(raw, fields=[("Y", "value"), ("X", "value")])
    assert list(report["declared_sequences"]) == ["input-1", "input-2"]
    assert report["records"]["input-3"]["Y"]["status"] == "abstained"
    assert report["records"]["input-0"]["Y"]["issues"] == ["unavailable_native_value"]


def test_scope_failures_unknown_rows_and_private_detail(snapshot):
    x, y, z = snapshot.runs
    x = replace(
        x,
        rows=x.rows + (ProviderRow("input-5", {"raw": 0}), ProviderRow("unknown", {})),
    )
    y = replace(y, operation_failure="private diagnostic")
    z = replace(z, requested_tokens=(), rows=())
    source = replace(snapshot, runs=(x, y, z)).to_json().encode()
    report = assessment_coverage(source, fields=example_assessment()[1])
    assert report["runs"]["X"]["unmatched_row_indices"] == [5]
    assert report["records"]["input-5"]["X"]["issues"] == [
        "not_requested",
        "unrequested_provider_row",
    ]
    assert report["runs"]["X"]["passed"] == 4
    assert report["runs"]["Y"]["operation_failed"]
    assert report["runs"]["Y"]["issue_counts"]["operation_failure"] == 6
    assert report["runs"]["Y"]["passed"] == 0
    assert report["runs"]["Z"]["requested"] == 0
    assert report["passed_all"] == report["requested_all"] == 0
    assert report["declared_sequences"] == {}
    encoded = json.dumps(report, allow_nan=False)
    for private in (
        "private diagnostic",
        "Fixture failure",
        "Fixture abstention",
        "repeat",
    ):
        assert private not in encoded


def test_text_comparison_is_separate_from_receiving_and_omits_sequences(snapshot):
    x, y, _ = snapshot.runs

    def with_views(run, texts):
        views = dict(run.views)
        for token, text in zip(views, texts):
            views[token] = {"sequence": text, "correspondence": "fixture"}
        return replace(run, views=views)

    x = with_views(x, ["same-private", "first-private"])
    y = with_views(y, ["same-private", "second-private"])
    source = replace(snapshot, runs=(x, y)).to_json().encode()
    report = assessment_coverage(source, fields=[("X", "value"), ("Y", "value")])
    assert report["passed_all"] == 3
    assert report["declared_sequences"] == {
        "input-0": "same_text",
        "input-1": "different",
        "input-2": "incomplete",
    }
    assert "-private" not in json.dumps(report)


def test_empty_pool_and_legacy_profile(snapshot):
    profile = replace(snapshot.profiles[0], version=1)
    runs = tuple(
        replace(r, rows=(), views={}, failures={}, requested_tokens=None, details={})
        for r in snapshot.runs
    )
    source = AssessmentSet("empty", (), (profile,), runs).to_json().encode()
    report = assessment_coverage(source, fields=example_assessment()[1])
    assert report["occurrences"] == report["passed_all"] == report["passed_any"] == 0
    assert not report["records"]
    assert report["runs"]["X"]["profile_version"] == 1


def test_full_size_invented_matrix_can_have_no_global_overlap(
    snapshot, tmp_path, capsys
):
    # Each run omits one occurrence. Every pair overlaps, but the 21 runs
    # taken together have no single occurrence with a result from everyone.
    profile = replace(snapshot.profiles[0], version=1)
    source = snapshot.runs[1]
    rows = tuple(ProviderRow(item.token, {"raw": 0}) for item in snapshot.inputs)
    runs = tuple(
        replace(
            source,
            run_id=f"run-{i}",
            rows=tuple(row for j, row in enumerate(rows) if j != i % len(rows)),
            details={},
        )
        for i in range(21)
    )
    raw = replace(snapshot, profiles=(profile,), runs=runs).to_json().encode()
    fields = [(run.run_id, "value") for run in reversed(runs)]
    report = assessment_coverage(raw, fields=fields)
    assert len(report["pairs"]) == 210
    assert {pair["passed_both"] for pair in report["pairs"]} == {4, 5}
    assert report["passed_all"] == 0
    path = tmp_path / "many.json"
    path.write_bytes(raw)
    main([str(path), *(arg for pair in fields for arg in ("--field", *pair))])
    text = capsys.readouterr().out
    assert "[1] 'run-20'" in text
    matrix = text.split("(run numbers)\n")[1].split("Requested by all")[0].splitlines()
    assert len(matrix) == 22
    assert list(map(int, matrix[0].split())) == list(range(1, 22))
    for i, line in enumerate(matrix[1:]):
        assert list(map(int, line.split())) == [
            i + 1,
            *(5 if (i - j) % 6 == 0 else 4 for j in range(21)),
        ]


@pytest.mark.parametrize(
    "fields, message",
    [
        ([], "at least two"),
        ([("X", "value")], "at least two"),
        ([("X", "value")] * 2, "one output per run"),
        ([("unknown", "value")], "Unknown run"),
        ([("X", "absent")], "Unknown output"),
        (["XY"], "pairs"),
    ],
)
def test_refuses_unresolved_comparisons(fields, message):
    with pytest.raises(ValueError, match=message):
        assessment_coverage(example_assessment()[0], fields=fields)


@pytest.mark.parametrize("version", [None, 99])
def test_rejects_missing_or_uncheckable_profiles(snapshot, version):
    profiles = (replace(snapshot.profiles[0], version=version),) if version else ()
    source = replace(snapshot, profiles=profiles).to_json().encode()
    with pytest.raises(ValueError, match="Cannot check profile"):
        assessment_coverage(source, fields=example_assessment()[1])


def test_cli_reads_exact_bytes_and_keeps_the_input(tmp_path, capsys):
    main(["--example"])
    assert "Passed any: 6    Passed all: 2" in capsys.readouterr().out
    raw, fields = example_assessment()
    path = tmp_path / "saved.json"
    path.write_bytes(raw + b"\n")
    main([str(path), "--field", "X", "value", "--field", "Y", "value", "--json"])
    report = json.loads(capsys.readouterr().out)
    assert report == assessment_coverage(raw + b"\n", fields=fields[:2])
    assert report["source_sha256"] != sha256(raw).hexdigest()
    assert path.read_bytes() == raw + b"\n"
    with pytest.raises(SystemExit, match="2"):
        main(["--example", "--field", "X", "value"])
