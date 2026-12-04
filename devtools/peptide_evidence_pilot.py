"""Receive and query synthetic fixtures or the reviewed five-record pilot."""

import argparse
import hashlib
import json
import math
import os
import re
import sys
import tempfile
from pathlib import Path

MANIFEST_SCHEMA = "peptidemt.synthetic_evidence_manifest@1"
SNAPSHOT_SCHEMA = "peptidemt.synthetic_evidence_snapshot@1"
REVIEWED_SNAPSHOT_SCHEMA = "peptidemt.reviewed_evidence_pilot_snapshot@1"
_REVIEWED_CANDIDATE_SHA256 = (
    "4d25bf6a45db23ee34e741ef40bc45935f9e0b91953f35c31a97e98257e3f849"
)
_REVIEWED_SOURCE_SHA256 = {
    "wender_capture": "c6dd6535a97ec292f6d3bbaf9cc624dcc2af93aa6da6d1e9cfd74ddfca818a8f",
    "cppsite3_csv": "bac2e83f4f0d4ca95ee3f4d7d4cae65b9446ad1f3c912bc18ff76deedfb3751c",
    "hydramp_source": "ae1ac16ad7f47f571a21a54dc4a45c3a3d7f1b0dae3e3eb62e6c8ccfc1eec9db",
    "hydramp_review": "e14fd7272e4894bb34cc4afe64ef8422c91474ace0c73cc201ea2e64fd5c049e",
    "hydramp_xml": "a9f0e232ae428abe2fba01eefa294babbf11d20b3106bf2ba62d39dabe1cea62",
}
SEQUENCE = re.compile(r"[ACDEFGHIKLMNPQRSTVWY]+")
SHA256 = re.compile(r"[0-9a-f]{64}")
DECIMAL = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[Ee][+-]?[0-9]+)?")
RECORD_ID = ("source", "version", "locator")
JSON_LIMIT = 2 * 1024 * 1024
SNAPSHOT_LIMIT = 6 * JSON_LIMIT


class PilotError(ValueError):
    """A rejected pilot input or snapshot."""


def _require(condition, message):
    if not condition:
        raise PilotError(message)


def _digest(data):
    return hashlib.sha256(data).hexdigest()


def _encode(value):
    return (json.dumps(value, sort_keys=True, allow_nan=False) + "\n").encode()


def _read(path, limit=JSON_LIMIT):
    with Path(path).open("rb") as stream:
        data = stream.read(limit + 1)
    _require(len(data) <= limit, "Input exceeds the pilot byte limit")
    return data


def _parse(raw):
    def object_from_pairs(pairs):
        result = {}
        for key, value in pairs:
            _require(key not in result, f"Duplicate JSON key: {key}")
            result[key] = value
        return result

    def finite_number(text):
        value = float(text)
        _require(math.isfinite(value), "Nonfinite JSON number")
        return value

    try:
        return json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=object_from_pairs,
            parse_float=finite_number,
            parse_constant=finite_number,
        )
    except (UnicodeError, json.JSONDecodeError, RecursionError) as error:
        raise PilotError("Invalid UTF-8 JSON input") from error


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _sequence(value):
    return isinstance(value, str) and SEQUENCE.fullmatch(value) is not None


def _key(row, fields):
    _require(isinstance(row, dict), "Expected a record mapping")
    values = tuple(row.get(field) for field in fields)
    _require(
        all(_text(value) for value in values), f"Invalid identity fields: {fields}"
    )
    return values


def _records_by_key(items, fields):
    _require(isinstance(items, list), "Expected an array of records")
    result = {}
    for item in items:
        key = _key(item, fields)
        _require(key not in result, f"Duplicate identity: {key}")
        result[key] = item
    return result


