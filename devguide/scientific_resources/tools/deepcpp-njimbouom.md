# DeepCPP (Njimbouom et al.)

[Section index](README.md) · [CPP resources](../README.md#cpp) ·
[Classifier comparison](../literature/cpp_classifier_comparison_2026_12_27.md).

- ID: `deepcpp_njimbouom`
- Labels: `family:cpp`, `role:prediction`
- Literature review: 2026-12-27
- Source: [Njimbouom et al. (2026), Advanced Intelligent Systems, online 8 November](https://doi.org/10.1002/aisy.70596)

## Scope

This classifier combines evolutionary sequence information and molecular
graphs. Section 3.1 reports 1,212 positive and 1,702 negative sequences
after excluding nonstandard residues. A separate Table 5 variant,
`DeepCPP*`, was trained on [CPP1708](../datasets/cpp1708.md).

## Limitations

The pooled sequence study and the CPP1708 experiment have separate
training populations. The aggregate metrics cannot establish performance
for a specific modification. The shared benchmark also appears in
[GraphCPP](graphcpp.md) and [SSEL-CPP](ssel-cpp.md).

## Access, terms and evidence

Keep the article separate from [DeepCPP by Guan et al.](deepcpp-guan.md),
which pairs residue graphs with a protein language model.

Literature candidate. This review covers the published account. The exact
code, weights, runtime, compute requirements, reuse terms and numerical
results remain unverified in PeptideMT.
