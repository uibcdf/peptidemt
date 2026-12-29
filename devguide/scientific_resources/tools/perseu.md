# PerseuCPP

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md).

- ID: `perseu`
- Labels: `family:cpp`, `role:prediction`
- Source snapshot: 2026-11-15 catalogue review

## Scope

PerseuCPP returns a CPP score and label for a compatible canonical sequence
view. It reports a conditional efficiency score and High/Low label only for
CPP-positive views. A missing second-stage value after a negative first-stage
decision means the condition was unmet. The two-residue minimum is technical.

## Access, terms and evidence

D70 records technical CPU receiving of the guarded source and original
artifacts. D71 accepts the exact native CPP output as experimental supporting
evidence and keeps efficiency as an auxiliary, unvalidated hypothesis. Code,
artifact and dataset reuse terms require separate evidence.

## Limitations

The received classifier uses 546 ordered features. The final paper describes
a 522-feature main variant. Exact fit lineage, correspondence to published
performance, and record-level efficiency assay labels remain unresolved. The
outputs lack calibration as uptake measurements and omit explicit chemistry.

## Published variants · 2026-12-27

Table 3 of the paper distinguishes PerseuCPP, a CPP1708 refit
(`PerseuCPP*`) and language-model comparisons (`PerseuESM` and
`PerseuESM*`). The starred results concern [CPP1708](../datasets/cpp1708.md)
training. The [DeepCPP comparison](deepcpp-njimbouom.md) cites the starred
PerseuCPP result. Keep these paper variants separate from the exact D71
acceptance and its own feature provenance.

## Sources

- [CPP classifier comparison, 2026-12-27](../literature/cpp_classifier_comparison_2026_12_27.md)
- [Primary implementation/documentation](https://github.com/goalmeida05/PERSEU/tree/e838b63fdb8125ac155048e75ef7df00b03e059b)
- [Final paper](https://doi.org/10.1093/bioadv/vbaf213)
- [D70 technical receiving](../../perseucpp_cpu_adapter_2026_11_15.md)
- [D71 experimental acceptance](../../perseucpp_experimental_acceptance_2026_11_15.md)
- [Static provenance](../../perseucpp_provenance_review_2026_11_15.md)
- [Maintained PeptideMT review](../../cpp_ml_portfolio_review_2026_11_13.md)
- [CPP pilot source reconciliation](../../cpp_catalogue_pilot_2026_11_23.md#perseucpp)

## Related resources

The repository publishes a training matrix and MLCPP2.0- and CPP924-associated
validation files. CPPsite is a lineage citation. The reviewed independent FASTA
matches the official MLCPP2.0 blob. The precise fit lineage of the received
artifacts remains unresolved.

- [CPP924 / SkipCPP-Pred benchmark](../datasets/cpp924.md)
- [CPPsite / CPPsite2 / CPPsite3](../datasets/cppsite.md)
- [MLCPP2.0 layer-specific training and evaluation data](../datasets/mlcpp-data.md)
- [PerseuCPP published training and validation collections](../datasets/perseu-data.md)

## Historical provenance

The sealed 2026-11-15 plan contains this entry without a recorded historical resource thread.
