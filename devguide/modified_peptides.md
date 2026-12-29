# Representing modified peptides

[Design guide](README.md) · [Open chemistry questions](open_questions.md#q3-candidate-chemistry-and-representation) · [Roadmap](roadmap.md)

**2026-12-28 · Proposed first case.** The investigator favours working on
modified peptide representation next. [D15 and D16](decisions.md#accepted-conceptual-architecture)
already allow incomplete proposals and several chemical realizations.
The choice of first case, supported chemistry and interface remain open.

## What changes when the sequence stays the same?

A researcher has several records with the same residue sequence. Can they
see which end groups differ, where the source is silent and which specimen
each observation concerns? Start with terminal groups because MolSysMT
already describes several of them without requiring coordinates.

Consider five invented records for the same alanine core. Rows 1–3 use
declarations from the [MolSysMT controls](https://git.uibcdf.org/MolI/molsysmt/src/commit/950998d1e4703c7ba29ae48ba357726a6b30ad0e/tests/physchem/test_peptide_terminal_references.py).
The last column shows what the proposed comparison should explain.

| Source | N terminus | C terminus | What a reader should learn |
| --- | --- | --- | --- |
| row-0 | Unreported | Unreported | The sequence alone leaves both terminal states unknown. |
| row-1 | Acetyl (ACE) | Primary amide (NHE) | The source specifies both ends. Residue stereochemistry remains unspecified. |
| row-2 | Acetyl (ACE) | N-methylamide (NME) | The C terminus differs from row-1 even though the sequence and N terminus agree. |
| row-3 | Acetyl (ACE) | Primary amide (NHE) | The declarations agree with row-1. Keep both records and their own observations. The batch relationship is unknown. |
| row-4 | Acetyl (ACE) | Explicitly unresolved | Only the reported N terminus can be compared with row-1. |

The first useful operation would answer **which reported features agree,
differ or remain unresolved between two records?** Show the source of each
claim. Matching declarations alone cannot establish full molecular identity.
A missing field cannot establish a free end. A conflict within a record
should retain both statements for review.

## What a modification describes

Keep the original notation alongside a statement about a particular
specimen. The statement identifies the reported feature, where it applies
and the source for that interpretation. Keep the ability to map it to a
molecular reference separate from how much the source tells us.

| Feature | Where it applies | Information to preserve |
| --- | --- | --- |
| End group | N or C end of a particular chain | The reported terminal state. A cap can have its own molecular group without adding a residue to the sequence. |
| Residue or stereochemistry | A source residue position, several possible positions or a site still unknown | Original symbol and any explicit configuration. Preserve a noncanonical symbol even if a sequence reader cannot interpret it. |
| Covalent link | Two attachment sites, each with its own chain and position when known | Reported link type and available endpoints. Keep a stated cycle with unknown closure sites unresolved. |
| Label or conjugate | A named component and its attachment to the peptide | Label, linker and attachment evidence separately. Knowing the label alone leaves the linker and site open. |

For example, row-2 explicitly reports NME. A reader unable to map that
group should still show NME. Row-4 leaves the C terminus unresolved even
when a reader can represent every supported end group.

## What runs today

This example uses the [existing sequence input](w1_core.md#ordered-inputs)
and a result with zero provider rows. The keys and values in `notes` are
caller text. They have no reserved meaning in PeptideMT.

```python
import peptidemt as pt

notes = [
    {},
    {"N": "ACE", "C": "NHE"},
    {"N": "ACE", "C": "NME"},
    {"N": "ACE", "C": "NHE"},
    {"N": "ACE", "C": "unresolved"},
]
records = pt.prepare_sequences(
    [
        pt.SequenceRecord("A", chemistry=note, source=f"row-{i}")
        for i, note in enumerate(notes)
    ]
)
origin = pt.Provenance("example", "no-provider", "controlled-fixture")
snapshot = pt.ResultSet("terminal-notes", records, (), origin)
saved = pt.ResultSet.from_json(snapshot.to_json()).inputs
assert saved == records
assert [row.proposal.chemistry for row in saved] == notes
assert saved[1].token != saved[3].token
assert saved[0].provider_sequence == "A"
assert all(row.provider_sequence is None for row in saved[1:])
assert all(row.issues == ("unassessed_explicit_chemistry",) for row in saved[1:])
```

**Local check on 2026-12-28.** The example passed in the editable
`MolI_dev@3.14` checkout on Python 3.14.10. The [input](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/src/peptidemt/inputs.py)
and [result](https://git.uibcdf.org/MolI/peptidemt/src/commit/f2a0d160b8c7d7b42e03df7ce2535a23f46eab28/src/peptidemt/results.py)
modules matched the linked revision. All five occurrences survived JSON
replay. The sequence route returned the same issue for every annotated
input, including the unresolved one. This demonstrates preservation only.
No molecular template, model or experimental data was used.

## How the components would work together

1. **PeptideMT preserves the source.** Keep the original notation and
   locator alongside any interpretation. Distinguish an explicit free
   terminus, a named modification, an unresolved declaration and an
   unreported field. Record whether a value came from a source or a
   separate hypothesis. Never fill in missing chemistry on the original.
2. **MolSysMT owns molecular representation.** When a supported molecular
   reference exists, associate its declared state and group or atom maps
   with the relevant record. Preserve gaps and reasons. A group number in
   a template can differ from a residue position in a publication.
3. **PeptideMT explains the differences.** Keep the specimen associated
   with its own observations. A sequence view can omit a known cap.
   Display that omission separately from uncertainty in the source.
   Preserve the existing [evidence lookup](../docs/content/user/peptide_evidence.md#search-an-exact-sequence)
   and sequence admission rules.
4. **ModelMT enters when a model result is involved.** Its
   [proposed role](https://git.uibcdf.org/MolI/modelmt/src/commit/9736e16e00ac5bf6f90634aef6b48584b0ee5a4a/devguide/boundaries.md)
   is to describe the effective input and native output. Comparing two
   source records should work without installing a model.

## MolSysMT support by revision

The [PeptideMT CI configuration](../.github/workflows/ci.yml) pins
[MolSysMT at 71fbe4f](https://git.uibcdf.org/MolI/molsysmt/src/commit/71fbe4f46d3c70e4e973c8025f01752a8c9b1084/molsysmt/physchem/get_peptide_chemical_template.py).
Its peptide template accepts free terminal states. The newer
[source at 950998d](https://git.uibcdf.org/MolI/molsysmt/src/commit/950998d1e4703c7ba29ae48ba357726a6b30ad0e/molsysmt/physchem/get_peptide_chemical_template.py)
includes the [cap extension](https://git.uibcdf.org/MolI/molsysmt/commit/a2ed8803ef96691e185228e938305158efbb9255)
for ACE, NHE and NME on linear templates. With ACE, the first residue
has zero-based template group index 1. Use the reported correspondence.
Neither the sequence letter nor the template establishes L stereochemistry.
[MolSysMT #655](https://git.uibcdf.org/MolI/molsysmt/issues/655) tracks
the remaining stereochemistry work.

This is a source comparison. Receiving the newer operation in PeptideMT
would require a separate compatibility check. Preserve unsupported
declarations when a reference is unavailable. Never replace an unsupported
cap with a free end.

## Proposed order and acceptance checks

1. **Review terminal declarations side by side.** Start with explicitly
   supplied facts. Reproduce all five interpretations above. Shuffle the
   inputs and recover each interpretation by its source. Add a documented
   free end and a conflicting declaration. Keep the original text intact
   in both cases. Require an explicit interpretation of the example keys
   so existing `chemistry` mappings keep their original meaning.
2. **Check one mapped molecular reference.** Compare the declared terminal
   groups with a supplied MolSysMT reference. Detect an exchanged NHE/NME
   reference and a residue mapped to the ACE group. Report any unresolved
   stereochemistry independently of successful terminal correspondence.
3. **Extend to site and link descriptions.** Allow a residue modification
   to have an unresolved location. For a crosslink preserve both endpoints
   when known. Address stereochemistry, noncanonical residues, cyclization,
   labels and linkers with separate examples before claiming support.
   Keep an unsupported source symbol verbatim.

The [Chu table review](scientific_resources/datasets/chu-u2os.md#assay-and-availability)
provides three checks for this extension. J11 and J23 share a core but
differ in linker. A38 and A50 share a listed core and linker yet retain
separate readings. J37 has noncanonical building blocks. Each case tests
a different loss of information without requiring a new assay or calculation.

**Decision for discussion.** Should the first operation compare declared
terminal chemistry even when a molecular reference is unavailable?
The recommendation is yes. This makes partially described publications
usable while keeping field agreement, molecular correspondence and
experimental attribution separate. A notation parser, a canonical
molecule identifier and a storage schema remain open choices.
