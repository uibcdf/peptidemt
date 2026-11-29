"""Exercise multi-source assembly and coverage with invented source records."""

import csv
import hashlib
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path

import pytest
from test_peptide_evidence_pilot import (
    identity,
    measurement,
    observation,
    record,
    source,
)

from devtools import cppsite3_evidence_index as catalogue
from devtools import peptide_evidence_multisource as tool
from devtools import peptide_evidence_pilot as receiving


@pytest.fixture
def inputs(tmp_path, monkeypatch):
    csv_path = tmp_path / "source.csv"
    native = dict.fromkeys(catalogue.FIELDS, "NA")
    native.update(id="8", pepseq="MNPQ", len="4", pid="0", pepnam="invented")
    raw = {**native, "id": "2", "pepseq": "m\x02", "len": "0"}
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, catalogue.FIELDS)
        writer.writeheader()
        writer.writerows([native, raw])
    monkeypatch.setattr(
        catalogue,
        "SOURCE",
        {
            **catalogue.SOURCE,
            "commit": "1",
            "sha256": hashlib.sha256(csv_path.read_bytes()).hexdigest(),
        },
    )
    monkeypatch.setattr(
        catalogue,
        "EXPECTED_COVERAGE",
        {
            "literal_indexable": 1,
            "retained_without_literal_index_key": 1,
        },
    )
    cpp = catalogue.build(csv_path, tmp_path / "cpp")
    monkeypatch.setattr(tool, "CPPSITE3_SNAPSHOT", cpp["snapshot"])

    subject = record("study", "actual-specimen", "AQVT", "fit")
    supplement = record("study", "linked-view", "MNPQ", "fit")
    derivative = record("cppsite3", "8", "MNPQ", "fit")
    derivative["original"] = {"name": "invented", "notation": "MNPQ", "fields": native}
    data = {
        "sources": [
            source("study", ["actual-specimen", "linked-view"]),
            {**source("cppsite3", ["8"]), "sha256": catalogue.SOURCE["sha256"]},
        ],
        "payload": {
            "records": [subject, supplement, derivative],
            "observations": [
                observation(
                    "fit",
                    identity("study", "actual-specimen"),
                    "uptake fit",
                    [measurement("Vmax", "0.80", None)],
                )
            ],
        },
    }
    return Path(cpp["path"]), data, raw, tmp_path


def reviewed_fixture(data, directory, monkeypatch):
    candidate = receiving._encode(data)
    envelope = {
        "schema": receiving.REVIEWED_SNAPSHOT_SCHEMA,
        "candidate": candidate.decode(),
        "source_sha256": receiving._REVIEWED_SOURCE_SHA256,
    }
    raw = receiving._encode(envelope)
    digest = hashlib.sha256(raw).hexdigest()
    path = directory / f"{digest}.json"
    path.write_bytes(raw)
    monkeypatch.setattr(
        receiving, "_REVIEWED_CANDIDATE_SHA256", hashlib.sha256(candidate).hexdigest()
    )
    monkeypatch.setattr(tool, "CURATED_SNAPSHOT", digest)
    return path


