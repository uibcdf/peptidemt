"""Data-only study checks with the invented X/Y register."""

import json
from dataclasses import replace
from hashlib import sha256

import pytest

from devtools.assessment_coverage import declarations_sha256, example_assessment
from devtools.benchmark_examples import example_files
from devtools.benchmark_study import EXAMPLE, audit_study, main
from peptidemt import AssessmentSet


@pytest.fixture
def plan():
    return example_assessment(include_results=False)[0]


@pytest.fixture
def saved():
    return example_assessment()[0]


def test_empty_plan_and_saved_results_share_only_declarations(plan, saved):
    study = EXAMPLE.read_bytes()
    before = audit_study(study, plan)
    assert "shared" not in before
    assert not before["study_hash_checked"]
    assert before["assessment_file_sha256"] == sha256(plan).hexdigest()
    assert before["population"]["occurrences"] == 6
    assert before["population"]["unlinked"] == ["input-5"]
    assert before["population"]["reference_count"] == 4
    assert before["population"]["measured"] == 2
    assert before["population"]["outcomes"] == {
        "measured_positive": 1,
        "measured_negative": 1,
        "unlabelled": 1,
        "assumed_background": 1,
    }
    report = audit_study(
        study, saved, with_results=True, expected_study_sha256=before["study_sha256"]
    )
    assert report["study_hash_checked"]
    assert report["assessment_file_sha256"] == sha256(saved).hexdigest()
    assert report["assessment_file_sha256"] != before["assessment_file_sha256"]
    assert report["declarations_sha256"] == before["declarations_sha256"]
    assert report["population"] == before["population"]
    shared = report["shared"]
    assert shared["occurrences"] == 3
    assert shared["reference_tokens"] == {
        "R1": ["input-0", "input-1"],
        "R2": ["input-2"],
    }
    assert shared["measured"] == 1
    assert shared["measured_prior_use"] == {"R1": {"X": "training", "Y": "unknown"}}
    assert shared["measured_with_development_use"] == ["R1"]
    assert shared["measured_with_unknown_history"] == ["R1"]
    assert "Listed in" not in json.dumps(report, allow_nan=False)
    assert "row-1" not in json.dumps(report)


def test_shared_observation_cannot_create_an_occurrence_match(saved):
    snapshot = AssessmentSet.from_json(saved)
    x, y, _ = snapshot.runs
    x = replace(x, rows=tuple(r for r in x.rows if r.token == "input-0"))
    y = replace(y, rows=tuple(r for r in y.rows if r.token == "input-1"))
    partial = replace(snapshot, runs=(y, x)).to_json().encode()
    report = audit_study(EXAMPLE.read_bytes(), partial, with_results=True)
    assert report["shared"]["occurrences"] == 0
    assert report["shared"]["reference_count"] == 0
    assert report["shared"]["measured"] == 0
    assert report["population"]["measured"] == 2


def test_new_files_cannot_inherit_the_old_study_identity(plan, saved):
    study = EXAMPLE.read_bytes()
    digest = audit_study(study, plan)["study_sha256"]
    changed = study.replace(b'"training"', b'"evaluation"')
    with pytest.raises(ValueError, match="expected SHA-256"):
        audit_study(changed, saved, with_results=True, expected_study_sha256=digest)
    updated = audit_study(changed, saved, with_results=True)
    assert not updated["study_hash_checked"]
    assert updated["study_sha256"] != digest
    assert updated["shared"]["measured_with_development_use"] == []
    assert updated["shared"]["measured_with_unknown_history"] == ["R1"]


def test_no_result_data_in_planning_mode(plan, saved):
    with pytest.raises(ValueError, match="plan cannot contain"):
        audit_study(EXAMPLE.read_bytes(), saved)
    snapshot = AssessmentSet.from_json(plan)
    x, y, _ = snapshot.runs
    for change in (
        {"operation_failure": "failure"},
        {"failures": {"input-1": "failure"}},
        {
            "details": {
                "output_status": {
                    "input-1": {"value": {"status": "failed", "reason": "fixture"}}
                }
            }
        },
    ):
        source = replace(snapshot, runs=(replace(x, **change), y)).to_json().encode()
        with pytest.raises(ValueError, match="plan cannot contain"):
            audit_study(EXAMPLE.read_bytes(), source)


