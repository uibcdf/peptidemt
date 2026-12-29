# BindCraft

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md) · [Peptide model review](../literature/peptide_model_review_2026_12_28.md).

- ID: `bindcraft`
- Labels: `role:generation`, `role:search`
- Source snapshot: 2026-11-15 catalogue review

## Scope

Target-guided sequence/structure design using AlphaFold optimization,
ProteinMPNN redesign and structural filtering. BindCraft2 is a separately
reviewed implementation with additional modalities and different terms.

## Access, terms and evidence

Original code is MIT; AF2 parameters and PyRosetta/dependency terms are
separate. The original README recommends 32 GB GPU memory for larger complexes;
small-case fit is unmeasured. BC2 is source-available/hosting-restricted and
its automatic workers need explicit caps.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

Original structure-guided binder pipeline remains conditional; later BindCraft2
is a distinct implementation/terms record. Short-peptide experiments do not
qualify arbitrary protocols.

## Sources

- [Pacesa et al. (2025), original BindCraft study](https://doi.org/10.1038/s41586-025-09429-6)
- [Original implementation](https://github.com/martinpacesa/BindCraft/tree/7713aa0d0d351e4117a8befeb8541f3a8ebd3368)
- [Short-peptide MDM2 study](https://doi.org/10.1021/acschembio.5c00774)
- [BindCraft2 comparison](https://github.com/PacesaLab/BindCraft2/tree/8c1a858fdc1bfc94c60846ff11a0d01c9aa44136)
- [Maintained PeptideMT review](../../tools_catalog.md)

## Related resources

- [Protein Data Bank structural archive](../datasets/pdb.md)

## Historical provenance

Captured resource in the original inventory. [GitHub Discussions #40](https://github.com/uibcdf/peptidemt/discussions/40).
