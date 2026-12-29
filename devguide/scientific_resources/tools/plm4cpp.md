# pLM4CPPs

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md).

- ID: `plm4cpp`
- Labels: `family:cpp`, `role:prediction`
- Source snapshot: 2026-11-15 catalogue review

## Scope

CPP classification using protein-language-model embeddings and CNNs.

## Access, terms and evidence

embedding notebooks, datasets and HDF5 model names; some listed files are only
133–134 bytes. Metadata does not establish complete received assets or the
exact embedding/scaler/CNN combination.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

Conditional classifier candidate: native scaling/batch composition,
pooling/padding, exact embedding/CNN identity and artifacts/terms remain open.
Existing issues #1/#2 are not silently repaired.

## Further literature · 2026-12-27

The published dataset excludes modified residues. Its 1,399 positives
and 4,080 negatives match the class counts reported in the CPP section
of [Bi-TEAM](bi-team.md). The studies describe negative provenance
differently. Their degree of record overlap remains open.

## Sources

- [Kumar, Du and Li (2025), final article](https://doi.org/10.1021/acs.jcim.4c01338)
- [CPP classifier comparison, 2026-12-27](../literature/cpp_classifier_comparison_2026_12_27.md)
- [Frozen source](https://github.com/drkumarnandan/pLM4CPPs/tree/2d648806c241f1dc64d9e4ff9d9f4baeb28a5d1f)
- [Author-hosted primary paper](https://www.grains.k-state.edu/research/ccl/files/publication_pdf/2025_JCIM_Nandan_PLM%20CPPs.pdf)
- [Local/web discrepancy #1](https://github.com/drkumarnandan/pLM4CPPs/issues/1)
- [Padding/pooling report #2](https://github.com/drkumarnandan/pLM4CPPs/issues/2)
- [Maintained PeptideMT review](../../tools_catalog.md)

## Related resources

- [KELM CPP benchmark lineage](../datasets/kelm.md)

## Historical provenance

Captured resource in the original inventory. [GitHub Discussions #24](https://github.com/uibcdf/peptidemt/discussions/24).
