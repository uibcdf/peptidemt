# MLCPP2.0 layer-specific training and evaluation data

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md).

- ID: `mlcpp_data`
- Labels: `family:cpp`
- Source snapshot: 2026-11-15 catalogue review

## Scope

The received Layer 1 FASTAs have 573 positive and 573 negative training
headers, and 157 positive and 2,184 negative independent headers. The negative
class has mixed provenance. Layer 2 defines a separate high/low-uptake task.

## Access, terms and evidence

Layer 1 text received; Layer 2 download links observed only. Explicit
originating-data licence unverified.

Previously inspected frozen sources and maintained review; new source metadata
only where explicitly described. No full corpus/model acquisition.

## Limitations

The separate LightCPPgen independent target CSV counts 158 positive and 2,183
negative targets. Its unique conflict is `Negative_1464`, whose CSV target is 1.
Preserve the original header and target claims. Experimental non-penetration
requires record-level evidence.

## Sources

- [Official downloads](https://balalab-skku.org/mlcpp2/download/)
- [Primary paper](https://doi.org/10.1016/j.jmb.2022.167604)
- [LightCPPgen copies](https://github.com/gabribg88/LightCPPgen/tree/4834b0744bb70126e165968bfd110d252eead66a/data)
- [Maintained PeptideMT review](../../cpp_dataset_resources_2026_11_15.md)
- [CPP pilot source reconciliation](../../cpp_catalogue_pilot_2026_11_23.md#mlcpp20-data)

## Related resources

Exact file identity applies to the LightCPPgen Layer 1 FASTAs and the PerseuCPP
independent FASTA. The separately received target and validation CSVs retain
their own identities. The review finds 738 shared literal sequence strings
between the LightCPPgen training files and PerseuCPP training matrix, with
agreeing labels. Experimental identity and independence require further
evidence.

- Referenced by [CPP2Vec](../tools/cpp2vec.md)
- Referenced by [CPPpred-En](../tools/cpppred.md)
- Referenced by [GraphCPP](../tools/graphcpp.md)
- Referenced by [LightCPPgen](../tools/lightcpp.md)
- Referenced by [MLCPP 2.0](../tools/mlcpp.md)
- Referenced by [PerseuCPP](../tools/perseu.md)

## Historical provenance

Successful historical creation response retained in the backup. [GitHub Discussions #67](https://github.com/uibcdf/peptidemt/discussions/67).
