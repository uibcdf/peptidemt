# SSEL-CPP

[Section index](README.md) · [CPP resources](../README.md#cpp) ·
[Classifier comparison](../literature/cpp_classifier_comparison_2026_12_27.md).

- ID: `ssel_cpp`
- Labels: `family:cpp`, `role:prediction`
- Literature review: 2026-12-27
- Source: [Kwon et al. (2026), Protein Science](https://doi.org/10.1002/pro.70704)

## Scope

The study describes an ensemble based on two-dimensional molecular
descriptors. Its [CPP1708](../datasets/cpp1708.md) input includes cyclic
and modified structures. In §5.1 the authors pool 1,465 training and 121
validation cases and retain 122 test cases. Table 3 reports a Matthews
correlation coefficient of 0.6335 on that test partition.

## Limitations

The partition description differs from [GraphCPP](graphcpp.md) §2.1.
Both papers use the same benchmark name. Exact record correspondence and
subgroup results for the chemical forms of interest remain open. Feature
importance describes the fitted classifier.

## Access, terms and evidence

Literature candidate. This review covers the published account. The exact
code, weights, runtime, compute requirements, reuse terms and numerical
results remain unverified in PeptideMT.
