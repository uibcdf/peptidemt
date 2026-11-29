"""Exercise the public snapshot reader with invented evidence."""

import shutil
import sqlite3
from contextlib import closing

import pytest
from test_peptide_evidence_pilot import (
    identity,
    measurement,
    observation,
    record,
    source,
)

from devtools import peptide_evidence_multisource as producer
from peptidemt.evidence import (
    EvidenceSnapshotError,
    RecordRef,
    SourceRef,
    open_snapshot,
)


def _save(path, manifest, rows, observations):
    manifest = {**manifest, "content_sha256": producer._digest((rows, observations))}
    snapshot_id = producer._digest(manifest)
    with closing(sqlite3.connect(path)) as conn, conn:
        conn.executescript(producer.SCHEMA)
        conn.execute(
            "INSERT INTO snapshot VALUES (?, ?)",
            (snapshot_id, producer._json(manifest)),
        )
        conn.executemany("INSERT INTO records VALUES (?, ?, ?, ?, ?)", rows)
        conn.executemany("INSERT INTO observations VALUES (?, ?)", observations)
    return snapshot_id


@pytest.fixture
def invented(tmp_path):
    primary = record("study", "primary", "AQVT", "response")
    derivative = record("catalogue", "first", "MNPQ", "response")
    derivative["annotations"] = [
        {
            "label": "reported receptor agonism",
            "function": "neuropeptide",
            "context": {"assay": "invented"},
        }
    ]
    other = record("catalogue", "second", "MNPQ")
    other["specimen"]["chemistry"]["c_terminus"] = "free acid"
    flagged = record("catalogue", "third", "MNPQ")
    flagged.update(specimen=None, conflict="Invented name and sequence conflict")
    flagged["catalogue_row"] = {
        "issues": ["sequence_name_conflict"],
        "disposition": "literal_indexable_flagged",
    }
    unindexed = record("catalogue", "raw", "MNPQ")
    unindexed.update(sequence=None, match_basis=None)
    unindexed["original"]["notation"] = "m\x02"
    items = [derivative, other, flagged, unindexed, primary]
    rows = [
        (
            ordinal,
            item["source"],
            item["locator"],
            item["sequence"],
            producer._json(item),
        )
        for ordinal, item in enumerate(items, 1)
    ]
    assay = observation(
        "response",
        identity("study", "primary"),
        "response",
        [measurement("rate", "0.015", None, ">")],
    )
    observations = [(assay["id"], producer._json(assay))]

    catalogue = {
        **source("catalogue", ["first", "second", "third", "raw"]),
        "scope": "full_source",
        "retained_records": 4,
        "indexed_records": 3,
        "unindexed_records": 1,
    }
    study = {
        **source("study", ["primary"]),
        "scope": "selected_rows",
        "retained_records": 1,
        "indexed_records": 1,
        "unindexed_records": 0,
    }
    no_rows = {"retained_records": 0, "indexed_records": 0, "unindexed_records": 0}
    citations = {**source("citation", [], "reference_only"), **no_rows}
    offline = {**source("offline", [], "unavailable"), **no_rows}
    manifest = {
        "format": producer.FORMAT,
        "inputs": {"invented": "a" * 64},
        "sources": [catalogue, study, citations, offline],
    }
    path = tmp_path / "snapshot.sqlite"
    snapshot_id = _save(path, manifest, rows, observations)
    return path, snapshot_id, manifest, rows, observations


