"""Read an explicit local snapshot of reported peptide evidence."""

import hashlib
import json
import re
import sqlite3
from collections import Counter
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, replace
from pathlib import Path

from ._data import load_json, mapping, nonempty_text
from .inputs import _ALPHABET

__all__ = [
    "EvidenceObservation",
    "EvidenceRecord",
    "EvidenceSnapshot",
    "EvidenceSnapshotError",
    "ObservationMatch",
    "ObservationReference",
    "RecordLookup",
    "RecordRef",
    "SequenceEvidence",
    "SourceCoverage",
    "SourceRef",
    "open_snapshot",
]

_FORMAT = "peptidemt.multisource_evidence_sqlite@1"
_SOURCE_ID = re.compile(r"[a-z][a-z0-9_.-]*")
_SHA256 = re.compile(r"[0-9a-f]{64}")


class EvidenceSnapshotError(ValueError):
    """A local evidence snapshot could not be opened or verified."""


def _require(condition, message):
    if not condition:
        raise EvidenceSnapshotError(message)


def _source_id(value):
    if not _SOURCE_ID.fullmatch(nonempty_text(value, "source_id")):
        raise ValueError("Invalid evidence source ID")


def _version(value):
    text = nonempty_text(value, "version")
    if text != text.strip():
        raise ValueError("Source version must not have surrounding whitespace")


@dataclass(frozen=True)
class SourceRef:
    """Select a source and optionally its exact version in an open snapshot."""

    source_id: str
    version: str | None = None

    def __post_init__(self):
        _source_id(self.source_id)
        if self.version is not None:
            _version(self.version)


@dataclass(frozen=True)
class RecordRef:
    """Identify a native source record by source, version and exact locator."""

    source_id: str
    version: str
    locator: str

    def __post_init__(self):
        _source_id(self.source_id)
        _version(self.version)
        if not nonempty_text(self.locator, "locator").strip():
            raise ValueError("Native locator must contain non-whitespace text")


@dataclass(frozen=True)
class SourceCoverage:
    """Resolved coverage, including any declared scope and availability reason."""

    source: SourceRef
    state: str
    metadata: Mapping | None
    hit_count: int | None = None
    reason: str | None = None

    @property
    def scope(self) -> str | None:
        """The extent of source material searched, when declared."""
        return self.metadata.get("scope") if self.state == "searched" else None


@dataclass(frozen=True)
class EvidenceRecord:
    """A detached native record with its reviewed fields and index disposition."""

    ref: RecordRef
    data: Mapping

    @property
    def sequence(self) -> str | None:
        return self.data["sequence"]

    @property
    def match_basis(self) -> str | None:
        return self.data["match_basis"]

    @property
    def original(self) -> Mapping:
        return self.data["original"]

    @property
    def specimen(self) -> Mapping | None:
        return self.data["specimen"]

    @property
    def annotations(self) -> tuple[Mapping, ...]:
        return self.data["annotations"]

    @property
    def issues(self) -> tuple[str, ...]:
        return self.data.get("catalogue_row", {}).get("issues", ())

    @property
    def conflict(self) -> str | None:
        return self.data.get("conflict")

    @property
    def index_disposition(self) -> str:
        native = self.data.get("catalogue_row", {})
        return native.get("disposition", self.match_basis or "unindexed")


@dataclass(frozen=True)
class ObservationMatch:
    """One matched source record with a reviewed link to an observation."""

    ref: RecordRef
    basis: str


@dataclass(frozen=True)
class ObservationReference:
    """A provenance link to an observation whose source is outside the selection."""

    id: str
    subject: RecordRef
    matched_records: tuple[ObservationMatch, ...]


@dataclass(frozen=True)
class EvidenceObservation:
    """A reported assay result and the source records that linked to it."""

    id: str
    subject: RecordRef
    matched_records: tuple[ObservationMatch, ...]
    reported_specimen: Mapping
    data: Mapping

    @property
    def measurements(self) -> tuple[Mapping, ...]:
        return self.data["measurements"]

    @property
    def conditions(self) -> Mapping:
        return self.data["conditions"]

    @property
    def endpoint(self) -> str:
        return self.data["endpoint"]

    @property
    def outcome(self) -> str | None:
        return self.data.get("outcome")


@dataclass(frozen=True)
class SequenceEvidence:
    """An exact sequence lookup with source coverage and linked evidence."""

    snapshot_id: str
    sequence: str
    requested_sources: tuple[SourceRef, ...] | None
    coverage: tuple[SourceCoverage, ...]
    hits: tuple[EvidenceRecord, ...]
    observations: tuple[EvidenceObservation, ...]
    observation_references: tuple[ObservationReference, ...]


