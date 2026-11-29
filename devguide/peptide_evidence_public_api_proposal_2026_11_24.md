# Peptide evidence query API and snapshot lifecycle

**Read-only API commissioned and locally received, 2026-11-24.** The agreed scope
covers source records, annotations and experimental observations across
peptide families. The developer pilot verifies exact queries and replay for
CPPsite3, Wender and two HydrAMP observations. The investigator commissioned
the first reader in `peptidemt.evidence`. The maintainer refresh lifecycle
has finite receiving with invented source versions.
[Database scope](peptide_evidence_database_proposal_2026_11_24.md) ·
[Received SQLite pilot](peptide_evidence_multisource_contract_2026_11_24.md#local-sqlite-receiving) ·
[Installed reader receiving](#installed-reader-receiving) ·
[Refresh report and installation pilot](peptide_evidence_snapshot_refresh_proposal_2026_11_24.md#local-receiving).

## First interface for researchers

The reader is available in `peptidemt.evidence`. A researcher opens a local
snapshot explicitly, searches an exact sequence within selected source
versions, then retrieves the original record by its reference. A notebook or
workflow can open the snapshot once and run several queries against the
same verified read-only view. Return detached, read-only data objects so
that callers can keep and inspect results after closing that view.

```python
from peptidemt.evidence import SourceRef, open_snapshot

with open_snapshot(path, expected_id=snapshot_id) as evidence:
    result = evidence.lookup("RQIKIWFQNRRMKWKK")
    scoped = evidence.lookup(
        "RQIKIWFQNRRMKWKK",
        sources=[SourceRef("cppsite3", version=cppsite3_commit)],
    )
    original = evidence.get_record(scoped.hits[0].ref).record
```

| Operation | Read-only contract |
| --- | --- |
| `open_snapshot(path, *, expected_id=None)` | Open a local snapshot in read-only mode. Verify its format, integrity and logical content identity on open and keep reads in that verified view until close. If supplied, `expected_id` must match that identity. The open snapshot exposes its `id`, format version and ordered source manifest. |
| `lookup(sequence, *, sources=None)` | Accept a nonempty, uppercase string over the 20 canonical residue symbols. Use exact equality with a literal or reviewed residue-core key. Search all declared sources when `sources` is omitted. Each `SourceRef(source_id, version=None)` resolves within the open snapshot. An exact version constraint applies only to that version. |
| `get_record(ref)` | Accept a `RecordRef(source_id, version, locator)` such as the `ref` on a hit. Return `snapshot_id`, `ref`, coverage and `record`. The record is absent when the locator is missing or the source version cannot be searched, with coverage identifying the reason. A retained record with no sequence key remains retrievable. |

If a source is requested by ID and by its present version, search it once.
Preserve manifest order across sources and native order within each source.
Keep an unavailable version request separate even if another version of the
same source was searched. A new capture with changed bytes needs a new
immutable version identity, including when a publisher reuses a display
release label. Use the other snapshot's path to query a different captured
version. [Received selection semantics](peptide_evidence_multisource_contract_2026_11_24.md#query-and-coverage).

### Returned evidence

The sequence result exposes `snapshot_id`, the exact query, the requested
selectors and resolved coverage, `hits`, `observations` and
`observation_references`. The caller can retain these identities with the
query to replay it. Snapshot metadata includes source and curation identities,
citations and recorded reuse terms. Keep the format version separate from
the PeptideMT package version so that older snapshots can be read by a
compatible reader or migrated explicitly.

| Part | What a researcher can inspect |
| --- | --- |
| Coverage | Per requested source/version, distinguish searched, unavailable and reference-only evidence. For a searched source expose full-source or selected-row scope, retained and indexed counts, unindexed count and hit count. Zero hits applies only to that scope. A reference-only entry provides its citation and availability reason. |
| Source hit | Record reference, original notation and fields, literal or reviewed-core basis, issues and any reviewed annotations. `get_record` exposes the same source record fields and index disposition. |
| Specimen | Reported chemistry and explicitly unknown fields when assigned. An unresolved correspondence exposes the issue and leaves the specimen unassigned. A query sequence can retrieve multiple reported specimens. |
| Observation | Source and subject references, endpoint, assay conditions, original value text, comparator and stated unit or its unknown state. Keep separate reported occurrences, including repeated native IDs at different table locators. |
| Link to a shared observation | A verified shared observation appears once with its matching source records and link bases. When its authoritative source is outside the selection, expose a reference with the subject and link bases. Include the measured values only when the authoritative source is in scope. |

A missing or corrupt snapshot, an unsupported format, an identity mismatch
and an invalid sequence or selector produce diagnostic failures before
returning query coverage. A valid source search with zero hits succeeds.
A locator absent from a searched version is absent within that coverage.
A missing version returns unavailable coverage even when another requested
source returns evidence. An annotation retains its reported meaning and
scope. An assay-specific observed negative retains its criteria. Absence of
a record keeps evidence unknown. Family terms and endpoints stay extensible,
with no required AMP or CPP fields for general records.

## Local snapshot lifecycle

Use an optional local SQLite artifact and a reader distributed as code.
Keep the storage schema private to the artifact reader. Use separate source
and native locator identities so SQL row IDs and local paths can change
without changing record references. Each snapshot carries an ordered source
manifest with content digests, exact versions, coverage, and parser and
curation revisions, plus the logical digest of its assembled evidence. A
receipt can additionally record the SHA-256 of the SQLite file for exact
byte custody. Moving the verified file preserves the query identity.

| Step | Proposed operator behavior |
| --- | --- |
| Prepare | Supply reviewed local inputs and their exact pins, source coverage and reuse basis. Stage a candidate independently of existing snapshots. Prepare a new identity when a source version, selected scope, mapping or scientific content changes. |
| Verify | Check native row and field retention, locator uniqueness, link integrity, counts and received curation. Report changes relative to the previous snapshot, including indexed/unindexed counts, changed coverage and any curated mappings that need review. A failed candidate leaves the older snapshot available. |
| Install | Place the verified file under its identity without replacing an existing artifact. Reuse an existing verified identity on repeat. Preserve old snapshots and receipts according to local custody. |
| Use or roll back | Choose the verified path and pin its expected identity in the workflow. Switch by naming another snapshot. Keep installation and selection explicit. |

The first reader only opens a caller-supplied local artifact. Refresh and
installation stay in separately invoked maintainer tooling. Use explicit
version selection to make research workflows replayable. A convenience
alias can be proposed later for interactive use with an explicit resolution
to an identity. Source acquisition, dataset redistribution and refreshed
versions have their own review. In the received pilot the Wender full-text
redistribution terms are unverified. CPPsite3's repository and Zenodo
archive declare MIT. The main CSV in the archive matches the frozen input
byte for byte. [Distribution check](peptide_evidence_snapshot_refresh_proposal_2026_11_24.md#cppsite3-distribution-check).
The retained HydrAMP article XML declares CC BY 4.0. Keep each source's
actual terms and citation with any reviewed export.
[Retained sources and terms](peptide_evidence_database_proposal_2026_11_24.md#proposed-pilot-sources-and-retention).

PeptideMT owns source mappings, evidence lookup and peptide interpretation.
MolSysMT owns chemical identity operations. PyUnitWizard owns typed
quantities and conversion when that capability is commissioned. Recorda
can optionally journal the chosen snapshot and query in a caller's workflow.
The evidenced version and operation remain in the reader response. Saved
predictor results have a later, separate receiving path.
[Responsibilities](../MOLSYSSUITE_GUIDE.md#component-responsibility-map) ·
[Existing Recorda integration boundary](hydramp_result_contract.md#optional-recording-and-attribution).

## Receiving criteria

The agreed method set uses the existing evidence receiving rules. The exact
developer snapshot is the parity reference for the package reader. An
artifact format change would require an explicit transition.

- Verify the same penetratin and Hydraganan-2 hit order, specimen assignment,
  observations and original values through the installed reader. Check the
  two curated CPPsite3 rows, exact-version and partial-source selection,
  the empty query and the unindexed locator.
- Check same-sequence records with distinct chemistry and conflicting source
  annotations. Use invented evidence from another functional family to show
  that the result requires no fixed family schema. Confirm that shared
  observation links respect source selection.
- Verify replay from a copied snapshot, identity pinning and diagnostic
  failures for unsupported or corrupt artifacts. Check the cost of repeated
  lookups after verification within one open view.
- Verify the installed reader from an isolated local artifact in the supported
  development environment. Keep the package import and query independent of
  developer scripts, private case paths and optional scientific engines.

Review the maintainer refresh tooling in a separate step, including a
failed refresh that leaves the older snapshot readable.
Similarity searches, assay filtering, batch lookup and custom source imports
can be reviewed against concrete research cases after that route is received.

## Installed reader receiving

The [reader](../src/peptidemt/evidence.py) opens the existing version-1 pilot
SQLite artifact directly. It verifies the SQLite file, manifest, logical
content and record/observation correspondence once per open view. Queries
use the verified read transaction, and results detach from the connection.
The [user guide](../docs/content/user/peptide_evidence.md) documents the
supported calls and result states.

An offline build from a staged source copy produced and installed one local
wheel using `MolI_dev@3.14`. Its development version is `0.1.0+unknown`
because the staged copy has no Git metadata. The installed module matches
the staged source bytes. The check ran on Python 3.14.10 and SQLite 3.54.1
with the wheel target explicitly added to an isolated interpreter outside
the checkout. The runtime used the standard library and wheel only.

Seven sequence queries matched the stored pilot readbacks from a renamed
copy of the snapshot. They include all-source and source-filtered
penetratin/Hydraganan-2 searches, the missing-version partial result and
the empty search. The API also recovered the original notation and native
fields of unindexed CPPsite3 row `6602`. The manifest, original hits,
curated fields, observation values and coverage agreed with the retained
readbacks. Identity mismatch, a changed SQLite copy, unsupported format
and an absent file produced the expected diagnostics. The pilot and its
two input hashes still match the original receipts.

The earlier **79 selected source tests** cover the detached readback,
shared-observation selection, distinct reported chemistry and additional
invented family controls. On the destination host, opening and verifying
the copied SQLite snapshot took about **0.31 s**. Within one open view, the
median of seven queries was **6.50 ms** for 161 penetratin hits and
**0.31 ms** for two Hydraganan-2 hits. These are one-host, one-CPU
measurements for this exact local artifact. The wheel, byte hashes, source
manifest, isolated readbacks and receipt are in
`local_data/peptide-evidence-public-reader-2026-11-24/`.

The user-guide example ran against the installed wheel and the new API
reference section passed the strict Sphinx text build. The broader API
reference check reported an existing unresolved class reference in
`AssessmentSet.findings`.

## Local integration candidate on Forgejo main

**2026-11-25.** The isolated reader-only commit
`0a18fe92b377da7c2d3c80ffadacd71764654296` is based on the verified
Forgejo main `688299fcd13f4daebb74fe04cb5d9a3b0f11ca3d`. It contains
the exact previously received reader bytes, user and API documentation,
the [source-specific distribution assessment](peptide_evidence_distribution.md)
and independent tests using invented SQLite rows. The tests carry their
own fixture schema and run independently of the maintainer producer
scripts and private source captures.

All **476 package tests** passed on the exact source in an isolated
checkout with `MolI_dev@3.14`. Ruff, the developer-guide index and
Git whitespace checks passed. The focused API reference passed a strict
Sphinx text build. The full documentation comparison is recorded below.
The offline package build produced
`peptidemt-0.1.0+135.g0a18fe9-py3-none-any.whl`, SHA-256
`407ab08db3ff22391b264f179b988d691c637cf3f71202fd24c39a54473706e7`.
The wheel inventory matches the packaged source and distribution
metadata. Package data for the reader is supplied separately.

The wheel was installed into a temporary target. Its reader reproduced
all seven stored queries and the unindexed locator from a renamed
copy of the verified SQLite snapshot in a fresh isolated Python 3.14.10
process with site loading disabled. Payloads, ordering, coverage, the
manifest, observations and attribution links matched the retained
baseline. A mismatched snapshot identity was refused. The original
snapshot digest and exact reader bytes matched the prior receipts.

The checkout, source checks, wheel and installed readback receipt are
in `local_data/peptide-evidence-reader-candidate-nzMfOC/`. The combined
snapshot and historical captures remain in their original custody. This
is a local review candidate. Forgejo CI, integration and any separately
distributed data artifact retain their respective approval and evidence.

## Full documentation comparison

**2026-11-25.** Peer builds use the exact reader candidate `0a18fe9`
and its Forgejo main parent `688299f`, Sphinx 9.2.0 and MyST Parser
5.1.0. The documented PyData Sphinx Theme series was supplied by the
verified 0.22.0 wheel. Existing Conda cache files supply the other
documentation extensions. The isolated import overlay leaves the shared
`MolI_dev@3.14` dependencies in place. Both source trees ran the
repository's HTML and doctest builders with `-n -W --keep-going`.
[PyData Sphinx Theme 0.22.0](https://pypi.org/project/pydata-sphinx-theme/0.22.0/).

Both doctest runs passed all six examples. The candidate HTML contains
the new user guide and linked API reference. Both strict HTML commands
returned status 1 with the same seven warnings after normalizing source
paths. One warning is an unresolved class role in
`AssessmentSet.findings`. The six others are MyST links from existing
assessment and PerseuCPP pages to files outside the documentation
source tree. The candidate adds no warnings. The rendered files and
exact-source logs are in
`local_data/peptide-evidence-reader-candidate-nzMfOC/full-docs-196b0oo1/`.
The strict HTML gate remains open while those existing warnings remain.

Forgejo main was still `688299f` at readback. The native Actions task
list for PeptideMT was empty and the platform issues still tracked the
runner pilot and interim procedure. At that point the reader was a
standalone local candidate. [MolI #69](https://git.uibcdf.org/MolI/MolI/issues/69) ·
[MolI-git #9](https://git.uibcdf.org/MolI/MolI-git/issues/9).

## Local integration with the accepted D52 work

**2026-11-25.** Commit `82eef92a9cdb5784645ac4534948a6f76f63b0a3` on
`integrate/peptide-evidence-reader` combines the D52 integration
`5d961cf` and the verified reader `0a18fe9` in a separate checkout.
The source and tests for the reader match its producer bytes. The D52
interface and K/N source match their integration parent. The only shared
path, `docs/api/public.rst`, merged automatically. The rendered API
contains the reader, paired interface context and saved burial entries.
[D52 baseline](d52_bindingmt_consumer_case_disposition_2026_11_24.md#local-integration-candidate-for-peptidemt-main).

On Python 3.14.10 with an isolated source overlay on `MolI_dev@3.14`,
27 focused interface and reader tests and six Sphinx doctests passed.
Ruff, `pip check`, the developer-guide index and Git whitespace checks
passed. A single read-only query of a renamed private snapshot copy
reproduced all 161 ordered penetratin hits and the three-source coverage
from the original readback. Both the copy and the original retained
their hashes. The strict HTML build rendered both APIs and returned
status 1 with the same seven normalized warnings as before.

The combined source candidate is local. Its scope is focused integration
validation using the existing source and saved data. Full CI remains
deferred, and the combined SQLite snapshot stays in private custody.
The exact checks are recorded in the ignored task's
`local_data/peptide-evidence-d52-integration-2026-11-25-bwNlT9/INTEGRATION-RECEIPT.json`.

## Strict documentation repair

**2026-11-25.** Local commit `f4989a3` corrects the seven inherited
Sphinx diagnostics on the combined source. The `AssessmentSet.findings`
docstring describes its tuple without triggering a class role. The six
source-record links in the assessment and PerseuCPP guides point to the
same four verified documents at immutable Forgejo commit `688299f`.
The Python syntax tree is unchanged apart from the docstring.

Strict Sphinx HTML and doctest builds both pass without warnings. The
rendered reference retains the evidence reader and D52 interface API,
and all six doctests pass. The candidate is local and the full suite
remains deferred. The [CPPsite3 v1 snapshot for distribution review](peptide_evidence_distribution.md#cppsite3-v1-snapshot-for-distribution-review)
has its own source manifest and readback.