def _validate_sources(source_rows):
    sources = _records_by_key(source_rows, ("source", "version"))
    _require(bool(sources), "Source coverage is required")
    selected = []
    for key, source in sources.items():
        for field in ("sha256", "citation", "attribution", "reuse", "curation"):
            _require(_text(source.get(field)), f"Missing source {field}: {key}")
        _require(SHA256.fullmatch(source["sha256"]), f"Invalid source digest: {key}")
        locators = source.get("locators")
        _require(
            isinstance(locators, list) and all(_text(item) for item in locators),
            "Invalid selected locators",
        )
        _require(
            len(locators) == len(set(locators)), f"Duplicate manifest locator: {key}"
        )
        availability = source.get("availability")
        _require(
            availability in ("indexed", "reference_only", "unavailable"),
            "Invalid source availability",
        )
        if availability == "indexed":
            _require(
                bool(locators), f"Indexed subset requires selected locators: {key}"
            )
            selected.extend((*key, locator) for locator in locators)
        else:
            _require(
                not locators and _text(source.get("detail")),
                "Unindexed source requires a reason",
            )
    return sources, selected


def _validate_record(row, key, observations, *, allow_unnamed=False):
    original = row.get("original")
    name = original.get("name") if isinstance(original, dict) else None
    _require(
        isinstance(original, dict)
        and (_text(name) or (allow_unnamed and (name is None or isinstance(name, str))))
        and isinstance(original.get("notation"), str)
        and isinstance(original.get("fields"), dict),
        f"Missing original source fields: {key}",
    )
    sequence = row.get("sequence")
    basis = row.get("match_basis")
    if sequence is None:
        _require(basis is None, f"Match basis requires an indexed sequence: {key}")
    else:
        _require(_sequence(sequence), f"Invalid indexed sequence: {key}")
        _require(basis in ("literal", "reviewed_core"), f"Invalid match basis: {key}")
        if basis == "literal":
            _require(
                sequence == original["notation"],
                f"Literal match changes native sequence: {key}",
            )
        else:
            _require(
                _text(row.get("core_evidence")),
                f"Missing reviewed core relation: {key}",
            )
    specimen = row.get("specimen")
    _require(
        specimen is None or isinstance(specimen, dict),
        f"Invalid reported specimen: {key}",
    )
    if specimen is not None:
        _require(
            isinstance(specimen.get("chemistry"), dict),
            f"Missing reported chemistry: {key}",
        )
        unknown = specimen.get("unknown")
        _require(
            isinstance(unknown, list) and all(_text(field) for field in unknown),
            f"Invalid unknown chemistry: {key}",
        )
    conflict = row.get("conflict")
    _require(conflict is None or _text(conflict), f"Invalid conflict diagnostic: {key}")
    annotations = row.get("annotations")
    links = _records_by_key(row.get("observations"), ("id",))
    _require(isinstance(annotations, list), f"Invalid annotations: {key}")
    for annotation in annotations:
        _key(annotation, ("label",))
        _require(
            isinstance(annotation.get("context"), dict),
            f"Missing annotation context: {key}",
        )
    if conflict is not None:
        _require(
            specimen is None and not annotations and not links,
            f"Conflicted source record assigns evidence or a specimen: {key}",
        )
    for link_id, link in links.items():
        _require(
            link_id in observations,
            f"Broken observation reference: {key}, {link_id[0]}",
        )
        _require(
            _text(link.get("basis")), f"Missing evidence for observation link: {key}"
        )


def _validate_observation(observation, records):
    identity = (observation["id"],)
    subject = _key(observation.get("subject"), RECORD_ID)
    _require(subject in records, f"Missing observation subject: {subject}")
    row = records[subject]
    _require(
        row.get("specimen") is not None,
        f"Observation subject has no reported specimen: {subject}",
    )
    _require(
        any(link["id"] == identity[0] for link in row["observations"]),
        f"Missing subject link: {identity}",
    )
    _require(_text(observation.get("endpoint")), f"Missing endpoint: {identity}")
    _require(
        isinstance(observation.get("conditions"), dict),
        f"Missing assay context: {identity}",
    )
    values = observation.get("measurements")
    outcome = observation.get("outcome")
    _require(outcome is None or _text(outcome), f"Invalid reported outcome: {identity}")
    _require(
        isinstance(values, list) and (values or outcome is not None),
        f"Missing reported result: {identity}",
    )
    for measurement in values:
        _key(measurement, ("quantity", "raw", "value"))
        _require(
            DECIMAL.fullmatch(measurement["value"]),
            f"Invalid reported numeric text: {identity}",
        )
        _require(
            "unit" in measurement, f"Declare the unit or its unknown state: {identity}"
        )
        _require(
            measurement["unit"] is None or _text(measurement["unit"]),
            f"Invalid unit: {identity}",
        )
        _require(
            measurement.get("comparator") in (None, "=", "<", ">", "<=", ">="),
            f"Invalid comparator: {identity}",
        )


