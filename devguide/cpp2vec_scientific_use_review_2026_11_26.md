# CPP2Vec experimental-use review

[D73](cpp2vec_experimental_acceptance_2026_11_27.md) records the
subsequent experimental acceptance and first assay-linked batch.

**2026-11-26. Recommendation for investigator review.** Admit the exact May
2025 CPP2Vec `C=1.0` classifier as an optional, exploratory source of
sequence-level CPP scores. Keep the score alongside the evidence from other
methods. Use it to ask whether a different sequence representation suggests
a different hypothesis for the same view. Biological discrimination,
calibration and the value of combining predictors remain unmeasured.
[Portfolio proposal](cpp_catalogue_data_portfolio_proposal_2026_11_15.md) ·
[PeptideMT tracking issue](https://git.uibcdf.org/MolI/peptidemt/issues/8).

## Exact resource proposed for admission

| Part | Scope |
| --- | --- |
| Source | May 2025 deposit, revision `382fe718b6404b1b43826ded3d4939f1c5fa8319`, with the exact received embedding helper and historical evaluation notebook. |
| Artifacts | `W2V_CPP-Classification.pt` and the extracted `ML_CPP-Classification.asv`. The latter is an RBF SVC with `C=1.0`, `gamma=scale`, 7,000 input features and fitted class order `[0, 1]`. Use the received SHA-256 values for both files and the helper. |
| Representation | Right-pad to 36 residues with the internal `X` token. Look up the 35 ordered overlapping dipeptides in the received Word2Vec model, keeping all 200 components per position. The SVC receives the full ordered vector directly. |
| Execution | Explicit optional Linux CPU worker. Numerical evidence covers the frozen staged PeptideMT worker under Python 3.14.10, Gensim 4.4.0 and scikit-learn 1.9.1, with the remaining numerical and support dependencies identified in its receipt. Keep the artifact identity and isolation checks. |
| Result | Existing `AssessmentSet` contract. Preserve the actual view, occurrence, both native probability columns, class order, version warning, partial failures and execution ledger. `cpp_probability` is the native class-1 value. |

The exact source and artifact hashes are recorded with passive receiving.
The later v2 tutorial uses a different embedding and a fitted PCA before a
separate SVM, whose payload identity remains unresolved. The uptake-efficiency
and PMO-delivery models have different endpoints and artifact identities.
[Versioned May deposit](https://zenodo.org/records/15401029) ·
[Artifact identities and later tutorial](cpp2vec_readiness_2026_11_26.md#authorized-passive-receiving).

## What the evidence establishes

The historical helper, the development fixture using the real pair and the
installed adapter produced the same features and both probability columns
for three technical views. These views have no measured labels. The native
fixture and installed adapter used the same numerical stack. Fresh saved
replay retained occurrence correspondence, the values and diagnostics with
the engines blocked. That supports reproducible receiving of this narrow
route. It leaves predictive performance and historical-version equivalence
open. The load-only, first-pilot and installed-parity allowances are spent.
[Load-only evidence](cpp2vec_readiness_2026_11_26.md#load-only-compatibility-check) ·
[First CPU pilot](cpp2vec_readiness_2026_11_26.md#executed-first-cpu-inference-pilot) ·
[Installed route](cpp2vec_adapter_proposal_2026_11_26.md#installed-worker-parity).

The preserved historical notebook names this pair and the KELM-CPPpred CSV
and calculates metrics from the second `predict_proba` column. Its saved
metric cell lacks artifact, input and runtime fingerprints for that execution.
The notebook therefore connects the files to the intended inference path by
name. It gives limited provenance for the displayed metrics. The final paper
selects `C=5.0` in §3.1.1. Leave published accuracy and AUC with their reported
configurations until a run can be tied to the exact received artifacts.
[May deposit](https://zenodo.org/records/15401029) ·
[Svolou et al., final paper](https://doi.org/10.1371/journal.pcbi.1014118).

The paper describes generated and background negatives alongside inherited
data, with pLM4CPPs used in negative filtering. Agreement with pLM4CPPs may
partly reflect that pipeline. The KELM and MLCPP tests also include presumed
nonpenetrating peptides. In the paper's main Word2Vec procedure, test sequence
strings contribute to embedding fitting. Its training-only MLCPP embedding
control offers separate evidence on that one dataset. Exposure for the
received Word2Vec and SVC remains unresolved, including membership at
representation fitting, supervised fitting, and model selection. Different
algorithms can still share data ancestry or correlated errors.
[Paper, §§2.2–2.4](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014118) ·
[GenSet and published dataset lineage](scientific_resources/datasets/cpp2vec-data.md).

The estimator was serialized with scikit-learn 1.0.2. The qualified 1.9.1 run
retains the cross-version warning in `stderr`. scikit-learn's persistence
documentation excludes cross-version loading from its supported routes. The
working-source structured warning fix has model-free evidence. The executed
worker remains the numerical reference, with its actual diagnostic format.
Recreating the historical runtime would answer a separate equivalence question
and can wait for a concrete need. Zenodo declares Apache-2.0 for the May
deposit and the matching licence text was received. Proposed use is local.
Publishing artifacts and reusing originating datasets retain their respective
terms and provenance review.
[Persistence guidance](https://scikit-learn.org/stable/model_persistence.html#security-maintainability-limitations) ·
[Installed parity and warning record](cpp2vec_adapter_proposal_2026_11_26.md#installed-worker-parity) ·
[Deposit and licence](https://zenodo.org/records/15401029).

## Use conditions for discussion

- **Input.** Require an explicit uppercase canonical sequence view of one to
  36 residues. This is the adapter's input boundary. Native coverage was
  checked for the seven dipeptides in the technical cases. A validated
  biological length range remains open. Record missing dipeptides and unusable
  inputs as occurrence-specific outcomes. Keep parent chemistry and unknowns
  explicit. A separately declared sequence hypothesis can have a score while
  the modified specimen remains unassessed. Preserve termini, chirality,
  modifications, cargo and any original assay context.
- **Output.** Keep both native columns and display `cpp_probability` as a
  model-assigned CPP probability for the declared view. A percentage display
  follows the established convention while retaining the original numerical
  value. Interpret a small score as model output and a missing score through
  its recorded reason. Experimental nonpenetration requires assay evidence.
  Quantitative uptake, endosomal escape, cargo delivery and assay-specific
  probability each require evidence for that endpoint. [C1 interpretation](cpp_C1_2026_11_15.md).
- **Decision policy.** Keep the score continuous. Historical metric helpers
  commonly used 0.8, and the v2 tutorial illustrates 0.5. Keep both cutoffs in
  their original context. An exploratory comparison may show where individual
  methods agree or disagree on the same views. A classification cutoff,
  consensus rule or optimization objective requires criteria and evidence for
  that decision. [Adapter output contract](cpp2vec_adapter_proposal_2026_11_26.md#input-and-result-contract).

Leaving CPP2Vec as a technical candidate would avoid premature scientific use
but defer controlled comparisons of an inexpensive alternative representation.
Requiring the final-paper artifact before any admission would improve the
link to that publication, with the cost of receiving another distinct
pipeline and still auditing its data. The narrow local admission above is
recommended because the exact route is inspectable and can contribute
method-specific hypotheses within explicit limits. Broader or automated use
has a higher evidentiary bar.

## Next scientific question

After the admission decision, start with a data-only panel design. Ask whether
the methods distinguish measured positive and negative outcomes under matched
assay conditions. Trace a small candidate set of measured negatives and
positive comparators back to their source records. Begin with the documented
Sanders/CellPPD leads and same-assay positives where available. Record the
specimen chemistry, cell, cargo, readout, concentration, time, and actual
criterion or detection limit. Keep conflicting or unknown labels separate.
Review exact and near-duplicate exposure against known model-source datasets
and preserve unknown artifact-specific exposure explicitly. Unknown exposure
allows a descriptive challenge panel and leaves independence unestablished.
A panel with compatible, adequately traced observations can then be proposed
for a bounded cross-method comparison. [Experimental-negative sources and known overlap](cpp_dataset_resources_2026_11_15.md#experimental-negative-leads-and-their-actual-limitations).

The [Sanders panel follow-up](cpp_sanders_assay_panel_2026_11_26.md) identified
six matched-assay outcomes and audited the published May KELM reference and
v2 GenSet text. LightCPPgen and PerseuCPP later completed the [Sanders
pilot](cpp_sanders_pilot_2026_11_26.md) and the [BaggingCPP
pilot](cpp_baggingcpp_pilot_2026_11_27.md). The [November 27 decision brief](cpp2vec_baggingcpp_followup_2026_11_27.md)
proposes a finite CPP2Vec extension to the latter, with static vocabulary
coverage and exact reuse of both saved comparator results.

This review used saved data, version metadata, source text and the publication.
It made zero model loads, native feature calls or predictions. The investigator's
disposition would accept the resource for the stated use. Any next execution
would have its own scientific case and fresh bounded ledger.
