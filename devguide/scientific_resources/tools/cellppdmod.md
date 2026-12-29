# CellPPD-Mod

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md).

- ID: `cellppdmod`
- Labels: `family:cpp`, `role:prediction`
- Source snapshot: 2026-11-15 catalogue review

## Scope

Prediction for source-defined chemically modified peptide domain.

## Access, terms and evidence

Source/documentary candidate only. Exact executable, code/weight/data terms,
environment, full inputs/outputs and measured resources need receiving; no
PeptideMT inference or scientific admission follows.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

Paper/repository data counts differ; source-defined chemistry and
other-function negatives do not establish universal non-CPP or support for
arbitrary modifications.

## CellPPDMod2 version review · 2026-12-27

The [IIIT-Delhi group](https://webs.iiitd.edu.in/raghava/cellppdmod2/help.html)
documents three routes for CellPPDMod2. The sequence representation records
modification categories, composition and length. Specific values within a
category may therefore be lost. The chemical and tertiary structure routes
have different representations and require their own evidence.

The [2.0.0 package description](https://pypi.org/project/cellppdmod2/2.0.0/)
dated 2026-11-26 lists the manuscript as in preparation. The 2018 metrics,
[data counts](../datasets/cellppdmod-data.md) and reuse observations describe
the earlier resource. Version 2 model identity, data overlap, licence scope,
runtime and experimental performance remain open. This review used public
documentation only.

## Sources

- [Kumar et al. (2018), original structure and sequence models](https://doi.org/10.3389/fmicb.2018.00725)
- [CPP classifier comparison, 2026-12-27](../literature/cpp_classifier_comparison_2026_12_27.md)
- [Primary implementation/documentation](https://github.com/raghavagps/CellPPD-Mod/tree/bed0203f3ae71eb733d8021aac6b60caf6394566)
- [Maintained PeptideMT review](../../cpp_dataset_resources_2026_11_15.md)

## Related resources

- [CellPPD-Mod modified-peptide datasets](../datasets/cellppdmod-data.md)
- [SATPdb therapeutic peptide annotations](../datasets/satpdb.md)

## Historical provenance

The sealed 2026-11-15 plan contains this entry without a recorded historical resource thread.
