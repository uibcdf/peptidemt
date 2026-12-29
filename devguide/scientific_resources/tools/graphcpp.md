# GraphCPP

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md).

- ID: `graphcpp`
- Labels: `family:cpp`, `role:prediction`
- Source snapshot: 2026-11-15 catalogue review
- Readiness reviewed: 2026-11-26

## Scope

Graph-based CPP classification with SMILES and sequence entry routes.

## Access, terms and evidence

Source/documentary candidate only. Exact executable, code/weight/data terms,
environment, full inputs/outputs and measured resources need receiving; no
PeptideMT inference or scientific admission follows.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

The frozen dashboard requests a different checkpoint from the one listed in
its source tree and applies its cutoff on the raw score. A technical pilot is
deferred pending a reproducible checkpoint, score contract and reuse terms.
The graph route's applicability to modified peptides also requires evidence.

## Further literature · 2026-12-27

[SSEL-CPP](ssel-cpp.md) and [DeepCPP by Njimbouom et al.](deepcpp-njimbouom.md)
also report CPP1708 results. The [partition review](../datasets/cpp1708.md#later-partition-account)
gives a possible explanation for the conflicting counts in the original
report. The checkpoint and score questions above remain open.

## Sources

- [CPP classifier comparison, 2026-12-27](../literature/cpp_classifier_comparison_2026_12_27.md)
- [Primary implementation/documentation](https://github.com/attilaimre99/GraphCPP/tree/628c4fb9b9fc345f37bc2844ea2ed63efef6eea8)
- [Original GraphCPP study](https://doi.org/10.1111/bph.17388)
- [Documentary readiness review](../../graphcpp_readiness_2026_11_26.md)
- [Maintained PeptideMT review](../../cpp_ml_portfolio_review_2026_11_13.md)

## Related resources

- [CPP1708 / GraphCPP molecular dataset](../datasets/cpp1708.md)
- [MLCPP2.0 layer-specific training and evaluation data](../datasets/mlcpp-data.md)

## Historical provenance

The sealed 2026-11-15 plan contains this entry without a recorded historical resource thread.
