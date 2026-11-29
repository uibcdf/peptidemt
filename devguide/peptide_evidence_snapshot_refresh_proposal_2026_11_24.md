# Peptide evidence snapshot refresh pilot

**Finite local pilot received, 2026-11-24.** The change report and guarded
installation were exercised with two versions of an invented catalogue and
a fixed invented primary source. The [local receiving](#local-receiving)
uses the installed reader and keeps the exact real pilot in its custody.
[Reader and lifecycle](peptide_evidence_public_api_proposal_2026_11_24.md) ·
[Received multi-source pilot](peptide_evidence_multisource_contract_2026_11_24.md#local-sqlite-receiving).

## Inputs and comparison

Supply the previous snapshot with its expected logical identity and a
candidate prepared from explicit, reviewed local inputs. Pin the source
versions and digests, selection scope, extraction and curation revisions,
and recorded reuse basis. The pilot refreshes one source at a time. Other
source inputs retain their version and digest. Report any affected links
to or from those sources.

A record keeps its full `source`, `version` and `locator` reference in each
snapshot. A change report may align records across versions when the source
documents stable identifiers or a reviewed correspondence explicitly pairs
the two references. Record the basis for the alignment. A repeated row
number, name or sequence alone supplies insufficient correspondence. For
an unaligned record report its presence in the old or new coverage. Keep
unresolved correspondences visible. Report absence within the declared
coverage, including when the new source contains only a selected subset.

## Change report

Produce a summary for review and a deterministic, structured report with
the underlying record references. Keep the detailed report in local
custody. Bind the report to the verified baseline identity, exact candidate
identity and candidate file digest. Compare the following independently so
that an unchanged total cannot hide changed evidence membership.

| Part | Expected information |
| --- | --- |
| Sources and coverage | Old and candidate version, digest, citation, reuse basis and curation revision. Report full or selected coverage, availability, retained/indexed/unindexed counts and changes to the selection. |
| Native records | Aligned unchanged and changed records, records present on only one side and unresolved alignment. Identify the fields that changed, retaining both native references. Report relative order changes among aligned records. |
| Sequence index | Old and candidate key and match basis, gains and losses of indexability, and new or resolved flags. Show the ordered membership changes for affected keys. |
| Curated evidence | Old and candidate specimen assignments, annotations, observation links and affected assay values or context. Identify which mappings remain valid, have an explicit new review disposition, or still require review. Preserve shared observation identity when its authoritative subject and supporting evidence still apply. |
| Verification | Candidate integrity, source-pin and correspondence checks, installed-reader replay cases and failure diagnostics. State eligibility for local installation or the exact reasons it is held or invalid. Keep the evidence and checks tied to the candidate tested. |

A report marks a candidate eligible after the required checks pass. It marks
verified content with a pending curation disposition as held. A digest
mismatch, unsupported format or broken link is invalid and records the
failed check and the attempted input identity.

A source-version change rebinds its record references. Report the rebinding
separately from changes to raw content and scientific conclusions. Keep an
observation in its original source and context unless a reviewed mapping
establishes the applicable new context. A missing link or a changed
annotation has no implied biological interpretation.

## Installation conditions

1. Verify both snapshot identities and the candidate's byte digest. Check
   source pins, scope, approved mappings, native records, locator uniqueness,
   index dispositions, and observation subjects and links. A reused source
   version with changed source bytes requires a new capture identity.
2. Reconcile the change report with the candidate. Resolve affected curated
   fields and links explicitly, including a documented retirement when
   a mapping no longer applies. An unresolved alignment may remain visible
   when it carries no evidence across versions. A candidate that depends on
   unresolved correspondence for a curated claim stays held.
3. Open the candidate with the installed reader. Verify expected query
   membership and native locator access, available observations and coverage.
   Reopen the old snapshot by its original identity and verify the expected
   original results. Include a copied-candidate query in the pilot.
4. Install only the exact verified artifact through an explicit local
   operation. Recheck the candidate bytes before publication and publish a
   complete file under its logical identity without replacement. If a file
   with the same logical identity is already present, verify it and reuse it.
   Record its actual byte digest if it differs from the candidate encoding.
   A conflicting or invalid destination stops installation.

Record the baseline, candidate, report and installed identities, result and
diagnostics in a local receipt. A held or invalid candidate leaves the
previous snapshot available. Research workflows choose the old or new
snapshot by explicit path and expected identity. Installation does not change
the snapshot selected by any workflow.

## Simulated refresh and expected outcomes

The invented catalogue declares stable accessions `C01`–`C05`. Its full
coverage changes from `catalogue@1` to `catalogue@2`. The fixed
`study@1` keeps record `P01`, literal key `MNPQ`, and reported observation
`E1` on `P01`. A reviewed link from catalogue record `C01` to `E1` is
explicitly confirmed for the new catalogue version. The table specifies
the catalogue's native strings and the candidate's intended curation.

| Catalogue accession | Version 1 | Version 2 | Expected report entry |
| --- | --- | --- | --- |
| `C01` | `MNPQ`, linked to `E1` | `MNPQ`, same link with reviewed correspondence | Native values unchanged. Reference rebound and observation link retained. |
| `C02` | `aQVT`, retained without a key | `AQVT`, literal key | Native sequence change and gain of indexability. Preserve the lowercase string in version 1. |
| `C03` | `MNPQ` with a reviewed annotation | `LQHG`, previous annotation retired | Changed exact key. Explicit review records that the previous annotation stays with version 1. |
| `C04` | `LQHG` | Absent | Prior record absent from the candidate's declared full coverage. |
| `C05` | Absent | `MNPQ` | New record within the candidate's declared full coverage. |

Catalogue native order changes from `[C01, C02, C03, C04]` to
`[C05, C03, C02, C01]`. The snapshot declares the catalogue before the
study in both versions. Catalogue coverage is **4 retained, 3 indexed,
1 unindexed** before refresh and **4 retained, 4 indexed, 0 unindexed** after.

| Reader check | Baseline | Candidate with reviewed curation |
| --- | --- | --- |
| Exact `MNPQ`, all sources | `C01`, `C03`, `P01` in that order, with one observation `E1` | `C05`, `C01`, `P01` in that order, with the same single `E1` |
| Exact `AQVT`, all sources | Zero indexed hits | `C02` |
| Exact `LQHG`, all sources | `C04` | `C03` |
| Source-locator `C02` in the catalogue version present | Original `aQVT`, no key | Original `AQVT`, literal key |
| Exact `MNPQ`, catalogue only | Catalogue hits and the `E1` reference | Updated catalogue hits and the `E1` reference |
| Request the previous catalogue version while opening the candidate | Version 1 is searchable when the baseline is open | Version 1 returns unavailable coverage. The baseline remains independently queryable. |

The successful report has one unchanged native pair, two changed pairs,
one record present only in each version, one key gain, one key replacement
and a relative-order change. `MNPQ` still has three hits across all sources,
with different membership and order. `E1` retains its authoritative source
and reported value. Catalogue-only queries keep its provenance reference.

Include two failure controls in the pilot. Remove the review disposition
for the changed `C03` mapping and expect a held candidate. Give the
candidate a link to a missing observation and expect rejection. In both
cases check the old snapshot's bytes and replay. For a successful candidate,
also check idempotent installation and replay after copying it to another
location.

## Local receiving

The [maintainer tool](../devtools/peptide_evidence_refresh.py) starts with
two prepared version-1 SQLite snapshots. It compares one changed source and
keeps the fixed source manifests and native rows bound to their received
identities. The report contains native field differences, index transitions,
curated changes, ordered sequence memberships and unresolved repeated
locators. An exact observation or source link keeps its original context.

The reviewed input file uses `peptidemt.snapshot_refresh_review@1`.
It supplies `baseline` and `candidate` logical IDs and file SHA-256 digests,
the refreshed `source`, an `alignment` with a basis and explicit old/new
locator pairs, `record_dispositions` and `observation_dispositions`, and
`replay` expectations for each snapshot. A record disposition gives the
before and after source/version/locator references (null on an absent
side) and a reason. The [invented fixture](../tests/test_peptide_evidence_refresh.py)
shows the prepared snapshots and review, including all query and locator
expectations.

```bash
python -m devtools.peptide_evidence_refresh compare \
  --baseline BASELINE.sqlite3 --candidate CANDIDATE.sqlite3 \
  --review REVIEW.json > REPORT.json

python -m devtools.peptide_evidence_refresh install \
  --baseline BASELINE.sqlite3 --candidate CANDIDATE.sqlite3 \
  --review REVIEW.json --report REPORT.json --store SNAPSHOTS
```

Choose a new report filename for each comparison you retain. A comparison
exits 0 for `eligible`, 3 for `held` and 2 for `invalid`. Installation
recomputes the report and checks it against the supplied one. It verifies a
private staging copy before exposing the complete file under its logical
identity. Repeat installation validates and reuses the existing file.
The public reader continues to take an explicit path and identity.

The pilot used the unchanged local installed reader wheel in an isolated
Python 3.14.10 process. Comparing a renamed candidate copy produced the
same report bytes. The tool installed the candidate beside the baseline,
then reused the exact file on repeat. A fresh reader recovered the same
three `MNPQ` hits with the expected different membership and order. `E1`
kept subject `study@1/P01` and the original `>12 nM` invented value. A
missing curation review held the candidate. A broken observation link
invalidated it. Both installation attempts preserved the baseline bytes
and could be followed by replay at the original identity.

The selected suite passed **86 tests**, including seven refresh controls
covering declared alignment, changed membership, concurrent reuse and
failure without replacement. The earlier real snapshot hash still matches
its receipt. The synthetic snapshots, reports, readbacks and execution
receipt are in `local_data/peptide-evidence-snapshot-refresh-2026-11-24/`.
Real source acquisition and distribution retain their separate review.

## First real-source candidate review

### CPPsite3 distribution check

The Zenodo version listing returned one public deposit, `v1` (`20065423`),
with no further page. The 982,247-byte archive matches the deposited MD5
`abc4686a76a9773b810e7cf1034cbc93` and has SHA-256
`78ad67b7d43ec93861727ffb231db8bee543d10f88cd6e4a2097c84f67d360ac`.
The `cppsite3_main1.csv` member is byte-identical to the frozen input,
including native fields, row order and unindexed notation. The archive
supplies an alternative source for those exact bytes. The existing
CPPsite3 source identity and evidence coverage still apply. The metadata
and archived `LICENSE` declare MIT. Retain the notice with the archive and
assess separately sourced content on its own terms. This review inspected
the main CSV and license. [Zenodo deposit](https://doi.org/10.5281/zenodo.20065423) ·
[Version listing](https://zenodo.org/api/records/20065423/versions) ·
[Frozen input](cppsite3_full_source_import_proposal_2026_11_24.md#frozen-input).

The CPPsite3 web summary reports 6,788 entries and 4,143 unique peptides.
The frozen CSV also has 6,788 entries and contains 4,285 distinct literal
sequence strings. The site offers FASTA and structure downloads and a query
API. The inspected pages provide no stable export identity for the live
annotations. The different unique counts leave both the presence and cause
of a content change unresolved. [Official statistics](https://webs.iiitd.edu.in/raghava/cppsite3/stats1.php) ·
[Downloads](https://webs.iiitd.edu.in/raghava/cppsite3/downloads.php) ·
[API documentation](https://webs.iiitd.edu.in/raghava/cppsite3/api.php).

### Proposed historical CPPsite 2.0 to 3.0 replay

Use a bounded CPPsite 2.0 capture as the historical baseline and the
verified CPPsite3 snapshot as the later version. One annotated CPPsite 2.0
browse page was retained. Its 50 rows each have a unique locator within
the page. All 50 find the same locator in the CPPsite3 CSV and match all
13 displayed fields after reading the HTML cell text. The fields include
sequence, PMID, chirality, terminal modifications and cargo. CPPsite 2.0
documents ID uniqueness within its database. Cross-version alignment
requires an explicit basis for each pair. The published FASTA headers give
peptide names with repeats and omit the annotated fields needed here.
Redistribution terms for the captured CPPsite 2.0 records remain unverified.
[Annotated page](https://webs.iiitd.edu.in/raghava/cppsite/browse_sub1.php?col=5&page=3&token=Linear) ·
[CPPsite 2.0 fields](https://webs.iiitd.edu.in/raghava/cppsite/information.php) ·
[CPPsite 2.0 downloads](https://webs.iiitd.edu.in/raghava/cppsite/downloads.php).

For the first replay, propose six explicitly paired records from that page.
Pin the historical capture by page digest and selected locators. Keep the
Wender and HydrAMP versions fixed and verify their source records and
observations. The combined pilot builder is pinned to the exact received
inputs. The historical baseline needs separate preparation within the
current snapshot format.

| CPPsite locators | Expected control |
| --- | --- |
| `2102`, `2103` | Same p28 notation and name with distinct PubMed references. Two selected historical hits and five literal hits in the full CPPsite3 CSV. |
| `2120` | Recover the mixed-case notation by locator with no exact canonical key. |
| `2126` | Match L-Penetratin with the same PMID, chirality, termini and insulin cargo. One selected historical hit and 160 full CPPsite3 hits. Keep the Wender assay separately sourced and the `7932` conflict unresolved. |
| `2131`, `2132` | Keep both R8 forms distinct. They share the literal key and PMID and have different reported N-terminal modifications. Two selected historical hits and 125 full CPPsite3 hits. |

Declare the historical coverage as `selected_rows` and CPPsite3 as
`full_source`. Rows present solely in the full snapshot fall outside the
earlier captured selection. The seven CSV fields beyond the 13 displayed
columns also have different coverage. Report both differences before
interpreting any change in scientific evidence.

The archive, metadata, historical page and comparison receipt are in
`local_data/peptide-evidence-cppsite3-version-review-2gyQR4/`. The existing
combined snapshot's byte digest was rechecked. The proposed selection was
subsequently used in the [local historical replay](#local-historical-replay).

## Local historical replay

The investigator's continuation commissioned the six-record comparison.
A case-local producer prepared a version-1 historical SQLite snapshot
from the pinned page and the six reviewed correspondences. It preserved
the 13 displayed fields and applied the existing literal key rules.
CPPsite 2.0 contributes six records, five indexed and one unindexed.
The three fixed Wender and HydrAMP records and their three observations
were copied unchanged from the verified snapshot. Together they give
nine historical source records in this artifact. Its logical identity is
`1af6c1fa7d7f949301150379feb1097a90e9df901cda6f91c287468d6bdc2484`.

The maintainer comparison used the exact installed reader in an isolated
Python 3.14.10 interpreter. It verified four queries and three locator
lookups against each snapshot, with expected orders derived from the
retained source records and frozen CSV. CPPsite-only counts were **2 → 5**
for p28 and **2 → 125** for R8. All-source penetratin counts were **2 →
161**, including the same Wender record. Hydraganan-2 returned the same
two source records and two MIC observations on both sides. The installed
reader verified the equality of the full fixed records and all three
observation payloads and their match links. Row `2120` was retrievable
without a key in both snapshots, and the two R8 terminal modifications
remained distinct.

All six declared pairs matched on their 13 shared fields, retained their
index disposition and kept their relative order. The report's six native
changes each describe seven additional fields visible in the newer
capture. Its **6,782 candidate-only records** fall outside the six-row
historical selection. The comparison establishes neither when those
records entered the catalogue nor whether the values of the additional
fields changed. Row `2126` retains the received CPPsite3 annotation in
its modern context. Row `7932` retains its reported sequence conflict and
unassigned specimen. Omitting its disposition correctly held the report.

The comparison passed with the two explicit existing-curation dispositions
and gave the same report after relocation of the modern snapshot. The
historical and modern file digests remained stable. The new historical
snapshot, review declarations, full report and receipts are in ignored
custody under `local_data/peptide-evidence-cppsite-historical-replay-SK7t2Z/`.
No snapshot was installed or selected by this operation. The historical
capture remains a local receiving fixture with redistribution terms
unverified.
