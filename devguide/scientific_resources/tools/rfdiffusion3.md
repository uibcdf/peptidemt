# RFdiffusion3

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md).

- ID: `rfdiffusion3`
- Labels: `role:generation`
- Source snapshot: 2026-11-15 catalogue review

## Scope

Generate biomolecular structures with richer atom/motif/target constraints.
RFD3 generation and RF3 structure prediction are distinct models and
operations.

## Access, terms and evidence

Foundry BSD-3-Clause explicitly covers source/referenced weights;
dependency/kernel and optional HBPLUS conditions remain separate. Native-Torch
and low-memory paths are documented; current Torch/AtomWorks, precision,
checkpoint and case footprint still need receiving.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

Conditional all-atom generator; RF3 prediction is a different operation/model.

## Sources

- [Official RFD3 source](https://github.com/RosettaCommons/foundry/tree/0d0b0ba44fab7ca76aa4b625c014ce5964c7d284/models/rfd3)
- [Inference options](https://github.com/RosettaCommons/foundry/blob/0d0b0ba44fab7ca76aa4b625c014ce5964c7d284/models/rfd3/docs/input.md)
- [Execution compatibility](https://github.com/RosettaCommons/foundry/blob/0d0b0ba44fab7ca76aa4b625c014ce5964c7d284/models/rfd3/docs/inference_acceleration.md)
- [Maintained PeptideMT review](../../tools_catalog.md)

## Related resources

- [Protein Data Bank structural archive](../datasets/pdb.md)

## Historical provenance

Captured resource in the original inventory. [GitHub Discussions #45](https://github.com/uibcdf/peptidemt/discussions/45).
