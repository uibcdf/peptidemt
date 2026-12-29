# DiffPepBuilder

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md) · [Peptide model review](../literature/peptide_model_review_2026_12_28.md).

- ID: `diffpepbuilder`
- Labels: `role:generation`
- Source snapshot: 2026-11-15 catalogue review

## Scope

Generate peptide sequence/structure proposals from receptor and binding-site
information, with optional disulfide stabilization. DiffPepDock in the same
repository is a different fixed-sequence operation/checkpoint.

## Access, terms and evidence

MIT code; generator weight deposit CC-BY-4.0. Published defaults include
extensive multi-GPU sampling and disulfide construction; these are neither
minimum hardware requirements nor an admitted linear single-sample profile.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

Conditional sequence/structure co-design. Synthetic interface pretraining and
experimental-complex subsets require exact construction/split review.
DiffPepDock is a separate given-sequence operation.

## Sources

- [Wang et al. (2024), journal article](https://doi.org/10.1021/acs.jcim.4c00975)
- [Official source](https://github.com/YuzheWangPKU/DiffPepBuilder/tree/c19eb4f0cd2419d3bcc116184c0868243b6c4169)
- [Primary preprint version](https://arxiv.org/abs/2405.00128v2)
- [Generator checkpoint metadata](https://zenodo.org/records/12794439)
- [Maintained PeptideMT review](../../tools_catalog.md)

## Related resources

- [Protein Data Bank structural archive](../datasets/pdb.md)

## Historical provenance

Captured resource in the original inventory. [GitHub Discussions #54](https://github.com/uibcdf/peptidemt/discussions/54).