def _validate_evidence(source_rows, payload, *, allow_unnamed=False):
    sources, selected = _validate_sources(source_rows)
    _require(isinstance(payload, dict), "Expected a prepared payload mapping")
    records = _records_by_key(payload.get("records"), RECORD_ID)
    _require(
        records.keys() == set(selected),
        "Prepared records differ from selected locators",
    )
    observations = _records_by_key(payload.get("observations"), ("id",))
    for key, record in records.items():
        _validate_record(record, key, observations, allow_unnamed=allow_unnamed)
    for observation in observations.values():
        _validate_observation(observation, records)
    return sources, {key: records[key] for key in selected}, observations


def _validate(manifest_raw, payload_raw):
    manifest = _parse(manifest_raw)
    _require(isinstance(manifest, dict), "Expected a manifest mapping")
    _require(
        manifest.get("schema") == MANIFEST_SCHEMA, "Expected a synthetic pilot manifest"
    )
    _require(
        manifest.get("payload_sha256") == _digest(payload_raw),
        "Prepared payload digest mismatch",
    )
    return _validate_evidence(manifest.get("sources"), _parse(payload_raw))


def _validate_reviewed(candidate_raw):
    _require(
        _digest(candidate_raw) == _REVIEWED_CANDIDATE_SHA256,
        "Reviewed five-record candidate digest mismatch",
    )
    candidate = _parse(candidate_raw)
    _require(isinstance(candidate, dict), "Expected a reviewed candidate mapping")
    return _validate_evidence(candidate.get("sources"), candidate.get("payload"))


def _publish(store, snapshot, data):
    store = Path(store)
    store.mkdir(parents=True, exist_ok=True)
    destination = store / f"{snapshot}.json"
    with tempfile.NamedTemporaryFile(dir=store, delete=False) as stream:
        temporary = Path(stream.name)
        try:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
            stream.close()
            try:
                os.link(temporary, destination)
            except FileExistsError:
                _require(
                    _read(destination, SNAPSHOT_LIMIT) == data,
                    "Existing snapshot bytes differ",
                )
        finally:
            temporary.unlink()
    return destination


def _save_snapshot(store, envelope, records):
    data = _encode(envelope)
    _require(len(data) <= SNAPSHOT_LIMIT, "Snapshot exceeds the pilot byte limit")
    snapshot = _digest(data)
    destination = _publish(store, snapshot, data)
    return {
        "snapshot": snapshot,
        "path": str(destination),
        "source_records": len(records),
    }


def import_snapshot(manifest_path, payload_path, manifest_sha256, store):
    """Verify a synthetic manifest and payload and publish an immutable snapshot."""
    manifest = _read(manifest_path)
    _require(manifest_sha256 == _digest(manifest), "Reviewed manifest digest mismatch")
    payload = _read(payload_path)
    _sources, records, _observations = _validate(manifest, payload)
    envelope = {
        "schema": SNAPSHOT_SCHEMA,
        "manifest": manifest.decode("utf-8"),
        "payload": payload.decode("utf-8"),
    }
    return _save_snapshot(store, envelope, records)


def import_reviewed_snapshot(candidate_path, source_paths, store):
    """Receive the exact reviewed five-record candidate and its pinned sources."""
    candidate = _read(candidate_path)
    _sources, records, _observations = _validate_reviewed(candidate)
    _require(
        source_paths.keys() == _REVIEWED_SOURCE_SHA256.keys(),
        "Provide each reviewed source explicitly",
    )
    for role, expected in _REVIEWED_SOURCE_SHA256.items():
        _require(
            _digest(_read(source_paths[role])) == expected,
            f"Source digest mismatch: {role}",
        )
    envelope = {
        "schema": REVIEWED_SNAPSHOT_SCHEMA,
        "candidate": candidate.decode("utf-8"),
        "source_sha256": _REVIEWED_SOURCE_SHA256,
    }
    return _save_snapshot(store, envelope, records)


