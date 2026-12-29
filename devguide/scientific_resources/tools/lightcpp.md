# LightCPPgen

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md).

- ID: `lightcpp`
- Labels: `family:cpp`, `role:prediction`, `role:search`
- Source snapshot: 2026-11-15 catalogue review

## Scope

LightCPPgen scores CPP membership with LightGBM and offers a separate genetic
search workflow. PeptideMT's accepted classifier takes explicitly declared
compatible canonical sequence views and returns the native CPP score. The
six-residue minimum is a technical constraint; experimental chemistry and assay
conditions require their own evidence.

## Access, terms and evidence

D60 identifies the exact artifact and CPU scoring policy for experimental
assessment. D63 records finite adapter parity with retained native outputs.
D64 records a separate worker hygiene change. Dependency licence metadata and
artifact redistribution terms have unresolved points in the acceptance review.

## Limitations

The score lacks biological calibration. The paper's benchmark metrics have no
verified correspondence to the received scoring configuration. The genetic
search workflow remains a separate candidate.

## Sources

- [CPP classifier comparison, 2026-12-27](../literature/cpp_classifier_comparison_2026_12_27.md)
- [Frozen source](https://github.com/gabribg88/LightCPPgen/tree/4834b0744bb70126e165968bfd110d252eead66a)
- [Published study](https://www.sciencedirect.com/science/article/pii/S0924857925001669)
- [Existing model-access issue](https://github.com/gabribg88/LightCPPgen/issues/1)
- [D60 experimental acceptance](../../lightcpp_experimental_acceptance_2026_11_13.md)
- [D63 adapter qualification](../../lightcpp_installed_adapter_qualification_2026_11_14.md)
- [D64 worker hygiene](../../lightcpp_worker_hygiene_2026_11_14.md)
- [Maintained PeptideMT review](../../tools_catalog.md)
- [CPP pilot source reconciliation](../../cpp_catalogue_pilot_2026_11_23.md#lightcppgen)

## Related resources

The MLCPP2.0 Layer 1 FASTAs in the reviewed LightCPPgen tree match the official
files byte for byte. Its independent target CSV disputes one FASTA header
label. See the shared data card for both claims.

- [MLCPP2.0 layer-specific training and evaluation data](../datasets/mlcpp-data.md)

## Historical provenance

Captured resource in the original inventory. [GitHub Discussions #22](https://github.com/uibcdf/peptidemt/discussions/22).
