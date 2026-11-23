# RFdiffusion2

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md).

- ID: `rfdiffusion2`
- Labels: `role:generation`
- Source snapshot: 2026-11-15 catalogue review

## Scope

Generate scaffolds around atomic/catalytic motifs, including unindexed motif
constraints; sequence fitting and structure checking are additional operations.

## Access, terms and evidence

BSD-3-Clause source. README reports a design-stage demo on RTX 2060; this is
published example hardware, not local measurement or a full-pipeline guarantee.
Downstream LigandMPNN/Chai-1 and exact weights/container terms have independent
gates.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

Conditional atomic-motif/enzyme scaffold generator; general peptide binder
evidence is not established.

## Sources

- [Official source](https://github.com/RosettaCommons/RFdiffusion2/tree/d365cbf4db3958814a9f8e4f6f94fa309dfebc2b)
- [Official scope guidance](https://rosettacommons.github.io/RFdiffusion2/)
- [Primary paper](https://doi.org/10.1038/s41592-025-02975-x)
- [Maintained PeptideMT review](../../tools_catalog.md)

## Related resources

- [Protein Data Bank structural archive](../datasets/pdb.md)

## Historical provenance

Captured resource in the original inventory. [GitHub Discussions #44](https://github.com/uibcdf/peptidemt/discussions/44).