@dataclass(frozen=True)
class RecordLookup:
    """A native locator result within a specified source version."""

    snapshot_id: str
    ref: RecordRef
    coverage: SourceCoverage
    record: EvidenceRecord | None

    @property
    def status(self) -> str:
        if self.coverage.state != "searched":
            return self.coverage.state
        return "found" if self.record is not None else "locator_absent"


def _observation_matches(hits):
    """Group links supplied by the matched records in their original order."""
    matches = {}
    for hit in hits:
        for link in hit.data["observations"]:
            matches.setdefault(link["id"], []).append(
                ObservationMatch(hit.ref, link["basis"])
            )
    return matches


def _record_ref(data):
    return RecordRef(data["source"], data["version"], data["locator"])


def _digest(value):
    canonical = json.dumps(
        value, sort_keys=True, separators=(",", ":"), allow_nan=False
    )
    return hashlib.sha256(canonical.encode()).hexdigest()


def _canonical(sequence):
    return isinstance(sequence, str) and bool(sequence) and set(sequence) <= _ALPHABET


def _read_manifest(conn, expected_id):
    rows = conn.execute("SELECT identity, manifest FROM snapshot LIMIT 2").fetchall()
    _require(len(rows) == 1, "Expected exactly one evidence snapshot manifest")
    identity, encoded = rows[0]
    manifest = load_json(encoded)
    _require(
        isinstance(manifest, dict) and manifest.get("format") == _FORMAT,
        "Unsupported evidence snapshot format",
    )
    _require(identity == _digest(manifest), "Snapshot manifest digest mismatch")
    _require(
        expected_id is None or expected_id == identity, "Snapshot identity mismatch"
    )
    inputs = manifest["inputs"]
    _require(
        isinstance(inputs, dict)
        and inputs
        and all(
            isinstance(digest, str) and _SHA256.fullmatch(digest)
            for digest in inputs.values()
        ),
        "Invalid snapshot input identities",
    )
    sources = {}
    _require(
        isinstance(manifest["sources"], list) and manifest["sources"],
        "Missing source manifest",
    )
    for entry in manifest["sources"]:
        ref = SourceRef(entry["source"], entry["version"])
        _require(ref.version is not None, "Missing immutable source version")
        _require(ref.source_id not in sources, "Duplicate source in evidence snapshot")
        for field in ("citation", "curation", "reuse"):
            nonempty_text(entry[field], field)
        _require(_SHA256.fullmatch(entry["sha256"]), "Invalid source content digest")
        availability = entry["availability"]
        _require(
            availability in ("indexed", "unavailable", "reference_only"),
            "Invalid source availability",
        )
        if availability == "indexed":
            _require(
                entry["scope"] in ("full_source", "selected_rows"),
                "Invalid source coverage scope",
            )
        else:
            nonempty_text(entry["detail"], "availability reason")
        for field in ("retained_records", "indexed_records", "unindexed_records"):
            count = entry[field]
            _require(type(count) is int and count >= 0, "Invalid source coverage count")
        sources[ref.source_id] = entry
    return identity, manifest, sources


