# Stalmans et al. CP-response compilation and negative lineage

[Section index](README.md) · [Catalogue](../README.md).

- ID: `stalmans-cp-response`
- Labels: `family:cpp`
- Source snapshot: 2026-11-28 receiving of Stalmans et al. (2013),
  PubMed Central version `PMC3739727.1`

Table S1 compiles 186 peptide records with sequence notation, source
references and a derived CP-response standardized relative to penetratin.
Table S3 interprets the study authors' qualitative descriptions.
The derived response combines measurements with different conditions
and normalization assumptions. Use the source references to recover
individual observations and assay conditions. The NLM archive supplied
the article XML, metadata and Tables S1–S3. Sizes and archive digests
were verified. The article declares a Creative Commons Attribution
licence. [Compilation](https://doi.org/10.1371/journal.pone.0071752) ·
[Table S1](https://doi.org/10.1371/journal.pone.0071752.s002) ·
[Table S3](https://doi.org/10.1371/journal.pone.0071752.s004).

## Negative records and source separation

Table S3 contains seven records with an explicit `No CPP` evaluation.
Five refer to the same Lundberg and Langel γ-secretase study. The others
are a noncanonical modified transporter (row 118) and five-residue R5
(row 136). R5 also has a `Low CPP` evaluation from a different study.
Keep both source interpretations. [Wender et al.](https://doi.org/10.1073/pnas.97.24.13003) ·
[Bodor et al.](https://doi.org/10.1211/jpp.59.8.0003).

The selected audit reused the 20 pinned collections and the [existing
sequence screen](milech-see.md#source-overlap-and-disposition). The
matches describe reference collections. Fitted-artifact exposure remains
unverified.

| Stalmans row | Evaluation attributed to Lundberg and Langel | Source audit |
| --- | --- | --- |
| 3, 5 | CPP | No hit in the inspected collections |
| 4, 6 | No CPP | No hit in the inspected collections |
| 7 | No CPP | Extended match in each predictor's inspected references |
| 8 | No CPP | Exact historical Dobchev negative |
| 9 | No CPP | Exact historical Dobchev positive and exact positive in the May CPP2Vec MLCPP reference test file |

Rows 3/4 and 5/6 form two candidate comparisons within APH-1 and nicastrin
respectively. Row 9's annotations and assay interpretation remain
separate evidence. The audit inspected the negative entries and selected
cross-references. It did not recurate all 186 study histories.

## Primary-source follow-up

Lundberg's thesis describes an eight-fragment screen and identifies three
fragments with uptake comparable to or above the study reference. The
third, PL1, has no corresponding identified row in the selected Stalmans
γ-secretase entries. The thesis describes the fluorescent lysate endpoint
separately from cargo assays. The journal article was accessible as a
preview. Verify specimen termini, row-level conditions, raw or plotted
readouts, detection rules and dispersion from the original article before
selecting a pilot. Stalmans's literal APH-1 positive string has 13
residues despite the inclusive 85–98 name. The audit retains that
string as printed. [Journal study](https://doi.org/10.1007/s10989-005-9007-y) ·
[Author thesis, sections 3.4.1 and 4.1](https://www.diva-portal.org/smash/get/diva2%3A189894/FULLTEXT01.pdf).

The selected lineage review used zero model calls. Independent
multi-family validation remains open.
