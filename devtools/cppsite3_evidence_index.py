"""Build and query the frozen CPPsite3 SQLite developer index."""

import argparse
import csv
import hashlib
import io
import json
import os
import re
import sqlite3
import sys
from collections import Counter
from contextlib import closing, contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory

FORMAT = "peptidemt.cppsite3_sqlite@1"
SOURCE = {
    "id": "cppsite3",
    "commit": "f6cccf8b316720c43fbcbeee172c3db8fc512b35",
    "sha256": "bac2e83f4f0d4ca95ee3f4d7d4cae65b9446ad1f3c912bc18ff76deedfb3751c",
    "file": "cppsite3_main1.csv",
    "citation": "https://doi.org/10.1016/j.drudis.2025.104421",
    "reuse_notice": "MIT metadata retained with the source. Local developer index.",
}
FIELDS = (
    "id",
    "pid",
    "pepseq",
    "pepnam",
    "chiral",
    "linear",
    "source",
    "cat",
    "subcellocal",
    "ntermod",
    "ctermod",
    "chmod",
    "upef",
    "proupmech",
    "ivv",
    "cellline",
    "ivmodel",
    "cargo",
    "pat",
    "len",
)
EXPECTED_COVERAGE = {
    "literal_indexable": 4850,
    "literal_indexable_flagged": 7,
    "retained_without_literal_index_key": 1931,
}
MAX_SOURCE_BYTES = 2 * 1024 * 1024
CANONICAL = re.compile(r"[ACDEFGHIKLMNPQRSTVWY]+").fullmatch
POSITIVE = re.compile(r"[1-9][0-9]*").fullmatch
PENETRATIN = "RQIKIWFQNRRMKWKK"
ROW_FIELDS = "ordinal, native_id, sequence_key, disposition, issues, qualifiers, native"
SCHEMA = """
CREATE TABLE snapshot (identity TEXT PRIMARY KEY, manifest TEXT NOT NULL);
CREATE TABLE records (
    ordinal INTEGER PRIMARY KEY,
    native_id TEXT NOT NULL UNIQUE,
    sequence_key TEXT,
    disposition TEXT NOT NULL,
    issues TEXT NOT NULL,
    qualifiers TEXT NOT NULL,
    native TEXT NOT NULL
);
CREATE INDEX records_exact_sequence ON records(sequence_key, ordinal)
    WHERE sequence_key IS NOT NULL;
"""


class EvidenceIndexError(ValueError):
    """A CPPsite3 source, index or query failed receiving."""


def _require(condition, message):
    if not condition:
        raise EvidenceIndexError(message)


