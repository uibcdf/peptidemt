# Sanders CPP pilot results

**2026-11-26. Investigator-authorized six-view pilot completed.** LightCPPgen
and PerseuCPP each assigned Peptide-5 a lower CPP score than four of the five
reported positives. Both gave Peptide-6 a lower score than Peptide-5, although
Sanders et al. reported internalization for Peptide-6 and classified Peptide-5
as nonpenetrating in their assay. This is a descriptive result from one
selected panel and one negative specimen. [Assay and scope](cpp_sanders_assay_panel_2026_11_26.md) ·
[Sanders et al., Results and Table 10](https://doi.org/10.1371/journal.pcbi.1002101) ·
[PeptideMT tracking issue](https://git.uibcdf.org/MolI/peptidemt/issues/8).

## Score interpretation

The queries are six distinct canonical sequence hypotheses tied to Table 10.
The N-terminal FITC and C-terminal amide specimens have their own identities
and experimental observations. The providers score the corresponding letter
strings. The intended assay controls and TP13 stayed as context. A native
model-assigned CPP score can be displayed as `100 × score` with the raw value
retained. Biological calibration and prediction of quantitative uptake need
separate evidence. [C1 interpretation](cpp_C1_2026_11_15.md).

| Map from the assay to a descriptive contrast | LightCPPgen | PerseuCPP |
| --- | --- | --- |
| Scores higher than Peptide-5 | Peptides 1, 2, 3 and 4 | Peptides 1, 2, 3 and 4 |
| Scores lower than Peptide-5 | Peptide-6 | Peptide-6 |
| Ties or missing scores | 0 | 0 |
| Higher after omitting the two GenSet-matched views | 2 of 3 | 2 of 3 |

PerseuCPP assigned its native positive category to Peptides 3 and 4. These
two rows entered native conditional efficiency. The other four remained
outside that stage. LightCPPgen supplies a continuous score under D60. The
pairwise directions use original score values, including differences that a
rounded display could hide. The four-of-five count describes the ordering
around the same negative specimen. The two GenSet records refer to the
separate CPP2Vec data source. The published LightCPPgen and PerseuCPP files
examined in the source audit had zero exact matches for the six views.
Artifact-specific and wider exposure remain open.
[Prior exposure audit](cpp_sanders_assay_panel_2026_11_26.md#source-overlap-and-conflicting-labels) ·
[PerseuCPP use conditions](perseucpp_experimental_acceptance_2026_11_15.md).

Both methods place Peptide-6 below the reported negative on this panel.
That gives a common point of disagreement with the assay and motivates more
matched experimental negatives before testing a method's discrimination. A
live CPP2Vec comparison would depend on its separate experimental admission
and a case-specific ledger. [CPP2Vec proposal](cpp2vec_scientific_use_review_2026_11_26.md).

## Execution and receiving

The case used the exact accepted D60 LightCPPgen artifact and native
twenty-feature refit/547 route. It used the exact D71 PerseuCPP artifacts,
guarded source and native 546/5-feature stages. The controller used the
received 37-file C1 PeptideMT source with `MolI_dev@3.14` as interpreter.
Task-owned workers staged those same sources over the received numerical
bases. The private PerseuCPP layout restored DepDigest and SMonitor from the
verified D62 wheels and Ackredit and ArgDigest from their historical Git
revisions. Both workers passed exact-source and dependency/version checks,
one-thread runtime checks and wrong-artifact public-path refusals with zero
loads or scoring. The preparation retained two failed model-free checks,
one on serializing the execution declaration and one on locating ArgDigest
for the restored Ackredit source. The diagnosis and repairs preceded model use.
[D60](lightcpp_experimental_acceptance_2026_11_13.md) · [D71](perseucpp_experimental_acceptance_2026_11_15.md) ·
[Original C1 execution routes](cpp_C1_2026_11_15.md#exact-execution-routes).

| Provider | Artifact-file loads | CPP rows | Conditional efficiency rows | Wall time | Peak sampled aggregate RSS |
| --- | ---: | ---: | ---: | ---: | ---: |
| LightCPPgen | 1 | 6 | 0 | 3.96 s | 201.7 MiB |
| PerseuCPP | 2 | 6 | 2 | 3.65 s | 226.2 MiB |
| Total | 3 | 12 | 2 | | |

The case used one CPU and one numerical thread, an 8 GiB available host RAM
reserve and a 2 GiB sampled RSS stop. Each child had an 8 GiB address-space
ceiling, 120 s wall and 60 s CPU ceilings and a 16 MiB output cap. Both
operations completed on their first native attempt. The four unused
conditional efficiency rows close with this case. The PerseuCPP result
retains two structured `InconsistentVersionWarning` entries for scikit-learn
1.4.2 to 1.9.1. The stored assessments retain attribution for actual
operations, warnings, full native values and ledgers. Fresh engine-free replay
reproduced both saved assessments exactly and derived the comparisons with
zero further provider calls. Detailed per-row values and receipts are stored
in local custody.
