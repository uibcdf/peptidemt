"""Assemble and query the finite multi-source peptide evidence pilot offline."""

import argparse
import hashlib
import json
import os
import re
import sqlite3
import sys
from collections import Counter
from contextlib import closing, contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory

from devtools import cppsite3_evidence_index, peptide_evidence_pilot
from peptidemt.evidence import open_snapshot

FORMAT = "peptidemt.multisource_evidence_sqlite@1"
CPPSITE3_SNAPSHOT = "815ee9260525df815730ce574c569b7e20cfeebeae2be5afeb09d6363b975cf8"
CURATED_SNAPSHOT = "e36f6458d0f7f4e8a5c33bab7de93364ecb0aa0216753c5db58785779a4e049d"
SOURCE_ID = re.compile(r"[a-z][a-z0-9_.-]*")
SCHEMA = """
CREATE TABLE snapshot (identity TEXT PRIMARY KEY, manifest TEXT NOT NULL);
CREATE TABLE records (
    ordinal INTEGER PRIMARY KEY,
    source TEXT NOT NULL,
    locator TEXT NOT NULL,
    sequence TEXT,
    payload TEXT NOT NULL,
    UNIQUE (source, locator)
);
CREATE INDEX records_exact_sequence ON records(sequence, ordinal)
    WHERE sequence IS NOT NULL;
CREATE TABLE observations (id TEXT PRIMARY KEY, payload TEXT NOT NULL);
"""


class MultiSourceError(ValueError):
    """An invalid multi-source pilot input or snapshot."""


def _require(condition, message):
    if not condition:
        raise MultiSourceError(message)


