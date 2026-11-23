# CPP catalogue pilot: LightCPPgen, PerseuCPP and linked data

**Pilot record, 2026-11-23.** The working cards now live in the
[scientific catalogue](scientific_resources/README.md). This page retains the
pilot comparison and source reconciliation. The investigator resumed local catalogue work
in the Forgejo checkout. This pilot follows two predictors and the four data
records directly linked to them in the sealed 2026-11-15 inventory. Citations
refer to the sources reviewed for that inventory and the maintained PeptideMT
records. [Catalogue guide](tools_catalog.md) ·
[Dataset audit](cpp_dataset_resources_2026_11_15.md) ·
[Publication and backup history](catalogue_access_review_2026_11_15.md).

## Models and tools

### LightCPPgen

**Prediction and search · CPP.** The native toolkit offers sequence-based CPP
scoring and genetic search. PeptideMT's D60 experimental acceptance covers the
exact received classifier for explicitly declared compatible canonical sequence
views. It reports a native CPP score. The six-residue minimum is a technical
input constraint. Termini, chirality, modifications and assay context require
their own evidence. The search route keeps its separate candidate status.

The reviewed source is commit `4834b0744bb70126e165968bfd110d252eead66a`.
D60 identifies the exact original artifact and the CPU scoring policy. D63
records finite adapter parity with retained native output. D64 documents a
later model-free worker hygiene change. The scores lack biological calibration,
and benchmark metrics from the paper remain unattributed to the received
scoring configuration. The terms review records unresolved dependency and
artifact redistribution questions. [Study](https://www.sciencedirect.com/science/article/pii/S0924857925001669) ·
[Pinned source](https://github.com/gabribg88/LightCPPgen/tree/4834b0744bb70126e165968bfd110d252eead66a) ·
[D60 acceptance and terms](lightcpp_experimental_acceptance_2026_11_13.md) ·
[D63 qualification](lightcpp_installed_adapter_qualification_2026_11_14.md) ·
[D64 worker hygiene](lightcpp_worker_hygiene_2026_11_14.md).

The repository's training and evaluation files belong with the
[MLCPP2.0 data record](#mlcpp20-data). The FASTAs are identical to the official
Layer 1 downloads. A separate LightCPPgen target file disputes one independent
FASTA header label. Historical resource thread
[GitHub #22](https://github.com/uibcdf/peptidemt/discussions/22).

### PerseuCPP

**Prediction · CPP.** The native method reports a CPP score and label for an
explicit compatible canonical sequence view, then reports a conditional
efficiency score and High/Low label for CPP-positive views. Absence of the
second-stage output after a negative first-stage decision means the condition
was unmet. The minimum of two residues is a technical input constraint.

The reviewed upstream source is `e838b63fdb8125ac155048e75ef7df00b03e059b`.
D70 records finite CPU receiving of the guarded candidate and original
artifacts. D71 accepts the exact native CPP result as experimental supporting
evidence and keeps conditional efficiency as an auxiliary, unvalidated
hypothesis. The received classifier uses 546 ordered features, while the paper
describes a 522-feature main variant. The precise mapping to paper performance
and the efficiency assay labels remains unresolved. Repository, artifact and
data reuse terms require separate evidence. [Final study](https://doi.org/10.1093/bioadv/vbaf213) ·
[Pinned source](https://github.com/goalmeida05/PERSEU/tree/e838b63fdb8125ac155048e75ef7df00b03e059b) ·
[D71 acceptance and terms](perseucpp_experimental_acceptance_2026_11_15.md) ·
[Static provenance review](perseucpp_provenance_review_2026_11_15.md).

The repository publishes a [training matrix and validation files](#perseucpp-published-data).
The paper reports [CPPsite lineage](#cppsite-family), and the repository includes
validation files associated with [MLCPP2.0](#mlcpp20-data) and
[CPP924](#cpp924-benchmark). The sealed plan has a draft resource record for
the tool and records no historical thread for it. GitHub #68 identifies the
published data discussion.

## Datasets and benchmarks

### MLCPP2.0 data

**Canonical sequence classification and conditional uptake.** The received
Layer 1 FASTAs contain 573 positive and 573 negative training headers, and
157 positive and 2,184 negative independent headers. The independent set name
and class labels are the source's. The inherited negative class has mixed
provenance, and record-level experimental support for non-penetration remains
incomplete. Layer 2 defines a separate high/low-uptake task. The review captured
its download links. The originating data licence remains unverified.

**LightCPPgen** carries byte-identical Layer 1 FASTAs. The training target CSV
agrees with the training headers. The independent target CSV instead contains
158 positive and 2,183 negative targets. Its single conflicting record is
`Negative_1464`, whose target is 1. Both source claims remain visible. The
**PerseuCPP** `independent.fasta` has the same Git blob as the official
independent FASTA. This exact-byte result applies to the FASTA. The separately
received validation CSVs have their own identities and parser requirements.
[Official downloads](https://balalab-skku.org/mlcpp2/download/) ·
[Primary paper](https://doi.org/10.1016/j.jmb.2022.167604) ·
[Audit of exposure and label conflict](cpp_dataset_resources_2026_11_15.md#known-exposure-to-our-predictors) ·
[Historical GitHub #67](https://github.com/uibcdf/peptidemt/discussions/67).

### PerseuCPP published data

**Training data and validation subsets.** The received first-layer training
matrix at `e838b63` has 1,934 rows with 967 labels per class and 837 columns
including sequence and label. The published negatives include nonexperimental
examples. Four received validation CSVs contain 157 positive and 2,184 negative
MLCPP-labelled rows and 85 positive and 98 negative CPP924-labelled rows. The
MLCPP-labelled negative CSV is headerless. The second-layer training file has
listing-level evidence in the static review. Its assay and label correspondence,
the exact fitted-artifact lineage and originating data redistribution terms
remain unresolved. [Pinned data](https://github.com/goalmeida05/PERSEU/tree/e838b63fdb8125ac155048e75ef7df00b03e059b/Datasets) ·
[Final study](https://doi.org/10.1093/bioadv/vbaf213) ·
[Dataset audit](cpp_dataset_resources_2026_11_15.md#known-exposure-to-our-predictors) ·
[Historical GitHub #68](https://github.com/uibcdf/peptidemt/discussions/68).

### CPPsite family

**Literature-derived experimental context.** Earlier CPPsite releases document
data ancestry. The received CPPsite3 CSV contains 6,788 records and 4,285
distinct literal sequence strings, with fields for chemistry, cell model, cargo
and uptake context. Repeated strings can describe different molecules and
conditions. The frozen CSV lacks a curated binary non-CPP field. The CellPPD
subset also called CPPsite3 has its own high/low-uptake endpoint and identity.
The pinned repository and Zenodo metadata declare MIT. The review received the
CSV and deposit metadata. The PerseuCPP paper identifies CPPsite lineage. Use of
the exact modern CPPsite3 snapshot in the received artifact's fit remains
unverified. [CPPsite2.0 study](https://doi.org/10.1093/nar/gkv1266) ·
[CPPsite3 study](https://doi.org/10.1016/j.drudis.2025.104421) ·
[Pinned CPPsite3 CSV](https://github.com/raghavagps/CPPsite3/blob/f6cccf8b316720c43fbcbeee172c3db8fc512b35/cppsite3_main1.csv) ·
[Zenodo record](https://doi.org/10.5281/zenodo.20065423) ·
[Historical GitHub #27](https://github.com/uibcdf/peptidemt/discussions/27).

### CPP924 benchmark

**Classification with synthetic negatives.** The original SkipCPP-Pred study
reports 462 positives and 462 randomly generated, length-matched negatives.
It describes a contrast with synthetic background. The received PerseuCPP
validation copy is a subset, with 85 positive and 98 negative rows. Full corpus
receiving, version-specific data terms and independence for the accepted
artifact remain open. [Original Methods](https://doi.org/10.1186/s12864-017-4128-1) ·
[PerseuCPP data](#perseucpp-published-data) ·
[Historical GitHub #69](https://github.com/uibcdf/peptidemt/discussions/69).

## What the links establish

| Relationship | Evidence | Consequence for catalogue use |
| --- | --- | --- |
| MLCPP2.0 → LightCPPgen and PerseuCPP | Exact file identity for the LightCPPgen Layer 1 training/independent FASTAs and the PerseuCPP independent FASTA. | Reuse a single MLCPP2.0 data record. Keep file format, target disagreement and provider-specific uses explicit. |
| CPP924 → PerseuCPP | Received validation subset and original benchmark Methods. | Record the subset separately within PerseuCPP's data record. Retain the generated-negative origin. |
| CPPsite family → PerseuCPP | Ancestry described in the paper. Exact fit inputs for the received artifact are unresolved. | Use the link for lineage. Keep the modern CPPsite3 snapshot's role as a contextual evidence source. |
| LightCPPgen training files ↔ PerseuCPP training matrix | The retained audit finds 738 shared literal sequence strings with agreeing labels. | Preserve potential shared exposure when planning a comparison. Experimental identity and benchmark independence require further evidence. |

The backed-up Discussions contain five resource threads for this pilot:
LightCPPgen and the four data records. Three data threads (#67, #68 and #69)
have successful historical create responses. CPPsite3 #27 also has a retained
provenance reply. The backup establishes local custody and recorded write
outcomes. Final live GitHub readback remains pending.

## Presentation proposed during the pilot

Use the [versioned catalogue](tools_catalog.md) as the internal index and keep a
single record per resource. Link the reviewed versions and related records from
each entry. Retain historical Discussion IDs as provenance. Open a Forgejo
issue when there is a concrete change or decision to track, and link it to the
relevant resource. This is a proposed presentation for review. The next batch
can use the same format once the navigability and data links in these six
entries have been reviewed.
