# CPP2Vec experimental acceptance and BaggingCPP extension

**D73 accepted and finite execution completed, 2026-11-27.** The investigator
approved the exact May 2025 CPP2Vec resource for local exploratory CPP
assessment and one batch over the eight previously declared BaggingCPP
sequence views. The case completed with two artifact-file loads and eight
scores. [Reviewed scope](cpp2vec_baggingcpp_followup_2026_11_27.md) ·
[PeptideMT portfolio tracking](https://git.uibcdf.org/MolI/peptidemt/issues/8).

## Accepted resource and interpretation

The accepted resource is the received May 2025 revision
`382fe718b6404b1b43826ded3d4939f1c5fa8319`, original embedding helper,
`W2V_CPP-Classification.pt` and the original extracted
`ML_CPP-Classification.asv`. The SVC uses `C=1.0`, an RBF kernel,
`gamma=scale` and fitted class order `[0, 1]`. The native representation
pads explicitly declared canonical views to 36 residues and concatenates
35 ordered 200-component dipeptide vectors. The accepted execution
route uses the exact received isolated Linux CPU worker on Python 3.14.10,
Gensim 4.4.0 and scikit-learn 1.9.1, with the dependencies and source
hashes in the local receipt. [May deposit](https://zenodo.org/records/15401029) ·
[Installed worker and identity](cpp2vec_adapter_proposal_2026_11_26.md#installed-worker-parity).

Use the continuous class-1 `cpp_probability` as model-assigned
sequence evidence. Preserve both native columns, original occurrences,
exact views, raw values, diagnostics and missing reasons. The 1–36
canonical-residue input range is a technical boundary. Keep the
labelled specimens, their chemistry and the assay observations as
separate evidence. A percentage display follows the C1 convention.
Biological calibration and performance on independent, heterogeneous
panels remain unestablished. D73 covers this exact local route. The
final paper's model parameters and metrics, the later Word2Vec/PCA/SVM
pipeline and the uptake and cargo-delivery tasks retain separate identities.
[Interpretation review](cpp2vec_scientific_use_review_2026_11_26.md) ·
[CPP2Vec data lineage](scientific_resources/datasets/cpp2vec-data.md).

## BaggingCPP comparison

The eight canonical inputs and four contrasts were fixed before inference.
The existing LightCPPgen and PerseuCPP assessments were read from their
saved bytes. Experimental references are the reported fluorescence means
for the FITC-labelled specimens in HeLa at 12 µM. The 24 µM condition
has the same directions for these pairs and remains separate assay context.
The four assay controls stayed as reported reference observations.
[Base case](cpp_baggingcpp_pilot_2026_11_27.md) ·
[Workshop paper, Table 4](https://openreview.net/attachment?id=teu3GAjqLi&name=pdf).

| Declared comparison | Assay mean order | LightCPPgen | PerseuCPP | CPP2Vec |
| --- | --- | --- | --- | --- |
| Angiotensin I (2) versus immunomodulating peptide (3) | Higher | Higher | Higher | Higher |
| Angiotensin I (2) versus antifungal peptide (6) | Higher | Lower | Higher | Higher |
| Cortistatin fragment (1) versus immunomodulating peptide (3) | Higher | Higher | Higher | Lower |
| Cortistatin fragment (1) versus antifungal peptide (6) | Higher | Lower | Higher | Lower |

CPP2Vec agrees with PerseuCPP in both primary angiotensin I contrasts.
It reverses the experimental mean order in both secondary cortistatin
contrasts. The cortistatin fragment resembles sequences labelled
negative in reference collections. Actual exposure of the fitted
May artifacts and the reason for this ordering remain unresolved.
The cohort is model-selected and shares specimens across contrasts.
Reported means lack replicate-level evidence and a detection limit.
The results support descriptive comparisons within each method.
An independent benchmark and any score-aggregation rule remain open.
All eight native scores per method and the comparison table are
preserved in ignored local custody. [Source overlap and experimental
context](scientific_resources/datasets/baggingcpp-hela.md).

## Execution and replay

Both the model-free isolation probe and the public adapter's invented-file
identity refusal passed with zero deserializations and zero scores.
The helper, both artifact digests, 43 PeptideMT package files and
the staged dependency files matched the preserved installed-worker
receipt. The single native invocation loaded the embedding and the
estimator once each, built an `8 × 7000` feature matrix and returned
eight valid pairs of native probabilities. The controller preserved
the complete row and field correspondence without a classification cutoff.

The run used one CPU and one numerical thread. It took 2.80 seconds
and peaked at 231.8 MiB of sampled aggregate RSS, within the
declared 60 s wall, 30 s CPU, 512 MiB sampled RSS and 1 GiB virtual
address-space ceilings. The preflight peaked at 200.3 MiB. The
cross-version scikit-learn warning for the 1.0.2 estimator was
preserved in untruncated stderr. The previously executed worker
still reports an empty structured warning list for this path.
The later warning-capture repair retains its own model-free evidence.

A fresh restricted process re-read all three assessments byte for
byte, checked the original occurrence and output mapping and
reproduced the four declared contrasts. It made zero model calls
and added zero attribution. The new case allowance of two loads,
one probability batch and eight rows is spent. D73 leaves any future
case subject to its own scientific scope and bounded ledger under D49.
