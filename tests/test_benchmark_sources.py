"""Connect the planned review to the local reader with invented, unindexed rows."""

import json
from hashlib import sha256
from pathlib import Path

import pytest
from test_evidence import _save
from test_peptide_evidence_pilot import record, source

from devtools import peptide_evidence_multisource as producer
from devtools.benchmark_examples import example_files
from devtools.benchmark_independence import main, review_independence
from devtools.benchmark_report import benchmark_report, render_markdown
from peptidemt.evidence import EvidenceSnapshot

EVIDENCE = (
    Path(__file__).resolve().parents[1]
    / "devguide/evidence/benchmark_independence_example_2026_12_27.json"
)


def _snapshot(path, revision="first"):
    # Independent fixture. Never copy the requested locators out of the study.
    documents = {
        "invented-rankings": ["P1", "P2", "N1", "N2", "P3", "N3", "P4", "N4", "U"],
        "invented-panel-records": ["entry-rules", "observation-groups"],
        "invented-method-records": ["method-a", "method-b", "disputed", "warning"],
        "bibliography": [],
        "offline": [],
    }
    special = {"bibliography": "reference_only", "offline": "unavailable"}
    sources, rows = [], []
    for name, locators in documents.items():
        sources.append(
            {
                **source(name, locators, special.get(name, "indexed")),
                "scope": "full_source"
                if name == "invented-rankings"
                else "selected_rows",
                "detail": "private coverage detail",
                "retained_records": len(locators),
                "unindexed_records": len(locators),
                "indexed_records": 0,
            }
        )
        for locator in locators:
            item = record(name, locator, None)
            item.update(match_basis=None, specimen=None)
            item["original"].update(notation="", fields={"private": revision})
            if locator == "disputed":
                item["conflict"] = "private conflict"
            if locator == "warning":
                item["catalogue_row"] = {
                    "disposition": "unindexed",
                    "issues": ["private issue"],
                }
            rows.append((len(rows) + 1, name, locator, None, producer._json(item)))
    manifest = {
        "format": producer.FORMAT,
        "inputs": {"invented": producer._digest(rows)},
        "sources": sources,
    }
    return {
        "snapshot_path": path,
        "expected_snapshot_id": _save(path, manifest, rows, []),
    }


@pytest.fixture
def snapshot(tmp_path):
    return _snapshot(tmp_path / "records.sqlite")


@pytest.fixture
def plan():
    return example_files(include_results=False)[:2]


def _check(plan, snapshot, evidence):
    return review_independence(
        *plan, **snapshot, evidence_bytes=json.dumps(evidence).encode()
    )


def test_unified_report_binds_the_original_citation_review(plan, snapshot, tmp_path):
    data = EVIDENCE.read_bytes()
    before = benchmark_report(*plan, evidence_bytes=data, **snapshot)
    saved = json.dumps(before).encode()
    result = benchmark_report(
        *plan,
        assessment=example_files()[2],
        expected_plan_bytes=saved,
        evidence_bytes=data,
        **snapshot,
    )
    assert result["independence"] == before["independence"]
    assert result["independence"]["source_check"]["citations"] == 13
    assert "found (13)" in render_markdown(result)
    assert "private" not in json.dumps(result)
    second = _snapshot(tmp_path / "other.sqlite", revision="second")
    for change in ({}, second):
        with pytest.raises(ValueError, match="plan report .*independence"):
            benchmark_report(
                *plan,
                assessment=tmp_path / "must-not-open.json",
                expected_plan_bytes=saved,
                evidence_bytes=data,
                **change,
            )


def test_pinned_citations_and_replay_are_read_only(plan, snapshot, tmp_path):
    path = snapshot["snapshot_path"]
    original = path.read_bytes()
    data = EVIDENCE.read_bytes()
    report = review_independence(*plan, evidence_bytes=data, **snapshot)
    assert report["status"] == "ready_for_review"
    assert report["source_check"] == {
        "snapshot_id": snapshot["expected_snapshot_id"],
        "citations": 13,
        "distinct_lookups": 13,
        "by_status": {"found": 13},
        "by_search_scope": {"full_source": 9, "selected_rows": 4},
    }
    prior = json.dumps(report).encode()
    assert (
        review_independence(
            *plan, evidence_bytes=data, **snapshot, expected_report_bytes=prior
        )
        == report
    )
    # Identical coverage with different contents cannot replay the original report.
    changed = _snapshot(tmp_path / "changed.sqlite", revision="second")
    for other in ({}, changed):
        with pytest.raises(ValueError, match="recomputed review"):
            review_independence(
                *plan, evidence_bytes=data, expected_report_bytes=prior, **other
            )
    assert path.read_bytes() == original
    assert b"private" not in prior and b"entry-rules" not in prior


@pytest.mark.parametrize(
    "change,reason",
    [
        ({"locator": "method-a "}, "locator_absent"),
        ({"version": "2"}, "version_absent"),
        ({"source_id": "unknown"}, "source_absent"),
        ({"source_id": "offline"}, "unavailable"),
        ({"source_id": "bibliography"}, "reference_only"),
        ({"locator": "disputed"}, "record_flagged"),
        ({"locator": "warning"}, "record_flagged"),
    ],
)
def test_citation_gap_keeps_original_finding_and_omits_private_details(
    plan, snapshot, change, reason
):
    evidence = json.loads(EVIDENCE.read_bytes())
    evidence["development"]["A"].update(change)
    report = _check(plan, snapshot, evidence)
    assert report["status"] == "incomplete" and not report["conflicts"]
    assert report["methods"]["A"]["development"] == "supports"
    gap = {"section": "development", "run": "A", "reason": reason, "count": 1}
    if reason in ("record_flagged", "locator_absent"):
        gap["search_scope"] = "selected_rows"
    assert report["gaps"] == [gap]
    assert report["source_check"]["by_status"] == {"found": 12, reason: 1}
    assert "private" not in json.dumps(report)


