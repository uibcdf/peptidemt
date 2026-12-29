# CPP2Vec

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md).

- ID: `cpp2vec`
- Labels: `family:cpp`, `role:prediction`
- Source snapshot: 2026-11-15 catalogue review
- Classification readiness reviewed: 2026-11-26

## Scope

Word2Vec/ML CPP classification; distinct uptake and PMO-delivery tasks.

## Access, terms and evidence

Two versioned Zenodo deposits declare Apache-2.0. The 2025 evaluation
notebook identifies the received Word2Vec and classifier pair. The later
Word2Vec–PCA–SVM tutorial has an unresolved Git LFS
payload. Model and dataset reuse require the applicable file-level provenance
and terms. The review used ZIP metadata and selected source text.

The 2025 pair and its matching source have since passed
[passive receiving](../../cpp2vec_readiness_2026_11_26.md#authorized-passive-receiving).
Static metadata identify the historical `C=1.0` SVC with scikit-learn 1.0.2.
The [synthetic check](../../cpp2vec_readiness_2026_11_26.md#synthetic-contract-receiving)
verifies the receiving contract with invented vectors and scores. The
[load-only check](../../cpp2vec_readiness_2026_11_26.md#load-only-compatibility-check)
receives both historical objects on Python 3.14 and preserves the SVC
cross-version warning. The [first CPU pilot](../../cpp2vec_readiness_2026_11_26.md#executed-first-cpu-inference-pilot)
verifies finite same-runtime technical parity and saved replay. The
[installed adapter](../../cpp2vec_adapter_proposal_2026_11_26.md#installed-worker-parity)
reproduces the saved features and both probability columns for the same
three technical views. [D73](../../cpp2vec_experimental_acceptance_2026_11_27.md)
accepts this exact route for local exploratory CPP scores. The approved
eight-view BaggingCPP batch completed on the received CPU worker.
Historical numerical equivalence remains open.

## Limitations

The received 2025 classifier has fitted class order `[0, 1]`. Its exact
training exposure remains unknown. The later tutorial uses a different
pipeline, whose fitted SVM and Python 3.14 execution remain unverified. CPP
classification, uptake and cargo-specific delivery have distinct endpoints.

## Sources

- [CPP classifier comparison, 2026-12-27](../literature/cpp_classifier_comparison_2026_12_27.md)
- [Primary implementation/documentation](https://github.com/SSvolou/CPP2Vec/tree/49c8f058ca6d8b95b1fc005ad7d38fda281ed3df)
- [Original task/data Methods](https://doi.org/10.1371/journal.pcbi.1014118)
- [Classification readiness review](../../cpp2vec_readiness_2026_11_26.md)
- [Maintained PeptideMT review](../../cpp_ml_portfolio_review_2026_11_13.md)

## Related resources

- [CellPPD classification and high/low-uptake datasets](../datasets/cellppd-sets.md)
- [CPP2Vec-GenSet and task-specific data collections](../datasets/cpp2vec-data.md)
- [KELM CPP benchmark lineage](../datasets/kelm.md)
- [MLCPP2.0 layer-specific training and evaluation data](../datasets/mlcpp-data.md)

## Historical provenance

The sealed 2026-11-15 plan contains this entry without a recorded historical resource thread.
