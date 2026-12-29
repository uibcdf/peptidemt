# POSEIDON uptake data and associated predictor

[Section index](README.md) · [CPP resources](../README.md#cpp) ·
[Classifier comparison](../literature/cpp_classifier_comparison_2026_12_27.md).

- ID: `poseidon`
- Labels: `family:cpp`
- Literature review: 2026-12-27
- Source: [Preto et al. (2024), Journal of Cheminformatics](https://doi.org/10.1186/s13321-024-00810-7)

## Endpoint and coverage

The authors collected quantitative uptake observations from the literature,
including reports cited by [CPPsite 2.0](cppsite.md). They describe 2,371
records for 1,315 distinct CPPs. The processed dataset has 1,263 entries
after restrictions including fluorescence measurements. It retains repeated
peptides under different conditions. Keep units, cell line, cargo, time and
concentration attached to each observation. Mean fluorescence intensity is
one of several reported units.

## Interpretation

The associated predictor concerns quantitative uptake under experimental
conditions. It belongs alongside the classification literature as a source
of assay context. A low measurement in one assay cannot supply a universal
negative label, a cytosolic delivery result or a target-binding result.
The exact partitioning of related specimens and source overlap with
classifier development data remain open.

## Access, terms and evidence

The [authors' resource page](https://moreiralab.com/resources/poseidon/)
describes access. This review and the [earlier assay review](../../cpp_matched_uptake_review_2026_11_27.md)
use the published account. Exact data files, releases, reuse terms and
predictor artifacts have not been received here.