def test_check_unlabelled_link_before_interpreting_the_full_panel(plan, snapshot):
    study = json.loads(plan[0])
    link = study["references"]["U"]["links"]
    link[next(iter(link))] = "missing-unlabelled-row"
    raw = json.dumps(study).encode()
    evidence = json.loads(EVIDENCE.read_bytes())
    evidence["study_sha256"] = sha256(raw).hexdigest()
    report = _check((raw, plan[1]), snapshot, evidence)
    assert report["status"] == "incomplete"
    assert report["gaps"] == [
        {
            "section": "study",
            "reason": "locator_absent",
            "count": 1,
            "search_scope": "full_source",
        }
    ]
    assert report["measured"] == 8 and report["references"] == 9


def test_local_record_checks_keep_missing_findings_open(plan, snapshot):
    report = review_independence(*plan, **snapshot)
    assert report["source_check"]["by_status"] == {"found": 9}
    assert report["status"] == "incomplete"
    assert len(report["gaps"]) == 5
    bare = json.dumps(review_independence(*plan)).encode()
    with pytest.raises(ValueError, match="source_check"):
        review_independence(*plan, **snapshot, expected_report_bytes=bare)


def test_check_each_distinct_identity_once_and_preserve_conflicts(
    snapshot, monkeypatch
):
    study, planned, _ = example_files("xy", include_results=False)
    # Repeated occurrence and repeated citation across sections.
    register = json.loads(study)
    register["references"]["R1"]["links"]["input-1"] = "row-1"
    raw = json.dumps(register).encode()
    ref = {
        "source_id": "offline",
        "version": "1",
        "locator": "private",
        "finding": "contradicts",
    }
    evidence = {
        "schema": "peptidemt.dev.independence_evidence@1",
        "study_sha256": sha256(raw).hexdigest(),
        "planned_file_sha256": sha256(planned).hexdigest(),
        "selection": ref,
        "units": {**ref, "finding": "unresolved"},
        "evaluation": {"Y": {**ref, "finding": "supports"}},
    }
    lookups = []
    lookup = EvidenceSnapshot.get_record

    def observed(view, locator):
        lookups.append(locator)
        return lookup(view, locator)

    monkeypatch.setattr(EvidenceSnapshot, "get_record", observed)
    report = _check((raw, planned), snapshot, evidence)
    assert report["status"] == "conflict"
    assert {"section": "selection", "reason": "contradicts"} in report["conflicts"]
    assert {
        "section": "evaluation",
        "run": "Y",
        "reason": "unavailable",
        "count": 1,
    } in report["gaps"]
    assert {"section": "units", "reason": "unresolved"} in report["gaps"]
    assert {"section": "study", "reason": "source_absent", "count": 5} in report["gaps"]
    assert report["source_check"]["by_status"] == {"source_absent": 5, "unavailable": 3}
    assert report["source_check"]["citations"] == 8
    assert (
        report["source_check"]["distinct_lookups"]
        == len(set(lookups))
        == len(lookups)
        == 5
    )
    assert "private" not in json.dumps(report)


def test_missing_pin_wrong_pin_and_corrupt_snapshot_stop_the_review(plan, snapshot):
    for key, value in snapshot.items():
        with pytest.raises(ValueError, match="Supply both"):
            review_independence(*plan, **{key: value})
    with pytest.raises(ValueError, match="pinned evidence snapshot"):
        review_independence(
            *plan,
            snapshot_path=snapshot["snapshot_path"],
            expected_snapshot_id="0" * 64,
        )
    snapshot["snapshot_path"].write_bytes(b"private invalid bytes")
    with pytest.raises(ValueError, match="pinned evidence snapshot"):
        review_independence(*plan, **snapshot)


def test_cli_matches_function_and_rejects_unpinned_replay(
    plan, snapshot, tmp_path, capsys
):
    args = ["--example", "ab", "--evidence", str(EVIDENCE)]
    pins = [
        "--snapshot",
        str(snapshot["snapshot_path"]),
        "--expected-snapshot-id",
        snapshot["expected_snapshot_id"],
    ]
    main([*args, *pins, "--json"])
    output = capsys.readouterr().out
    assert json.loads(output) == review_independence(
        *plan, evidence_bytes=EVIDENCE.read_bytes(), **snapshot
    )
    previous = tmp_path / "saved.json"
    previous.write_text(output, encoding="utf-8")
    verify = ["--verify-report", str(previous)]
    main([*args, *pins, *verify])
    summary = capsys.readouterr().out
    assert (
        "13 citations, 13 distinct lookups" in summary
        and "saved report matches" in summary
    )
    assert "private" not in summary and "method-a" not in summary
    evidence = json.loads(EVIDENCE.read_bytes())
    evidence["units"]["locator"] = "absent-private-locator"
    partial = tmp_path / "partial.json"
    partial.write_text(json.dumps(evidence), encoding="utf-8")
    main([*args[:-1], str(partial), *pins])
    summary = capsys.readouterr().out
    assert "units in selected_rows | locator_absent (1)" in summary
    assert "private" not in summary
    for extras in (verify, pins[:2], pins[2:]):
        with pytest.raises(SystemExit, match="2"):
            main([*args, *extras])
        assert not capsys.readouterr().out
