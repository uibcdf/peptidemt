# CPP2Vec-GenSet and task-specific data collections

[Section index](README.md) · [Catalogue](../README.md) ·
[Historical provenance](../provenance.md).

- ID: `cpp2vec_data`
- Labels: `family:cpp`
- Source snapshot: 2026-11-15 catalogue review

## Scope

Processed classification, high/low uptake and PMO-delivery collections; GenSet
combines generated material and experimental CPP sources.

## Access, terms and evidence

On 2026-11-26, the May deposit's KELM reference training text and both
classification test sets were received, along with the v2 deposit's GenSet
text. Each test set's two representations agree in sequence order and labels.
Full archive scope, original assay data and every originating-data term
remain separate questions. [May deposit](https://zenodo.org/records/15401029) ·
[v2 deposit](https://zenodo.org/records/17884470).

## Limitations

Inherited KELM/MLCPP tests, the old Gautam high/low set and 64/7-peptide PMO
outcomes answer distinct questions. One wording conflict about old negatives
remains unresolved. Generated examples and cargo-specific activity cannot be
relabelled universal experimental CPP negatives.

The paper describes test exposure during Word2Vec fitting and reports a
separate training-only control on MLCPP. Artifact-specific fit and membership
remain unverified. [Classification readiness review](../../cpp2vec_readiness_2026_11_26.md#dataset-and-evaluation-limits).

The 34 historical Sanders negative strings occur in both received reference
training files. GenSet designates fourteen of them as CPP, and three have
both labels in the May KELM file. The findings concern literal sequence
exposure and source labels. [Sanders panel and overlap audit](../../cpp_sanders_assay_panel_2026_11_26.md#source-overlap-and-conflicting-labels).

The v2 GenSet also assigns the positive label to the exact NCO sequence
used as a low-signal control in Guo et al.'s matched HepG2 experiment.
Preserve that contextual observation and its source label.
[Guo source review and scope](../../cpp_matched_uptake_review_2026_11_27.md#other-source-dispositions).

## Sources

- [Pinned data directory](https://github.com/SSvolou/CPP2Vec/tree/49c8f058ca6d8b95b1fc005ad7d38fda281ed3df/Data)
- [Original paper](https://doi.org/10.1371/journal.pcbi.1014118)
- [Maintained PeptideMT review](../../cpp_dataset_resources_2026_11_15.md)

## Related resources

- Referenced by [CPP2Vec](../tools/cpp2vec.md)

## Historical provenance

The sealed 2026-11-15 plan contains this entry without a recorded historical resource thread.
