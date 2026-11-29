# BindingMT P2 synthetic input and expected correspondence

**2026-11-24.** BindingMT proposes starting with the two-chain Ala–Ala
control. The saved MolSysMT preparation and composed atom map are verified.
The PeptideMT consumer export and its saved readback are still needed for P2
receiving. The supplied and absent BindingSite cases follow their existing
review schedules. [PeptideMT #15](https://git.uibcdf.org/MolI/peptidemt/issues/15)
· [BindingMT #44](https://git.uibcdf.org/MolI/bindingmt/issues/44)
· [Previous case dispositions](d52_bindingmt_consumer_case_disposition_2026_11_24.md).

The investigator authorized posting the synthetic summary to PeptideMT #15.
Forgejo readback confirmed the exact comment body and the open issue state.
The H5MSM and original map remain in local custody.
[Verified Forgejo comment](https://git.uibcdf.org/MolI/peptidemt/issues/15#issuecomment-11258).

The [public export record](d52_bindingmt_p2_export_proposal_2026_11_24.md#local-export-verification)
records the agreed call and local saved pairs for the joint review.

## Existing public owner call and saved result

The received fixture built `AA` through MolSysMT, removed H and `OXT`,
merged two copies with `keep_ids=False`, and cleared the molecular-mechanics
carrier. It then made the following public MolSysMT calls with the synthetic
20-heavy-atom source. These are the preparation, map composition and
persistence calls recorded by the original receiving run.

```python
result = msm.build.add_missing_terminal_cappings(
    source,
    N_terminal="ACE",
    C_terminal="NME",
    pH=8.0,
    keep_ids=True,
    engine="MolSysMT",
    return_report=True,
)
atom_map = msm.basic.compose_atom_maps([result["report"]])
msm.convert(result["molecular_system"], to_form=str(saved_path.resolve()))
```

| Saved material in local custody | SHA-256 |
| --- | --- |
| Capped H5MSM, `artificial-capped.h5msm` | `5d56c3c6130cf6ae68beb632ff98013dcff7a3425b468f057f9ccdef3f201720` |
| Composed atom map, `composed-map.json` | `825c8ffca6a6cc79b609e10088f46cb6bd29891dd511029ea8bec795c91c761d` |

The original run verified coordinates and preparation-history replay.
The new read-only MolSysMT query verified local group indices, chain and group
IDs, atom membership and elements in the same H5MSM. It used the owner
source at `be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44` and
`get_missing_bonds=False`. The original producer and both file hashes retain
their identities. The synthetic geometry still carries incomplete chemical
state. [Original owner receiving](mdm2_1ycr_recipe_receiving_2026_11_10.md#new-molsysmt-delivery-and-isolated-receiving).

## Expected sequence, source and local group axes

Each synthetic source chain contributes `AA`. Sequence positions are
one-based within each chain. Source and local group and atom indices are
zero-based. The original group indices come from the original four-group
fixture and its atom correspondence. The ID column reports the group ID
preserved in the saved core groups by `keep_ids=True`.

| Role | Chain | Sequence position | Source group index / preserved ID | Saved local group | Saved local atoms |
| --- | --- | ---: | --- | ---: | --- |
| N-terminal ACE | A | — | — | 0 | 0–5 |
| Core ALA | A | 1 | 0 / `0` | 1 | 6–10 |
| Core ALA | A | 2 | 1 / `1` | 2 | 11–15 |
| C-terminal NME | A | — | — | 3 | 16–21 |
| N-terminal ACE | B | — | — | 4 | 22–27 |
| Core ALA | B | 1 | 2 / `2` | 5 | 28–32 |
| Core ALA | B | 2 | 3 / `3` | 6 | 33–37 |
| C-terminal NME | B | — | — | 7 | 38–43 |

The 20 original atoms retain inverse correspondence. Every atom in the
four terminal groups is generated and has inverse-map sentinel `-1`. The
24 generated atoms comprise 10 heavy atoms and 14 H. The saved A-chain
ACE and first ALA both have group ID `0`. Preserve the local group index and
its molecular context alongside the source residue identity. Keep terminal
groups within their molecular participants and outside the residue sequence.

## Independent controls for the consumer export

The original expectation below for a change in local group indices applies
to a separately renumbered group axis. BindingMT clarified that MolSysMT
`permute_atoms` changes only the atom axis. For that delivered control, the
local groups remain `(1, 2)` for A and `(5, 6)` for B with atom order
`22…43, 0…21`. The two controls have separate carrier and map identities.

- **Group-renumbered reorder and replay.** Put whole chain B before A, with its internal
  atom and group order preserved. The expected new-to-old group order is
  `[4, 5, 6, 7, 0, 1, 2, 3]`, and the atom order is `22…43, 0…21`.
  By sequence position the expected local groups for A are `(5, 6)` and
  for B `(1, 2)` after the swap. Keep original group and sequence identities
  unchanged. Compare the actual public export and saved readback against
  these targets using the owner-supported correspondence. The expected
  permutation is recorded independently of export output.
- **Generated core H.** The saved cap control contains zero generated core
  hydrogens. Use a separate owner-backed control with a known missing and
  generated H on an identified ALA core group and an explicit hydrogen
  placement report. Expect a generated atom with no source atom identity,
  attached to a core group whose sequence position and source residue still
  resolve. Test the cap H in the saved input alongside this control. Keep
  atom lineage and chemical group role as independent fields.
- **Public seam.** PeptideMT supplies sequence interpretation, the admitted
  molecular input and the correspondence it consumes from MolSysMT. Agree
  the public export and persistence contract with BindingMT before naming
  an implementation. Include the source, sequence and local group axes and
  explicit provenance for generated atoms. BindingMT exercises its own
  receiving and readback on the resulting data.

The initial expectation and topology readback are in
`local_data/d52-p2-handoff-2026-11-24/`. The atom-only permutation has its
own verified pair. The group-renumbered and owner-backed core-H controls
remain separate.
