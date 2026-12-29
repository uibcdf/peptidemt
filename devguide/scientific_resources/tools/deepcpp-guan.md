# DeepCPP (Guan et al.)

[Section index](README.md) · [CPP resources](../README.md#cpp) ·
[Classifier comparison](../literature/cpp_classifier_comparison_2026_12_27.md).

- ID: `deepcpp_guan`
- Labels: `family:cpp`, `role:prediction`
- Literature review: 2026-12-27
- Source: [Guan et al. (2026), IEEE Journal of Biomedical and Health Informatics, online 2 July](https://doi.org/10.1109/JBHI.2026.3709844)

## Scope

The published abstract describes CPP classification with a graph of
residues and an ESM-2 sequence representation. It reports a benchmark
derived from [CPPsite3](../datasets/cppsite.md) with cluster-based splits.

## Limitations

A residue graph carries different information from a graph of atoms and
bonds. The abstract does not resolve negative-label provenance, the actual
partitions or coverage of chemical modifications. A cluster split within
one study leaves overlap with other studies open.

## Access, terms and evidence

Abstract-level review via [PubMed](https://pubmed.ncbi.nlm.nih.gov/42391080/).
[DeepCPP by Njimbouom et al.](deepcpp-njimbouom.md) has a different DOI,
representation and evaluation.

Literature candidate. This review covers the published account. The exact
code, weights, runtime, compute requirements, reuse terms and numerical
results remain unverified in PeptideMT.
