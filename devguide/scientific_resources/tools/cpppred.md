# CPPpred-En

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md).

- ID: `cpppred`
- Labels: `family:cpp`, `role:prediction`
- Source snapshot: 2026-11-15 catalogue review

## Scope

CPP classifier combining conventional descriptors, PLM features and an ensemble
of classical models; not a generator or uptake-efficiency estimator.

## Access, terms and evidence

precomputed-feature benchmark scripts and named selected classifier weights for
CPP924 and MLCPP datasets. README recommends Python 3.9.20; requirements pin
old scientific libraries and CUDA packages.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

Conditional ensemble candidate; complete arbitrary-sequence
feature/scaler/model chain and resources remain unreceived. Related benchmark
scores are not independent validation.

## Sources

- [Jang et al. (2025), CPP924 and MLCPP 2.0 comparisons](https://doi.org/10.1016/j.compbiomed.2025.110590)
- [CPP classifier comparison, 2026-12-27](../literature/cpp_classifier_comparison_2026_12_27.md)
- [Frozen source](https://github.com/YE-MJ/CPPpred-En/tree/339eed196edd2e62a97c8bc0b1f0458f86e5f34d)
- [Maintained PeptideMT review](../../tools_catalog.md)

## Related resources

- [CPP924 / SkipCPP-Pred benchmark](../datasets/cpp924.md)
- [MLCPP2.0 layer-specific training and evaluation data](../datasets/mlcpp-data.md)

## Historical provenance

Captured resource in the original inventory. [GitHub Discussions #25](https://github.com/uibcdf/peptidemt/discussions/25).
