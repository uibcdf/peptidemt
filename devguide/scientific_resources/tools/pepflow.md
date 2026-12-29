# PepFlow (Li et al., ICML 2024)

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md) · [Peptide model review](../literature/peptide_model_review_2026_12_28.md).

- ID: `pepflow`
- Labels: `role:generation`
- Source snapshot: 2026-11-15 catalogue review

## Scope

Receptor-pocket-conditioned sequence/structure generation with partial tasks
such as fixed-backbone sequence assignment and side-chain packing. This record
refers specifically to Li et al.'s ICML 2024 model.

## Access, terms and evidence

MIT code with linked weight/data assets; actual artifact terms, preprocessing,
mappings and environment need receiving. Advertised checkpoint disk sizes are
not peak VRAM. Source recommends different benchmark and broader-data models.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

Conditional pocket-conditioned full-atom design. Different checkpoints/training
collections have different independence; supplied reference-derived pockets
must be declared.

## Sources

- [Li et al. (2024), ICML proceedings](https://proceedings.mlr.press/v235/li24o.html)
- [Official source](https://github.com/Ced3-han/PepFlowww/tree/16e0d267c2dbd96cdacbe5ac07c4dada0d61169b)
- [Primary paper](https://arxiv.org/abs/2406.00735)
- [Maintained PeptideMT review](../../tools_catalog.md)

## Related resources

- [PepBDB peptide–protein structural collection](../datasets/pepbdb.md)

## Historical provenance

Captured resource in the original inventory. [GitHub Discussions #57](https://github.com/uibcdf/peptidemt/discussions/57).
