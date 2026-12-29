# ConvBoost-CPP

[Section index](README.md) · [CPP resources](../README.md#cpp) ·
[Classifier comparison](../literature/cpp_classifier_comparison_2026_12_27.md).

- ID: `convboost_cpp`
- Labels: `family:cpp`, `role:prediction`
- Literature review: 2026-12-27
- Source: [Seixas Feio et al. (2024), PLOS ONE](https://doi.org/10.1371/journal.pone.0305253)

## Scope

The authors compare sequence and structure descriptors for CPP
classification. They report 600 training structures and 150 held-out
structures, with natural and modified peptides in both partitions.
Their sources include [CPPsite 2.0](../datasets/cppsite.md) and C2Pred.

## Limitations

The paper cites [BChemRF-CPPred](bchemrf-cppred.md) and uses its
descriptor tools. Matching counts alone do not prove identical records.
The overlap between the test panels and the performance for each
modification class remain open.

## Access, terms and evidence

Literature candidate. This review covers the published account. The exact
code, weights, runtime, compute requirements, reuse terms and numerical
results remain unverified in PeptideMT.