def _verify_contents(conn, manifest, sources):
    _require(
        conn.execute("PRAGMA integrity_check").fetchall() == [("ok",)],
        "SQLite integrity check failed",
    )
    rows = conn.execute(
        "SELECT ordinal, source, locator, sequence, payload FROM records ORDER BY ordinal"
    ).fetchall()
    observations = conn.execute(
        "SELECT id, payload FROM observations ORDER BY id"
    ).fetchall()
    _require(
        _digest((rows, observations)) == manifest["content_sha256"],
        "Snapshot content digest mismatch",
    )

    counts, indexed = Counter(), Counter()
    links = {}
    subjects = set()
    source_order = {source: rank for rank, source in enumerate(sources)}
    previous_rank = -1
    for expected_ordinal, (ordinal, source, locator, sequence, payload) in enumerate(
        rows, 1
    ):
        row = load_json(payload)
        ref = _record_ref(row)
        entry = sources[source]
        rank = source_order[source]
        _require(
            ordinal == expected_ordinal
            and rank >= previous_rank
            and ref == RecordRef(source, entry["version"], locator)
            and ref not in links,
            "Invalid evidence record identity or order",
        )
        previous_rank = rank
        _require(
            sequence == row["sequence"], "Stored sequence key differs from its record"
        )
        basis = row["match_basis"]
        original = row["original"]
        _require(
            isinstance(original["notation"], str)
            and isinstance(original["fields"], dict),
            "Invalid original evidence record",
        )
        if sequence is None:
            _require(basis is None, "Unindexed record has a match basis")
        else:
            _require(
                _canonical(sequence) and basis in ("literal", "reviewed_core"),
                "Invalid indexed evidence sequence",
            )
            if basis == "literal":
                _require(
                    sequence == original["notation"],
                    "Literal match changes native notation",
                )
        _require(
            isinstance(row["annotations"], list)
            and isinstance(row["observations"], list),
            "Invalid record evidence links",
        )
        if "catalogue_row" in row:
            native = row["catalogue_row"]
            _require(isinstance(native["issues"], list), "Invalid native record issues")
            nonempty_text(native["disposition"], "index disposition")
        links[ref] = {
            nonempty_text(link["id"], "observation ID") for link in row["observations"]
        }
        for link in row["observations"]:
            nonempty_text(link["basis"], "observation link basis")
        _require(
            len(links[ref]) == len(row["observations"]), "Duplicate observation link"
        )
        if row["specimen"] is not None:
            _require(isinstance(row["specimen"], dict), "Invalid reported specimen")
            subjects.add(ref)
        if row.get("conflict") is not None:
            nonempty_text(row["conflict"], "conflict")
            _require(
                row["specimen"] is None and not row["annotations"] and not links[ref],
                "Conflicted record assigns a specimen or transfers evidence",
            )
        counts[source] += 1
        indexed[source] += sequence is not None

    observation_ids = set()
    for identity, payload in observations:
        observation = load_json(payload)
        subject = _record_ref(observation["subject"])
        _require(
            identity == observation["id"]
            and identity not in observation_ids
            and subject in subjects
            and identity in links[subject],
            "Invalid observation identity or subject link",
        )
        _require(
            isinstance(observation["conditions"], dict)
            and isinstance(observation["measurements"], list),
            "Invalid stored observation payload",
        )
        nonempty_text(observation["endpoint"], "observation endpoint")
        observation_ids.add(identity)
    _require(
        all(ids <= observation_ids for ids in links.values()),
        "Unknown observation link",
    )

    for source, entry in sources.items():
        retained = counts[source]
        searchable = indexed[source]
        _require(
            retained == entry["retained_records"]
            and searchable == entry["indexed_records"]
            and retained - searchable == entry["unindexed_records"]
            and (entry["availability"] == "indexed" or retained == 0),
            "Stored records differ from declared source coverage",
        )


