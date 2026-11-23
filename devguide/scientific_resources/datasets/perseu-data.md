# PerseuCPP published training and validation collections

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md).

- ID: `perseu_data`
- Labels: `family:cpp`
- Source snapshot: 2026-11-15 catalogue review

## Scope

Pinned first-layer matrix has 1,934 records with 967/967 labels and 837 columns
including sequence/label. Four received validation files cover CPP924 and
MLCPP2-labelled subsets.

## Access, terms and evidence

Five text files received at the pinned revision; exact binary fit lineage,
originating-data redistribution terms and some assay mappings remain
incomplete.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

Negatives are not all experimentally validated. The CPP924 validation copies
contain 85 positive/98 negative rows, not the complete original benchmark;
MLCPP copies have 157/2,184. One negative CSV is headerless. Published matrix
presence is not an exact fitted-artifact build manifest. Efficiency High/Low is
a different endpoint.

## Sources

- [Pinned data](https://github.com/goalmeida05/PERSEU/tree/e838b63fdb8125ac155048e75ef7df00b03e059b/Datasets)
- [Final paper](https://doi.org/10.1093/bioadv/vbaf213)
- [Maintained PeptideMT review](../../cpp_dataset_resources_2026_11_15.md)
- [CPP pilot source reconciliation](../../cpp_catalogue_pilot_2026_11_23.md#perseucpp-published-data)

## Related resources

The primary article and the repository data files document their own
collections. The published 522-feature variant and received classifier with 546
ordered features retain separate identities. Verify the exact fit inputs before
attributing a result to these files.

- Referenced by [PerseuCPP](../tools/perseu.md)

## Historical provenance

Successful historical creation response retained in the backup. [GitHub Discussions #68](https://github.com/uibcdf/peptidemt/discussions/68).