def _json(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def _digest(value):
    return hashlib.sha256(value).hexdigest()


def _logical_digest(rows):
    digest = hashlib.sha256()
    for row in rows:
        digest.update((_json(row) + "\n").encode())
    return digest.hexdigest()


def _notation_qualifier(sequence):
    if not sequence.strip():
        return "blank_or_whitespace_only"
    if CANONICAL(sequence.upper()):
        return "case_only_difference"
    if CANONICAL(sequence.strip()):
        return "outer_whitespace_only_difference"
    if CANONICAL(sequence.strip().upper()):
        return "case_and_outer_whitespace_difference"
    return "other_notation_or_symbols"


def _classify(row):
    sequence = row["pepseq"]
    key = sequence if CANONICAL(sequence) else None
    issues = []
    qualifiers = []
    length = row["len"]
    if length == "0":
        qualifiers.append("reported_length_zero")
    elif not POSITIVE(length):
        qualifiers.append("invalid_reported_length")
    elif key is not None and int(length) != len(sequence):
        issues.append("reported_length_differs_from_literal")
    if not POSITIVE(row["pid"]) and row["pat"] in ("", "NA", "0"):
        qualifiers.append("no_positive_pubmed_id_or_reported_patent")
    if row["id"] == "7932":
        _require(
            sequence == PENETRATIN
            and row["pepnam"].strip() == "nonaarginine (r9)"
            and row["chiral"] == "D",
            "Source row 7932 differs from its reviewed conflict",
        )
        issues.append("reviewed_sequence_name_conflict")
    if key is None:
        qualifiers.append(_notation_qualifier(sequence))
        if any(ord(c) < 32 or ord(c) == 127 for c in sequence):
            qualifiers.append("sequence_has_control_character")
        disposition = "retained_without_literal_index_key"
    else:
        disposition = "literal_indexable_flagged" if issues else "literal_indexable"
    return key, disposition, issues, qualifiers


def _prepare(source_path):
    with Path(source_path).open("rb") as stream:
        raw = stream.read(MAX_SOURCE_BYTES + 1)
    _require(len(raw) <= MAX_SOURCE_BYTES, "CSV exceeds the frozen-source byte limit")
    _require(_digest(raw) == SOURCE["sha256"], "CPPsite3 source digest mismatch")
    reader = csv.reader(io.StringIO(raw.decode("utf-8"), newline=""), strict=True)
    _require(tuple(next(reader, ())) == FIELDS, "Unexpected CPPsite3 CSV header")
    rows = []
    seen = set()
    coverage = Counter()
    for ordinal, values in enumerate(reader, 1):
        _require(len(values) == len(FIELDS), f"Field count differs at record {ordinal}")
        row = dict(zip(FIELDS, values, strict=True))
        native_id = row["id"]
        _require(POSITIVE(native_id), f"Invalid source ID at record {ordinal}")
        _require(native_id not in seen, f"Duplicate source ID: {native_id}")
        seen.add(native_id)
        key, disposition, issues, qualifiers = _classify(row)
        coverage[disposition] += 1
        rows.append(
            (
                ordinal,
                native_id,
                key,
                disposition,
                _json(issues),
                _json(qualifiers),
                _json(values),
            )
        )
    _require(
        coverage == EXPECTED_COVERAGE, "Source coverage differs from the reviewed audit"
    )
    manifest = {
        "format": FORMAT,
        "source": SOURCE,
        "fields": list(FIELDS),
        "coverage": dict(coverage),
        "source_records": len(rows),
        "indexed_records": sum(row[2] is not None for row in rows),
        "ordered_records_sha256": _logical_digest(rows),
    }
    return manifest, rows


@contextmanager
def _readonly(path):
    path = Path(path)
    uri = path.resolve().as_uri() + "?mode=ro&immutable=1"
    with closing(sqlite3.connect(uri, uri=True)) as conn:
        snapshots = conn.execute(
            "SELECT identity, manifest FROM snapshot LIMIT 2"
        ).fetchall()
        _require(len(snapshots) == 1, "Expected exactly one snapshot manifest")
        identity, text = snapshots[0]
        manifest = json.loads(text)
        _require(isinstance(manifest, dict), "Expected a snapshot manifest mapping")
        _require(
            identity == _digest(_json(manifest).encode()),
            "Snapshot manifest digest mismatch",
        )
        _require(
            path.name == f"{identity}.sqlite3",
            "Snapshot filename differs from its identity",
        )
        _require(
            manifest.get("format") == FORMAT
            and manifest.get("source") == SOURCE
            and manifest.get("fields") == list(FIELDS),
            "Unsupported CPPsite3 snapshot profile",
        )
        _require(
            manifest.get("coverage") == EXPECTED_COVERAGE
            and manifest.get("source_records") == sum(EXPECTED_COVERAGE.values())
            and manifest.get("indexed_records")
            == sum(
                count
                for state, count in EXPECTED_COVERAGE.items()
                if state.startswith("literal_indexable")
            ),
            "Snapshot coverage differs from the reviewed audit",
        )
        yield conn, identity, manifest


def _verified_rows(path):
    with _readonly(path) as (conn, identity, manifest):
        _require(
            conn.execute("PRAGMA integrity_check").fetchall() == [("ok",)],
            "SQLite integrity check failed",
        )
        rows = conn.execute(
            f"SELECT {ROW_FIELDS} FROM records ORDER BY ordinal"
        ).fetchall()
        _require(len(rows) == manifest["source_records"], "Snapshot row count mismatch")
        _require(
            _logical_digest(rows) == manifest["ordered_records_sha256"],
            "Stored records digest mismatch",
        )
    return identity, manifest, rows


def verify(path):
    """Check SQLite integrity and every stored logical record."""
    identity, manifest, _ = _verified_rows(path)
    return {"snapshot": identity, "manifest": manifest}


def read_full_snapshot(path):
    """Read all verified rows in native order, including unindexed rows."""
    identity, manifest, rows = _verified_rows(path)
    return identity, manifest, [_record(row) for row in rows]


def build(source_path, directory):
    """Validate the complete source and publish a snapshot without replacement."""
    manifest, rows = _prepare(source_path)
    text = _json(manifest)
    identity = _digest(text.encode())
    directory = Path(directory)
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    destination = directory / f"{identity}.sqlite3"
    with TemporaryDirectory(prefix=".build-", dir=directory) as staging:
        temporary = Path(staging) / destination.name
        temporary.touch(mode=0o600, exist_ok=False)
        with closing(sqlite3.connect(temporary)) as conn, conn:
            conn.executescript(SCHEMA)
            conn.execute("INSERT INTO snapshot VALUES (?, ?)", (identity, text))
            conn.executemany("INSERT INTO records VALUES (?, ?, ?, ?, ?, ?, ?)", rows)
        verify(temporary)
        try:
            os.link(temporary, destination)
            publication = "created"
        except FileExistsError:
            previous = verify(destination)
            _require(
                previous["manifest"] == manifest,
                "Existing index contains different evidence",
            )
            publication = "reused"
    return {
        "snapshot": identity,
        "path": str(destination),
        "bytes": destination.stat().st_size,
        "publication": publication,
        "manifest": manifest,
    }


def _record(result):
    ordinal, native_id, key, disposition, issues, qualifiers, native = result
    original = dict(zip(FIELDS, json.loads(native), strict=True))
    return {
        "ordinal": ordinal,
        "id": native_id,
        "literal_sequence_key": key,
        "disposition": disposition,
        "issues": json.loads(issues),
        "qualifiers": json.loads(qualifiers),
        "original": original,
    }


def lookup(path, sequence):
    """Return exact sequence hits in source order and snapshot coverage."""
    _require(
        isinstance(sequence, str) and CANONICAL(sequence),
        "Expected an uppercase canonical residue sequence",
    )
    with _readonly(path) as (conn, identity, manifest):
        rows = conn.execute(
            f"SELECT {ROW_FIELDS} FROM records WHERE sequence_key = ? ORDER BY ordinal",
            (sequence,),
        )
        return {
            "snapshot": identity,
            "manifest": manifest,
            "sequence": sequence,
            "match_rule": "exact",
            "hits": [_record(row) for row in rows],
        }


def get_record(path, native_id):
    """Return a retained source row, including rows without a sequence key."""
    _require(
        isinstance(native_id, str) and POSITIVE(native_id),
        "Expected a positive decimal source ID",
    )
    with _readonly(path) as (conn, identity, manifest):
        row = conn.execute(
            f"SELECT {ROW_FIELDS} FROM records WHERE native_id = ?", (native_id,)
        ).fetchone()
        return {
            "snapshot": identity,
            "manifest": manifest,
            "source_id": native_id,
            "record": _record(row) if row is not None else None,
        }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="operation", required=True)
    receiving = commands.add_parser(
        "build", help="Build the exact frozen CPPsite3 snapshot"
    )
    receiving.add_argument("--source", required=True, type=Path)
    receiving.add_argument("--store", required=True, type=Path)
    for operation in ("lookup", "get", "verify"):
        command = commands.add_parser(operation)
        command.add_argument("--snapshot", required=True, type=Path)
        if operation != "verify":
            command.add_argument("value")
    args = parser.parse_args(argv)
    try:
        if args.operation == "build":
            result = build(args.source, args.store)
        elif args.operation == "lookup":
            result = lookup(args.snapshot, args.value)
        elif args.operation == "get":
            result = get_record(args.snapshot, args.value)
        else:
            result = verify(args.snapshot)
    except (ValueError, OSError, csv.Error, sqlite3.DatabaseError) as error:
        print(_json({"error": str(error)}), file=sys.stderr)
        return 2
    print(_json(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
