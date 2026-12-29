# PepMLM

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md) · [Peptide model review](../literature/peptide_model_review_2026_12_28.md).

- ID: `pepmlm`
- Labels: `role:generation`
- Source snapshot: 2026-11-15 catalogue review

## Scope

Generate linear peptide sequences from target sequence context through masked
language modelling; separate structure/experimental assessment is still needed.

## Access, terms and evidence

Current 650M HF metadata labels MIT, whereas an older received preprint
described academic-only use; freeze actual artifact/revision and terms. Raw
FP32 parameter storage is only an arithmetic lower component of memory, not
peak VRAM. Context length, sampling and scoring costs remain unmeasured.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

Conditional target-sequence generator. Data references are source/exposure
context; exact filtered training/retrieval lists and actual weight fit must be
traced, not inferred from database membership.

## Sources

- [Official source](https://github.com/programmablebio/pepmlm/tree/3169c4920f8c383948e0a5d3a7c8f87e5e7d2436)
- [Published paper](https://doi.org/10.1038/s41587-025-02761-2)
- [Current 650M model record](https://huggingface.co/ChatterjeeLab/PepMLM-650M)
- [Maintained PeptideMT review](../../tools_catalog.md)

## Related resources

- [PepBDB peptide–protein structural collection](../datasets/pepbdb.md)
- [Propedia peptide–protein interaction collections](../datasets/propedia.md)

## Historical provenance

Captured resource in the original inventory. [GitHub Discussions #51](https://github.com/uibcdf/peptidemt/discussions/51).