def test_open_query_source_selection_and_shared_observation(invented):
    path, snapshot_id, *_ = invented
    with open_snapshot(path, expected_id=snapshot_id) as snapshot:
        assert snapshot.id == snapshot_id and snapshot.format_version == 1
        assert snapshot.manifest["inputs"] == {"invented": "a" * 64}
        result = snapshot.lookup("MNPQ")
        assert result.snapshot_id == snapshot_id and result.requested_sources is None
        assert [item.state for item in result.coverage] == [
            "searched",
            "searched",
            "reference_only",
            "unavailable",
        ]
        assert [item.hit_count for item in result.coverage] == [3, 0, None, None]
        assert result.coverage[0].scope == "full_source"
        assert result.coverage[0].metadata["unindexed_records"] == 1
        assert result.coverage[2].metadata["citation"] == "Invented study citation"

        first, second, conflict = result.hits
        assert first.annotations[0]["function"] == "neuropeptide"
        assert first.specimen["chemistry"]["c_terminus"] == "amide"
        assert second.specimen["chemistry"]["c_terminus"] == "free acid"
        assert conflict.specimen is None and not conflict.annotations
        assert conflict.issues == ("sequence_name_conflict",)
        assert snapshot.get_record(conflict.ref).record == conflict
        (observed,) = result.observations
        assert observed.subject == RecordRef("study", "1", "primary")
        assert observed.measurements[0] == {
            "quantity": "rate",
            "value": "0.015",
            "comparator": ">",
            "unit": None,
            "raw": ">0.015",
        }
        assert observed.matched_records[0].ref == first.ref
        assert observed.reported_specimen["chemistry"]["c_terminus"] == "amide"
        assert not result.observation_references

        requested = (
            SourceRef("study", "2"),
            SourceRef("catalogue"),
            SourceRef("catalogue", "1"),
            SourceRef("absent"),
        )
        partial = snapshot.lookup("MNPQ", sources=requested)
        assert partial.requested_sources == requested
        assert partial.hits == result.hits and not partial.observations
        assert [item.reason for item in partial.coverage] == [
            None,
            "version_absent",
            "source_absent",
        ]
        assert partial.coverage[1].hit_count is None
        (reference,) = partial.observation_references
        assert reference.subject == observed.subject
        assert reference.matched_records == observed.matched_records
        assert not hasattr(reference, "measurements")

        empty = snapshot.lookup("ACDE", sources=[SourceRef("study")])
        assert (
            empty.coverage[0].scope == "selected_rows"
            and empty.coverage[0].hit_count == 0
        )
        assert not empty.hits and not empty.observations

    assert result.hits[0].original["notation"] == "MNPQ"
    with pytest.raises(TypeError):
        first.specimen["chemistry"]["c_terminus"] = "changed"
    with pytest.raises(RuntimeError, match="closed"):
        snapshot.lookup("MNPQ")


def test_native_locator_replays_from_renamed_copy(invented, tmp_path):
    path, snapshot_id, *_ = invented
    copy = tmp_path / "copy with spaces %.sqlite3"
    shutil.copyfile(path, copy)
    with (
        open_snapshot(path) as first,
        open_snapshot(copy, expected_id=snapshot_id) as replay,
    ):
        ref = RecordRef("catalogue", "1", "raw")
        item = replay.get_record(ref)
        assert item == first.get_record(ref) and item.status == "found"
        assert item.coverage.hit_count == 1
        assert (
            item.record.sequence is None
            and item.record.index_disposition == "unindexed"
        )
        assert item.record.original["notation"] == "m\x02"
        assert (
            replay.get_record(RecordRef("catalogue", "1", "missing")).status
            == "locator_absent"
        )
        assert (
            replay.get_record(RecordRef("catalogue", "2", "raw")).status
            == "unavailable"
        )
        assert (
            replay.get_record(RecordRef("citation", "1", "raw")).status
            == "reference_only"
        )


def test_invalid_requests_and_artifacts(invented, tmp_path):
    path, _, manifest, rows, observations = invented
    with open_snapshot(path) as snapshot:
        with pytest.raises(ValueError, match="uppercase canonical"):
            snapshot.lookup("mnpq")
        with pytest.raises(ValueError, match="nonempty source"):
            snapshot.lookup("MNPQ", sources=[])
        with pytest.raises(TypeError, match="SourceRef"):
            snapshot.lookup("MNPQ", sources=["catalogue"])
        with pytest.raises(TypeError, match="RecordRef"):
            snapshot.get_record("raw")
    with pytest.raises(EvidenceSnapshotError, match="identity mismatch"):
        open_snapshot(path, expected_id="f" * 64)
    missing = tmp_path / "missing.sqlite3"
    with pytest.raises(EvidenceSnapshotError, match="Cannot open"):
        open_snapshot(missing)
    assert not missing.exists()

    future = tmp_path / "future.sqlite3"
    _save(
        future,
        {**manifest, "format": "peptidemt.multisource_evidence_sqlite@2"},
        rows,
        observations,
    )
    with pytest.raises(
        EvidenceSnapshotError, match="Unsupported evidence snapshot format"
    ):
        open_snapshot(future)
    invalid = tmp_path / "invalid.sqlite3"
    _save(invalid, manifest, rows, [])
    with pytest.raises(EvidenceSnapshotError, match="Unknown observation link"):
        open_snapshot(invalid)


def test_view_holds_verification_transaction_until_close(invented):
    path, _, *_ = invented
    with (
        open_snapshot(path) as snapshot,
        closing(sqlite3.connect(path, timeout=0)) as writer,
    ):
        writer.execute("UPDATE records SET sequence = 'ACDE' WHERE locator = 'first'")
        with pytest.raises(sqlite3.OperationalError, match="locked"):
            writer.commit()
        writer.rollback()
        assert len(snapshot.lookup("MNPQ").hits) == 3
    with closing(sqlite3.connect(path, timeout=0)) as writer, writer:
        writer.execute("UPDATE records SET sequence = 'ACDE' WHERE locator = 'first'")
    with pytest.raises(EvidenceSnapshotError, match="content digest mismatch"):
        open_snapshot(path)
