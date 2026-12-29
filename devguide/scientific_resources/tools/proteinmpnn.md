# ProteinMPNN

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md) · [Peptide model review](../literature/peptide_model_review_2026_12_28.md).

- ID: `proteinmpnn`
- Labels: `role:generation`
- Source snapshot: 2026-11-15 catalogue review

## Scope

Assign sequences to a supplied backbone/complex with explicit designed versus
fixed chains/positions. A supporting inverse-folding component, rather than a
standalone binding-site search or complex predictor.

## Access, terms and evidence

MIT repository with several weight variants; the official runner has CUDA and
CPU routes. Receive the selected artifact, environment, chain/position maps and
actual resource footprint; do not assume all variants are equivalent.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

Conditional inverse-folding provider; sequence/backbone compatibility is not
affinity or a standalone pose search.

## Sources

- [Official source](https://github.com/dauparas/ProteinMPNN/tree/8907e6671bfbfc92303b5f79c4b5e6ce47cdef57)
- [Primary paper](https://doi.org/10.1126/science.add2187)
- [Maintained PeptideMT review](../../tools_catalog.md)

## Related resources

- [Protein Data Bank structural archive](../datasets/pdb.md)

## Historical provenance

Captured resource in the original inventory. [GitHub Discussions #41](https://github.com/uibcdf/peptidemt/discussions/41).