def _read_evidence_snapshot(data):
    _require(isinstance(data, dict), "Expected a snapshot mapping")
    schema = data.get("schema")
    if schema == REVIEWED_SNAPSHOT_SCHEMA:
        _require(
            data.get("source_sha256") == _REVIEWED_SOURCE_SHA256,
            "Reviewed source pins differ",
        )
        candidate = data.get("candidate")
        _require(isinstance(candidate, str), "Missing reviewed candidate")
        return _validate_reviewed(candidate.encode())
    _require(schema == SNAPSHOT_SCHEMA, "Unknown snapshot schema")
    _require(
        all(isinstance(data.get(key), str) for key in ("manifest", "payload")),
        "Missing snapshot contents",
    )
    return _validate(data["manifest"].encode(), data["payload"].encode())


def _load_snapshot(path, snapshot):
    _require(
        isinstance(snapshot, str) and SHA256.fullmatch(snapshot),
        "Invalid snapshot identity",
    )
    raw = _read(path, SNAPSHOT_LIMIT)
    _require(_digest(raw) == snapshot, "Snapshot digest mismatch")
    return _parse(raw)


def read_reviewed_snapshot(path):
    """Read the pinned five-record snapshot with its scope and subject links."""
    path = Path(path)
    _require(path.suffix == ".json", "Expected a reviewed JSON snapshot")
    data = _load_snapshot(path, path.stem)
    _require(
        isinstance(data, dict) and data.get("schema") == REVIEWED_SNAPSHOT_SCHEMA,
        "Expected a reviewed five-record snapshot",
    )
    return path.stem, *_read_evidence_snapshot(data)


def lookup(store, snapshot, sequence):
    """Return exact matches with coverage and shared observation provenance."""
    _require(
        _sequence(sequence), "Expected a nonempty uppercase canonical residue sequence"
    )
    data = _load_snapshot(Path(store) / f"{snapshot}.json", snapshot)
    sources, records, observations = _read_evidence_snapshot(data)
    hits = [record for record in records.values() if record.get("sequence") == sequence]
    matched_observations = {}
    for row in hits:
        record = {key: row[key] for key in RECORD_ID}
        for link in row["observations"]:
            identity = (link["id"],)
            if identity not in matched_observations:
                observation = observations[identity]
                subject = records[_key(observation["subject"], RECORD_ID)]
                matched_observations[identity] = {
                    **observation,
                    "reported_specimen": subject["specimen"],
                    "matched_records": [],
                }
            matched_observations[identity]["matched_records"].append(
                {**record, "basis": link["basis"]}
            )
    return {
        "sequence": sequence,
        "match_rule": "exact",
        "snapshot": snapshot,
        "coverage": list(sources.values()),
        "hits": hits,
        "observations": list(matched_observations.values()),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    receiving = commands.add_parser(
        "import", help="Import a prepared synthetic snapshot"
    )
    receiving.add_argument("--store", required=True, type=Path)
    receiving.add_argument("--manifest", required=True, type=Path)
    receiving.add_argument("--manifest-sha256", required=True)
    receiving.add_argument("--payload", required=True, type=Path)
    reviewed = commands.add_parser(
        "import-reviewed", help="Receive the exact five-record candidate"
    )
    reviewed.add_argument("--store", required=True, type=Path)
    reviewed.add_argument("--candidate", required=True, type=Path)
    for role in _REVIEWED_SOURCE_SHA256:
        reviewed.add_argument(f"--{role.replace('_', '-')}", required=True, type=Path)
    searching = commands.add_parser("lookup", help="Look up an exact residue sequence")
    searching.add_argument("--store", required=True, type=Path)
    searching.add_argument("--snapshot", required=True)
    searching.add_argument("sequence")
    args = parser.parse_args(argv)
    try:
        if args.command == "import":
            result = import_snapshot(
                args.manifest, args.payload, args.manifest_sha256, args.store
            )
        elif args.command == "import-reviewed":
            paths = {role: getattr(args, role) for role in _REVIEWED_SOURCE_SHA256}
            result = import_reviewed_snapshot(args.candidate, paths, args.store)
        else:
            result = lookup(args.store, args.snapshot, args.sequence)
    except (ValueError, OSError, RecursionError) as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        return 2
    print(_encode(result).decode(), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
