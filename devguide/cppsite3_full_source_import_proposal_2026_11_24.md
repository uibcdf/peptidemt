# CPPsite3 full-source import contract proposal

**Full frozen source received in a SQLite developer prototype, 2026-11-24.**
The five-record pilot supplies the provenance and exact-lookup baseline.
The static audit accounts for every row in the frozen CPPsite3 CSV. The
[SQLite receiving](#sqlite-prototype-receiving) verifies the full import
against the private row ledger. The production interface remains open.
[Finite pilot](peptide_evidence_pilot_contract_2026_11_24.md#finite-real-receiving)
· [CPPsite3 source and terms](scientific_resources/datasets/cppsite.md).

## Frozen input

The retained `cppsite3_main1.csv` has Git commit
`f6cccf8b316720c43fbcbeee172c3db8fc512b35`, Git blob
`dd1343a40d113ce214842258361e0b4fe4628af7`, and SHA-256
`bac2e83f4f0d4ca95ee3f4d7d4cae65b9446ad1f3c912bc18ff76deedfb3751c`.
Strict UTF-8 CSV reading verifies 20 source fields and 6,788 logical
records. All native `id` values are unique positive decimal strings in
this version. The physical line count includes quoted record content.
Keep the exact file and original format separately from the materialized
index. The received MIT notice and the source citation accompany the local
data. The associated Zenodo v1 archive retains its separate identity.
[Original dataset description](https://doi.org/10.1016/j.drudis.2025.104421)
· [Associated deposit](https://doi.org/10.5281/zenodo.20065423).

## Audited coverage

| Disposition under the proposed rule | Source rows |
| --- | ---: |
| Exact literal key with no conflict detected by the audited checks | 4,850 |
| Exact literal key with a flagged conflict | 7 |
| Retained source notation without an exact literal key | 1,931 |
| **Total retained** | **6,788** |

The 4,857 keyed rows represent 2,707 distinct canonical strings. The full
CSV contains 4,285 distinct literal strings. No `pepseq` field is blank.
The 1,931 unindexed rows use case variants, whitespace or other notation
and symbols. Of those, 303 differ from a canonical string by case alone,
five by surrounding whitespace and one by both. These diagnostics only
compare text. Preserve the original notation and admit a searchable core
for such a row only through a separately reviewed mapping.

Six keyed rows have a positive reported `len` that differs from the number
of characters in their literal sequence. The seventh flag is `7932`, whose
name refers to nonaarginine while `pepseq` is the penetratin sequence. The
audit also finds 466 rows with a raw `len` of `0`, one of which has a valid
literal key. The proposed lookup keeps that key and marks the reported
length unavailable for comparison. These checks locate documented conflicts
and missing metadata. Chemical identity requires source-specific review.

Nineteen rows lack a positive PubMed ID and a reported patent reference.
Across the corpus, `pid=0` occurs in 257 rows, including records with a
reported patent. Preserve raw identifiers and qualifiers. Ten surplus
rows in two groups have the same 19 non-ID fields as another record.
Keep all source IDs and their memberships. A shared source row text or
sequence alone supplies insufficient evidence for a shared experiment.

## Proposed receiving contract

1. Verify the full source digest, version and header before staging an
   import. A different file enters as a separately reviewed source version.
2. Use source identity, exact version and native `id` as the record key.
   Retain all 20 fields as supplied, including case, spaces, control
   characters and native placeholder values. Use logical record order for
   replay and diagnostics. Reject malformed CSV, missing or duplicate IDs,
   and a manifest/count inconsistency before replacing anything.
3. Index `pepseq` by literal equality only when it is a nonempty string over
   the 20 uppercase canonical symbols. Retain source notation for unindexed
   rows and allow retrieval by source ID. Each row carries its reason for
   indexability or retention without a key. Preserve the raw `len` field
   and its qualifier or conflict under the audited rule.
4. Keep native chemistry, sequence, assay context and annotation separate.
   A literal key allows finding records with different reported chirality,
   termini or cargo. It asserts a sequence match. Interpret unavailable
   fields only under a documented, field-specific policy and keep the raw
   value alongside it. CPPsite3's `upef` stays a source annotation unless a
   separate source review establishes a particular experimental endpoint
   and specimen. Keep `7932` unassigned with its conflict visible in results.
5. Publish a local immutable version after verifying complete accounting.
   Bind the exact source bytes and mapping revision to the index identity.
   Reimporting the same input should reproduce the snapshot. On validation
   failure the previous snapshot remains queryable. Keep the source bytes
   and the detailed record ledger in local custody.

## Lookup and acceptance controls

- Querying the exact penetratin sequence against this full release returns
  **160 CPPsite3 records in source order**, including `7932` as a flagged
  literal hit. The private audit receipt preserves the expected ID list.
  All 160 belong to this frozen CSV. The separately sourced Wender fit
  keeps its own record and specimen.
- Query coverage reports the exact source version, 6,788 retained rows,
  4,857 indexed rows and 1,931 retained without an index key. A source-ID
  lookup reaches any retained row. An empty exact-sequence result describes
  the scope of that index.
- Check the six length mismatches, length `0`, the shared strings and
  identical field groups. A lowercase or modified source sequence stays
  in its native form. The original `id`, all fields and any qualifier
  survive an indexed or source-ID readback.
- Validate repeat import, byte/manifest refusal, source order and a
  clean replay of the index. Keep the existing two Hydraganan-2 results
  as the AMP compatibility control for the shared lookup contract.

The production interface and storage are open. Keep JSON for an explicit
exchange format and evaluate a local SQLite index for versioned records,
exact sequence and source-ID lookups, and transactional receiving. The test
should measure build cost, size, lookup latency and replay consistency on
this frozen release before selecting a backend or public API.

The record identity, coverage and lookup rules carry across peptide families.
Field meanings such as CPPsite3's placeholders and uptake annotations stay
with the CPPsite3 mapping. Further sources supply their own mappings.

## SQLite prototype receiving

The [developer tool](../devtools/cppsite3_evidence_index.py) receives the
exact pinned file into a single SQLite snapshot. It validates and stages
before publishing, checks SQLite integrity and the digest of the ordered
logical records, and uses the manifest digest as the snapshot identity.
Read-only lookup uses the stored sequence index and returns the native
fields with the audited disposition. Source-ID lookup includes records
without a sequence key. CPPsite3's raw annotation fields remain attached to
their source row.

```bash
python devtools/cppsite3_evidence_index.py build \
  --source FROZEN_CPPSITE3.csv --store SNAPSHOT_DIRECTORY

python devtools/cppsite3_evidence_index.py lookup \
  --snapshot SNAPSHOT.sqlite3 RQIKIWFQNRRMKWKK

python devtools/cppsite3_evidence_index.py get --snapshot SNAPSHOT.sqlite3 7932
python devtools/cppsite3_evidence_index.py verify --snapshot SNAPSHOT.sqlite3
```

`build` reports the exact snapshot filename. Preserve that name when
copying the snapshot for replay. The store, original source and full
readbacks remain in private custody.

The local run received **6,788 source rows** and compared all 20 logical
field values, order and dispositions against the independent audit ledger.
The penetratin query returned all **160 IDs** in audited order, with `7932`
flagged. Source-ID lookup recovered an unindexed row whose original notation
contains a control character. Reimport reused the existing snapshot and
preserved its SQLite file bytes. A copied snapshot produced byte-identical
JSON for both readbacks from fresh processes. The five-record snapshot
retained its original hash and remains the cross-family control.

| Measurement on the destination host | Observed |
| --- | ---: |
| SQLite file, excluding source and receipts | 2,932,736 bytes (2.80 MiB) |
| First build through the CLI, including verification | 481 ms |
| Repeated build and existing snapshot verification | 538 ms |
| First complete penetratin query through the CLI | 114 ms |
| Warm exact query with read-only connection and result decoding, 50 samples | 2.56 ms median, 2.77 ms p95 |

These are one-host timings using Python 3.14.10, SQLite 3.54.1 and one
logical CPU. The warm measurements reuse the operating system file cache
and exclude interpreter start and JSON output. The selected checks pass
**69 tests**, including nine [SQLite prototype controls](../tests/test_cppsite3_evidence_index.py)
and the 60 earlier data-receiving controls. Production storage, public
interfaces and other source versions retain their separate review.

The [multi-source SQLite pilot](peptide_evidence_multisource_contract_2026_11_24.md#local-sqlite-receiving)
combines this received index and the curated evidence from the five-record
pilot. It verifies the original CPPsite3 fields and row dispositions in the
combined snapshot.
