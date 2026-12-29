# BoltzGen

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md) · [Peptide model review](../literature/peptide_model_review_2026_12_28.md).

- ID: `boltzgen`
- Labels: `role:generation`
- Source snapshot: 2026-11-15 catalogue review

## Scope

Target/geometry-conditioned all-atom binder generation with peptide-oriented
protocols and downstream inverse-folding, refolding and filtering.

## Access, terms and evidence

MIT code/weight statement does not settle every dependency. Current source adds
SolubleMPNN and a separately received ESMFold2 CUDA/BF16 runtime.
Generator-only feasibility does not qualify the whole pipeline; download sizes
are not peak VRAM.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

Conditional all-atom generation pipeline; refolding, sequence design and
peptide modalities need exact data/asset/terms receiving.

## Sources

- [Official source](https://github.com/HannesStark/boltzgen/tree/6472b44e8072187e6eaa51271ae6838245206013)
- [Received preprint version](https://pmc.ncbi.nlm.nih.gov/articles/PMC12697729/)
- [Current refolding integration](https://github.com/HannesStark/boltzgen/blob/6472b44e8072187e6eaa51271ae6838245206013/docs/esmfold2.md)
- [Maintained PeptideMT review](../../tools_catalog.md)

## Related resources

- [Protein Data Bank structural archive](../datasets/pdb.md)

## Historical provenance

Captured resource in the original inventory. [GitHub Discussions #43](https://github.com/uibcdf/peptidemt/discussions/43).
