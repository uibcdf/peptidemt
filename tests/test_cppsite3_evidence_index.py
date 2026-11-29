"""Exercise full-source import and exact lookup with small invented CSV files."""

import csv
import hashlib
import importlib.util
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "devtools/cppsite3_evidence_index.py"
SPEC = importlib.util.spec_from_file_location("cppsite3_evidence_index", SCRIPT)
tool = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tool)


def row(native_id, sequence, length, **changes):
    fields = dict.fromkeys(tool.FIELDS, "NA")
    fields.update(id=native_id, pepseq=sequence, len=length, pid="0", pepnam="invented")
    fields.update(changes)
    return fields


def write_source(path, data, monkeypatch, *, header=None):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(tool.FIELDS if header is None else header)
        writer.writerows([record[field] for field in tool.FIELDS] for record in data)
    monkeypatch.setattr(
        tool,
        "SOURCE",
        {**tool.SOURCE, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()},
    )


@pytest.fixture
def source(tmp_path, monkeypatch):
    path = tmp_path / "invented.csv"
    exact = row("8", "MNPQ", "4", upef="invented annotation")
    duplicate = {**exact, "id": "3"}
    flagged = row("5", "MNPQ", "3")
    raw = row("9", "mn\r\x02", "0", upef='quoted, "invented"\r\nsecond line')
    zero_length = row("10", "AQVT", "0")
    rows = [exact, duplicate, flagged, raw, zero_length]
    write_source(path, rows, monkeypatch)
    monkeypatch.setattr(
        tool,
        "EXPECTED_COVERAGE",
        {
            "literal_indexable": 3,
            "literal_indexable_flagged": 1,
            "retained_without_literal_index_key": 1,
        },
    )
    return path, rows, tmp_path / "index"


def test_exact_lookup_preserves_order_and_original_rows(source):
    path, rows, store = source
    index = tool.build(path, store)
    result = tool.lookup(index["path"], "MNPQ")
    assert result["manifest"]["source_records"] == 5
    assert result["manifest"]["indexed_records"] == 4
    assert [hit["id"] for hit in result["hits"]] == ["8", "3", "5"]
    assert [hit["original"] for hit in result["hits"]] == rows[:3]
    assert result["hits"][2]["issues"] == ["reported_length_differs_from_literal"]
    assert tool.lookup(index["path"], "ACDE")["hits"] == []


def test_source_id_reads_unindexed_and_missing_metadata(source):
    path, rows, store = source
    index = tool.build(path, store)
    result = tool.get_record(index["path"], "9")["record"]
    assert result["original"] == rows[3]
    assert result["literal_sequence_key"] is None
    assert result["disposition"] == "retained_without_literal_index_key"
    assert "sequence_has_control_character" in result["qualifiers"]
    zero = tool.get_record(index["path"], "10")["record"]
    assert zero["literal_sequence_key"] == rows[4]["pepseq"]
    assert "reported_length_zero" in zero["qualifiers"]
    assert tool.get_record(index["path"], "100")["record"] is None
    with pytest.raises(tool.EvidenceIndexError, match="positive decimal source ID"):
        tool.get_record(index["path"], "' OR TRUE")
    with pytest.raises(tool.EvidenceIndexError, match="uppercase canonical"):
        tool.lookup(index["path"], "mnpq")


def test_concurrent_publication_and_replay_without_source(source):
    path, _, store = source
    with ThreadPoolExecutor(max_workers=2) as executor:
        first, second = executor.map(lambda _: tool.build(path, store), range(2))
    assert first["snapshot"] == second["snapshot"]
    assert {first["publication"], second["publication"]} == {"created", "reused"}
    assert list(store.iterdir()) == [Path(first["path"])]
    before = tool.lookup(first["path"], "MNPQ")
    path.unlink()
    assert tool.verify(first["path"])["snapshot"] == first["snapshot"]
    assert tool.lookup(first["path"], "MNPQ") == before


def test_source_mutation_preserves_materialized_snapshot(source):
    path, _, store = source
    index = tool.build(path, store)
    snapshot = Path(index["path"])
    before = snapshot.read_bytes()
    path.write_bytes(path.read_bytes() + b"\n")
    with pytest.raises(tool.EvidenceIndexError, match="source digest mismatch"):
        tool.build(path, store)
    assert list(store.iterdir()) == [snapshot]
    assert snapshot.read_bytes() == before


@pytest.mark.parametrize(
    ("malformation", "diagnostic"),
    [
        ("header", "Unexpected CPPsite3 CSV header"),
        ("duplicate", "Duplicate source ID"),
        ("id", "Invalid source ID"),
        ("omission", "Source coverage differs"),
    ],
)
def test_invalid_rows_stop_before_creating_store(
    source, monkeypatch, malformation, diagnostic
):
    path, rows, store = source
    header = None
    if malformation == "header":
        header = tool.FIELDS[:-1]
    elif malformation == "duplicate":
        rows.append(rows[0])
    elif malformation == "id":
        rows[0]["id"] = ""
    else:
        rows.pop()
    write_source(path, rows, monkeypatch, header=header)
    with pytest.raises(tool.EvidenceIndexError, match=diagnostic):
        tool.build(path, store)
    assert not store.exists()


def test_verification_refuses_changed_stored_records(source):
    path, _, store = source
    index = tool.build(path, store)
    snapshot = Path(index["path"])
    with closing(sqlite3.connect(snapshot)) as conn, conn:
        conn.execute("UPDATE records SET native = '[]' WHERE ordinal = 1")
    with pytest.raises(tool.EvidenceIndexError, match="Stored records digest mismatch"):
        tool.verify(snapshot)
    with pytest.raises(tool.EvidenceIndexError, match="Stored records digest mismatch"):
        tool.build(path, store)
    assert list(store.iterdir()) == [snapshot]
