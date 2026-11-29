# Milech et al. split-GFP cytosolic cargo delivery panel

[Section index](README.md) · [Catalogue](../README.md).

- ID: `milech-see`
- Labels: `family:cpp`
- Source snapshot: 2026-11-27 receiving of Milech et al. (2015), Scientific
  Reports 5, 18329, Supplementary Table 2 and Figures 5–6, archive
  `PMC4680871.1`

## Assay, identity and access

The split-GFP endosomal escape (SEE) assay reads out functional cytosolic
access of a recombinant thioredoxin cargo by complementation with the
intracellular GFP reporter. Supplementary Table 2 identifies the N-terminal
sequence fragments for eleven previously described CPP fusions and the PYC35
peptide negative check. The twelve distinct fragments span 10–35 residues.
The source screen preserves the leading glycine in each listed fragment.
The fragments are sequence views of full CPP–TRX–S11 constructs, whose
reporter signal depends on the fusion and the assay. The “No CPP” fusion and
the HisMBP background control lack comparable peptide views. [Primary
article](https://doi.org/10.1038/srep18329) · [Supplementary Table
2](https://pmc-oa-opendata.s3.amazonaws.com/PMC4680871.1/srep18329-s1.pdf).

Figure 5 reports percent GFP-positive cells and mean fluorescence fold change
for CHO-K1 and HCC827 reporter cell lines in separate panels. The authors
report dose-dependent complementation for TAT, R9, PEN and PenArg and
minimal complementation for the other seven conventional CPP fusions at
the tested doses. PYC35 produces negligible signal over background. These
outcomes apply to the fusion and assay context. The series has nominal
concentrations of 5, 10, 20 and 40 µM. R9 and PenArg lack the 40 µM
condition, making 20 µM the highest concentration common to the fusions.
The displayed bars are technical-replicate SEM and the data are
representative of two independent experiments per cell line. Individual
replicate data and a detection limit remain unverified. Figure 6 shows that
all CPP fusions can complement GFP in the cell-free control. [Figure
5](https://www.nature.com/articles/srep18329/figures/5) · [Figure
6](https://www.nature.com/articles/srep18329/figures/6).

The public PMC archive supplied the article XML, metadata, original
supplement PDF and both figure files. File sizes, archive digests and local
SHA-256 hashes were verified. The source advertises CC BY 4.0.
The original bytes, table transcription and per-row evidence remain in
local custody. [PMC article and licence](https://pmc.ncbi.nlm.nih.gov/articles/PMC4680871/).

## Source overlap and disposition

The twelve literal fragments were screened against twenty pinned source
collections, including the historical CellPPD tables and the two context
collections below. The first screen counts exact matches and whole-string
Levenshtein distances up to two. The extended screen includes those hits
and also counts global edit similarity of at least 0.70, calculated as one
minus edit distance divided by the longer length, or a shared exact
seven-residue stretch. Each column counts distinct assay fragments with a
match. The screen establishes source relationships. Exposure of a specific
fitted artifact remains unresolved. [Reference collection
lineage](../../cpp_second_panel_identity_followup_2026_11_26.md) ·
[CPP2Vec data](cpp2vec-data.md) · [PerseuCPP data](perseu-data.md).

| Reference group | Exact | Exact or within two edits | Extended |
| --- | ---: | ---: | ---: |
| LightCPPgen training and independent references | 0 | 6 | 10 |
| PerseuCPP training and validation references | 2 | 8 | 11 |
| May 2025 CPP2Vec references | 2 | 8 | 11 |
| CPP2Vec v2 GenSet context | 4 | 11 | 11 |
| CPPsite3 context | 5 | 11 | 11 |
| All inspected collections combined | 5 | 11 | 11 |

Every conventional CPP has a match within two edits in at least one
collection. The four dose-dependent fusions are covered by the extended
screen in each predictor's reference group. Only PYC35 has no hit. The
panel supplies a retrospective example of how conventional CPP annotation
and functional cargo-delivery outcomes can diverge. It leaves no
source-separated positive for independent CPP-sequence classification.
Seven low-signal fusion observations remain distinct from general CPP
negative labels.

For the next candidate panel, record both observed uptake and measured
negative or below-control outcomes under matched specimen chemistry and assay
conditions. Check source separation and the spread across peptide families before
freezing any comparison. Keep distinct endpoint and study strata in the
interpretation. [Ramaker uptake source](ramaker.md) · [BaggingCPP assay
panel](baggingcpp-hela.md) · [D73 BaggingCPP
comparison](../../cpp2vec_experimental_acceptance_2026_11_27.md).
This source review used zero model calls.
The [subsequent U2OS source review](chu-u2os.md) identifies a separate
candidate for a descriptive ordering by fixed-cell fluorescence.
