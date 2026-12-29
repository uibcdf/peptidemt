# RFdiffusion

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md) · [Peptide model review](../literature/peptide_model_review_2026_12_28.md).

- ID: `rfdiffusion`
- Labels: `role:generation`
- Source snapshot: 2026-11-15 catalogue review

## Scope

Generate structural backbones subject to target, motif or site constraints;
sequence assignment and refolding are separate stages. Flexible-peptide and
RFpeptides examples are documented, with task-specific model/profile choices.

## Access, terms and evidence

BSD source notice covers referenced weights. Exact checkpoint, SE(3)/DGL/CUDA
environment, sampling and case-specific RAM/VRAM/time remain to receive. Source
examples and hardware compatibility are not local qualification.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

Conditional backbone-generation resource; source-specific peptide profile and
downstream stages need receiving.

## Sources

- [Official source](https://github.com/RosettaCommons/RFdiffusion/tree/86507b6538f51fce57b5a72477165f03999ed7ae)
- [Primary paper](https://doi.org/10.1038/s41586-023-06415-8)
- [Maintained PeptideMT review](../../tools_catalog.md)

## Related resources

- [Protein Data Bank structural archive](../datasets/pdb.md)

## Historical provenance

Captured resource in the original inventory. [GitHub Discussions #39](https://github.com/uibcdf/peptidemt/discussions/39).
