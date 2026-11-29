"""Compare two prepared peptide evidence snapshots and install a reviewed candidate."""

import argparse
import hashlib
import os
import shutil
import sqlite3
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory

from devtools.peptide_evidence_multisource import _digest, _json
from peptidemt._data import load_json
from peptidemt.evidence import RecordRef, SourceRef, open_snapshot

REVIEW = "peptidemt.snapshot_refresh_review@1"
REPORT = "peptidemt.snapshot_refresh_report@1"
CURATED_FIELDS = (
    "specimen",
    "annotations",
    "observations",
    "conflict",
    "core_evidence",
)


class RefreshError(ValueError):
    """A refresh comparison or installation cannot proceed."""


def _require(condition, message):
    if not condition:
        raise RefreshError(message)


def _sha256(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _ref(record):
    return tuple(record[key] for key in ("source", "version", "locator"))


def _ordered_hits(hits):
    return [[hit.ref.source_id, hit.ref.version, hit.ref.locator] for hit in hits]


def _replay(snapshot, cases):
    _require(
        cases["queries"] and cases["locators"],
        "Supply sequence and locator expectations",
    )
    for case in cases["queries"]:
        sources = case.get("sources")
        result = snapshot.lookup(
            case["sequence"],
            sources=None
            if sources is None
            else [SourceRef(*source) for source in sources],
        )
        actual = {
            "hits": _ordered_hits(result.hits),
            "observations": [item.id for item in result.observations],
            "observation_references": [
                item.id for item in result.observation_references
            ],
            "coverage": [
                [
                    item.source.source_id,
                    item.source.version,
                    item.state,
                    item.scope,
                    item.hit_count,
                ]
                for item in result.coverage
            ],
        }
        _require(actual == case["expect"], f"Sequence replay differs: {case['name']}")
    for case in cases["locators"]:
        result = snapshot.get_record(RecordRef(*case["ref"]))
        record = result.record
        actual = {
            "status": result.status,
            "notation": None if record is None else record.original["notation"],
            "sequence": None if record is None else record.sequence,
        }
        _require(actual == case["expect"], f"Locator replay differs: {case['name']}")
    return {
        "queries": [item["name"] for item in cases["queries"]],
        "locators": [item["name"] for item in cases["locators"]],
    }


def _receive(path, pin, cases):
    _require(
        _sha256(path) == pin["sha256"],
        "Snapshot file digest differs from its reviewed pin",
    )
    with open_snapshot(path, expected_id=pin["id"]) as snapshot:
        _require(snapshot.id == pin["id"], "Supply a pinned logical snapshot identity")
        checks = _replay(snapshot, cases)
        # Internal owner-side inspection on the same verified read transaction.
        conn = snapshot._open_connection()
        manifest = load_json(
            conn.execute("SELECT manifest FROM snapshot").fetchone()[0]
        )
        payloads = conn.execute("SELECT payload FROM records ORDER BY ordinal")
        records = {_ref(row): row for row in (load_json(raw) for (raw,) in payloads)}
        observations = {
            identity: load_json(raw)
            for identity, raw in conn.execute(
                "SELECT id, payload FROM observations ORDER BY id"
            )
        }
    _require(_sha256(path) == pin["sha256"], "Snapshot bytes changed during comparison")
    return manifest, records, observations, checks


def _source_change(before, after, source):
    old = {item["source"]: item for item in before["sources"]}
    new = {item["source"]: item for item in after["sources"]}
    _require(
        list(old) == list(new) and source in old,
        "Refresh must retain the ordered source manifest",
    )
    for identity, previous in old.items():
        current = new[identity]
        if previous["version"] == current["version"]:
            _require(
                previous["sha256"] == current["sha256"],
                f"A new capture identity is required: {identity}",
            )
        if identity != source:
            _require(
                previous == current,
                f"Unexpected change to the fixed source manifest: {identity}",
            )
    _require(
        old[source]["version"] != new[source]["version"],
        "Expected one source version change",
    )
    return old[source], new[source]


def _align(old, new, old_source, new_source, declaration):
    basis = declaration["basis"]
    _require(
        isinstance(basis, str) and basis.strip(),
        "Record a basis for the declared alignment",
    )
    source = old_source["source"]
    pairs = {ref: ref for ref in old if ref[0] != source and ref in new}
    mapped = set(pairs.values())
    for old_locator, new_locator in declaration["pairs"]:
        previous = source, old_source["version"], old_locator
        current = source, new_source["version"], new_locator
        _require(
            previous in old
            and current in new
            and previous not in pairs
            and current not in mapped,
            "Invalid or duplicate declared record alignment",
        )
        pairs[previous] = current
        mapped.add(current)
    return pairs


def _fields(before, after):
    return {
        key: {
            side: values[key]
            for side, values in (("before", before), ("after", after))
            if key in values
        }
        for key in sorted(before.keys() | after.keys())
        if key not in before or key not in after or before[key] != after[key]
    }


def _curation(record):
    return {key: record[key] for key in CURATED_FIELDS if record.get(key)}


def _index(record):
    result = {key: record[key] for key in ("sequence", "match_basis") if key in record}
    native = record.get("catalogue_row", {})
    result.update(
        {
            key: native[key]
            for key in ("issues", "disposition", "qualifiers")
            if key in native
        }
    )
    return result


def _record_changes(old, new, pairs, changed_observations):
    compared = [(ref, pairs.get(ref)) for ref in old]
    mapped = set(pairs.values())
    compared.extend((None, ref) for ref in new if ref not in mapped)
    details = []
    affected = set()
    for previous, current in compared:
        before, after = old.get(previous, {}), new.get(current, {})
        curation_before, curation_after = _curation(before), _curation(after)
        native_before, native_after = (
            before.get("original", {}),
            after.get("original", {}),
        )
        native_fields = _fields(
            native_before.get("fields", {}), native_after.get("fields", {})
        )
        native = _fields(
            {k: v for k, v in native_before.items() if k != "fields"},
            {k: v for k, v in native_after.items() if k != "fields"},
        )
        if native_fields:
            native["fields"] = native_fields
        index = _fields(_index(before), _index(after))
        curation = _fields(curation_before, curation_after)
        touched_links = sorted(
            {
                link["id"]
                for row in (before, after)
                for link in row.get("observations", [])
            }
            & changed_observations
        )
        if (curation_before or curation_after) and (
            previous != current or native or index or curation or touched_links
        ):
            affected.add((previous, current))
        if previous != current or native or index or curation or touched_links:
            presence = (
                "aligned"
                if previous and current
                else "before_only"
                if previous
                else "after_only"
            )
            details.append(
                {
                    "before": previous,
                    "after": current,
                    "presence": presence,
                    "native": native,
                    "index": index,
                    "curation": curation,
                    "affected_observations": touched_links,
                }
            )
    return details, affected


def _summary(records, source):
    counts = dict(
        native_unchanged=0,
        native_changed=0,
        before_only=0,
        after_only=0,
        gained_keys=0,
        lost_keys=0,
        changed_keys=0,
    )
    for record in records:
        ref = record["before"] or record["after"]
        if ref[0] != source:
            _require(
                record["presence"] == "aligned" and not record["native"],
                f"Native rows changed in the fixed source: {ref[0]}",
            )
            continue
        if record["presence"] != "aligned":
            counts[record["presence"]] += 1
            continue
        counts["native_changed" if record["native"] else "native_unchanged"] += 1
        if "sequence" in record["index"]:
            change = record["index"]["sequence"]
            if change["before"] is None:
                counts["gained_keys"] += 1
            elif change["after"] is None:
                counts["lost_keys"] += 1
            else:
                counts["changed_keys"] += 1
    return counts


def _memberships(old, new, pairs):
    def by_sequence(records):
        grouped = defaultdict(list)
        for ref, row in records.items():
            if row["sequence"] is not None:
                grouped[row["sequence"]].append(ref)
        return grouped

    old_keys, new_keys = by_sequence(old), by_sequence(new)
    return {
        key: {
            "before": old_keys[key],
            "after": new_keys[key],
            "membership_or_order_changed": [pairs.get(ref) for ref in old_keys[key]]
            != new_keys[key],
        }
        for key in sorted(old_keys.keys() | new_keys.keys())
        if old_keys[key] != new_keys[key]
    }


def _dispositions(review, affected_records, changed_observations):
    records = {}
    for item in review["record_dispositions"]:
        before, after = (
            tuple(item[side]) if item[side] is not None else None
            for side in ("before", "after")
        )
        key = before, after
        _require(
            key in affected_records and key not in records,
            "Unmatched or duplicate curation disposition",
        )
        _require(
            isinstance(item["reason"], str) and item["reason"].strip(),
            "Missing curation review reason",
        )
        records[key] = item
    observations = review["observation_dispositions"]
    _require(
        isinstance(observations, dict) and observations.keys() <= changed_observations,
        "Unmatched observation disposition",
    )
    _require(
        all(
            isinstance(reason, str) and reason.strip()
            for reason in observations.values()
        ),
        "Missing observation review reason",
    )
    pending = [
        {"before": before, "after": after}
        for before, after in sorted(affected_records - records.keys(), key=_json)
    ]
    return pending, sorted(changed_observations - observations.keys())


def compare(baseline, candidate, review):
    """Return the deterministic pilot report for a reviewed pair of snapshots."""
    report = {"schema": REPORT, "review_sha256": _digest(review)}
    try:
        _require(review["schema"] == REVIEW, "Unsupported refresh review format")
        report["baseline"] = review["baseline"]
        report["candidate"] = review["candidate"]
        before, old, old_observations, old_checks = _receive(
            baseline, review["baseline"], review["replay"]["baseline"]
        )
        after, new, new_observations, new_checks = _receive(
            candidate, review["candidate"], review["replay"]["candidate"]
        )
        old_source, new_source = _source_change(before, after, review["source"])
        pairs = _align(old, new, old_source, new_source, review["alignment"])
        observed = _fields(old_observations, new_observations)
        changed_observations = set(observed)
        records, affected = _record_changes(old, new, pairs, changed_observations)
        summary = _summary(records, review["source"])
        pending_records, pending_observations = _dispositions(
            review, affected, changed_observations
        )
        aligned_new = set(pairs.values())
        before_order = [ref for ref in old if ref in pairs]
        after_order = [ref for ref in new if ref in aligned_new]
        unmatched_old = {
            ref[2] for ref in old if ref[0] == review["source"] and ref not in pairs
        }
        unmatched_new = {
            ref[2]
            for ref in new
            if ref[0] == review["source"] and ref not in aligned_new
        }
        report.update(
            {
                "status": "held"
                if pending_records or pending_observations
                else "eligible",
                "refreshed_source": {"before": old_source, "after": new_source},
                "fixed_sources": [
                    item
                    for item in before["sources"]
                    if item["source"] != review["source"]
                ],
                "alignment": review["alignment"],
                "unresolved_repeated_locators": sorted(unmatched_old & unmatched_new),
                "summary": summary,
                "record_changes": records,
                "relative_order_changed": [pairs[ref] for ref in before_order]
                != after_order,
                "sequence_membership": _memberships(old, new, pairs),
                "observation_changes": observed,
                "record_dispositions": review["record_dispositions"],
                "observation_dispositions": review["observation_dispositions"],
                "pending_record_reviews": pending_records,
                "pending_observation_reviews": pending_observations,
                "replay": {"baseline": old_checks, "candidate": new_checks},
            }
        )
    except (KeyError, TypeError, ValueError, OSError, sqlite3.DatabaseError) as error:
        report.update(status="invalid", diagnostic=str(error))
    return load_json(_json(report))


def install(baseline, candidate, review, report, store):
    """Install the exact eligible candidate without replacing an existing path."""
    actual = compare(baseline, candidate, review)
    _require(
        actual == report, "Refresh report no longer matches the candidate and review"
    )
    _require(
        actual["status"] == "eligible", "Candidate is not eligible for installation"
    )
    pin = actual["candidate"]
    store = Path(store)
    store.mkdir(mode=0o700, parents=True, exist_ok=True)
    destination = store / f"{pin['id']}.sqlite3"
    with TemporaryDirectory(prefix=".refresh-", dir=store) as staging:
        temporary = Path(staging) / destination.name
        temporary.touch(mode=0o600, exist_ok=False)
        with Path(candidate).open("rb") as source, temporary.open("wb") as target:
            shutil.copyfileobj(source, target)
        _require(
            _sha256(temporary) == pin["sha256"],
            "Candidate bytes changed before installation",
        )
        with open_snapshot(temporary, expected_id=pin["id"]):
            pass
        try:
            os.link(temporary, destination)
            action = "created"
            installed_sha256 = pin["sha256"]
        except FileExistsError:
            action = "reused"
            with open_snapshot(destination, expected_id=pin["id"]):
                installed_sha256 = _sha256(destination)
    return {
        "baseline": actual["baseline"],
        "candidate": pin,
        "report_sha256": _digest(actual),
        "installed_sha256": installed_sha256,
        "path": str(destination),
        "action": action,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="operation", required=True)
    for operation in ("compare", "install"):
        command = commands.add_parser(operation)
        for name in ("baseline", "candidate", "review"):
            command.add_argument(f"--{name}", required=True, type=Path)
        if operation == "install":
            command.add_argument("--report", required=True, type=Path)
            command.add_argument("--store", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        review = load_json(args.review.read_text(encoding="utf-8"))
        if args.operation == "compare":
            result = compare(args.baseline, args.candidate, review)
        else:
            report = load_json(args.report.read_text(encoding="utf-8"))
            result = install(args.baseline, args.candidate, review, report, args.store)
    except (ValueError, OSError, sqlite3.DatabaseError) as error:
        print(_json({"status": "invalid", "diagnostic": str(error)}))
        return 2
    print(_json(result))
    return {"invalid": 2, "held": 3}.get(result.get("status"), 0)


if __name__ == "__main__":
    raise SystemExit(main())
