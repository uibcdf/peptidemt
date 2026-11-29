# CPP2Vec experimental-use decision after the BaggingCPP pilot

The investigator approved both proposed decisions. [D73 and the
completed case](cpp2vec_experimental_acceptance_2026_11_27.md) record
the approved scope, observed comparisons and spent ledger.

**2026-11-27. Recommendation for investigator review.** Admit the exact
May 2025 CPP2Vec `C=1.0` pair for local exploratory CPP scores and commission
one optional comparison on the eight existing BaggingCPP sequence views.
This gives a third representation for a known disagreement. At the
time of this review, CPP2Vec was a technical candidate.
[Original experimental-use review](cpp2vec_scientific_use_review_2026_11_26.md) ·
[Completed BaggingCPP base case](cpp_baggingcpp_pilot_2026_11_27.md).

## Question for the third method

LightCPPgen and PerseuCPP both give angiotensin I (source row 2) a higher
score than the immunomodulating peptide (row 3). They disagree on
angiotensin I versus the antifungal peptide (row 6). PerseuCPP agrees
with the experimental mean order for both pairs and assigns its native
negative category to every view. This distinguishes relative ordering
from behavior at a threshold. [Saved base contrasts](cpp_baggingcpp_pilot_2026_11_27.md#assay-contrasts).

Apply the same two primary contrasts to CPP2Vec's full-precision class-1
scores. A higher score for row 2 than row 6 agrees with the reported
assay means and PerseuCPP's ordering. A lower score agrees with
LightCPPgen's ordering. Keep ties and missing values explicit. Report
all eight scored views or their occurrence-specific unavailability.
The two cortistatin contrasts stay secondary because of known similarity
to reference data. Use 12 µM as the primary assay condition and retain
24 µM as context on the same specimens. The two native base assessments
have verified hashes and are reused as saved. The four experimental
controls stay as assay references.
[Panel and source limitations](scientific_resources/datasets/baggingcpp-hela.md) ·
[Workshop paper, Table 4](https://openreview.net/attachment?id=teu3GAjqLi&name=pdf).

The readout is fixed-cell fluorescence from FITC-labelled specimens with
unresolved detection limits and replicate counts. A single bounded
comparison can reveal agreement and disagreement on these exact views.
Claims about biological discrimination, calibration and classifier
ensembles require separate validation. A larger study should retain
source-level provenance, measured negative controls and grouped
evaluation across sequence families. The original threshold choices
in CPP2Vec's historical notebook and later tutorial stay in their
source context. The proposal uses the native continuous CPP score.

## Verified input and route availability

The unchanged historical helper pads these eight canonical views to
36 residues. The resulting 280 positions require 85 distinct
overlapping dipeptide keys, including padding. All 85 occur in the
verified May Word2Vec vocabulary. Eighty-four of the required keys
were outside the three technical views used for numerical parity.
This check reads the two literal vocabulary fields in the artifact's
pickle opcode stream and confirms that they agree for all 446 entries.
It performs no deserialization, vector construction or feature
extraction. Per-occurrence vocabulary handling and native scoring
remain part of live receiving. [Original representation](cpp2vec_readiness_2026_11_26.md#load-only-compatibility-check).

The original helper, Word2Vec and SVC digests agree with the receiving
receipt. The preserved installed worker file and its 43 staged
PeptideMT package files also match the numerical parity record. Use
that exact received worker for this proposed first case. Preserve
its bounded stderr recording of the scikit-learn version warning.
The later structured-warning repair has model-free evidence and stays
a distinct source identity. The historical scikit-learn 1.0.2 numerical
route remains unverified. The final paper's `C=5.0` model choice, later
pipeline and reported metrics have separate provenance.
[Installed numerical record](cpp2vec_adapter_proposal_2026_11_26.md#installed-worker-parity) ·
[May deposit](https://zenodo.org/records/15401029).

## Finite dispatch proposal

After investigator approval, receive the exact installed runtime with
the model-free identity and isolation controls. Then use one
`assess(..., method=cpp2vec_method(bundle=...), ...)` batch on the eight
already mapped views. Set a fresh ceiling of **two artifact-file loads,
one probability batch and eight CPP score rows**. Use one logical CPU
and one numerical thread, the recorded 8 GiB host RAM reserve,
512 MiB sampled aggregate RSS stop, 1 GiB child virtual-memory ceiling,
60 s wall and 30 s CPU, and 8 MiB output cap. Check current host
availability before dispatch. These bounds come from the received
layout's earlier case and remain ceilings for the new run.

Keep both native probability columns, row tokens, accepted and failed
views, runtime and representation identities, diagnostics and the new
ledger. Inspect and replay the resulting `AssessmentSet` in a fresh
engine-free process. Treat any failed attempt according to its actual
recorded calls and preserve partial output. The existing LightCPPgen
and PerseuCPP calls are already spent. They contribute only saved
scores to this comparison.

The approval concerns two decisions. The first is the exact resource's
experimental use as optional sequence-level evidence. The second is
the finite eight-view dispatch above. The current preparation used
zero model loads, features and predictions.
