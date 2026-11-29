# Sanders CPP assay panel for exploratory comparison

The [subsequent pilot](cpp_sanders_pilot_2026_11_26.md) completed the six-view
descriptive comparison with LightCPPgen and PerseuCPP.

**2026-11-26. Data-only proposal for investigator review.** Use the six
numbered peptides synthesized and measured together by Sanders et al. as a
small challenge panel. The common microscopy assay yielded five internalization
observations and one reported nonpenetrating specimen. This panel can support
descriptive score comparisons for the corresponding sequence views. The
chemical differences between inputs and specimens, the small negative class,
and the exposure findings below limit a claim of independent performance.
[Sanders et al., Results, Figure 1 and Table 10](https://doi.org/10.1371/journal.pcbi.1002101) ·
[PeptideMT tracking issue](https://git.uibcdf.org/MolI/peptidemt/issues/8).

## Proposed panel and common assay

The specimens share N-terminal FITC and C-terminal amidation. The microscopy
assay used quail SOgE muscle cells and reported internalization after 30 min
at 10 µM in serum-free medium. A separate lysate fluorescence assay in SOgE
and chicken embryonic fibroblasts compared each specimen with untreated
controls. The paper uses both assays to discuss Peptide-5. Figure 2 reports
the significant uptake results and gives no numerical detection limit for
Peptide-5. Record the outcome as the authors' context-specific report. A
zero uptake value or a general non-CPP label would require additional
evidence. [Sanders et al., Methods and Figures 1–2](https://doi.org/10.1371/journal.pcbi.1002101).

| Table 10 specimen | Sanders classifier used to select specimens | Reported SOgE microscopy outcome | Exact matches to the inspected files |
| --- | --- | --- | --- |
| Peptide-1 | Predicted CPP | Internalization | None found |
| Peptide-2 | Predicted CPP | Internalization | None found |
| Peptide-3 | Predicted CPP | Internalization | CPPsite3 `6659` and v2 GenSet, label `1` |
| Peptide-4 | Predicted CPP | Internalization | CPPsite3 `6660` and v2 GenSet, label `1` |
| Peptide-5 | Predicted non-CPP | Reported nonpenetrating | None found |
| Peptide-6 | Predicted non-CPP | Internalization | None found |

Peptide-6 is useful because selection by the original classifier and the
measured outcome disagree. The six specimens were chosen using the original
classifier, so the five-to-one split reflects this selected challenge. The
paired CPPsite3 records for Peptides 3 and 4 point to Cho et al.'s Cy5.5-tagged
SVM3 and SVM4 in blood–brain barrier spheroids. Their exact letter strings
match the Sanders views, while the tag and experimental endpoint differ.
The database records therefore supply sequence exposure and distinct
measurements. They add no independent replications of the Sanders assay.
[CPPsite3 source card](scientific_resources/datasets/cppsite.md) ·
[Cho et al., Table 1 and Figure 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC5467173/).

Keep the three known CPP positive controls and the intended negative controls
as assay context. Negative-2 failed synthesis to the desired purity and has
no assay outcome. The negative-control designations of Negative-1 and
Negative-3 do not enter the six-row panel as measurements. TP13 is a separate
context control. Sanders reports internalization for its FITC-labelled
specimen in both avian cell types. The earlier Bowes melanoma study reports
no internalization for TP13 in its own experiments. Keep the different cell
systems and labelling procedures visible as separate observations.
[Sanders et al., validation study and Table 10](https://doi.org/10.1371/journal.pcbi.1002101) ·
[Soomets et al., deletion analogues of transportan](https://doi.org/10.1016/S0005-2736(00)00216-9).

## Source overlap and conflicting labels

The 34 negative sequence strings from Table 8 match the CellPPD Sanders-2011b
release exactly, including order. This is a literature compilation across
studies. The six same-assay outcomes above come from the validation experiment
reported in Table 10. The four historical CellPPD releases, the
LightCPPgen published training/independent files, PerseuCPP's training and
validation files, and the pinned CPPsite3 table were checked against the
received text hashes before comparison. [Earlier resource audit](cpp_dataset_resources_2026_11_15.md#experimental-negative-leads-and-their-actual-limitations).

| Received classification source | Findings for the 34 Table 8 strings |
| --- | --- |
| LightCPPgen and PerseuCPP published data | Eight strings occur in the LightCPPgen training FASTA and eleven in the PerseuCPP training matrix. Their union covers fourteen. The shared independent data contain TP13 as positive. |
| May CPP2Vec deposit, KELM reference training file | All 34 strings occur with label `0`. Three also occur with label `1` in the same file. The two May reference test sets contain zero matches in KELM and one labelled positive in MLCPP. Each test CSV matches its corresponding text file in row order and labels. |
| CPP2Vec v2, `CPP2Vec-GenSet.txt` | All 34 strings occur once. Twenty are labelled `0` and fourteen are labelled `1`, including TP13. The full text has 5,197 rows with 2,378 positives and 2,819 negatives. |

The newly received CPP2Vec text belongs to the two versioned deposits, with
our reads checked against the recorded archive directories. Each source
label describes a file entry. The opposite labels on the same string need
source and specimen context before any binary reconciliation. For example,
TP13 appears as negative in the May KELM reference and as positive in both
v2 GenSet and the PerseuCPP training matrix. The May and v2 corpus results
give evidence of sequence exposure in the provider's published resources.
The exact embedding and SVC fit histories of the received `C=1.0` pair
remain unresolved. [May deposit](https://zenodo.org/records/15401029) ·
[v2 deposit](https://zenodo.org/records/17884470) ·
[CPP2Vec scientific-use review](cpp2vec_scientific_use_review_2026_11_26.md).

The six numbered sequence views have zero exact matches in the inspected
LightCPPgen and PerseuCPP files or the May CPP2Vec datasets. Peptides 3 and 4
match the two sources above. The other four have no exact match in the
inspected corpus. An additional whole-string Levenshtein screen that allowed
one or two single-residue edits found zero nonidentical matches for the six
views. This narrow screen covers nearby literal variants. It leaves longer
motifs, broader homology, other corpora and unrecorded fit or selection
exposure open. The private table retains row locators, source labels, exact
and near matches, and the original source hashes.

## Proposed interpretation and decision

Use the six canonical letter strings as explicitly declared sequence
hypotheses. Preserve a separate identity for each labelled, amidated
experimental specimen, and associate its measured result with that
specimen. Keep the reported five positives and one negative as reference
observations. A possible later comparison would ask whether each exact
classifier assigns Peptide-5 a lower CPP score than each of the five
reported positives. Report those five contrasts per method, including ties
and unavailable scores. Annotate the two GenSet-positive views and show how
the descriptive comparison reads on the remaining four. Those contrasts
share the same negative specimen and cannot supply five independent
negative observations.

Recommend this six-row panel for a bounded descriptive case. Require more
measured negatives and better control of overlap and chemistry for an
independent benchmark. Prefer independently traced negative specimens
measured alongside positives in a defined assay, ideally with a stated
detection criterion. Leave thresholds, calibration, rankings of providers
and pooled performance metrics for a different study. CPP2Vec admission
and any live case still need investigator disposition and a fresh bounded
ledger. This documentary phase used zero model artifact loads, model calls,
native feature calculations and GPU operations. [CPP2Vec admission proposal](cpp2vec_scientific_use_review_2026_11_26.md).