def _json(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def _digest(value):
    return hashlib.sha256(_json(value).encode()).hexdigest()


def _catalogue_records(source, native_rows, curated):
    for row in native_rows:
        locator = row["id"]
        original = {
            "name": row["original"]["pepnam"],
            "notation": row["original"]["pepseq"],
            "fields": row["original"],
        }
        sequence = row["literal_sequence_key"]
        catalogue_row = {
            field: row[field]
            for field in ("ordinal", "disposition", "issues", "qualifiers")
        }
        review = curated.pop(locator, None)
        if review is not None:
            _require(
                review["original"] == original
                and review["sequence"] == sequence
                and review["match_basis"] == "literal",
                f"CPPsite3 curation differs from the native row: {locator}",
            )
            yield {**review, "catalogue_row": catalogue_row}
            continue
        yield {
            "source": source["source"],
            "version": source["version"],
            "locator": locator,
            "sequence": sequence,
            "match_basis": "literal" if sequence is not None else None,
            "original": original,
            "catalogue_row": catalogue_row,
            "specimen": None,
            "annotations": [],
            "observations": [],
        }
    _require(
        not curated,
        f"CPPsite3 curation locators absent from native rows: {list(curated)}",
    )


def _assemble(cpp_path, curated_path):
    cpp_identity, cpp_manifest, cpp_rows = cppsite3_evidence_index.read_full_snapshot(
        cpp_path
    )
    curated_identity, sources, curated, observations = (
        peptide_evidence_pilot.read_reviewed_snapshot(curated_path)
    )
    _require(cpp_identity == CPPSITE3_SNAPSHOT, "Unexpected CPPsite3 snapshot identity")
    _require(
        curated_identity == CURATED_SNAPSHOT, "Unexpected curated snapshot identity"
    )

    cpp = cpp_manifest["source"]
    cpp_key = (cpp["id"], cpp["commit"])
    source = sources.get(cpp_key)
    _require(
        source is not None and source["sha256"] == cpp["sha256"],
        "CPPsite3 curation is for a different source version or digest",
    )
    _require(
        len({key[0] for key in sources}) == len(sources),
        "The pilot requires one version per source",
    )
    curated_cpp = {key[2]: row for key, row in curated.items() if key[:2] == cpp_key}
    catalogue = list(_catalogue_records(source, cpp_rows, curated_cpp))
    records = catalogue + [row for key, row in curated.items() if key[:2] != cpp_key]
    indexed = Counter(row["source"] for row in records if row["sequence"] is not None)
    counts = Counter(row["source"] for row in records)
    ordered_keys = [cpp_key, *(key for key in sources if key != cpp_key)]
    coverage = []
    for key in ordered_keys:
        source_id = key[0]
        entry = dict(sources[key])
        if key == cpp_key:
            entry["curated_locators"] = entry.pop("locators")
        coverage.append(
            {
                **entry,
                "scope": "full_source" if key == cpp_key else "selected_rows",
                "retained_records": counts[source_id],
                "indexed_records": indexed[source_id],
                "unindexed_records": counts[source_id] - indexed[source_id],
            }
        )
    stored_records = [
        (ordinal, row["source"], row["locator"], row["sequence"], _json(row))
        for ordinal, row in enumerate(records, 1)
    ]
    stored_observations = sorted(
        (row["id"], _json(row)) for row in observations.values()
    )
    manifest = {
        "format": FORMAT,
        "inputs": {"cppsite3": cpp_identity, "curated": curated_identity},
        "sources": coverage,
        "content_sha256": _digest((stored_records, stored_observations)),
    }
    return manifest, stored_records, stored_observations


@contextmanager
def _verified(path):
    path = Path(path)
    uri = path.resolve().as_uri() + "?mode=ro&immutable=1"
    with closing(sqlite3.connect(uri, uri=True)) as conn:
        conn.execute("PRAGMA query_only=ON")
        snapshots = conn.execute(
            "SELECT identity, manifest FROM snapshot LIMIT 2"
        ).fetchall()
        _require(len(snapshots) == 1, "Expected exactly one snapshot manifest")
        identity, raw_manifest = snapshots[0]
        manifest = json.loads(raw_manifest)
        _require(
            isinstance(manifest, dict) and manifest.get("format") == FORMAT,
            "Unsupported multi-source snapshot format",
        )
        _require(identity == _digest(manifest), "Snapshot manifest digest mismatch")
        _require(
            path.name == f"{identity}.sqlite3",
            "Snapshot filename differs from its identity",
        )
        _require(
            conn.execute("PRAGMA integrity_check").fetchall() == [("ok",)],
            "SQLite integrity check failed",
        )
        records = conn.execute("SELECT * FROM records ORDER BY ordinal").fetchall()
        observations = conn.execute("SELECT * FROM observations ORDER BY id").fetchall()
        _require(
            _digest((records, observations)) == manifest["content_sha256"],
            "Snapshot content digest mismatch",
        )
        del records, observations
        yield conn, {"snapshot": identity, "manifest": manifest}


def verify(path):
    """Verify the snapshot's manifest, SQLite integrity and logical contents."""
    with _verified(path) as (_, result):
        return result


def _write_snapshot(manifest, records, observations, store):
    identity = _digest(manifest)
    store = Path(store)
    store.mkdir(mode=0o700, parents=True, exist_ok=True)
    destination = store / f"{identity}.sqlite3"
    with TemporaryDirectory(prefix=".build-", dir=store) as staging:
        temporary = Path(staging) / destination.name
        temporary.touch(mode=0o600, exist_ok=False)
        with closing(sqlite3.connect(temporary)) as conn, conn:
            conn.executescript(SCHEMA)
            conn.execute(
                "INSERT INTO snapshot VALUES (?, ?)", (identity, _json(manifest))
            )
            conn.executemany("INSERT INTO records VALUES (?, ?, ?, ?, ?)", records)
            conn.executemany("INSERT INTO observations VALUES (?, ?)", observations)
        verify(temporary)
        try:
            os.link(temporary, destination)
            publication = "created"
        except FileExistsError:
            verify(destination)
            publication = "reused"
    return {
        "snapshot": identity,
        "path": str(destination),
        "bytes": destination.stat().st_size,
        "publication": publication,
        "manifest": manifest,
    }


def build(cppsite3, curated, store):
    """Assemble the two pinned inputs into an immutable developer snapshot."""
    return _write_snapshot(*_assemble(cppsite3, curated), store)


def _file_sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def combine(inputs, store):
    """Combine ordered (path, logical ID, SHA-256) pins for disjoint snapshots."""
    _require(len(inputs) >= 2, "Supply at least two pinned evidence snapshots")
    sources, records, observations, pins = {}, [], {}, []
    for path, identity, digest in inputs:
        path = Path(path)
        _require(
            peptide_evidence_pilot.SHA256.fullmatch(identity), "Invalid snapshot ID"
        )
        _require(
            _file_sha256(path) == digest, "Snapshot file digest differs from its pin"
        )
        with open_snapshot(path, expected_id=identity) as snapshot:
            conn = snapshot._open_connection()
            (manifest_json,) = conn.execute("SELECT manifest FROM snapshot").fetchone()
            for source in json.loads(manifest_json)["sources"]:
                source_id = source["source"]
                _require(
                    source_id not in sources, f"Duplicate snapshot source: {source_id}"
                )
                sources[source_id] = source

            native_rows = conn.execute(
                "SELECT source, locator, sequence, payload FROM records ORDER BY ordinal"
            )
            records.extend(
                (ordinal, *row)
                for ordinal, row in enumerate(native_rows, len(records) + 1)
            )
            for observation_id, payload in conn.execute(
                "SELECT id, payload FROM observations"
            ):
                _require(
                    observation_id not in observations,
                    f"Duplicate observation ID: {observation_id}",
                )
                observations[observation_id] = payload
        _require(_file_sha256(path) == digest, "Snapshot bytes changed during assembly")
        pins.append({"id": identity, "sha256": digest})

    ordered_observations = sorted(observations.items())
    manifest = {
        "format": FORMAT,
        "inputs": {
            f"snapshot_{ordinal}": pin["id"] for ordinal, pin in enumerate(pins, 1)
        },
        "sources": list(sources.values()),
        "content_sha256": _digest((records, ordered_observations)),
    }
    result = _write_snapshot(manifest, records, ordered_observations, store)
    return {**result, "input_snapshots": pins}


def _selector(text):
    _require(isinstance(text, str), "Expected a source ID or source@version")
    source, separator, version = text.partition("@")
    _require(
        SOURCE_ID.fullmatch(source)
        and (not separator or (version and version.strip() == version)),
        f"Invalid source selector: {text!r}",
    )
    return source, version if separator else None


def _select(sources, requested):
    if requested is None:
        return sources, []
    by_id = {entry["source"]: entry for entry in sources}
    selected = set()
    unavailable = []
    for source, version in dict.fromkeys(requested):
        entry = by_id.get(source)
        if entry is not None and version in (None, entry["version"]):
            selected.add(source)
        else:
            unavailable.append(
                {
                    "source": source,
                    "version": version,
                    "availability": "unavailable",
                    "reason": "source_absent" if entry is None else "version_absent",
                }
            )
    return [entry for entry in sources if entry["source"] in selected], unavailable


def _get(conn, source, locator):
    result = conn.execute(
        "SELECT payload FROM records WHERE source = ? AND locator = ?",
        (source, locator),
    ).fetchone()
    return json.loads(result[0]) if result is not None else None


def _evidence(conn, hits, selected):
    matches = {}
    for hit in hits:
        correspondence = {key: hit[key] for key in peptide_evidence_pilot.RECORD_ID}
        for link in hit["observations"]:
            matches.setdefault(link["id"], []).append(
                {**correspondence, "basis": link["basis"]}
            )

    observations = []
    references = []
    for identity, matched_records in matches.items():
        (payload,) = conn.execute(
            "SELECT payload FROM observations WHERE id = ?", (identity,)
        ).fetchone()
        observation = json.loads(payload)
        subject = observation["subject"]
        if subject["source"] in selected:
            authoritative = _get(conn, subject["source"], subject["locator"])
            observations.append(
                {
                    **observation,
                    "reported_specimen": authoritative["specimen"],
                    "matched_records": matched_records,
                }
            )
        else:
            references.append(
                {"id": identity, "subject": subject, "matched_records": matched_records}
            )
    return observations, references


def lookup(path, sequence, sources=None):
    """Look up an exact canonical sequence under an optional source selection."""
    _require(
        isinstance(sequence, str) and cppsite3_evidence_index.CANONICAL(sequence),
        "Expected a nonempty uppercase canonical residue sequence",
    )
    if sources is not None:
        _require(
            isinstance(sources, (list, tuple)) and sources,
            "Expected a nonempty source selection",
        )
        sources = [_selector(text) for text in sources]
    with _verified(path) as (conn, result):
        selected, unavailable = _select(result["manifest"]["sources"], sources)
        source_ids = {entry["source"] for entry in selected}
        rows = conn.execute(
            "SELECT source, payload FROM records WHERE sequence = ? ORDER BY ordinal",
            (sequence,),
        )
        hits = [json.loads(payload) for source, payload in rows if source in source_ids]
        counts = Counter(hit["source"] for hit in hits)
        observations, references = _evidence(conn, hits, source_ids)
        return {
            "snapshot": result["snapshot"],
            "sequence": sequence,
            "match_rule": "exact",
            "coverage": [
                {**entry, "hit_count": counts[entry["source"]]} for entry in selected
            ]
            + unavailable,
            "hits": hits,
            "observations": observations,
            "observation_references": references,
        }


def get_record(path, source, locator):
    """Look up one native locator within a source, with or without a sequence key."""
    selector = _selector(source)
    _require(
        isinstance(locator, str) and locator.strip(),
        "Expected a nonempty native locator",
    )
    with _verified(path) as (conn, result):
        selected, unavailable = _select(result["manifest"]["sources"], [selector])
        return {
            "snapshot": result["snapshot"],
            "coverage": selected + unavailable,
            "locator": locator,
            "record": _get(conn, selector[0], locator) if selected else None,
        }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="operation", required=True)
    receiving = commands.add_parser("build", help="Assemble the two received snapshots")
    receiving.add_argument("--cppsite3", required=True, type=Path)
    receiving.add_argument("--curated", required=True, type=Path)
    receiving.add_argument("--store", required=True, type=Path)
    combined = commands.add_parser(
        "combine", help="Combine pinned snapshots with disjoint sources"
    )
    combined.add_argument(
        "--input",
        action="append",
        nargs=3,
        metavar=("PATH", "ID", "SHA256"),
        required=True,
        help="Snapshot path, logical identity and file SHA-256, in source order",
    )
    combined.add_argument("--store", required=True, type=Path)
    for operation in ("lookup", "get", "verify"):
        command = commands.add_parser(operation)
        command.add_argument("--snapshot", required=True, type=Path)
        if operation == "lookup":
            command.add_argument(
                "--source", action="append", help="Source ID or source@version"
            )
            command.add_argument("sequence")
        elif operation == "get":
            command.add_argument(
                "--source", required=True, help="Source ID or source@version"
            )
            command.add_argument("locator")
    args = parser.parse_args(argv)
    try:
        if args.operation == "build":
            result = build(args.cppsite3, args.curated, args.store)
        elif args.operation == "combine":
            result = combine(args.input, args.store)
        elif args.operation == "lookup":
            result = lookup(args.snapshot, args.sequence, args.source)
        elif args.operation == "get":
            result = get_record(args.snapshot, args.source, args.locator)
        else:
            result = verify(args.snapshot)
    except (ValueError, OSError, sqlite3.DatabaseError) as error:
        print(_json({"error": str(error)}), file=sys.stderr)
        return 2
    print(_json(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
