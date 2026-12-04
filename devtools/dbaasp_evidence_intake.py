"""Build a selected-row evidence snapshot from pinned local DBAASP cards."""

import argparse
import json
import re
import sqlite3
from pathlib import Path

from devtools import peptide_evidence_multisource as snapshots
from devtools import peptide_evidence_pilot as evidence
from devtools.peptide_evidence_pilot import _require

SCHEMA = "peptidemt.dbaasp_capture@1"
_COLLECTIONS = ("targetActivities", "hemoliticCytotoxicActivities")
_BOUND = re.compile(r"<=|>=|[<>≤≥]")


def _card(entry, directory):
    required = {"path", "id", "sha256"}
    _require(
        isinstance(entry, dict) and required <= entry.keys() <= required | {"review"},
        "Each capture needs a path, numeric ID and SHA-256, with optional review",
    )
    _require(evidence._text(entry["path"]), "Capture path must be nonempty text")
    _require(type(entry["id"]) is int and entry["id"] > 0, "Invalid capture ID")
    raw = evidence._read(directory / entry["path"])
    _require(evidence._digest(raw) == entry["sha256"], "DBAASP capture digest mismatch")
    card = evidence._parse(raw)
    _require(
        isinstance(card, dict)
        and type(card.get("id")) is int
        and card["id"] == entry["id"],
        "DBAASP card ID differs from the captured request",
    )
    _require(
        evidence._text(card.get("dbaaspId")) and isinstance(card.get("sequence"), str),
        "DBAASP card requires an accession and original sequence text",
    )
    return card, len(raw)


def _observation(card, subject, review):
    _require(
        isinstance(review, dict)
        and set(review)
        == {"collection", "row_id", "reference", "endpoint", "conditions"},
        "Each reviewed observation needs a native row, reference, endpoint and conditions",
    )
    collection, row_id = review["collection"], review["row_id"]
    _require(
        collection in _COLLECTIONS and type(row_id) is int,
        "Invalid reviewed DBAASP assay locator",
    )
    rows = card.get(collection)
    _require(isinstance(rows, list), "Reviewed native assay collection is absent")
    matches = [
        row
        for row in rows
        if isinstance(row, dict) and type(row.get("id")) is int and row["id"] == row_id
    ]
    _require(len(matches) == 1, "Reviewed native assay row must occur exactly once")
    (row,) = matches
    _require(
        type(row.get("peptideId")) is int and row["peptideId"] == card["id"],
        "Reviewed native assay row belongs to a different peptide",
    )
    reference, conditions = review["reference"], review["conditions"]
    _require(
        evidence._text(reference) and row.get("reference") == reference,
        "Reviewed reference differs from the native assay row",
    )
    _require(
        isinstance(conditions, dict)
        and evidence._text(conditions.get("primary_source"))
        and {"native_collection", "native_assay_row"}.isdisjoint(conditions),
        "Reviewed assay conditions require a primary source and unreserved keys",
    )

    raw = row.get("concentration")
    _require(isinstance(raw, str), "Reviewed concentration must be original text")
    value = raw.strip()
    comparator = "="
    if match := _BOUND.match(value):
        comparator = {"≤": "<=", "≥": ">="}.get(match[0], match[0])
        value = value[match.end() :].strip()
    _require(
        evidence.DECIMAL.fullmatch(value),
        "Reviewed concentration must be a scalar or one-sided bound",
    )
    unit = row.get("unit")
    _require(
        unit is None or isinstance(unit, dict), "Invalid native concentration unit"
    )
    return {
        "id": f"{subject['locator']}:{collection}:{row_id}",
        "subject": subject,
        "endpoint": review["endpoint"],
        "conditions": {
            **conditions,
            "native_collection": collection,
            "native_assay_row": row,
        },
        "measurements": [
            {
                "quantity": "concentration",
                "raw": raw,
                "value": value,
                "unit": None if unit is None else unit.get("name"),
                "comparator": comparator,
            }
        ],
    }