def test_changes_to_inputs_views_scopes_profiles_and_bundles_fail(saved):
    snapshot = AssessmentSet.from_json(saved)
    x, y, _ = snapshot.runs
    (profile,) = snapshot.profiles
    (output,) = profile.outputs
    item, *others = snapshot.inputs
    changed = replace(
        item, proposal=replace(item.proposal, context={"source": "other"})
    )
    candidates = [
        replace(snapshot, inputs=(changed, *others)),
        replace(snapshot, snapshot_id="other"),
        replace(
            snapshot,
            profiles=(
                replace(profile, outputs=(replace(output, meaning="different"),)),
            ),
        ),
        replace(snapshot, runs=(replace(x, requested_tokens=None), y)),
        replace(snapshot, runs=(replace(x, views={}), y)),
        replace(
            snapshot,
            runs=(replace(x, provenance=replace(x.provenance, bundle_id="other")), y),
        ),
    ]
    for candidate in candidates:
        with pytest.raises(ValueError, match="declarations do not match"):
            audit_study(
                EXAMPLE.read_bytes(), candidate.to_json().encode(), with_results=True
            )


@pytest.mark.parametrize(
    "edit, message",
    [
        (lambda d: d.update(schema="unknown"), "schema"),
        (lambda d: d.update(extra=True), "missing fields"),
        (lambda d: d.update(unit="row"), "unit"),
        (lambda d: d.update(missing_policy="zero"), "policy"),
        (lambda d: d.update(question=" "), "question"),
        (lambda d: d["fields"].reverse(), "declarations"),
        (lambda d: d["source"].update(version=None), "version"),
        (lambda d: d["unlinked"].clear(), "every occurrence"),
        (lambda d: d["unlinked"].update({"input-0": "second link"}), "more than once"),
        (lambda d: d["unlinked"].update({"other": "unmatched"}), "every occurrence"),
        (lambda d: d["references"]["R1"].update(outcome="unknown"), "outcome"),
        (
            lambda d: d["references"]["R2"]["links"].update({"input-2": "row-1"}),
            "conflicting",
        ),
        (lambda d: d["references"]["R1"]["prior_use"].pop("Y"), "prior use"),
        (lambda d: d["references"]["R1"]["prior_use"]["X"].update(role="safe"), "role"),
        (lambda d: d["references"]["R1"]["prior_use"]["Y"].update(basis=""), "basis"),
    ],
)
def test_ambiguous_or_untraceable_study_is_rejected(plan, edit, message):
    study = json.loads(EXAMPLE.read_bytes())
    edit(study)
    with pytest.raises(ValueError, match=message):
        audit_study(json.dumps(study).encode(), plan)


def test_duplicate_json_keys_are_not_silently_overwritten(plan):
    raw = EXAMPLE.read_bytes().replace(b'"X": {', b'"X": {}, "X": {', 1)
    with pytest.raises(ValueError, match="Duplicate JSON key"):
        audit_study(raw, plan)


def test_cli_example_and_file_replay(tmp_path, capsys, saved):
    main(["--example", "--json"])
    preview = json.loads(capsys.readouterr().out)
    path = tmp_path / "assessment.json"
    path.write_bytes(saved)
    args = [
        "--with-results",
        "--expected-study-sha256",
        preview["study_sha256"],
        "--json",
    ]
    main(["--example", *args])
    example = json.loads(capsys.readouterr().out)
    main(["--study", str(EXAMPLE), "--assessment", str(path), *args])
    assert json.loads(capsys.readouterr().out) == example
    assert path.read_bytes() == saved
    with pytest.raises(SystemExit, match="2"):
        main(["--example", "--assessment", str(path)])


def test_joint_history_counts_measured_references_once_in_each_scope(plan, saved):
    study = EXAMPLE.read_bytes()
    before = audit_study(study, plan, include_history=True)
    actual = audit_study(study, saved, with_results=True, include_history=True)
    assert actual["population"] == before["population"]
    assert actual["population"]["history"]["joint"] == [
        {
            "roles": {"X": "training", "Y": "unknown"},
            "measured_positive": 1,
            "measured_negative": 0,
        },
        {
            "roles": {"X": "unknown", "Y": "evaluation"},
            "measured_positive": 0,
            "measured_negative": 1,
        },
    ]
    assert (
        actual["shared"]["history"]["joint"]
        == actual["population"]["history"]["joint"][:1]
    )
    assert actual["shared"]["reference_tokens"]["R1"] == ["input-0", "input-1"]
    assert actual["shared"]["history"]["per_run"]["X"] == {
        "training": {"measured_positive": 1, "measured_negative": 0}
    }
    assert "tuning" not in actual["population"]["history"]["per_run"]["X"]
    assert "Listed in" not in json.dumps(actual)
    for scope in ("population", "shared"):
        actual[scope].pop("history")
    assert actual == audit_study(study, saved, with_results=True)