class EvidenceSnapshot:
    """A verified read-only view. Create it with :func:`open_snapshot`."""

    def __init__(self, connection, identity, manifest):
        self._connection = connection
        self._id = identity
        self._manifest = mapping(manifest)
        self._sources = {entry["source"]: entry for entry in self.sources}

    @property
    def id(self) -> str:
        """Logical content identity of the snapshot."""
        return self._id

    @property
    def format_version(self) -> int:
        return 1

    @property
    def manifest(self) -> Mapping:
        """The verified source, input and content identities."""
        return self._manifest

    @property
    def sources(self) -> tuple[Mapping, ...]:
        """The ordered source manifest."""
        return self._manifest["sources"]

    def __enter__(self):
        self._open_connection()
        return self

    def __exit__(self, exc_type, exc, traceback):
        self.close()

    def close(self) -> None:
        """Release the SQLite read transaction and connection."""
        if self._connection is not None:
            self._connection.close()
            self._connection = None

    def _open_connection(self):
        if self._connection is None:
            raise RuntimeError("Evidence snapshot is closed")
        return self._connection

    def _coverage(self, requested):
        entry = self._sources.get(requested.source_id)
        if entry is None:
            return SourceCoverage(
                requested, "unavailable", None, reason="source_absent"
            )
        source = SourceRef(entry["source"], entry["version"])
        if requested.version not in (None, source.version):
            return SourceCoverage(
                requested, "unavailable", None, reason="version_absent"
            )
        availability = entry["availability"]
        if availability != "indexed":
            return SourceCoverage(source, availability, entry, reason=entry["detail"])
        return SourceCoverage(source, "searched", entry, hit_count=0)

    @staticmethod
    def _get(conn, ref):
        row = conn.execute(
            "SELECT payload FROM records WHERE source = ? AND locator = ?",
            (ref.source_id, ref.locator),
        ).fetchone()
        return (
            EvidenceRecord(ref, mapping(load_json(row[0]))) if row is not None else None
        )

    def _linked_observations(self, conn, hits, selected):
        observed = []
        references = []
        for identity, records in _observation_matches(hits).items():
            (encoded,) = conn.execute(
                "SELECT payload FROM observations WHERE id = ?", (identity,)
            ).fetchone()
            data = mapping(load_json(encoded))
            subject = _record_ref(data["subject"])
            if subject.source_id in selected:
                specimen = self._get(conn, subject).specimen
                observed.append(
                    EvidenceObservation(
                        identity, subject, tuple(records), specimen, data
                    )
                )
            else:
                references.append(
                    ObservationReference(identity, subject, tuple(records))
                )
        return tuple(observed), tuple(references)

    def lookup(
        self, sequence: str, *, sources: Sequence[SourceRef] | None = None
    ) -> SequenceEvidence:
        """Search an exact uppercase sequence in the requested source versions."""
        if not _canonical(sequence):
            raise ValueError("Expected a nonempty uppercase canonical residue sequence")
        if sources is not None:
            if not isinstance(sources, Sequence) or isinstance(sources, (str, bytes)):
                raise TypeError("sources must be a sequence of SourceRef objects")
            if not sources:
                raise ValueError("Expected a nonempty source selection")
            if not all(isinstance(source, SourceRef) for source in sources):
                raise TypeError("sources must contain SourceRef objects")
            sources = tuple(sources)

        conn = self._open_connection()
        requested = (
            sources
            if sources is not None
            else tuple(SourceRef(key) for key in self._sources)
        )
        resolved = {}
        for ref in requested:
            coverage = self._coverage(ref)
            resolved.setdefault(coverage.source, coverage)
        selected = {
            ref.source_id
            for ref, coverage in resolved.items()
            if coverage.state == "searched"
        }
        rows = conn.execute(
            "SELECT source, payload FROM records WHERE sequence = ? ORDER BY ordinal",
            (sequence,),
        )
        hits = []
        for source, payload in rows:
            if source in selected:
                data = mapping(load_json(payload))
                hits.append(EvidenceRecord(_record_ref(data), data))
        counts = Counter(hit.ref.source_id for hit in hits)

        ordered = [
            SourceRef(entry["source"], entry["version"]) for entry in self.sources
        ]
        present = [resolved.pop(ref) for ref in ordered if ref in resolved]
        coverage = tuple(
            replace(item, hit_count=counts[item.source.source_id])
            if item.state == "searched"
            else item
            for item in (*present, *resolved.values())
        )
        observations, references = self._linked_observations(conn, hits, selected)
        return SequenceEvidence(
            self.id, sequence, sources, coverage, tuple(hits), observations, references
        )

    def get_record(self, ref: RecordRef) -> RecordLookup:
        """Find one exact native locator, including records without sequence keys."""
        if not isinstance(ref, RecordRef):
            raise TypeError("ref must be a RecordRef")
        conn = self._open_connection()
        requested = SourceRef(ref.source_id, ref.version)
        coverage = self._coverage(requested)
        record = self._get(conn, ref) if coverage.state == "searched" else None
        if record is not None:
            coverage = replace(coverage, hit_count=1)
        return RecordLookup(self.id, ref, coverage, record)


def open_snapshot(
    path: str | Path, *, expected_id: str | None = None
) -> EvidenceSnapshot:
    """Open a standalone SQLite artifact and verify its logical content once.

    Supply ``expected_id`` to pin the verified content to a known snapshot.
    Close the returned view explicitly or manage it with a context manager.
    """
    if expected_id is not None and not _SHA256.fullmatch(
        nonempty_text(expected_id, "expected_id")
    ):
        raise ValueError("expected_id must be a lowercase SHA-256 digest")
    path = Path(path).resolve()
    conn = None
    try:
        with path.open("rb") as stream:
            header = stream.read(20)
        _require(
            header.startswith(b"SQLite format 3\x00") and header[18:20] == b"\x01\x01",
            "Expected a standalone SQLite snapshot in rollback-journal format",
        )
        conn = sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)
        conn.execute("PRAGMA trusted_schema=OFF")
        conn.execute("PRAGMA query_only=ON")
        conn.execute("BEGIN")
        identity, manifest, sources = _read_manifest(conn, expected_id)
        _verify_contents(conn, manifest, sources)
        return EvidenceSnapshot(conn, identity, manifest)
    except BaseException as error:
        if conn is not None:
            conn.close()
        if isinstance(error, EvidenceSnapshotError):
            raise
        if isinstance(
            error,
            (
                OSError,
                sqlite3.DatabaseError,
                ValueError,
                TypeError,
                KeyError,
                RecursionError,
            ),
        ):
            raise EvidenceSnapshotError(
                f"Cannot open evidence snapshot: {error}"
            ) from error
        raise
