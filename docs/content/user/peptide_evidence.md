(peptide-evidence-reader)=
# Looking up reported peptide evidence

Use {func}`peptidemt.evidence.open_snapshot` with an explicit local SQLite
artifact. The reader verifies the logical snapshot identity and keeps a
read-only view open for your queries. For a reproducible notebook or workflow,
retain that identity with the query, source selection and PeptideMT version.
Obtain the snapshot separately through your project's data custody.

If the paper gives a compound name and the chemical identity is unresolved,
see {ref}`mdm2-p53-reading`. That offline example reads a fixed sheet of
figure citations and preserves the distinction between labelled specimens
and the original parents.

## Search an exact sequence

```python
from peptidemt.evidence import SourceRef, open_snapshot

# Use a local snapshot path and its recorded logical identity.
with open_snapshot(snapshot_path, expected_id=snapshot_id) as snapshot:
    result = snapshot.lookup("RQIKIWFQNRRMKWKK")
    cppsite = snapshot.lookup("RQIKIWFQNRRMKWKK", sources=[SourceRef("cppsite3")])
    if cppsite.hits:
        located = snapshot.get_record(cppsite.hits[0].ref)

for coverage in result.coverage:
    print(coverage.source, coverage.state, coverage.scope, coverage.hit_count)
```

Supply an uppercase string over the 20 canonical residue letters. Matching
uses exact equality with the original sequence field or a reviewed residue
core. A core match can lead to a chemically modified specimen. Inspect
`hit.match_basis`, `hit.original`, `hit.specimen` and `hit.issues` before
interpreting a match. Returned evidence remains available after the view closes.

By default the reader checks the declared sources in the open snapshot.
`SourceRef("cppsite3", version=source_version)` requires an exact source
version. Each `coverage` entry identifies the resolved or requested version.
For a searched source, `scope` indicates full-source or selected-row coverage.
`metadata` provides counts, citation and reuse terms. A searched source
can have `hit_count=0`, while a reference-only or unavailable source has
`hit_count=None` and an explanation in `reason`. Keep this coverage when
reporting a search result.

`result.observations` contains reported assay values and conditions. When a
matched catalogue record has a reviewed link to an observation outside the
source selection, `result.observation_references` holds its provenance. A
source label is available through `hit.annotations` along with its recorded
context. A zero-hit search reports zero indexed matches within its scope.

## Read reported observations alongside a saved assessment

Pass a detached result to {func}`peptidemt.review_candidate_evidence` by
occurrence token. The {ref}`invented example <candidate-evidence>` shows
how the source specimen, conditions and conflicts stay separate from
the proposal and model outputs. A lookup can be read after the snapshot
closes. Two occurrences with the same sequence keep separate records.

## Retrieve a native source record

The hit's `ref` supplies its source ID, version and native locator. For a
record you already know, construct a {class}`peptidemt.evidence.RecordRef`
with those three values and pass it to `snapshot.get_record(ref)`. This
works for retained records without a sequence key. The lookup has a
`record` and a `status` that distinguishes `found`, `locator_absent`,
`reference_only` and `unavailable`.

Use the context manager to close the view after querying. Missing, corrupt,
unsupported or incorrectly pinned artifacts raise
{exc}`peptidemt.evidence.EvidenceSnapshotError`. `expected_id` takes the
logical snapshot identity, available as `snapshot.id`, from your receipt.
The SQLite file SHA-256 identifies the exact file bytes for custody checks.