def test_per_run_counts_can_hide_disjoint_development_histories():
    study, planned, _ = example_files()
    data = json.loads(study)

    def history(disjoint):
        for ref_id, ref in data["references"].items():
            if ref_id == "U":
                continue
            first_half = ref_id[-1] in "12"
            for run, used in (("A", first_half), ("B", first_half != disjoint)):
                ref["prior_use"][run] = {
                    "role": "training" if used else "no_known_use",
                    "basis": "Invented use pattern",
                }
        report = audit_study(json.dumps(data).encode(), planned, include_history=True)
        return report["population"]["history"]

    same, different = history(False), history(True)
    assert same["per_run"] == different["per_run"]
    counts = {"measured_positive": 2, "measured_negative": 2}
    for roles in same["per_run"].values():
        assert roles == {"training": counts, "no_known_use": counts}
    assert same["joint"] == [
        {"roles": {"A": "no_known_use", "B": "no_known_use"}, **counts},
        {"roles": {"A": "training", "B": "training"}, **counts},
    ]
    assert different["joint"] == [
        {"roles": {"A": "no_known_use", "B": "training"}, **counts},
        {"roles": {"A": "training", "B": "no_known_use"}, **counts},
    ]


def test_history_follows_declared_run_order_and_keeps_a_third_role(plan):
    data = json.loads(EXAMPLE.read_bytes())
    data["fields"] = [["Z", "value"], ["Y", "value"], ["X", "value"]]
    data["declarations_sha256"] = declarations_sha256(
        AssessmentSet.from_json(plan), fields=data["fields"]
    )
    for ref in data["references"].values():
        ref["prior_use"]["Z"] = {"role": "tuning", "basis": "Invented tuning"}
    report = audit_study(json.dumps(data).encode(), plan, include_history=True)
    history = report["population"]["history"]
    assert list(history["per_run"]) == ["Z", "Y", "X"]
    assert history["per_run"]["Z"] == {
        "tuning": {"measured_positive": 1, "measured_negative": 1}
    }
    assert all(list(row["roles"]) == ["Z", "Y", "X"] for row in history["joint"])
    assert sum(row["measured_positive"] for row in history["joint"]) == 1


def test_history_handles_no_shared_measurements(saved):
    snapshot = AssessmentSet.from_json(saved)
    x, y, z = snapshot.runs
    source = replace(snapshot, runs=(replace(x, rows=()), y, z)).to_json().encode()
    result = audit_study(
        EXAMPLE.read_bytes(), source, with_results=True, include_history=True
    )
    assert result["shared"]["history"] == {"per_run": {"X": {}, "Y": {}}, "joint": []}


def test_history_requires_explicit_flag_and_preserves_digest_checks(plan, saved):
    study = EXAMPLE.read_bytes()
    with pytest.raises(TypeError, match="include_history"):
        audit_study(study, plan, include_history="false")
    changed = study.replace(b'"unknown"', b'"no_known_use"', 1)
    with pytest.raises(ValueError, match="expected SHA-256"):
        audit_study(
            changed,
            saved,
            with_results=True,
            include_history=True,
            expected_study_sha256=sha256(study).hexdigest(),
        )


def test_history_cli(capsys):
    main(["--example", "--history"])
    text = capsys.readouterr().out
    assert "'X'=training, 'Y'=unknown: 1 positive, 0 negative" in text
    assert "'X'=unknown, 'Y'=evaluation: 0 positive, 1 negative" in text
    main(["--example", "--history", "--with-results", "--json"])
    report = json.loads(capsys.readouterr().out)
    assert len(report["shared"]["history"]["joint"]) == 1
    assert (
        "history"
        not in audit_study(
            EXAMPLE.read_bytes(), example_assessment(include_results=False)[0]
        )["population"]
    )
