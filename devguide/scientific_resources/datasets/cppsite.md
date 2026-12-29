# CPPsite / CPPsite2 / CPPsite3

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md).

- ID: `cppsite`
- Labels: `family:cpp`
- Source snapshot: 2026-11-15 catalogue review

## Scope

Literature-derived CPP observations with source, chemistry, cell/cargo and
uptake context. Received CPPsite3 CSV: 6,788 records and 4,285 distinct literal
sequence strings, not that many independently tested chemical entities.

## Access, terms and evidence

The pinned CSV and the main CSV in Zenodo `v1` match byte for byte. The
repository, deposit metadata and the archived license declare MIT. The
live API has been reviewed at the documentation level. A comparison of
50 records on one CPPsite 2.0 page confirms matches on the displayed
fields and supports a proposal for a historical replay. Earlier releases
document the lineage of the dataset. [Version and reuse review](../../peptide_evidence_snapshot_refresh_proposal_2026_11_24.md#first-real-source-candidate-review).

## Limitations

No curated binary non-CPP field is present in the received CSV. Preserve
repeated chemistry/conditions; low uptake is not universal non-CPP. The old
CellPPD subset called CPPsite3 is a different high/low-uptake task. Home-page
and frozen-file counts differ; counts above identify the frozen file.

## Sources

- [Database](https://webs.iiitd.edu.in/raghava/cppsite3/)
- [Pinned CPPsite3 CSV](https://github.com/raghavagps/CPPsite3/blob/f6cccf8b316720c43fbcbeee172c3db8fc512b35/cppsite3_main1.csv)
- [Earlier CPPsite2 paper](https://doi.org/10.1093/nar/gkv1266)
- [CPPsite3 paper](https://doi.org/10.1016/j.drudis.2025.104421)
- [Versioned deposit](https://doi.org/10.5281/zenodo.20065423)
- [Maintained PeptideMT review](../../cpp_dataset_resources_2026_11_15.md)
- [CPP pilot source reconciliation](../../cpp_catalogue_pilot_2026_11_23.md#cppsite-family)
- [Full CSV audit and proposed import contract](../../cppsite3_full_source_import_proposal_2026_11_24.md)

## Related resources

The paper describes CPPsite lineage for PerseuCPP. Use of the exact modern
CPPsite3 snapshot in the received artifact remains unverified. Preserve
repeated sequence strings as context-dependent records.

- Referenced by [CellPPD](../tools/cellppd.md)
- Referenced by [PerseuCPP](../tools/perseu.md)
- Referenced by [PractiCPP](../tools/practicpp.md)
- [DeepCPP by Guan et al.](../tools/deepcpp-guan.md) reports a CPPsite3-derived benchmark.
- [TriplEP-CPP](../tools/triplep-cpp.md) uses filtered CPPsite 2.0 positives.
- [ConvBoost-CPP](../tools/convboost-cpp.md) lists CPPsite 2.0 among its sources.
- [POSEIDON](poseidon.md) includes measurements from studies cited by CPPsite 2.0.

## Historical provenance

Captured resource in the original inventory. [GitHub Discussions #27](https://github.com/uibcdf/peptidemt/discussions/27).

The 2026-11-15 follow-up records the frozen CSV counts and distinguishes the
modern database from the legacy high/low-uptake set with a similar name.
[Historical comment](https://github.com/uibcdf/peptidemt/discussions/27#discussioncomment-19645461).