def test_source_selection_and_shared_observation(inputs, monkeypatch):
    cpp, data, _, directory = inputs
    curated = reviewed_fixture(data, directory, monkeypatch)
    path = tool.build(cpp, curated, directory / "store")["path"]
    lookup = tool.lookup(path, "MNPQ")
    assert [row["locator"] for row in lookup["hits"]] == ["8", "linked-view"]
    (observed,) = lookup["observations"]
    assert observed["subject"]["locator"] == "actual-specimen"
    assert observed["reported_specimen"]["chemistry"]["c_terminus"] == "amide"
    assert observed["measurements"][0]["unit"] is None
    assert [row["source"] for row in observed["matched_records"]] == [
        "cppsite3",
        "study",
    ]
    assert tool.lookup(path, "MNPQ", ["study", "cppsite3@1", "cppsite3"]) == lookup

    filtered = tool.lookup(path, "MNPQ", ["cppsite3", "study@2", "absent"])
    assert filtered["hits"] == lookup["hits"][:1]
    assert filtered["observations"] == []
    (reference,) = filtered["observation_references"]
    assert reference == {
        "id": "fit",
        "subject": observed["subject"],
        "matched_records": observed["matched_records"][:1],
    }
    cpp_scope, version_absent, source_absent = filtered["coverage"]
    assert cpp_scope["scope"] == "full_source"
    assert cpp_scope["hit_count"] == 1 and cpp_scope["unindexed_records"] == 1
    assert (
        version_absent["reason"] == "version_absent"
        and "hit_count" not in version_absent
    )
    assert (
        source_absent["reason"] == "source_absent" and "hit_count" not in source_absent
    )
    assert tool.lookup(path, "MNPQ", ["study@2"])["hits"] == []
    empty = tool.lookup(path, "ACDE", ["study"])
    assert empty["hits"] == []
    assert empty["coverage"][0]["scope"] == "selected_rows"
    assert empty["coverage"][0]["hit_count"] == 0


def test_unindexed_query_replay_and_atomic_reuse(inputs, monkeypatch):
    cpp, data, raw, directory = inputs
    curated = reviewed_fixture(data, directory, monkeypatch)
    store = directory / "store"
    with ThreadPoolExecutor(max_workers=2) as executor:
        builds = list(executor.map(lambda _: tool.build(cpp, curated, store), range(2)))
    assert {item["publication"] for item in builds} == {"created", "reused"}
    (path,) = store.iterdir()
    before = tool.get_record(path, "cppsite3@1", "2")
    assert before["record"]["sequence"] is None
    assert before["record"]["original"]["fields"] == raw
    assert tool.get_record(path, "cppsite3@2", "2")["record"] is None
    cpp.unlink()
    curated.unlink()
    replay = directory / path.name
    replay.write_bytes(path.read_bytes())
    assert tool.get_record(replay, "cppsite3@1", "2") == before


@pytest.mark.parametrize("mutation", ["locator", "fields", "observation"])
def test_failed_assembly_preserves_existing_snapshot(inputs, monkeypatch, mutation):
    cpp, data, _, directory = inputs
    curated = reviewed_fixture(data, directory, monkeypatch)
    store = directory / "store"
    path = Path(tool.build(cpp, curated, store)["path"])
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    derivative = data["payload"]["records"][-1]
    if mutation == "locator":
        derivative["locator"] = "missing"
        data["sources"][1]["locators"] = ["missing"]
        message = "locators absent"
    elif mutation == "fields":
        derivative["original"]["fields"]["chiral"] = "changed"
        message = "differs from the native row"
    else:
        derivative["observations"][0]["id"] = "missing"
        message = "Broken observation reference"
    changed = reviewed_fixture(data, directory, monkeypatch)
    with pytest.raises(ValueError, match=message):
        tool.build(cpp, changed, store)
    assert list(store.iterdir()) == [path]
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest


def test_bad_requests_and_logical_snapshot_mutation_fail(inputs, monkeypatch):
    cpp, data, _, directory = inputs
    curated = reviewed_fixture(data, directory, monkeypatch)
    path = tool.build(cpp, curated, directory / "store")["path"]
    with pytest.raises(tool.MultiSourceError, match="uppercase canonical"):
        tool.lookup(path, "mnpq")
    with pytest.raises(tool.MultiSourceError, match="nonempty source selection"):
        tool.lookup(path, "MNPQ", [])
    with pytest.raises(tool.MultiSourceError, match="Invalid source selector"):
        tool.lookup(path, "MNPQ", ["cppsite3@"])
    with closing(sqlite3.connect(path)) as conn, conn:
        conn.execute("UPDATE records SET sequence = 'ACDE' WHERE locator = '8'")
    with pytest.raises(tool.MultiSourceError, match="Snapshot content digest mismatch"):
        tool.lookup(path, "MNPQ")
