# BChemRF-CPPred

[Section index](README.md) · [CPP resources](../README.md#cpp) ·
[Classifier comparison](../literature/cpp_classifier_comparison_2026_12_27.md).

- ID: `bchemrf_cppred`
- Labels: `family:cpp`, `role:prediction`
- Literature review: 2026-12-27
- Source: [de Oliveira et al. (2021), Scientific Reports](https://doi.org/10.1038/s41598-021-87134-w)

## Scope

The authors compare CPP classification from sequence and structural
descriptors. They describe 600 structures for training and 150 for testing.
For the natural-residue sequence comparison they report 60 positive and
75 negative test cases. The structure comparison also includes modified
peptides. These rows have different denominators.

## Limitations

The mixed test set does not isolate performance on modified specimens.
[ConvBoost-CPP](convboost-cpp.md) reports a similar split and cites this work.
The exact shared structures, assay conditions and origin of each negative
label remain unresolved.

## Access, terms and evidence

Literature candidate. This review covers the published account. The exact
code, weights, runtime, compute requirements, reuse terms and numerical
results remain unverified in PeptideMT.
