# PepTune

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md).

- ID: `peptune`
- Labels: `role:generation`, `role:search`
- Source snapshot: 2026-11-15 catalogue review

## Scope

Generate peptide SMILES through discrete diffusion with Monte Carlo tree
guidance over several learned property objectives.

## Access, terms and evidence

Current code Apache-2.0; linked generator/scorer/data assets have separate
unreceived terms and identities. Multiple scorers and branching search require
complete call/resource accounting; training precision is not an
inference-footprint guarantee.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

Future peptide-SMILES/multiobjective search; generator pretraining and each
property scorer have different corpora, terms and domains. No new
chemistry/search or model acceptance.

## Sources

- [Official source](https://github.com/sophtang/PepTune/tree/ce4daf00ade848cca7007b04b70ae9fe54ed2268)
- [Primary ICML paper](https://proceedings.mlr.press/v267/tang25n.html)
- [Maintained PeptideMT review](../../tools_catalog.md)

## Related resources

- [PepTune peptide-SMILES training collection](../datasets/peptune-data.md)

## Historical provenance

Captured resource in the original inventory. [GitHub Discussions #59](https://github.com/uibcdf/peptidemt/discussions/59).
