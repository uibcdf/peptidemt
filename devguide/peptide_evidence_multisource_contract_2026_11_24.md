# Multi-source peptide evidence lookup pilot

**Finite local pilot received, 2026-11-24.** The developer tool queries the
[received full CPPsite3 index](cppsite3_full_source_import_proposal_2026_11_24.md#sqlite-prototype-receiving)
and the curated evidence from the [received five-record pilot](peptide_evidence_pilot_contract_2026_11_24.md#finite-real-receiving)
in one immutable SQLite snapshot. The [receiving checks](#local-sqlite-receiving)
verify the combined import and both sequence queries. Public interfaces and
production storage remain for review.

## Snapshot composition and identity

| Source | Fixed version | Coverage in the pilot snapshot |
| --- | --- | --- |
| CPPsite3 (`cppsite3`) | Commit `f6cccf8b316720c43fbcbeee172c3db8fc512b35` and its received CSV digest | All 6,788 rows, including 1,931 retained without a literal key. Two rows also carry the reviewed interpretation from the five-record pilot. |
| Wender (`wender2000`) | PMC27168 indexed capture pinned in the five-record pilot | Selected evidence from Table 1, Antennapedia43–58. One curated record with the reported uptake fit. |
| HydrAMP (`hydramp2023`) | `PMC10017685.1`, pinned article XML and D46 review lineage | Selected evidence from Table 1 XML row `3` and Table 2 XML row `40`. Two curated records with separate reported MIC observations. |

Use one version per source in this pilot. Bind the ordered source manifest,
each content digest and coverage, and the reviewed curation revision to the
logical snapshot identity. Other versions or revised curation would produce
another snapshot. A source record's identity is its source, immutable
version and native locator. For example, the two HydrAMP table locations
remain distinct even though the paper reports the same ID `2` in both.

Rows `2126` and `7932` enter once from the full CPPsite3 index. Apply the
reviewed interpretation by exact record identity and verified native values.
Retain the interpretation and its provenance alongside the original fields.
Keep the scoped qualitative annotation on `2126` and the sequence/name
conflict and unassigned specimen on `7932`. Refuse an assembly with a
missing or changed record needed by that interpretation. Keep both input
snapshots, the frozen source files and all original receipts in their
existing custody. [Five-record mapping review](peptide_evidence_pilot_contract_2026_11_24.md#five-record-mapping-review).

## Query and coverage

Supply an immutable snapshot and a nonempty uppercase string over the 20
canonical residue symbols. Match the exact string against each source's
index keys. Label the basis as its literal source sequence or its reviewed
relation to the residue core of a reported specimen. Preserve source
notation, chemistry and uncertainty. Source-scoped locator lookup can also
retrieve a retained row without an index key. No sequence rewriting is part
of the lookup. [Original lookup contract](peptide_evidence_pilot_contract_2026_11_24.md#exact-sequence-lookup).

| Source selection | Result |
| --- | --- |
| Omitted | Search every declared source. Report the exact versions and coverage used. |
| Source ID | Use that ID's version from the specified snapshot. |
| Source ID and exact version | Search only that version. If absent, report the requested source/version as unavailable and continue with the other requested sources. Do not substitute another version. |
| Invalid selector or sequence | Return an input diagnostic. An explicitly empty selection is invalid. Repeated equivalent selectors resolve to a single search. |
| Missing or invalid snapshot | Return a snapshot error. No query coverage has been verified. |

Report coverage for each requested source. For a searched source, report
its exact version, full or selected-row coverage, retained/indexed/unindexed
row counts and the hit count. Zero hits applies within that declared scope.
For an unavailable source/version, report the reason and omit a hit count.
A source outside the selection is outside the result's coverage. Use
manifest order across sources and the retained source order within each
source, independent of the selector order. List unavailable requests after
searched sources, in first request order. An available version and a
separately requested unavailable version of the same source have distinct
coverage entries.

Return source hits, reported specimens or unresolved assignments, source
annotations and linked experimental observations. Preserve each observation's
subject, endpoint, values, units, comparators and conditions. A demonstrated
shared experiment appears once with its participating source records. For a
verified link to an observation whose authoritative source falls outside the
selection, return the provenance reference without including its measured
values in the selected results. A linked record from a selected source can
provide observation context without counting as a sequence hit. A sequence
match establishes neither specimen equivalence nor experimental independence.
[Evidence interpretation](peptide_evidence_database_proposal_2026_11_24.md#what-a-sequence-lookup-should-answer).

## Checked expectations for the combined pilot

A read-only check verified the SHA-256 digests of both input snapshots. The
two overlapping CPPsite3 rows have the same version, literal key and all
20 native fields in both. The 160 ordered penetratin IDs from the CPPsite3
index matched the saved query. The Hydraganan-2 sequence has no literal hit
in that CPPsite3 version. These checks established the expected total of
**6,791 source records**, **4,860 indexed records** and **1,931 unindexed
records** for the assembly.

| Query | Selected sources | Expected result |
| --- | --- | --- |
| Penetratin | All | 161 source hits, including all 160 CPPsite3 hits in their received order and one Wender record. One experimental uptake fit. Retain the unknown `Vmax` unit, discrepant temperatures and unassigned CPPsite3 row `7932`. |
| Penetratin | CPPsite3 | 160 source hits. Include the scoped annotation and conflict. The Wender fit is outside coverage. |
| Penetratin | Wender | One source hit and the uptake fit, with selected-row coverage. |
| Penetratin | Another exact CPPsite3 version and Wender | Requested CPPsite3 version unavailable. The Wender hit and fit remain available. |
| Hydraganan-2 | All | Two HydrAMP source hits and both reported MICs, 16 and 128 µg/mL for ATCC 25922, at separate table locators. CPPsite3 and the Wender subset report zero hits. |
| `ACDEFGHIKLMNPQRSTVWY` | All | Zero exact hits across the declared coverage. |

For implementation review, also check source-locator access to an unindexed
row, deterministic replay from a copied snapshot, idempotent assembly and
refusal of a changed input or broken curation reference. Use invented data
to exercise shared-observation links and source filtering independently of
these real cases. The pilot covers local receiving and lookup of source
records, annotations and reported observations. Predictor results, new
source admissions, distribution and a production interface remain separate
decisions.

## Local SQLite receiving

Run the [developer tool](../devtools/peptide_evidence_multisource.py) from
the checkout with the authorized development interpreter. Supply the two
exact materialized inputs located by their existing private receipts. Use
the filename reported by `build` for subsequent commands and preserve it
when copying the snapshot. Omit `--source` to query all three sources or
repeat it to request several sources or source versions.

```bash
python -m devtools.peptide_evidence_multisource build \
  --cppsite3 RECEIVED_CPPSITE3.sqlite3 --curated RECEIVED_FIVE_RECORDS.json \
  --store SNAPSHOT_DIRECTORY

python -m devtools.peptide_evidence_multisource lookup \
  --snapshot SNAPSHOT.sqlite3 --source cppsite3 RQIKIWFQNRRMKWKK

python -m devtools.peptide_evidence_multisource get \
  --snapshot SNAPSHOT.sqlite3 --source cppsite3 6602

python -m devtools.peptide_evidence_multisource verify --snapshot SNAPSHOT.sqlite3
```

The build verified both input identities and stored **6,791 records** and
**three observations**. An ordered comparison checked all 20 native CPPsite3
fields, index keys, dispositions, issues and qualifiers for all 6,788 rows.
The 160 CPPsite3 hits appeared once each and in their received order. Row
`2126` retained its reviewed annotation and `7932` retained its conflict and
unassigned specimen. Both HydrAMP records and all three linked observations
matched the five-record readbacks, including the unknown `Vmax` unit and the
two separate MIC reports. The source filters and empty query produced the
expected outputs above. Source-locator lookup returned the original notation
of unindexed row `6602`.

The second build reused the same file with unchanged bytes. Both sequence
queries, the unindexed-row lookup and verification replayed byte-for-byte
in fresh processes from a directory containing only the copied snapshot.
Assembly rejected a changed copy of the CPPsite3 input and the existing
snapshot remained intact. Both original input hashes still matched their
receipts. The private snapshot, readbacks and execution receipt are in
`local_data/peptide-evidence-multisource-2026-11-24/`.

The resulting file is 7,188,480 bytes (6.86 MiB). On one logical CPU in
`MolI_dev@3.14` (Python 3.14.10, SQLite 3.54.1), the supervised build took
about 0.72 s and each supervised query about 0.26 s. The lookup uses a
sequence index after checking SQLite integrity and the complete logical
content digest on each open. The times include process startup and
supervisor polling and describe this small local prototype. The selected
tests passed **75 checks**, including six [multi-source controls](../tests/test_peptide_evidence_multisource.py)
for filtering linked evidence, malformed requests, corruption and assembly
failures. These results support review of the finite lookup behavior.
The [public API and snapshot lifecycle proposal](peptide_evidence_public_api_proposal_2026_11_24.md)
uses the verified readbacks as its parity reference.

## Offline reconstruction from retained inputs

The full reconstruction starts with the reviewed five-record mapping and the
five retained source files. The five-record mapping receipt locates the frozen
CPPsite3 CSV, the Wender capture, the HydrAMP audit and the D46 review. The
five-record receiving receipt pins those files and the HydrAMP article XML.
Use the received copy of the XML and check its digest against that receipt.
The reconstruction does not need the materialized inputs or the combined
database. The retained copies serve as comparison references.

Run the developer tools from the checkout in `MolI_dev@3.14`. Use new output
directories. In the commands below, paths in uppercase are the verified
inputs and chosen outputs. The first two commands print the input paths for
the third command.

```bash
python -m devtools.peptide_evidence_pilot import-reviewed \
  --candidate REVIEWED_MAPPING.json --wender-capture WENDER_CAPTURE.json \
  --cppsite3-csv CPPSITE3.csv --hydramp-source HYDRAMP_AUDIT.json \
  --hydramp-review D46_REVIEW.json --hydramp-xml HYDRAMP_ARTICLE.xml \
  --store CURATED_DIRECTORY

python -m devtools.cppsite3_evidence_index build \
  --source CPPSITE3.csv --store CPPSITE3_DIRECTORY

python -m devtools.peptide_evidence_multisource build \
  --cppsite3 BUILT_CPPSITE3.sqlite3 --curated BUILT_CURATED.json \
  --store SNAPSHOT_DIRECTORY
```

The reconstruction with Python 3.14.10 and SQLite 3.54.1 reproduced the logical
identities and SHA-256 digests of all three artifacts. The combined SQLite
file retained **6,791 source records and three observations**, with logical
identity `fada26bfb23a5b9c059e23e65639aee3c9e864d0a48f14caef0d64ad88c805d8`
and file digest `b368d7d6bf6d636bc30baa60cc3c04dcfa0246361e0db038b3be65f5dfa0f82b`.
The file digest establishes exact reproduction in this environment. The
reader uses the logical identity to verify the evidence independently of its
location.

The exact retained wheel files were checked against the installed reader.
In an isolated interpreter that reader opened a relocated copy of the new
snapshot, matched the previous manifest and reproduced seven query readbacks
and the unindexed CPPsite3 locator `6602`. The comparisons covered ordered
hits, reported values and coverage, including an unavailable source version.
The first comparison of locator coverage omitted the reader's `hit_count`.
The diagnosed retry compared the complete coverage without rebuilding the
snapshot again. The original inputs and snapshots retained their digests.

The run used one CPU and one numerical thread. The rebuild and reader
comparison ran sequentially with local files only. The executable procedure,
artifact digests and both verification receipts are in ignored custody under
`local_data/peptide-evidence-offline-rebuild-2026-11-24-7td3tz/`. The record
confirms reconstruction of the existing local pilot. A new source version
needs a reviewed correspondence and reuse decision before a real refresh.
[Refresh pilot](peptide_evidence_snapshot_refresh_proposal_2026_11_24.md#local-receiving) ·
[Source coverage and terms](peptide_evidence_database_proposal_2026_11_24.md#proposed-pilot-sources-and-retention).
