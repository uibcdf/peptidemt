# Public input export proposal for BindingMT P2

**Independent receiving verified and source handed off, 2026-11-24.** BindingMT agreed
to receive the JSON and the H5MSM, open the record with `InterfaceInput.read`
and call `validate_carrier` before its own correspondence checks. PeptideMT
verified both calls for the original fixture, an atom-only permutation and
a separate owner-backed core-H control. BindingMT independently verified all
three pairs. The exact commit and manifest reference are now in Forgejo for
joint disposition. The shared contacts and burial receiving decision covers
its own profiles.
[PeptideMT handoff](https://git.uibcdf.org/MolI/peptidemt/issues/15#issuecomment-11258) ·
[BindingMT #44](https://git.uibcdf.org/MolI/bindingmt/issues/44) ·
[MolSysSuite PR #131](https://git.uibcdf.org/MolI/MolSysSuite/pulls/131).

The investigator authorized posting the proposal in PeptideMT #15. The exact
comment readback was verified. The investigator subsequently relayed
BindingMT's agreement and its clarification of the atom permutation.
[Posted proposal](https://git.uibcdf.org/MolI/peptidemt/issues/15#issuecomment-11284).

## Public calls

PeptideMT prepares a detached input record from the exact MolSysMT-owned H5MSM,
the peptide sequence declaration and owner correspondence. The caller supplies
the sequences and their original residue addresses explicitly. The exporter
checks their presentation on the local group axis through MolSysMT.

```python
from peptidemt.interface import InterfaceInput, export_interface_input

exported = export_interface_input(
    h5msm_path,
    chains=declared_chains,
    correspondence=owner_correspondence,
    structure_index=0,
)
exported.save(json_path)

restored = InterfaceInput.read(json_path)
restored.validate_carrier(h5msm_path)
```

`declared_chains` is an ordered list of participants with `participant`,
`source_chain`, `carrier_chain`, `sequence` and `source_residues`. The last
field lists original group indices in sequence order. `owner_correspondence`
provides `target_sha256`, `source_axis`, `atom_map`, `terminal_groups` and
`evidence`. The source axis contains its identity, original groups and the
group index for each original atom. The terminal roles record the owner
assignments. The evidence list binds the map and its provenance by digest.
Here the original heavy-atom axis is the recorded synthetic declaration.
Each carrier has its own file hash and map evidence.

The exporter uses MolSysMT for the topology query and `compose_atom_maps`
for the declared molecular correspondence. PeptideMT validates the sequence
interpretation. The first profile admits one explicit structure and the
finite declared participants in P2. Keep the origin and target axes explicit
even when atom counts, group labels or sequences agree.
[MolSysMT public map contract](https://git.uibcdf.org/MolI/molsysmt/src/commit/be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44/molsysmt/basic/compose_atom_maps.py).

## Saved record and reader

Use a versioned JSON record alongside the existing H5MSM, initially
`peptidemt.interface_input@1`. The H5MSM is the native molecular carrier.
The JSON records the target file SHA-256, structure index and exact
source-axis provenance. Keep the owner correspondence and references to
the original map and preparation evidence. Hash the JSON content using
the agreed canonical encoding with the digest field excluded. Preserve
explicit axes in arrays so JSON object key order carries no scientific
meaning. `save` creates a new JSON file and preserves existing files.

| Axis | Required P2 fields |
| --- | --- |
| Participant and sequence | Stable participant and source chain identity, sequence and explicit ordered core positions with original residue references. Sequence positions are one-based within a chain. |
| Local group | Zero-based local group index, participant, owner-supported role, and source residue and sequence position where applicable. A source residue reference identifies its original chain and group on the declared source axis. A terminal group remains in the participant with both residue and sequence references null. |
| Local atom | Zero-based local atom index, local group, element, original atom index where retained, and generation state and supporting owner stage when generated. A generated atom has a null original atom address. Preserve the owner map's own inverse sentinel in its representation. |

`InterfaceInput.read` validates the version, digest, ordered axes and internal
correspondence and returns a detached record. Duplicate keys and unsupported
versions are errors. `validate_carrier` explicitly checks the paired H5MSM
digest and molecular axes through MolSysMT before molecular use. Reject
mismatched artifacts and conflicting correspondences.
For a retained core atom, check its original group against the declared
sequence-to-residue relationship. A null atom address alone does not establish
the generating operation or the chemical role of its group. Require the owner
evidence for that assignment in this P2 profile.

Use PeptideMT's reader at the joint receiving seam. BindingMT can evaluate
the correspondence on that input through its integration checks. Its own
`BindingInterface.save/read` persists BindingMT records after creation.
The current native contact and burial profile refuses original-source
correspondence if a selected atom lacks an original identity. The P2 input
record preserves that fact and qualifies mapping transport. A numerical use
of the derivative has its own context and admission.
[BindingMT persistence](https://git.uibcdf.org/MolI/bindingmt/src/commit/34d4501e9ab0f69a2c9abfe785d677be968008b2/bindingmt/_private/interface_records.py) ·
[BindingMT source correspondence check](https://git.uibcdf.org/MolI/bindingmt/src/commit/34d4501e9ab0f69a2c9abfe785d677be968008b2/bindingmt/_private/interface_context.py).

## Joint receiving checks

| Case | Independent expectation |
| --- | --- |
| Saved two-chain `AA` fixture | A positions 1 and 2 map to local groups `(1, 2)` and B positions 1 and 2 to `(5, 6)`. The 20 original atoms retain their source indices. All 24 generated atoms belong to terminal groups, including 14 H. |
| Atom-only swap B before A | Apply MolSysMT `permute_atoms` and its map to the atom order `22…43, 0…21`. Local group indices remain `(1, 2)` for A and `(5, 6)` for B. Preserve source chain, residue and sequence identities. The reordered carrier has its own identity. An export paired with the other carrier fails validation. |
| Renumber groups | This is a distinct control with a separately mapped carrier. The earlier expectation `(5, 6)` for A and `(1, 2)` for B applies to the proposed group order `[4, 5, 6, 7, 0, 1, 2, 3]`. |
| Generated core H | Use a separate owner-backed control with a verified new H on an identified alanine. Its atom origin is null and its group retains the original residue and sequence position. ACE/NME atoms and groups retain their terminal roles. |
| Save and read | Compare the actual export and its saved readback against the same independently declared axes. Preserve results after a relocation of the JSON and carrier, using the explicit paired file. Reject an inconsistent group, a tampered record or a mismatched owner map. |

## Local export verification

The [exporter and reader](../src/peptidemt/interface.py) produced and reread
the two synthetic pairs with the `MolI_dev@3.14` interpreter and MolSysMT at
`be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44`. The 20 retained atoms and 24
generated atoms match the original owner map. All 14 generated hydrogens
in these two carriers belong to ACE or NME. Both pairs validate with their
exact H5MSM, and each rejects the other carrier by SHA-256. An isolated
process reads both JSON files without importing MolSysMT or BindingMT.

The first permuted export was refused because the MolSysMT group-level
`chain_index` and `chain_id` results followed first atom appearance while
the reported group indices kept their original axis. This occurred for
both the native object and saved carrier. The same owner's per-atom group
and chain indices remained aligned. The exporter now checks each group's
chain from those explicit atom memberships and validates the sequence
against the owner backbone report. The diagnosed retry uses the same
permuted bytes and reproduces the original export. These observations
locate the group-level query discrepancy in the owner operation.
[MolSysMT atom permutation contract](https://git.uibcdf.org/MolI/molsysmt/src/commit/be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44/molsysmt/basic/permute_atoms.py).

The files, declarations, exact implementation hash, failed attempt and
successful retry receipt remain in `local_data/d52-p2-export-2026-11-24/`.
The selected suite passes 14 tests, including the
[invented core-H check](../tests/test_interface_input.py).

## Delivery commit and separate core-H control

Local branch `p2-interface-input-export` contains commit
`dbc4ff17816dab6298ea3680e80eda230a346467`. Its two added paths are the
exporter and its focused tests, with the exact bytes recorded for the
original paired exports. The three focused tests pass from the clean
commit worktree. The active `main` index, revision and worktree status
were preserved during the commit.

The core-H control uses that commit with the received Ala–Ala H5MSM.
MolSysMT's `add_terminal_atoms` attaches one explicitly declared H to the
CA of the first alanine in chain A, using a supplied synthetic coordinate.
The owner `terminal_attachment@1` report identifies parent local index `7`
and output local index `44`. Composition with the original capping map
retains the atom as generated, with `source_atom_index=null`. Its local
group `1` still points to source chain A, original group `0`, sequence
position `1`. The 14 previously generated cap H keep their roles. Both the
paired validation and engine-free JSON replay passed. The earlier H5MSM
was refused when explicitly paired with the core-H JSON.

The first attachment attempt with unspecified isotope raised a `TypeError`
when MolSysMT cast a missing isotope into the carrier's `float64` column.
The retry explicitly declared protium for the synthetic added atom and
kept the original carrier and all other case inputs. The failure and
dtype diagnosis remain in custody. This control evaluates lineage and
group membership under supplied coordinates.
[MolSysMT explicit attachment](https://git.uibcdf.org/MolI/molsysmt/src/commit/be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44/molsysmt/build/add_terminal_atoms.py).

The local `DELIVERY_MANIFEST.json` in
`local_data/d52-p2-delivery-2026-11-24/` binds the three JSON/H5MSM pairs,
their hashes, the commit and the expected correspondences. BindingMT can
receive the original pair first and exercise the other pairs independently.

## Independent receiving and Forgejo handoff

BindingMT passed 11 checks on producer `dbc4ff1`. The three JSON/H5MSM pairs
survived relocation and readback. All six crossed pairs were refused. Its
receipt confirms the atom-only permutation and core-H/source-residue
distinction. PeptideMT matched the six file hashes and the manifest SHA-256
`1efe358ceae495b29f1404d46f3f1784aaef71eff68a469027e3709dc67c2f3b`.
[BindingMT verification](https://git.uibcdf.org/MolI/bindingmt/src/commit/731addcc06217bddd1604629962af1644cc478e5/devguide/binding_interface_peptide_receiving.md#p2-independent-receiving--2026-11-24).

The investigator authorized one internal delivery while the inherited CI
still requires GitHub. The published branch tip `1e9e98207979d1a827fcc01164d67c006ee95738`
is an empty administrative `[skip ci]` child of the exact tested commit.
Both remote code files match their recorded hashes. Applicable hosted CI
remains pending for integration or release. The approved internal CI route
will need to record validation at the exact integration point. The
transitional procedure is proposed in [MolI #69](https://git.uibcdf.org/MolI/MolI/issues/69).

The [published delivery reference](https://git.uibcdf.org/MolI/peptidemt/issues/15#issuecomment-11400)
links the [exact exporter](https://git.uibcdf.org/MolI/peptidemt/src/commit/dbc4ff17816dab6298ea3680e80eda230a346467)
and identifies the retained manifest by hash. The three fixture pairs and
the receipts remain in local custody. BindingMT and PeptideMT accepted the
three verified synthetic pairs for the exercised correspondence transport.
[Joint acceptance](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11418) ·
[Next-case assessment](d52_bindingmt_consumer_case_disposition_2026_11_24.md#follow-up-after-joint-p2-acceptance).
