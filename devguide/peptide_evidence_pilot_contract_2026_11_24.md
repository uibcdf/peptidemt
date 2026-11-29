# Peptide evidence pilot import and lookup contract

**Finite local pilot received, 2026-11-24.** The agreed first-release scope
covers source records, annotations and experimental observations. The
[synthetic implementation](#synthetic-implementation-and-checks) exercises
the lookup contract with invented data. The [five-record receiving](#finite-real-receiving)
verifies the two real queries. Public interface names and production
serialization and storage remain for review.
[Database proposal and selected sources](peptide_evidence_database_proposal_2026_11_24.md#proposed-pilot-sources-and-retention).

## Import

The importer receives a local, prepared set of records and its manifest.
Source-specific extraction and curation prepare that set against the already
reviewed inputs. CPPsite3 preparation selects two rows from the pinned CSV.
Wender and HydrAMP preparation uses the reviewed table extractions. The
pilot importer validates and indexes the prepared records offline. It can
use the same receiving contract for a new peptide family when its evidence
and field mappings are ready.

| Input | Required information |
| --- | --- |
| Source manifest | Source identifier, immutable version or capture, integrity digest, citation, attribution and applicable reuse notice. Declare selected record locators, coverage, the extraction or curation revision and the prepared payload digest. |
| Source record | Source version and original locator, original sequence or notation, name and source fields required by the approved extraction. Preserve native text and any declared meaning. A curated record identifies the reviewed extraction that supplied its facts. |
| Searchable sequence | An explicit canonical residue string and the basis for indexing it. The basis may be a literal source field or a reviewed relation to the residue core of a reported specimen. An unassigned sequence remains traceable through the source record. |
| Reported specimen | A source-scoped reference with reported chemistry and explicit unknown or conflicting fields. Link one when supported. Cross-source molecular equivalence requires its own evidence. |
| Annotation or measurement | The kind of evidence, source record, subject or specimen when known, endpoint or annotation, and conditions. For a measurement retain the original value text, comparator and unit or its unknown state. Preserve uncertainties, disagreements and the original locator. |

Preparation verifies the frozen source or retained capture against its
reviewed digest. The importer checks those source identifiers against the
reviewed pins and verifies the prepared payload digest. Paths and URLs
carried in provenance are references. A wrong version or digest, missing
selected record, duplicate locator within one source version or broken
evidence reference rejects the import with a diagnostic. A known conflict
within a present record can be indexed as a flagged source hit. It retains
its original fields and the reason the specimen assignment is unresolved.
A missing experimental field can also be represented explicitly. Both
cases leave the rest of the snapshot usable.

Successful import produces an immutable local snapshot with a stable
identity for the validated sources, selection, curation and prepared
content. The same inputs reproduce its content and record identities without
adding copies. Changing a source version, selected row or mapped content
produces a distinct snapshot.
A failed import leaves the previous snapshot available. Keep original files
in their existing custody and retain the provenance needed to replay a
successful lookup from the materialized snapshot.

## Exact sequence lookup

The caller supplies a snapshot and one nonempty, uppercase, one-letter
sequence over the 20 canonical residue symbols. The pilot uses exact string
equality. Lowercase, whitespace and modification notation return an input
diagnostic. Search can return a modified specimen through its declared core
or a source hit with unresolved chemistry. Limitations of predictor input
admission have their own execution scope. The leading `M`, for example,
remains an ordinary residue in a lookup.

The response identifies the original query, match rule, snapshot and source
coverage. It returns stable ties to each source record, its accession or
table locator, the match basis, applicable annotations or observations, and
record-specific uncertainty. Measurements remain attached to the reported
specimen and conditions. A derivative catalogue record can retain both its
own identity and a link to a demonstrated shared observation. Distinct
measurements and disagreements remain visible, including reports from the
same paper or strain.

Return the results in the manifest's source and selected-record order. An
empty search identifies the indexed subsets that were searched. An
unavailable requested subset is shown as such with a diagnostic. A
bibliographic reference outside the indexed scope can be listed as a
reference. A measured negative is an observation with an endpoint and
conditions. All four outcomes carry different information for a researcher.
A successfully materialized subset remains searchable when its original
source is offline. A corrupt snapshot is an error.

## Expected results for the selected records

The two queries use the same five-record snapshot. Source coverage shows
one Wender row, two CPPsite3 rows and two HydrAMP rows indexed. The full
CPPsite3 CSV counts belong to source documentation. Each result reports the
subset it actually searched.

| Query | Source record | Expected result |
| --- | --- | --- |
| Penetratin `RQIKIWFQNRRMKWKK` | Wender, Table 1, Antennapedia43–58 | Reviewed core match. The fluorescein–Ahx, C-terminally amidated specimen has apparent uptake `Km 427 µM` and reported `Vmax 0.41`, with unknown unit. Keep them in the same reported fit, with the Jurkat assay and the source temperature discrepancy. |
| Same query | CPPsite3 `2126` | Literal source hit. L-penetratin with the reported insulin cargo and source annotations, including a qualitative relative-permeability annotation. Retain the reference and each field's available context. |
| Same query | CPPsite3 `7932` | Flagged literal source hit. Preserve the reported name `nonaarginine (r9)`, D chirality and original annotation fields. The reported name conflicts with the sequence field. The response exposes that conflict and withholds specimen assignment and transfer of functional annotations to penetratin. |
| Hydraganan-2, exact shared sequence in the retained D46 review | HydrAMP, Table 1 XML row `3` | Reviewed source-sequence match. Reported MIC `16 µg/mL`, *E. coli* ATCC 25922, and C-terminal amide. Retain the source locator and any unresolved assay or chemistry details. |
| Same query | HydrAMP, Table 2 XML row `40` | Separate MIC observation at `128 µg/mL`, with the same reported strain and its own locator and conditions. Preserve both source occurrences and the limits on claims about comparable material and conditions. |

The CPP result has three source hits. Its Wender fit, CPPsite3 annotation and
CPPsite3 conflict have distinct meanings. The AMP result has two source hits
and two reported MIC observations. The pilot returns these measurements
directly, with the D47 classification retained in its separate historical
comparison record. [Evidence basis and source identities](peptide_evidence_database_proposal_2026_11_24.md).

## Proposed acceptance checks

- Check the two readbacks against the expected records above. Retain the
  unknown `Vmax` unit and the CPPsite3 sequence/name conflict. Keep the
  Hydraganan-2 measurements and locators separate.
- Verify exact sequence matching, invalid input, verified empty coverage
  and partial source availability. A leading `M` remains searchable.
- Use invented controls for a `>512 µg/mL` bound, a measured negative,
  overlapping AMP and CPP annotations, and a demonstrated observation with
  two source memberships. A same-sequence record alone never establishes
  either the same specimen or the same experiment.
- Import the same prepared set twice. Verify stable record identities and
  results. Change a version, omit a required row or break a reference to
  check that a failed import preserves the previous snapshot. An explicitly
  prepared new version should remain queryable alongside the earlier one.

PeptideMT owns source mappings, lookup and interpretation. Molecular identity
operations and typed quantity interchange remain with MolSysMT and
PyUnitWizard, respectively. Saved predictions retain a later receiving path
through the existing assessment contract. [MolSysSuite responsibilities](../MOLSYSSUITE_GUIDE.md#component-responsibility-map)
· [Assessment receiving](common_assessment_receiving_implementation_2026_11_12.md).

## Synthetic implementation and checks

The [developer tool](../devtools/peptide_evidence_pilot.py) receives a local
synthetic manifest and prepared JSON payload. The import command requires a
separately supplied reviewed manifest SHA-256. The manifest binds the payload
digest and records each source, version and locator selection. An immutable
JSON snapshot retains the manifest and payload bytes and is addressed by its
own SHA-256. Publication exposes a complete file and reuses an existing
byte-identical snapshot. The lookup verifies that snapshot and returns hits,
deduplicated linked observations and coverage without reopening the input
files. This is a developer interface with a bounded linear lookup.

The synthetic manifest contains a `sources` list and `payload_sha256`. The
payload has `records` and `observations` lists. The [invented fixtures and CLI checks](../tests/test_peptide_evidence_pilot.py)
show the data shapes, including explicit observation links, unresolved
chemistry and source coverage. For prepared synthetic inputs use the returned
`snapshot` value in the lookup command.

```bash
python devtools/peptide_evidence_pilot.py import \
  --manifest MANIFEST.json --manifest-sha256 REVIEWED_SHA256 \
  --payload PAYLOAD.json --store SNAPSHOT_DIRECTORY

python devtools/peptide_evidence_pilot.py lookup \
  --store SNAPSHOT_DIRECTORY --snapshot SNAPSHOT_SHA256 MNPQ
```

The selected checks pass **55 tests** under `MolI_dev@3.14` (Python 3.14.10).
They cover 17 new synthetic tests and 38 existing historical data-receiver
controls. The new checks cover canonical input, conflicting records,
unknown and censored values, shared observation links, concurrent initial
publication, version isolation, invalid and corrupt inputs, and fresh-process
CLI lookup after removing the invented input files. Ruff lint and format
checks pass for the two Python files.

## Five-record mapping review

The retained source bytes and the D46 review manifest were verified against
their recorded SHA-256 digests on 2026-11-24. A private candidate contains
the mapped fields, exact row identities and source references. The reviewed
mapping covers **five source records, three observations and four reported
values**. It includes one unresolved literal sequence hit. Receiving and
lookup of the real candidate are a separate step.

| Source locator | Sequence and specimen mapping | Evidence and fields retained |
| --- | --- | --- |
| Wender Table 1, Antennapedia43–58 | Use the reviewed core relationship. Preserve the reported labelled sequence notation and the fluorescein–Ahx and amide evidence from the indexed capture and footnote. | One apparent uptake-kinetic fit with two values. Keep `427` with `µM`, `0.41` with an unknown unit, the Jurkat assay, and the Methods `4 °C` and Results `3 °C` references. Keep temperature and per-fit uncertainty unresolved. |
| CPPsite3 row `2126`, PMID `24060698` | Index the unchanged `pepseq`. Retain the L designation and the two termini reported as free. Keep insulin as reported cargo and its linkage unknown. | Retain all 20 source fields in the private candidate. Keep `upef` as a qualitative annotation with its source context. The native cell-line field is `NA` and the curated value is unknown. |
| CPPsite3 row `7932`, PMID `34201507` | Index the unchanged `pepseq` as a flagged literal hit. The name refers to nonaarginine while the string matches the penetratin core. Keep the reported D designation in the native fields. | Preserve the original name and all 20 fields. The mapping leaves the specimen assignment unresolved. The normalized observation and annotation links are empty. |
| HydrAMP Table 1, XML row `3` | Use `raw_cells[2]` from C0 as the literal residue string, verified against the D46 occurrence digest. Retain the reported C-terminal amide. | Use `raw_cells[5]` for the ATCC 25922 MIC and verify it against D46. Retain `16 µg/mL`, original source ID `2` and the full table/row locator. The other strain-column discrepancy remains a source note. |
| HydrAMP Table 2, XML row `40` | Apply the same sequence rule and preserve its own source occurrence and reported amide. | Use `raw_cells[6]` for ATCC 25922 and retain `128 µg/mL`. Its original source ID is also `2`. Table and row distinguish the observations. |

The first lookup is expected to give three source hits, one reported fit
and one catalogue annotation. The conflicting hit remains visible and
unassigned. The second lookup is expected to give two source hits and two
reported MIC observations. Counting follows the source locators and evidence
links. A shared residue string alone establishes a sequence match.

The candidate and receipt remain in ignored custody. This mapping supplies
the expected readbacks for the pinned receiving below. The existing corpus
reviews retain the source provenance and use terms.
[CPP C1 literature review](cpp_first_scientific_case_proposal_2026_11_15.md#experimental-anchor-and-source-limits)
· [CPPsite3 source review](cpp_dataset_resources_2026_11_15.md#cppsite3-the-strongest-first-catalogue-candidate)
· [C0 measured-table audit](hydramp_C0_data_audit.md#historical-hydramp-panel-and-chemistry-gate).

## Finite real receiving

The investigator's continuation commissions receiving this exact candidate.
The developer tool's `import-reviewed` operation verifies the candidate and
five explicitly supplied SHA-256-pinned source files before publication. The
files cover the Wender capture, CPPsite3 CSV, HydrAMP audit and D46 review,
and the retained HydrAMP article XML. The new reviewed snapshot schema
retains the exact prepared bytes and source pins. The synthetic import and
snapshot formats remain available for invented fixtures. Original source
files and receipts keep their previous identities.

One receiving operation materialized five source records, three reported
observations and four reported values in local JSON snapshot
`e36f6458d0f7f4e8a5c33bab7de93364ecb0aa0216753c5db58785779a4e049d`.
The first two queries matched the reviewed source records and mapped values.

| Query | Verified result |
| --- | --- |
| Penetratin | Three source hits, one Wender fit and one CPPsite3 qualitative annotation. Wender's unknown `Vmax` unit and temperature discrepancy survive. CPPsite3 `7932` retains its native fields and conflict with the specimen unassigned. |
| Hydraganan-2 | Two source hits and two MIC observations, **16 and 128 µg/mL** for ATCC 25922. The original source ID `2` repeats. Distinct table and row locators identify the two observations. |

Both lookups replay byte-for-byte in fresh isolated processes from a
directory containing only the copied snapshot. The receipt records the
source digests, both original and replayed outputs and the bounded run. Full
readbacks and the snapshot remain in ignored custody. The final selected
test run passes **60 tests**, comprising 22 pilot tests with invented
inputs and 38 existing historical receiver controls. The new controls
exercise the separate receiving path, source mutation refusal and pinned
replay. This evidence covers exact receiving and lookup for the five-record
subset. Broader source imports, public interfaces and distribution remain
open design work. [CPPsite3 full-source audit and next import proposal](cppsite3_full_source_import_proposal_2026_11_24.md).