def _record(card, version, review):
    subject = {"source": "dbaasp", "version": version, "locator": card["dbaaspId"]}
    record = {
        **subject,
        "sequence": None,
        "match_basis": None,
        "original": {
            "name": card.get("name"),
            "notation": card["sequence"],
            "fields": card,
        },
        "specimen": None,
        "annotations": [],
        "observations": [],
    }
    if review is None:
        return record, []
    _require(
        isinstance(review, dict)
        and set(review) == {"sequence", "specimen", "observations"}
        and isinstance(review["specimen"], dict)
        and isinstance(review["observations"], list),
        "A review needs a literal sequence, reported specimen and assay list",
    )
    _require(
        evidence._sequence(review["sequence"])
        and review["sequence"] == card["sequence"],
        "Reviewed sequence must equal the original canonical sequence",
    )
    observations = [
        _observation(card, subject, item) for item in review["observations"]
    ]
    record.update(
        sequence=review["sequence"],
        match_basis="literal",
        specimen=review["specimen"],
        observations=[
            {"id": row["id"], "basis": "Explicit reviewed native assay correspondence"}
            for row in observations
        ],
    )
    return record, observations


def build(manifest_path, manifest_sha256, store):
    """Verify the capture manifest and write an immutable private evidence snapshot."""
    manifest_path = Path(manifest_path)
    raw = evidence._read(manifest_path)
    _require(
        evidence._digest(raw) == manifest_sha256, "Capture manifest digest mismatch"
    )
    declaration = evidence._parse(raw)
    _require(
        isinstance(declaration, dict)
        and declaration.get("schema") == SCHEMA
        and set(declaration) == {"schema", "cards"}
        and isinstance(declaration["cards"], list)
        and declaration["cards"],
        "Expected a DBAASP capture manifest with an ordered nonempty card list",
    )
    cards, native_ids = {}, set()
    source_pins = []
    total_bytes = 0
    for entry in declaration["cards"]:
        card, size = _card(entry, manifest_path.parent)
        total_bytes += size
        _require(
            total_bytes <= evidence.SNAPSHOT_LIMIT,
            "Captures exceed the pilot byte limit",
        )
        locator = card["dbaaspId"]
        _require(
            locator not in cards and card["id"] not in native_ids,
            "Duplicate DBAASP identity",
        )
        native_ids.add(card["id"])
        cards[locator] = card, entry.get("review")
        source_pins.append((card["id"], entry["sha256"]))

    capture = snapshots._digest(source_pins)
    version = f"capture-sha256:{capture}"
    records, observations = [], []
    for card, review in cards.values():
        record, observed = _record(card, version, review)
        records.append(record)
        observations.extend(observed)
    indexed = sum(row["sequence"] is not None for row in records)
    source = {
        "source": "dbaasp",
        "version": version,
        "sha256": capture,
        "citation": "DBAASP, https://dbaasp.org/",
        "attribution": "DBAASP source captures and their reviewed primary references",
        "reuse": "Acknowledge DBAASP, https://www.dbaasp.org/terms-and-conditions",
        "curation": "Explicit local DBAASP capture manifest, version 1",
        "locators": list(cards),
        "availability": "indexed",
        "scope": "selected_rows",
        "retained_records": len(records),
        "indexed_records": indexed,
        "unindexed_records": len(records) - indexed,
    }
    evidence._validate_evidence(
        [source], {"records": records, "observations": observations}, allow_unnamed=True
    )
    stored_records = [
        (ordinal, row["source"], row["locator"], row["sequence"], snapshots._json(row))
        for ordinal, row in enumerate(records, 1)
    ]
    stored_observations = sorted(
        (row["id"], snapshots._json(row)) for row in observations
    )
    manifest = {
        "format": snapshots.FORMAT,
        "inputs": {"dbaasp_capture": capture},
        "sources": [source],
        "content_sha256": snapshots._digest((stored_records, stored_observations)),
    }
    result = snapshots._write_snapshot(
        manifest, stored_records, stored_observations, store
    )
    return {
        **result,
        "capture_manifest_sha256": manifest_sha256,
        "observations": len(observations),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("store", type=Path)
    parser.add_argument("--manifest-sha256", required=True)
    args = parser.parse_args()
    try:
        result = build(args.manifest, args.manifest_sha256, args.store)
    except (OSError, sqlite3.Error, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
