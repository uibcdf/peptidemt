# FusPB-ESM2

[Section index](README.md) · [CPP resources](../README.md#cpp) ·
[Classifier comparison](../literature/cpp_classifier_comparison_2026_12_27.md).

- ID: `fuspb_esm2`
- Labels: `family:cpp`, `role:prediction`
- Literature review: 2026-12-27
- Source: [Zhang et al. (2024), Computational Biology and Chemistry](https://doi.org/10.1016/j.compbiolchem.2024.108098)

## Scope

The authors combine two protein language models, ProtBERT and ESM-2, for
sequence classification. The article describes negative sampling from
peptides in [SATPdb](../datasets/satpdb.md) lacking a CPP annotation.

## Limitations

Missing annotation supplies weaker evidence than measured absence of uptake.
The contribution of chemistry beyond the residue sequence and exact overlap
with the SATPdb examples used in [CellPPD-Mod](cellppdmod.md) are open.

## Access, terms and evidence

Review based on the [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/38820799/)
and the publisher's available methods excerpt.

Literature candidate. This review covers the published account. The exact
code, weights, runtime, compute requirements, reuse terms and numerical
results remain unverified in PeptideMT.
