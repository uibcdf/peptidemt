# PeptideMT dispositions for BindingSite and BindingInterface receiving

**2026-11-25 BindingMT 0.2.0 closeout.** BindingMT recorded both joint
acceptances and marked PeptideMT's contribution complete for the agreed
source milestone. The accepted cases are the finite K/N pre-provider
exchange and the migrated synthetic second P1 exchange on the delivered
revisions.
[K/N](https://git.uibcdf.org/MolI/bindingmt/issues/43#issuecomment-11738) ·
[Second P1](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11740) ·
[BindingMT milestone record](https://git.uibcdf.org/MolI/bindingmt/src/commit/7f870bfdaa0b2f8b1c7098b073c52774fb7d2bb9/devguide/releases/0.2.0_candidate.md#initial-profiles-accepted-for-the-source-milestone).

**2026-11-24.** [PeptideMT #15](https://git.uibcdf.org/MolI/peptidemt/issues/15)
requests exact cases and independent expectations or a dated disposition.
The sections below retain the initial dispositions and subsequent deliveries.
See the [joint P3 acceptance](#joint-p3-acceptance) and
[November 25 receiving update](#receptor-receiving-and-independent-first-p1-checks).
The [second P1 proposal](#second-interface-p1-atom-lineage-and-confidence-proposal)
specifies the synthetic case for review. The
[versioned exchange review](#second-p1-exchange-contract-and-rejection-controls)
specifies the proposed receiving obligations and independent controls.
[Verified disposition on #15](https://git.uibcdf.org/MolI/peptidemt/issues/15#issuecomment-11175)
· [BindingMT Site](https://git.uibcdf.org/MolI/bindingmt/issues/43)
· [BindingMT Interface](https://git.uibcdf.org/MolI/bindingmt/issues/44).

## Source and ownership review

PeptideMT `b48ee87ac7c453f9f088b3bc246be7c120515fcc` has public sequence,
assessment and result APIs. Its MDM2 T0 workflow and preparation receipts
cover their original developer and owner operations. They do not expose a
public PeptideMT Site request or Interface contribution export.

BindingMT `25933682ac07da91163e02df12d20f430e20eaeb` exposes
`BindingSite.from_residues`, `BindingSite.resolve_region`,
`calculate_interface_contacts` and `calculate_interface_burial` in source.
The admitted owner operations and the actual PeptideMT consumer call have
separate receiving obligations. MolSysMT retains molecular preparation and
map ownership. Its native endpoint work is source-delivered. The current
capping scope and archived refusal correction preserve the broader capped
primary-amide and complete chemical-reference question.
[BindingMT closeout](https://git.uibcdf.org/MolI/bindingmt/src/commit/25933682ac07da91163e02df12d20f430e20eaeb/devguide/checkpoints/2026-11-24_site_interface_closeout.md)
· [MolSysMT endpoint issue](https://git.uibcdf.org/MolI/molsysmt/issues/560)
· [MolSysMT owner status](https://git.uibcdf.org/MolI/molsysmt/src/commit/be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44/devguide/release_1_0_status.md).

## Case dispositions

This table records the November 24 starting point. The later receiving
sections document the completed cases and joint decisions.

| Case | Disposition and available evidence | Requirement for receiving |
| --- | --- | --- |
| Site supplied, D52 K | **Deferred.** The accepted C15 declaration has 15 verified author-chain A residue addresses against the original 1YCR revision 1.5, model 1. This verifies the declaration on the source axes. | PeptideMT needs independently admitted primary inputs and the actual public export. Expect C15 with original and resolved receptor membership auditable through owner maps. Keep the reference peptide geometry outside the effective inputs. Region membership leaves provider conditioning and restraints to their reviewed profiles. |
| Site absent, D52 N | **Deferred.** N has a distinct accepted information policy. Its independent construction and qualifying export remain pending. | PeptideMT must build the request independently while K and the evaluation reference remain available. Inspect actual fields, coordinates and arguments for absence of C15, site-derived crop or box, restraints, reference peptide placement, and reused K observations. Any required global search domain needs its own admitted origin. |
| Interface P1, original and derived | **Deferred.** The saved 1YCR intermediate retains 817 atoms, removes one OXT and generates 12 receptor-cap atoms. Its original peptide coordinates and incomplete chemistry restrict it to preparation evidence. | Receive an admissible original and derivative and a public consumer export. Keep prior observations and any confidence on their original context. Refuse requested parent identity for generated atoms. Mark affected observations unavailable until recalculated on the derivative. Keep any unaffected reference attached to its own context. |
| Interface P2, sequence and correspondence | **Deferred with an exact synthetic candidate.** The saved two Ala–Ala chains with ACE/NME have a verified nonidentity atom map from 20 to 44 atoms, including 24 generated atoms with no original identity. | PeptideMT needs the source residue, sequence position and local group axes through an actual public export and saved readback. Use a separate owner-backed reordering control and distinguish a generated core H from a cap. The current fixture establishes atom-lineage behavior. The full P2 export remains pending. |
| Interface P3, full-system contribution views | **Unsupported through the current PeptideMT interface.** BindingMT has native burial contributions on an admitted calculation context. | Agree an admitted complete participant and occluder population, then expose the actual contributions and explicit core/cap view. Report accounting, denominator, coverage and partition policy while retaining the full calculation identity. Additional occluders outside the selected participant union require a separately admitted BindingMT profile. |

The original [P1 information agreement](d52_p1_information_contract_2026_11_11.md)
sets K before N for the scientific study. Case P describes effective exports
and supported correspondence. A later observation of an exported input
cannot determine a provider's internal use or enforcement.
[C15 acceptance and ancestry](mdm2_k_site_proposal_2026_11_12.md)
· [1YCR intermediate and use restrictions](mdm2_1ycr_state_stereo_preparation_2026_11_11.md)
· [Artificial terminal-map receiving](mdm2_1ycr_recipe_receiving_2026_11_10.md).

## Verified retained artifacts

The following hashes match the original receipts. H5MSM files were checked
as bytes and only saved JSON was inspected for map consistency.

| Artifact | SHA-256 |
| --- | --- |
| Original 1YCR revision 1.5 coordinate source | `03f62994ea1ff55d98c0d9d835b706319e523367fce56d9deb51b850c83e47a8` |
| Restricted 1YCR intermediate H5MSM | `2a99655a1fe738b6273913dea3a9def69b9c5bdd0532c9fa688b302b53828025` |
| Original-to-intermediate atom map | `a827c1fdf543f8d85578335621817d59b8f9dad37b873f90d8a2df38baa6568b` |
| Synthetic Ala–Ala capped H5MSM | `5d56c3c6130cf6ae68beb632ff98013dcff7a3425b468f057f9ccdef3f201720` |
| Synthetic composed atom map | `825c8ffca6a6cc79b609e10088f46cb6bd29891dd511029ea8bec795c91c761d` |

Both maps preserve inverse correspondence for retained atoms and the absent
source for generated atoms. The source C15 addresses agree with the adopted
residue identities. Earlier coordinate retention and H5MSM replay results
retain their original authority. The detailed records remain in local custody.

## First candidate for review

The [P2 synthetic handoff](d52_bindingmt_p2_handoff_2026_11_24.md) gives the
executed MolSysMT calls, verified local group axis and independent reorder
expectations requested for the first consumer check.

Start the consumer export review with the synthetic P2 control. The small
existing case permits review of original, sequence and extracted group axes
while the complete 1YCR analogue is pending. Agree the actual PeptideMT
export and independently record the original residue identities, the
expected permutation and the generated terminal groups before calling it.
Require saved readback to preserve the correspondence and keep cap groups
outside the residue sequence. Defer full P2 receiving until the independent
core-H and reordering cases can be exercised through that export.

For each later case bring the immutable inputs, exact maps, actual call,
effective output and independently derived expectations to the appropriate
BindingMT ledger. These dispositions preserve their separate reopen
conditions and the scope of the existing D52 scientific choices.

## Follow-up after joint P2 acceptance

BindingMT accepted the three synthetic P2 pairs on the published exporter
commit `dbc4ff1`. The accepted scope is sequence and atom/group
correspondence through the saved input pair. The owner asked which case
PeptideMT can prepare next. The recommendation below is for discussion.
[Joint P2 decision](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11418).

**Proposed priority P3.** BindingMT's saved-result preflight already verifies
how a group subset can read native burial contributions with its coverage
and the full-side denominator. A next PeptideMT case can use one small
chemically complete capped peptide and one other fully specified participant.
Choose a system whose calculation requires only their two-participant union.
Record exact chemical state, conformer, atoms, group map, source and
calculation settings. The accepted P2 carriers establish lineage and the
main carrier's peptide core is missing hydrogen atoms. P3 requires a new
chemistry-complete input and its own calculation admission. Use the prepared
system's identity for numerical output and preserve source correspondence
through the owner maps. [P2 source preparation](d52_bindingmt_p2_handoff_2026_11_24.md#existing-public-owner-call-and-saved-result) ·
[BindingMT P3 preflight](https://git.uibcdf.org/MolI/bindingmt/src/commit/678a0e976a65eebd966eb77fa3bedd89502a7f2a/devguide/binding_interface_peptide_receiving.md#p3-reporting-preflight-from-a-saved-calculation).

Agree the public PeptideMT call for receiving the full saved
`calculate_interface_burial` result. Declare disjoint peptide-core and
terminal-group selections, retaining core hydrogens within their groups.
Compare the recorded sums against independent sums of the stored atomic
losses, with units, selected and total atom counts and the full peptide-side
loss as denominator. Check that the two subsets cover their declared
partition and still name the full calculation after saved readback. The
reporting view reuses the saved contributions. External occluders require
a distinct BindingMT calculation scope if a later case needs them.

**P1.** The next input is a small admitted original and complete derivative
with the actual MolSysMT atom map and declared coordinate changes. The public
export must bind original confidence and observations to their original
producer and context, keep generated atoms without source identity and mark
affected observations unavailable until reevaluation. The retained 1YCR
intermediate is a source of preparation evidence. An owner-backed synthetic
pair can address this receiving question upstream of 1YCR.

**BindingSite.** The accepted C15 declaration is available for K. The two
consumer requests still need admitted receptor input and actual public
exports. Construct N independently from the permitted receptor information
and keep reference peptide placement, K site membership and derived crops
or restraints outside its effective input. [BindingMT #43](https://git.uibcdf.org/MolI/bindingmt/issues/43).

## P3 pilot input and numerical receiving proposal

The proposed system contains two separately identified copies of neutral
`ACE–L-Ala–NME` in one Cartesian frame. The reporting peptide has one
sequence position. Its ACE and NME groups remain covalently attached to
that participant. The second molecule supplies the opposing surface.
Choose one rigid placement with nontrivial burial and an admitted contact
geometry. Keep both complete molecules in the calculation. This is a
constructed reporting fixture with no experimental complex or affinity
claim.

| Input | Verified evidence and role |
| --- | --- |
| MolSysMT `alanine_dipeptide.h5msm` at `be9aadc06` | The bundled 0.4 seed opens through public MolSysMT conversion without bond reconstruction. Frame 0 has ACE, ALA and NME groups of 6, 10 and 6 atoms, with 12 indexed H and 21 stored connections. The readiness audit resolves the frame state and finds formal charges, bond orders and atom stereo missing. Use its grouping and coordinates as a seed. |
| PubChem `5484387`, 3D SDF | The retained single 3,523-byte record opens through the MolSysMT SDF adapter with explicit RDKit stereo interpretation. It supplies 12 indexed H, 19 single bonds, two double bonds, zero formal charge at each atom and one `S` label. Its original SD properties are retained in the SDF. Native projection left aromatic flags and virtual-H counts unknown. Use the source graph as a reference. |

[MolSysMT seed](https://git.uibcdf.org/MolI/molsysmt/src/commit/be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44/molsysmt/data/h5msm/alanine_dipeptide.h5msm) ·
[PubChem compound](https://pubchem.ncbi.nlm.nih.gov/compound/5484387).

The MolSysMT peptide builder provides coordinates and atom/bond inventory.
Its peptide-template factory currently covers free termini. For this capped
case use the owner-supported explicit-template route with a complete template
and a reviewed map of all 22 atoms. The reference SDF needs the remaining
fields admitted for that route, including aromaticity and virtual-H policy.
Assess with `physchem.assess_chemical_template` before applying chemistry.
Verify that the mapped graph, explicit H, carbonyl orders and L-Ala
configuration agree with the reference and the selected coordinate seed.
Freeze the geometry, complete state and H5MSM digest of the two-molecule
system before the calculation. MolSysMT owns those molecular operations.
[Template factory scope](https://git.uibcdf.org/MolI/molsysmt/src/commit/be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44/molsysmt/physchem/get_peptide_chemical_template.py) ·
[Explicit template admission](https://git.uibcdf.org/MolI/molsysmt/src/commit/be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44/molsysmt/physchem/assess_chemical_template.py).

For review, use the probe and sample count of the existing BindingMT owner
test. `side_a` and `side_b` mean the admitted 22-atom arrays from the
prepared carrier. The carrier and its structure index define the numerical
source. Original preparation lineage can accompany it as evidence.

```python
result = bindingmt.calculate_interface_burial(
    prepared_system,
    participants={"peptide": side_a, "partner": side_b},
    structure_index=0,
    source_id=f"sha256:{prepared_h5msm_sha256}",
    probe_radius="0.14 nm",
    n_sphere_points=960,
    hydrogen_policy="as_supplied",
    max_surface_evaluations=3_000_000,
)
result.save(full_result_path)
received = bindingmt.BindingInterface.read(full_result_path, experimental=True)
```

This call proposes one parent calculation on one frame. BindingMT derives
isolated A, isolated B and the combined 44-atom surface with its native CPU
route. The source work bound is `960 × (22² + 22² + 44²) = 2,787,840`
surface evaluations. The internal work ceiling is distinct from a measured
runtime or memory reservation. [Owner operation and tests](https://git.uibcdf.org/MolI/bindingmt/src/commit/678a0e976a65eebd966eb77fa3bedd89502a7f2a/tests/test_interface_burial.py).

The proposed public PeptideMT boundary takes the full saved analysis,
the matching molecular and group-role declarations, and the reporting
participant. It exposes the following two views tied to the original
`analysis_id`, carrier and structure. Bind the saved BindingMT calculation's
participant and group axes to the exact admitted map before aggregating.

| Reporting view | Expected partition and reference |
| --- | --- |
| Core ALA | 10 of 22 peptide atoms, including five H. Independently sum the signed stored atomic losses on this group. |
| Terminal ACE and NME | 12 of 22 peptide atoms, including seven H. Independently sum the signed stored losses on both terminal groups. |
| Full peptide side | 22 of 22 atoms. Both subsets must be disjoint and cover this exact population. Their combined loss must reproduce the stored peptide-side loss within the recorded numerical bound. |

Report area in `nm²` using PyUnitWizard. The optional area fractions use
the full positive, usable peptide-side loss as denominator and preserve
the signed values. A zero or unusable denominator leaves the fraction
unavailable. Verify sums independently from the atom contributions and
compare them with the saved group contributions. Keep the full result and
its identity on replay. Include one mismatched carrier or analysis control
and verify that readback performs zero new SASA calls. Exact area values
will come from the admitted saved calculation.

The seed and reference inspections ran read-only under `MolI_dev@3.14`.
An initial audit hook blocked the HDF5 adapter's local processor metadata
query. Resolving that metadata before the hook allowed the isolated retry.
Both attempts, the reference SDF, their hashes and diagnostic summaries are
in `local_data/d52-bindingmt-p3-source-review-63v41p/`. The case is ready for
review of the complete chemical input, mapped public interface and bounded
calculation. The inspection produced no completed preparation or SASA
result. [BindingMT #44](https://git.uibcdf.org/MolI/bindingmt/issues/44).

## Prepared P3 pair and public call review

The investigator's continuation commissioned the synthetic preparation.
MolSysMT `be9aadc06` accepted the explicit 22-atom bijection from the
PubChem SDF to the grouped coordinate seed. The map follows the covalent
backbone and its attached H. Equivalent methyl H were paired by source
serial and the seed's H-name order. The template uses the owner aromaticity
result for its nonaromatic graph and declares zero virtual H because all 12
H are indexed. `assess_chemical_template` returned `compatible`. Swapping
the two carbonyl oxygens produced a connectivity conflict.

`apply_chemical_template` transferred the declared chemistry to a copy
with the seed coordinates unchanged. The owner CIP check from those
coordinates returned `S` on local atom 8. The second molecule is an
independent copy translated by `[0.0, 0.0, 0.58] nm`. The merged result
has one frame, 44 atoms, 24 explicit H, 38 single bonds and four double
bonds. Each molecule is neutral and the two sides have no covalent link.
The closest cross-side distance is about `0.2801 nm`. The minimum
clearance between element-vdW spheres is about `0.0601 nm`. Some
probe-expanded spheres overlap on the core and on the terminal groups.
These are geometry checks for fixture admission. Actual area loss will
come from the saved BindingMT calculation.

The H5MSM 1.0 pair replay preserved coordinates, atom and group axes,
bond orders, assignments and indexed H. Its SHA-256 is
`588f1b73c9a7b9cb042bf5a51066edafca3dd78d7c5ce1b2ddd1b2f99015b1f0`.

| Frame 0 selection | Inclusive local atom indices |
| --- | --- |
| `peptide` | 0–21 |
| `partner` | 22–43 |
| `core_atom_indices` | 6–15 |
| `terminal_atom_indices` | 0–5 and 16–21 |

The proposed `summarize_burial_contributions(interface, *, participant,
core_atom_indices, terminal_atom_indices)` call from BindingMT fits the
first case. Use the calculation's local indices and require the two
selections to partition the full named participant. Retain the exact
calculation identity, signed areas, coverage and same-side denominator.
An unusable calculation is refused. If a usable full-side denominator is
zero, preserve the areas and mark the fraction unavailable. Prepare the
public implementation and its numerical reference after agreement on the
saved case and call. [BindingMT design](https://git.uibcdf.org/MolI/bindingmt/src/commit/334b4fa398ebc46d9e9d3c6e990eff6593e56886/devguide/binding_interface_peptide_receiving.md#p3-first-shared-input-and-public-call-proposal) ·
[PeptideMT #15 response](https://git.uibcdf.org/MolI/peptidemt/issues/15#issuecomment-11449) ·
[MolSysMT request](https://git.uibcdf.org/MolI/molsysmt/issues/655#issuecomment-11439).

The investigator authorized posting the response in PeptideMT #15. Forgejo
readback matched the exact text, including the proposed call, selections
and carrier hash. The H5MSM and readback receipt remain in local custody.

The receipt and full map are in `local_data/d52-bindingmt-p3-preparation-NwGdAy/`.
The first axis dump tried to turn the SDF's absent group index into an
integer. The corrected dump preserved that absence explicitly. The first
complete preparation finished while the user turn was interrupted. The
subsequent invocation stopped at an existing report, preserving its bytes.
Both attempts and the successful H5MSM readback are retained. No SASA
operation was part of this receiving.

## P3 reference calculation and saved reporting

The investigator continued the published synthetic case after PeptideMT
confirmed BindingMT's proposed scope. One local
`calculate_interface_burial` call used the verified H5MSM, frame 0, the two
22-atom participants, the `0.14 nm` probe and 960 points per sphere. The
three native CPU SASA calls took the expected 22, 22 and 44 atoms. BindingMT
marked the burial usable. The saved result has record ID
`50249ce8-4a17-4e75-852f-8666e2ba118a`, analysis ID
`f497ad3d-5fb8-4f84-9497-b410699b9fe0` and SHA-256
`6e118cb9b881610c3c4cd169b86407bee66605252c9eb75e40b657da7afec434`.
The H5MSM hash remained stable. [BindingMT source](https://git.uibcdf.org/MolI/bindingmt/src/commit/e0a761d3818402350ad17cbf7a780bdd4e870dc1/bindingmt/burial.py) ·
[PeptideMT case reply](https://git.uibcdf.org/MolI/peptidemt/issues/15#issuecomment-11449).

`peptidemt.interface.summarize_burial_contributions` uses the validated
BindingMT interface and the two explicit local-atom selections. It returns
`core` and `terminal` views in the saved atom order. Each view preserves
the calculation, carrier, frame and participant identities, selected
indices and the selected and complete atom counts. Signed loss is returned
as a PyUnitWizard `QuantityRecord` in `nm²`. The denominator retains the
original BindingMT record. A zero denominator leaves the fraction
unavailable with the areas retained. Repeated, overlapping, incomplete or
out-of-side selections and unusable calculations are refused.

| View in saved peptide side | Atoms | Signed area loss (nm²) | Fraction of full side |
| --- | ---: | ---: | ---: |
| Core ALA | 10 | `0.17801370077653222` | `0.4380403576102336` |
| Terminal ACE and NME | 12 | `0.22837282887498464` | `0.5619596423897665` |
| Full peptide side | 22 | `0.40638652965151684` | `1.0` |

A fresh process decoded the original atomic losses with the explicit
owner field and unit and computed independent decimal sums. The views
agreed with those sums, the stored group contributions and the complete
peptide-side denominator within BindingMT's recorded relative bound. The
process read under a `pm/fs` unit policy with the BindingMT calculation,
MolSysMT conversion, extraction and SASA operations blocked. An index
from the opposing participant was refused. The selected P2 and P3 suite
passed **12 tests**, including signed sums, unit conversion, zero denominator
and partition/quantity refusals. These results qualify the finite local
source path and describe the geometry of this synthetic case.
The P3 API reference passed a focused strict Sphinx text build. The full
documentation build stopped while loading `myst_parser`, which is missing
from `MolI_dev@3.14`.

The full owner result, preparation/owner pins, execution bounds and replay
receipt are in `local_data/d52-bindingmt-p3-reference-IoZVm8/`. The one
parent calculation and three surface calls were consumed. The later
[independent receiving](#p3-independent-receiving-and-local-delivery-candidate)
and [joint disposition](#joint-p3-acceptance) record BindingMT's
verification and the accepted shared reference.

## P3 independent receiving and local delivery candidate

BindingMT verified the exact PeptideMT implementation in **15 tests**.
Its source snapshot matches the local bytes of `interface.py` and the
focused P3 test. It read its own saved reference and PeptideMT's separate
saved calculation with molecular recalculation blocked. The two records
yield the same signed areas, coverage and denominator. Both reference
digests, both producer record identities and the common H5MSM and geometry
digests were checked. Each record retains its own calculation identity and
source identifier. [Independent receiving](https://git.uibcdf.org/MolI/bindingmt/src/commit/c06e7091080b544fd570cbe4ec20901ceb214bbe/devguide/binding_interface_peptide_receiving.md#p3-public-call-checked-on-both-saved-calculations).

Propose BindingMT's record `c7ef0865-a4e1-41c9-af78-a45019e87266`, SHA-256
`7db41d135a09cc1cecc8b3d66da1d303707de0d089634dd6b5a6d5aee1f60391`, as the
shared P3 reference. PeptideMT's independently saved calculation remains
available by its own identity. [BindingMT candidate reference](https://git.uibcdf.org/MolI/bindingmt/src/commit/06c713df46e1f2f6f9f09e3b7b01e0f805e5ad74/devguide/binding_interface_peptide_receiving.md#p3-agreed-call-and-candidate-reference).

An isolated local clone contains delivery commit
`fddf83264d7de44fbc7de476232d3b1ad9215a22` on `p3-burial-contributions`,
based on the published P2 handoff tip `1e9e982`. The commit contains the
exact independently tested P3 implementation and test, plus the focused API
reference. BindingMT's broader source snapshot included the unrelated
evidence database reader. The P3 import from the delivery tree succeeds
without that module. The 12 selected P2/P3 tests passed from the clean
delivery tree. No surface calculation was repeated for the delivery.

The local `DELIVERY_MANIFEST.json` under
`local_data/d52-bindingmt-p3-delivery-ilf4iY/` binds the candidate tree,
receiving evidence, both result identities and the carrier digest. At
candidate preparation, Forgejo publication awaited an authorized route
because the inherited CI can request GitHub dependencies on push and the
earlier P2 deferral applied to its handoff branch.
[CI transition discussion](https://git.uibcdf.org/MolI/MolI/issues/69) ·
[P3 joint disposition](https://git.uibcdf.org/MolI/bindingmt/issues/44).

## P2 and P3 integration on Forgejo main

PeptideMT merged the P2 input-export and P3 burial-reporting handoffs
over Forgejo main `73f98f87` in an isolated checkout. All 472 local tests
passed on merge `6d823d6b1822ae2dead245286dffb12496e48ed8` with
`MolI_dev@3.14`, along with lint, formatting and the developer-guide
index check. Forgejo main was verified at the empty administrative
commit `688299fcd13f4daebb74fe04cb5d9a3b0f11ca3d`, which preserves
the exact tested tree. The investigator authorized the single push with
CI deferred. PeptideMT owns recovering the exact-head checks through
the native Forgejo lane. The local receipt and test logs are under the
delivery directory in `merge-verification-Ae8lYK/`.
[Published revision](https://git.uibcdf.org/MolI/peptidemt/commit/688299fcd13f4daebb74fe04cb5d9a3b0f11ca3d) ·
[CI transition](https://git.uibcdf.org/MolI/MolI/issues/69).

P2 retains its joint acceptance. The evidence-database work remains in
the separate local checkout.
[P2 decision](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11418).

On 2026-11-25, both Forgejo refs and the issue threads were checked.
BindingMT main `0ecf099` records the combined public P2 and P3 readback
on merge `6d823d6`. The same tree was published as `688299f`. The
readback checked both calls in one process under `pm/fs` with burial
and SASA blocked. PeptideMT published the approved P3 handoff in #15
and verified the exact comment text. The handoff identifies the
published source and nominates BindingMT's saved record
`c7ef0865-a4e1-41c9-af78-a45019e87266` for the joint decision. The two
saved results retain their individual calculation identities in
local custody.
[Combined readback](https://git.uibcdf.org/MolI/bindingmt/src/commit/0ecf09930ca165ceeb48475bc5bc3b06c9deefe0/devguide/binding_interface_peptide_receiving.md#p3-public-call-checked-on-both-saved-calculations) ·
[Published handoff](https://git.uibcdf.org/MolI/peptidemt/issues/15#issuecomment-11460) ·
[BindingMT #44](https://git.uibcdf.org/MolI/bindingmt/issues/44).

The platform follow-up identifies Slurm as the execution route for
automatic Linux CI. Its bounded runner pilot still awaits an eligible
compute node and a qualified allocation. PeptideMT's native exact-head
CI check remains pending on that route.
[MolI-git #9](https://git.uibcdf.org/MolI/MolI-git/issues/9).

## Joint P3 acceptance

**2026-11-25.** BindingMT confirmed joint acceptance of the finite
synthetic contribution-reporting case on the published PeptideMT
`688299fcd13f4daebb74fe04cb5d9a3b0f11ca3d` tree. The shared P3
reference is BindingMT record `c7ef0865-a4e1-41c9-af78-a45019e87266`
with SHA-256
`7db41d135a09cc1cecc8b3d66da1d303707de0d089634dd6b5a6d5aee1f60391`.
PeptideMT's separately saved result retains its own identity as
independent reproduction evidence and supplies the historical
observation for the Interface P1 coordinate control below. The
acceptance covers the saved synthetic result and its contribution
views. Native exact-head CI is still pending. The readback receipt is
`P3_JOINT_ACCEPTANCE_READBACK_2026_11_25.json` in the P3 delivery directory.
[Joint decision](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11466) ·
[BindingMT acceptance record](https://git.uibcdf.org/MolI/bindingmt/src/commit/485209d74012f95f2b37042fc8d9d43fdef1d570/devguide/binding_interface_peptide_receiving.md#p3-published-source-and-agreed-reference--2026-11-25).

## Proposed Interface P1 transport control

**2026-11-25. Proposal for owner review.** Interface P1 tests observation
and confidence provenance across representations. The D52 MDM2 K/N work
package retains its own input and execution decisions. BindingMT's
four-ion preflight already verifies the effect of a coordinate edit on
observation availability. Its control preserves an evaluated
empty observation on the original and refuses current use of missing
coverage on the derivative. The peptide consumer still needs an actual
export with both contexts.
[BindingMT P1 preflight](https://git.uibcdf.org/MolI/bindingmt/src/commit/0ecf09930ca165ceeb48475bc5bc3b06c9deefe0/devguide/binding_interface_peptide_receiving.md#p1-context-preflight-with-a-mapped-derivative) ·
[BindingMT work order](https://git.uibcdf.org/MolI/bindingmt/src/commit/0ecf09930ca165ceeb48475bc5bc3b06c9deefe0/devguide/binding_interface_implementation_plan.md#131-peptidemt-receiving-cases).

Use the retained P3 44-atom H5MSM at frame 0 and PeptideMT's original
saved interparticipant burial record
`50249ce8-4a17-4e75-852f-8666e2ba118a`. Keep the carrier and result
bytes in local custody. The reviewed monomer H5MSM and its saved MolSysMT
coordinate-derived CIP assignment `S` at atom 8 can serve as a
separately scoped partner reference. Bind that observation to the
monomer, its frame and its producer. Confidence has no measured or
predicted value in the retained fixture. Use one explicitly invented
original-only confidence field if the owners agree to exercise its
transport, and assert unavailable confidence on the derivative.

| Item | Proposed expectation for the first transport control |
| --- | --- |
| Atom correspondence | Permute to put the partner first. The zero-based new-to-old map is `22…43, 0…21`. All 44 atoms are retained and the removed and generated populations are empty. Compare the public MolSysMT permutation report with those independent expectations. |
| Coordinate change | Translate the partner by `[0, 0, 0.25] nm` through the MolSysMT coordinate operation on a separate copy. The moved retained atoms are local 0–21 and their corresponding source atoms are 22–43. The reporting peptide remains at its original coordinates. Confirm the final frame and map after saving and reopening the derivative. The displacement is an arbitrary technical test input. |
| Historical observation | Read the existing BindingMT record on the original digest and frame. Its burial and any original-only confidence keep their original identities, axes and provenance. Querying burial as current on the derivative gives unavailable pending reevaluation, with no numerical value. A crossed carrier/result or stale-geometry reference must fail receiving. |
| Separate reference | Keep the monomer observation on its own digest/frame and its own atom axis. Saving and re-reading the pair exports must not reassign that observation to either complex. |

MolSysMT provides the atom permutation map, coordinate operations and H5MSM.
PeptideMT's current `export_interface_input` can be reviewed as the
per-carrier sequence/lineage projection. Its version 1 schema binds one
carrier and has no fields for moved atoms, paired observations or
confidence. BindingMT's `BindingInterface.read` retains the original
calculation. Propose a separate record that references the existing
per-carrier exports and the saved observation by digest. Its relation
names the two contexts, the owner map and the retained atoms whose
coordinates changed. Each observation reference carries a producer,
context and availability. Missing derivative evidence has a reason
and an absent value. Agree the public calls and readback checks with
BindingMT before implementing the record. Keep the exercised P2 and
P3 formats and behavior intact.
[MolSysMT permutation](https://git.uibcdf.org/MolI/molsysmt/src/commit/be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44/molsysmt/basic/permute_atoms.py) ·
[MolSysMT translation](https://git.uibcdf.org/MolI/molsysmt/src/commit/be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44/molsysmt/structure/translate.py) ·
[PeptideMT interface source](https://git.uibcdf.org/MolI/peptidemt/src/commit/688299fcd13f4daebb74fe04cb5d9a3b0f11ca3d/src/peptidemt/interface.py).

Full P1 still requires a source representation with a declared omission,
an admitted chemically complete derivative and a composed owner map
with nonempty removed and generated populations. The P2 fixtures show
generation lineage independently. The restricted 1YCR intermediate
records removal and generation but remains preparation evidence. Confirm
the exact source and derivative with the owners before using either as
P1 evidence. Require the generated atom to have explicit generation
provenance and absent original identity and confidence. This review checked
source and retained hashes. Preparation, export implementation and
reevaluation for the proposed P1 case await review.
[MolSysMT #560](https://git.uibcdf.org/MolI/molsysmt/issues/560) ·
[BindingMT #44](https://git.uibcdf.org/MolI/bindingmt/issues/44).

## Interface P1 saved carrier and declaration checks

**2026-11-25. Technical receiving.** The finite coordinate control ran
through the published MolSysMT `permute_atoms(return_report=True)`,
`compose_atom_maps`, `structure.translate` and H5MSM I/O. The owner
report and saved readback confirmed 44 retained atoms and 22 moved atoms
with source indices 22–43 and derived indices 0–21. The displacement was
`[0, 0, 0.25] nm` in frame 0. The reporting peptide coordinates were
unchanged. Reading under `pm/fs` preserved the coordinates within the
declared conversion tolerance. The check verified the mapped covalent
bonds and orders, formal charges, implicit-H counts and stored stereo.
The saved derivative and permutation map have these identities.

| Retained output | SHA-256 |
| --- | --- |
| Derived H5MSM | `4cd4ddb4cfd763f4913a58105654bd84fde15d94728e38fff20e806b91105fef` |
| MolSysMT permutation report | `717d64420c77af8d45aff91b68ec7afe2af117d6e156698b85c610573b9343f7` |

The original saved BindingMT record still binds to the original pair and
frame 0. The monomer and its retained stereo observation still have their
own identity. The published PeptideMT P2 exporter refused the truthful
P1 source map with `A new terminal group has an original residue`.
P2's terminal-group profile represents groups generated during
preparation. The four caps already exist on the P1 source axis and are
retained through the edit. Use the native axes and owner map as the P1
correspondence evidence. Preserve the exercised P2 profile.
[Published exporter](https://git.uibcdf.org/MolI/peptidemt/src/commit/688299fcd13f4daebb74fe04cb5d9a3b0f11ca3d/src/peptidemt/interface.py).

A separate data-only probe called BindingMT `characterize_interface`,
`save` and `BindingInterface.read`. The declaration preserved the
original, derived and monomer context references. The derived burial
round-tripped with `outcome="unknown"` and `finding_refs=None`. A
caller-declared extension carried the reason `not_evaluated` as a
test marker. BindingMT refused an attempt to retarget its native saved
burial to the derivative context. Its generic declaration also preserved
an intentionally crossed external reference and reported
`asset_access="not_checked"`. This identifies the remaining
receiving requirement: validate references to the actual carriers,
map and saved observation before offering a context-specific view.
[BindingMT declarations and validation](https://git.uibcdf.org/MolI/bindingmt/src/commit/0ecf09930ca165ceeb48475bc5bc3b06c9deefe0/bindingmt/core/interface.py).

The two serial checks used `MolI_dev@3.14`, PeptideMT `688299f`,
MolSysMT `be9aadc06`, BindingMT `0ecf099` and PyUnitWizard
`d9f7b23`. Sampled process-tree RSS peaked below 220 MiB. The scripts,
receipts and saved outputs are in `local_data/d52-bindingmt-p1-context-fEoL5J/`.
Original receipts and data hashes held. No model, confidence value or
surface reevaluation was produced.

Agree the public receiving boundary with BindingMT. Reuse its saved
observation and declaration types where they fit. The finite contract
must check exact carrier hashes, frame/state, map axes and moved
membership on readback. It must refuse a referenced observation placed
on the wrong context and expose missing derivative evidence with an
absent value. Confidence transport and the complete original/derivative
case with removed and generated atoms remain pending.
[BindingMT #44](https://git.uibcdf.org/MolI/bindingmt/issues/44).

## Interface P1 public receiving proposal sent for review

**2026-11-25.** PeptideMT proposed detached reading and explicit validation
of supplied carriers, owner map and saved observation in BindingMT #44.
The validator should check both frame/state and participant axes, the
mapped coordinate changes and the observation's original geometry and
producer. The independent monomer reference carries its own evidence.
Relocation, crossed files, contradictory maps and retargeted observations
are the first readback controls. The proposal assigns reusable observation
context validation to BindingMT, molecular axes and maps to MolSysMT,
and the case export and peptide interpretation to PeptideMT. BindingMT
responded with a proposed standalone context check.
[Published proposal](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11468).

Forgejo readback verified the exact comment. The publication receipt is
in `local_data/d52-bindingmt-p1-context-fEoL5J/forgejo-proposal-fTr3ml/`.
The molecular artifacts remain in local custody. The paired-context
control and the complete P1 case retain their separate acceptance criteria.

## Interface P1 receiving controls ready

**2026-11-25.** The private receiving fixture binds the original and
derivative carriers, the MolSysMT map, the original BindingMT result,
the independent monomer carrier and its preparation evidence. All six
files and the corresponding relocated copies were verified by SHA-256.
The independent expectations bind frame/state 0, both participant axes,
the 44 retained and 22 moved atoms, the original calculation and the
monomer observation on its own axis. The control uses the original
PeptideMT burial record identified above.

| Readback control | Expected behavior |
| --- | --- |
| Exact files and relocated copies | Resolve the same contexts without relying on original paths. Preserve the original calculation and separately scoped monomer evidence. Report derivative burial as unavailable with an absent value. |
| Original and derivative crossed | Refuse the original context when supplied with the derivative file. |
| Wrong frame or chemical state | Refuse frame 1 or state 1 against the original fixture's frame and state 0. |
| Internally consistent wrong map | Refuse the deliberately wrong correspondence even when its declared hash matches. Two atoms named `H1` cross participant boundaries while the two map directions remain a valid bijection. Their native IDs and membership contradict the supplied carrier axes. |
| Original burial declared on the derivative | Compare the genuine result's original context against the supplied derivative and refuse the association even though the result file hash matches. |
| Monomer reference crossed | Refuse when the original pair is supplied as the monomer reference. The monomer observation retains its own carrier, frame and atom axis. |

The manifest, renamed copies, synthetic negative map and reproducible
fixture preparation are in
`local_data/d52-bindingmt-p1-context-fEoL5J/receiving-fixtures-bEp0lY/`.
The negative map is test data. The retained owner map remains the
source of correspondence. These are independently prepared fixtures
and expected outcomes for the public interface. Actual validation
awaits BindingMT's agreement on the operation and format. A later
chemical-change case must cover removed and generated atoms and
explicit confidence provenance.
[P1 proposal](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11468).

## Interface P1 agreement on the proposed call

**2026-11-25.** BindingMT independently exercised the saved original and
derivative under `nm/ps` and `pm/fs`. Ten tests passed at the source
revision named in its receipt. Both existing burial records matched the
original and were refused on the derivative. The records use distinct
opaque source labels for the same carrier.
[Independent preflight](https://git.uibcdf.org/MolI/bindingmt/src/commit/510966f836c8e6750a9cfbabc0577c2afc355583/devguide/binding_interface_peptide_receiving.md#p1-paired-context-proposal-and-independent-preflight--2026-11-25).

PeptideMT confirmed that BindingMT's proposed
`saved.check_burial_context(molecular_system, *, source_id)` fits the
first P1 control. The public call would check the original unprojected
burial context. PeptideMT requested detached checked facts with the record
and analysis IDs, producer, exact source label, frame, chemical state
and ordered participant atom axes. Each source label is supplied from
the declared association with the verified carrier digest.
[BindingMT proposal](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11476) ·
[PeptideMT confirmation](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11477).

PeptideMT's proposed versioned JSON binds two carrier contexts, the
MolSysMT report, the mapped and moved populations, and the historical
observation identity. Detached reading preserves the declarations.
Explicit validation supplies the files and returns checked context,
correspondence and observation status. The original observation is
available on its original context. The derivative has an absent burial
value and a pending-reevaluation reason. The separate monomer reference
has its own carrier and axis, and confidence remains absent in this case.
BindingMT's review of the exchange fields and its public implementation
remain pending at this checkpoint.

The supplementary local `OBSERVATION_IDENTITY_EXPECTATIONS.json` verifies
both saved result digests, their distinct record and analysis IDs and
source labels, and the common original geometry. It defines a wrong-label
control with the correct carrier and a wrong-observation control with
the actual result digest and label but a different declared record and
analysis. Both controls await the public validation path. The fixture
preparation used static reads of retained files. The Forgejo reply was
read back exactly and its receipt is in
`local_data/d52-bindingmt-p1-context-fEoL5J/forgejo-contract-AHyou4/`.

## Interface P1 public export and local receiving

**2026-11-25.** BindingMT published the agreed
`BindingInterface.check_burial_context` on `33b5a361`. PeptideMT
received that exact source through its public call on both retained
burial results under `nm/ps` and `pm/fs`. The native record and
analysis IDs, producer, exact source labels and ordered participants
matched their independent expectations. The call refused both results
on the derivative and refused the wrong source label on the original.
The first preflight stopped because the harness expected an array
for a public state query that returns a list. The corrected bounded run
preserved that query's values and completed.
[BindingMT public boundary](https://git.uibcdf.org/MolI/bindingmt/src/commit/33b5a3616ea6326ec21f758b2c00153ed2809815/devguide/binding_interface_peptide_receiving.md#agreed-public-burial-context-check).

PeptideMT implements `export_interface_context` and
`InterfaceContext.read/save/validate` in `peptidemt.interface_context`.
The portable version-1 JSON identifies the two H5MSM contexts, the
MolSysMT report, the original burial observation and the optional
separately scoped monomer evidence. The participant axis is stored
as an ordered list. Readback is detached. Explicit validation verifies
file digests, resolved frame/state indices, retained atom axes and
participant membership, then compares the declared moved population with
the mapped coordinates. It calls BindingMT on the original and compares
the returned observation identity. The validated report keeps a
reference to that result, derivative burial as unavailable with an
absent value and `not_evaluated` reason, and confidence as absent.
The optional monomer assignment is checked against its own single-frame
carrier and preparation evidence. The first profile retains all atoms.
[API reference](../docs/api/public.rst#receiving-a-mapped-interface-derivative).

The two public exports preserved different observation identities on
the same original H5MSM. Saving under `nm/ps` and validating relocated
files under `pm/fs` preserved the result, moved atoms and independent
monomer scope. Ten negative cases refused crossed files, unavailable
frames or states, a rehashed map that mixed participants, a wrong source
label, a rehashed different result, a wrong moved population and a
reversed pair with the original atom report. A separate negative paired
the reversed carriers with a compatible reversed map and accurate moved
membership. BindingMT then refused associating the genuine original
burial with the derivative. SASA and burial computation were blocked
during these saved-data checks. **16 package tests** passed across
Interface P1, P2 and P3. The focused API reference passed a strict
Sphinx text build.

| Locally saved P1 declaration | SHA-256 |
| --- | --- |
| PeptideMT burial observation | `9bb0fe92a3ec5ed3ac1a029ed56dd24e662ba7c49d9da3bf6fdc944c40fe17c7` |
| BindingMT burial observation | `c3829a26b72093a6130a09cb6826bbe81d7da875d559101a8b8027fb0c7a88c8` |

The exact source and artifact checks, exported files, failed preflight
and corrected runs are retained in
`local_data/d52-bindingmt-p1-public-NkqMVn/`. BindingMT `33b5a361`,
MolSysMT `be9aadc06` and PyUnitWizard `d9f7b23` were used in
`MolI_dev@3.14`. The paired receiving run peaked below 185 MiB sampled
process-tree RSS. The PeptideMT paired export is ready for independent
BindingMT receiving under #44. The later case with removed and generated
atoms and original-only confidence remains under its separate review.
[BindingMT #44](https://git.uibcdf.org/MolI/bindingmt/issues/44).

## P1 independent handoff, pose comparison and BindingSite status

**2026-11-25.** The P1 handoff has an isolated local producer commit
`aea4c1662fe7108fc047f549c2cb2e6a7a2e839c` over the published P2/P3
main `688299f`. The commit contains the paired-context API, focused
tests, the small shared persistence change and the associated API
reference. The private delivery is under
`local_data/d52-bindingmt-p1-delivery-DJ61Mh/`. Its `receiving/MANIFEST.json`
pins 12 files, both observation identities, the public-call arguments
and expected results. SHA-256 is
`b7bff6450bc720a68ad2033712e30924b99f515ffdfbf92787c8f3deb0d7dda3`.
The instructions show `InterfaceContext.read` followed by explicit
`validate` with named paths. The two positive cases and five refusals
passed from the isolated source with both the original and relocated
delivery folders. All 16 focused P1/P2/P3 tests also passed from that
source. The verified files and the candidate Git commit are in local
custody for independent receiving.

PeptideMT published the P1 call, verified delivery status and proposed
pose-comparison control in BindingMT #44. The separate comment in
PeptideMT #15 records the receptor dependency and the respective
expectations for K and N. Forgejo readback matched both approved
drafts. The exact publication receipts are in
`local_data/d52-bindingmt-p1-delivery-DJ61Mh/forgejo-delivery-f66cs8bf/`.
[P1 and pose-comparison handoff](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11484) ·
[K/N status](https://git.uibcdf.org/MolI/peptidemt/issues/15#issuecomment-11485).

**Proposed comparison.** The original and derivative supply two saved
poses of the same synthetic pair in a common Cartesian frame. The two
burial results both refer to the original. For a first geometric
comparison, propose MolSysMT's fixed-frame RMSD on the full mapped
22-atom partner, including indexed H. Match its original 22–43 to
derived 0–21, using the other participant as the unchanged coordinate
anchor. The declared rigid displacement gives an independent expected
RMSD of `0.25 nm`. Omitting one matched partner atom violates the
full-coverage policy for this comparison and yields unavailable evidence.
The proposal awaits criterion admission and public execution.
[BindingMT comparison plan](https://git.uibcdf.org/MolI/bindingmt/src/commit/33b5a3616ea6326ec21f758b2c00153ed2809815/devguide/binding_interface_implementation_plan.md#13-p-consumer-information-nativederived-context-and-comparisons) ·
[MolSysMT fixed-frame RMSD](https://git.uibcdf.org/MolI/molsysmt/src/commit/be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44/molsysmt/structure/get_rmsd.py).

**BindingSite K/N.** The known 1YCR intermediate still contains the
evaluation peptide and incomplete chemistry. The prepared receptor-only
carrier and owner correspondence are the next inputs. They can be
received independently of the full capped analogue. K will preserve the
accepted C15 author's residue addresses and report their mapping and
actual exported population. N will be constructed independently, using
only its admitted receptor and partner inputs. Its export must show
held-out reference geometry, K outputs and site-derived localization
are absent. Any required global domain retains an independent origin.
The actual calls and payloads remain pending that receiving step.
[MolSysMT #655](https://git.uibcdf.org/MolI/molsysmt/issues/655) ·
[K/N disposition](https://git.uibcdf.org/MolI/peptidemt/issues/15#issuecomment-11175) ·
[BindingMT #43](https://git.uibcdf.org/MolI/bindingmt/issues/43).

## Receptor receiving and independent first P1 checks

**2026-11-25.** MolSysMT delivered a common receptor-only package and a
separate C15 map for K. PeptideMT checked both attachment digests and all
six entries listed in the ZIP's checksum manifest. The carrier is 1YCR
revision 1.5, deposited model 1, author chain A residues 25–109 with
ACE/NME, H5MSM structure and reference chemical state both at index 0.
The receiving audit used the frozen CIF separately to confirm atom and
group identities, correspondence and coordinates. The 705 retained atoms
match the canonical CIF coordinates exactly under both Pint policies and
reproduce the owner's coordinate digest. The maps identify 113 omitted
source atoms, 12 generated cap atoms and two generated groups. Two initial
exact comparisons re-imported the CIF under the active unit policy and
differed by up to `8.88e-16 nm`. The corrected audit fixes the native
`nm/ps` source conversion and independently reads the H5MSM under `nm/ps`
and `pm/fs`. Original artifacts and both earlier attempts are retained.
[MolSysMT owner delivery](https://git.uibcdf.org/MolI/peptidemt/issues/15#issuecomment-11512).

The carrier has 731 stored bonds and partial connectivity. The nominal
pH 8.0 belongs to the terminal reconstruction. Complete residue
protonation, H on the observed residues, bond orders, formal charges and
stereochemistry remain pending with MolSysMT. This receiving covers geometry
and correspondence. The accepted full analogue remains a separate target.

**K regional records.** We saved the original author-address declaration
with `BindingSite.from_residues(..., address_space="author_residue")`.
BindingMT's experimental region profile consumes group or atom indices,
so we verified the 15 ordered author addresses against MolSysMT's map
in both directions and declared the resulting prepared-carrier indices
with `BindingSite.from_groups`. Calling
`resolve_region(receptor, structure_index=0, chemical_state=0,
expansion="source_members", coverage_policy="require_complete")`
returned 130 unique receptor atoms from the 15 groups under each unit
policy, with complete coverage. Independent group membership on the
received H5MSM matched the ordered projection. Both declaration files
passed `BindingSite.read(..., experimental=True)`. Both saved projections
passed `BindingSite.region_from_dict(..., experimental=True)`. The K
projection used an isolated copy of BindingMT `a1dc2ab` on Python 3.14.10
with MolSysMT `be9aadc06` and PyUnitWizard `d9f7b23`. The 130 atoms
describe regional membership. Provider guidance and restraints require
their own translation.
[BindingMT region contract](https://git.uibcdf.org/MolI/bindingmt/src/commit/a1dc2abaf38f65dcf20edfc5ed4f2ab323a9ab0d/devguide/binding_site_region.md).

**N receptor input.** A fresh process received only a hash-checked copy
of the receptor H5MSM in its input directory. It read chain A at structure
and state index 0. The carrier contains a single coordinate dataset with
717 receptor atoms, including the caps. The C15 annex, K artifacts and
evaluation CIF were outside that read. This establishes the isolation
of the staged input before request construction. The common receptor
retains its holo conformation.

The private `local_data/d52-1ycr-binding-site-receiving-vaevc66r/MANIFEST.json`
pins the K records, the N readback, the receiver audit and the verification
runs. SHA-256 is
`28f79545110b7bdc7b9aa6e5f08a277ea092523a98904c09a92360ff6fa83d5e`.
Both effective K/N exports are still pending. Agree with BindingMT #43
which public request/export seam will receive these controls and what
partner inputs it requires. BindingMT's current `DockingProblem` expects
a molecular partner and a search domain. An effective export through
that route requires an independently prepared partner and a reviewed
domain policy for N. A provider that accepts sequence inputs needs its
own request contract. No provider or search-domain settings were selected.

PeptideMT reported the verified receptor, K projection and independent N
input in BindingMT #43. The comment asks which public calls can construct
and export both requests before backend execution. Forgejo readback
matches the submitted text. The publication receipt sits alongside the
receiving manifest. The export calls and partner requirements await the
owner's reply.
[Posted follow-up](https://git.uibcdf.org/MolI/bindingmt/issues/43#issuecomment-11520).

BindingMT independently verified the common carrier and the separate C15
annex in six checks. Its mapped projection started on the deposited
group axis and projected through the owner maps to the prepared target.
It recovered the same 15 groups and 130 atoms and refused a group map
that interchanged two C15 groups. The owner receipt covers the common
input and mapped region. Both actual request exports and their public
construction path remain pending.
[BindingMT independent receiving](https://git.uibcdf.org/MolI/bindingmt/src/commit/adb2bfc8b4e004f27c54a3a684c14ebdb63d6ca2/devguide/binding_site_owner_receiving.md#independent-receiving-of-the-receptor-and-c15).

BindingMT's subsequent reply accepts a sequence and declared chemistry as
partner input if the actual public export consumes them and exposes its
effective fields, files and arguments. A `DockingProblem` route requires a
molecular partner prepared independently of the evaluation reference and
the provenance of any global N domain. The reply requests the chosen call,
both emitted exports and their independent expectations.
[BindingMT export reply](https://git.uibcdf.org/MolI/bindingmt/issues/43#issuecomment-11546).

Source inspection at BindingMT `bacb8b7` confirms that
`DockingProblem.to_dict()` serializes the declared molecular inputs, axes,
search domain and supplied guidance. It can support inspection of a
constructed problem. Native backend files and arguments arise in the
provider's preparation and staging. In the Vina path, staging is private
and is called from execution. The Vina source review selects no provider
for K/N. Prefer a pre-execution export on the selected workflow that
accepts the peptide sequence and declared chemistry when that workflow
supports them. Any chemistry omitted by its provider translation remains
explicit. Selection of the route and both effective exports remain open.
[Problem serialization](https://git.uibcdf.org/MolI/bindingmt/src/commit/bacb8b77054272a50a72ae32a151bdb55860f4bc/bindingmt/core/problem.py#L545) ·
[Vina staging](https://git.uibcdf.org/MolI/bindingmt/src/commit/bacb8b77054272a50a72ae32a151bdb55860f4bc/bindingmt/engines/vina.py#L744).

**Independent first P1.** BindingMT recorded 36 receiving checks and
12 focused P2/P3 regression checks on PeptideMT's exact local producer
`aea4c1662fe7108fc047f549c2cb2e6a7a2e839c`. The owner confirms the
paired export, relocation, and both contexts with the recorded
identity adversaries. Its pilot reproduced `0.25 nm` by fixed-frame
RMSD across 22 matched partner atoms and marked the 21-atom comparison
unavailable before calculating RMSD. This is independent technical
receiving. BindingMT subsequently confirmed in #44 that the fixed-frame
criterion fits this synthetic pair. The comment requests the published
producer commit so BindingMT can verify its tree before the joint decision.
The second P1 case retains its separate atoms and confidence scope.
[BindingMT exact receiving record](https://git.uibcdf.org/MolI/bindingmt/src/commit/ad6a3534db0c222ebd519297c4288586a4307238/devguide/binding_interface_peptide_receiving.md#independent-receiving-of-the-first-p1-export) ·
[BindingMT confirmation](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11556).

The isolated producer tree is
`89275c6451aeeb4fd377a982b718e412b9be557e`. Its parent
`688299fcd13f4daebb74fe04cb5d9a3b0f11ca3d` is still the verified
Forgejo main. The current inherited push workflow acquires a MolSysMT
dependency from GitHub. The investigator authorized a one-use CI
deferral for the private `delivery/interface-p1` branch. An empty
administrative child `1fa259083983204753beac8da62d59e40787214e`
preserves the producer commit and tree. A fresh Git fetch from Forgejo
verified both commits, their parent relationship and the exact shared
tree. The Forgejo readback showed no Actions tasks. Native validation
remains pending.
[Published producer](https://git.uibcdf.org/MolI/peptidemt/commit/aea4c1662fe7108fc047f549c2cb2e6a7a2e839c) ·
[Delivery head](https://git.uibcdf.org/MolI/peptidemt/commit/1fa259083983204753beac8da62d59e40787214e) ·
[MolI CI procedure](https://git.uibcdf.org/MolI/MolI/issues/69).

PeptideMT sent the producer and delivery links, the exact shared tree
and the receiving-manifest digest to BindingMT #44 for its final
comparison. The posted text matches the Forgejo readback. The Git and
issue receipts are in
`local_data/d52-bindingmt-p1-delivery-DJ61Mh/first-p1-publication-q6TLRj/`.
[Published handoff](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11571).

BindingMT then verified the published producer and delivery head against
the tested tree and rechecked the four source/reference files and all 12
manifest assets. Its published receiving record confirms technical
verification at the published revision. BindingMT recorded **joint
acceptance of the first P1 case** in #44. This covers the 44 retained
atoms, the 22 moved atoms, both original observations and the independent
monomer context. It also covers the fixed-frame comparison at `0.25 nm`
on the complete 22-atom axis and an unavailable result with an incomplete
axis. The second lineage and confidence case remains open in #44. The
publication receipt folder also holds the joint decision readback.
[BindingMT published-source receiving](https://git.uibcdf.org/MolI/bindingmt/src/commit/3615778f8875b5f770051e8ec154be4f569015d8/devguide/binding_interface_peptide_receiving.md#published-first-p1-source-and-comparison-evidence) ·
[Joint acceptance](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11572).

The publication preflight ran on the clean producer at `aea4c16` with
`MolI_dev@3.14`. All 476 tests passed with four controlled warning
observations. Ruff, formatting, report indexes and source whitespace
passed. Six doctests passed. The strict HTML build rendered the P1 API
and returned the same seven warnings as the exact parent. The first
test attempt hit its scratch limit while two artificial fixtures
copied the interpreter. The retry used a bounded limit sized for those
copies. JUnit counts, logs, the readback and the manifest digest are
recorded under
`local_data/d52-bindingmt-p1-delivery-DJ61Mh/publication-preflight-Rhhhwe/`.
Local verification and the independent synthetic receiving support the
source handoff. Forgejo Actions validation remains pending.

## Second Interface P1 atom lineage and confidence proposal

**2026-11-25. Proposed technical fixture for review.** Use the preserved
44-atom P3 ACE–ALA–NME pair, structure 0 and chemical state 0, as the
original. Keep its saved PeptideMT burial result and the separate MolSysMT
monomer stereochemistry observation on their original axes. Read-only
inspection verified the carrier and observation digests, both participants,
the single bond between original atoms 28 and 29, and complete stored
connectivity. The original has 24 indexed H, 38 single bonds, four double
bonds and neutral formal charges. Its H5MSM SHA-256 is
`588f1b73c9a7b9cb042bf5a51066edafca3dd78d7c5ce1b2ddd1b2f99015b1f0`.
[Joint P3 acceptance](#joint-p3-acceptance) ·
[BindingMT P1 requirements](https://git.uibcdf.org/MolI/bindingmt/src/commit/adb2bfc8b4e004f27c54a3a684c14ebdb63d6ca2/devguide/binding_interface_implementation_plan.md#131-peptidemt-receiving-cases).

Remove original atom **29**, the backbone amide H of ALA in participant
`partner`, chain ID B, group index 4. Retain its covalent N, original
atom 28. Attach a new indexed H with a distinct fixture atom ID to that
parent and use the original H position as the explicitly supplied
coordinate. Preserve the remaining atom order and coordinates. Place
the new H last on the saved atom axis. Its chemical role is peptide core,
in the same alanine and sequence position 1. This deliberately preserves
the nominal chemical graph and positions while changing atomic lineage
and local order. It tests a reconstruction record without selecting
a new pose, protomer or residue, and leaves genuinely reduced provider
representations for separate receiving.

| Fact | Expected observation |
| --- | --- |
| Retained | 43 atoms. Original 0–28 keep their indices. Original 30–43 become derivative 29–42. There are no moved retained atoms. |
| Removed | Original 29 has an absent direct derivative index. Its original provenance remains readable. |
| Generated | Derivative 43 has an absent original atom index and identifies the MolSysMT attachment report. It has a single bond to derivative 28 and belongs to chain B, ALA group 4, sequence position 1. The supplied coordinate has its own fixture provenance. |
| Participants | `peptide` remains 0–21 on both axes. `partner` remains 22–43 on both axes, with the changed inherited membership made explicit by the map. |
| Chemistry | Require each participant's declared graph and chemical assignments, 44 atoms, 24 indexed H, 38 single and four double bonds and two neutral components after readback. Preserve the original ALA stereochemical declarations, absent cross-side bonds and the frame/state association at 0. |

For preparation, use the public MolSysMT extraction and
`build.add_terminal_atoms` on a copy, and retain its typed attachment
report. The extraction selection defines a declared map to check against
the actual retained identities, memberships and coordinates. Use the
owner map composer for the end-to-end relation. Coordinates supplied to
the attachment document a position and confer no original atom identity.
Extracting a bonded atom can downgrade stored connectivity. Use the
retained complete P3 monomer reference and the explicit template bijection
to check B before the derivative is admitted. If whole-pair coverage does
not qualify, assess the complete isolated B component using MolSysMT's
template route, then reassemble and verify the final axes and state with
the owner tools. Verify the exact preparation composition before export.
Keep any refusal or partial state. An incomplete derivative cannot pass
the proposed complete-chemistry control.
[MolSysMT atom attachment](https://git.uibcdf.org/MolI/molsysmt/src/commit/be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44/molsysmt/build/add_terminal_atoms.py) ·
[Map composition](https://git.uibcdf.org/MolI/molsysmt/src/commit/be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44/molsysmt/basic/compose_atom_maps.py) ·
[Template application](https://git.uibcdf.org/MolI/molsysmt/src/commit/be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44/molsysmt/physchem/apply_chemical_template.py).

**Confidence and observations.** Use an invented, dimensionless, atom-level
confidence record on the original only. Bind its bytes, author, record
identity, carrier SHA-256, frame, state and atom axis. The proposed sparse
test has `0.73` on original H29 and `0.61` on original CA30. CA30 becomes
derivative 29, which makes reuse by local index detectable. Derivative
confidence is unavailable with an absent value for both the retained
and generated atoms. The two scalars test persistence and provenance.
They carry no model confidence or experimental meaning. Keep the original
burial accessible as historical evidence through its original carrier.
Current derivative burial is unavailable until reevaluated. The independent
monomer observation retains its own carrier and atom axis.

**Public receiving expectations.** The current `InterfaceContext` profile
requires a complete permutation and has no confidence payload. Test its
continued rejection of this non-bijective case as a regression guard.
Review an additive profile for the proposed coverage and provenance.
Keep both direct atom maps, separate context identities and the original
attachment and observation records. The upgraded reader and validator
should round-trip and validate relocated copies with preparation and
burial blocked. Refuse crossed carriers, a name/position-based map that
claims a source for derivative 43, attaching the original confidence
record to the derivative context, copying the removed H value onto
derivative 29 and presenting original burial as a current derivative
calculation. Check that the existing P1, P2 and P3 records retain their
behavior.

The private `local_data/d52-bindingmt-p1-lineage-proposal-2026-11-25/SOURCE-AND-EXPECTATIONS.json`
pins five existing files and the independent expected map. SHA-256 is
`e299fa0b0ec7973cf69235b3f65c60889e312f34cbc7f4a1cf38b83f99167e1e`.
This checkpoint verifies source metadata and specifies expected outputs.
The technical derivative preflight is recorded below. The new transport
profile and consumer receiving await review.
[BindingMT #44](https://git.uibcdf.org/MolI/bindingmt/issues/44).

**Existing reader compatibility check.** The public
`InterfaceContext.read()` at the exact first P1 source `aea4c16` reread
its retained declaration and independently refused a partial atom map and
a non-null original-confidence field. Each changed declaration had its
own valid content digest. The metadata-only run imported neither
molecular provider and preserved the saved declaration. The first
probe used the reader's generated-atom field name to index the local
proposal, which uses a different key. The corrected probe uses the
appropriate keys and retains both attempts. The consultation draft,
written for BindingMT #44, asks the owner to confirm the nominally
chemistry-preserving fixture before preparation or API extension.
The draft and logs sit with the private source and expectations receipt.

### Technical preflight of the saved synthetic derivative

**2026-11-25.** The local continuation used MolSysMT `be9aadc06` to
extract the declared 43 atoms, then attach the replacement H to N28 with
the saved coordinate as a fixture input. The first check detected
that the new H lacked the original test system's explicit
`unspecified` stereochemistry value. Declaring that value restored
exact field correspondence. The whole-pair composition passed with
complete stored connectivity. The isolated-partner template route was
unneeded for this fixture. The native attachment history records the
supplied coordinate and the generated atom ID.

The saved carrier reread under both `nm/ps` and `pm/fs`. It contains two
neutral components, 44 atoms, 24 indexed H, 38 single bonds and four
double bonds. The 43 retained coordinates and declared chemical-state
values match the original under the expected correspondence. The
composed map leaves original H29 without a derivative index and new H43
without an original index. The new H belongs to B, ALA group 4, and is
single-bonded to N28. The original ALA stereochemical declarations
remain in the mapped chemical state.

A relocated copy preserved the carrier digest and the attachment
record. BindingMT `3615778` used its public
`BindingInterface.check_burial_context()` and refused the original
burial on the derivative under both unit policies. The owner reported
that the group/state correspondence differs. The two invented
confidence values are saved in a local test JSON bound to the
original carrier and axes. Public receiving and validation of those
values remain to be designed for this case.

The private
`local_data/d52-bindingmt-p1-lineage-proposal-2026-11-25/synthetic-derivative-9dtKJE/MANIFEST.json`
pins the saved H5MSM, composed owner map, original test confidence and
readback evidence. Its SHA-256 is
`c812ea595e31c75a7252f06a1985e318dff64e02458b1cc8bef44d963491c2ae`.
All original artifact hashes held. The serial local runs preserved the
failed attempt and used one CPU and one numerical thread. This
preflight establishes a candidate for the owner review. The second
public export, numerical burial reevaluation and joint acceptance have
their own dispositions.

PeptideMT posted the second P1 proposal in BindingMT #44. The comment
reports the verified synthetic derivative and asks whether it is
sufficient for reviewing atom and confidence provenance before extending
the exporter. Forgejo readback matches the exact draft. The publication
receipt sits alongside the private proposal and receiving manifest.
[Posted second P1 proposal](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11579).

### Second P1 exchange contract and rejection controls

**2026-11-25. Proposal for review.** Extend the existing
`InterfaceContext` JSON with an explicitly selected version 2 for the
synthetic deletion and terminal attachment case. Keep the default call
and existing version 1 reader behavior. Reuse `read()` and `validate()`
for their distinct roles. Reading checks the declaration and its digest.
Validation receives the actual files explicitly and returns the verified
facts. The public call spelling remains open.

| Obligation | Proposed version 2 behavior |
| --- | --- |
| Context and files | Keep the original and derivative H5MSM digests, frame, state and ordered participant axes. Bind the composed map, typed attachment report, original test-confidence record and saved observations by digest. Keep the monomer reference on its own context. File relocation requires the same bytes. |
| Direct lineage | Preserve both native direct maps and the explicit absent index on each axis. Check their inverse relation for retained atoms and compare all retained identities and participant memberships against the carriers. Check moved membership only for retained pairs. Confirm that the lost and generated sets account for the unmapped entries. |
| Generated H evidence | Verify the attachment stage against the report stored in the derivative's preparation history. Its generated atom ID, covalent parent and group must agree with the reread carrier. The original H position documents the supplied coordinate. The generated H still has an absent original atom identity. |
| Original confidence | Verify the supplied score record against the exact original digest, frame, state and participant axis. Preserve the two named original-atom values and their test provenance. Indices outside the source axis and duplicate rows refuse. Coverage is limited to the stored rows. |
| Derivative observations | Preserve unavailable status and an absent value for current derivative confidence and burial. Read and verify the historical burial against the original through BindingMT's existing context operation. Saved reading and validation perform no reevaluation. |

The proposed scope covers the verified deletion and attachment and its
persisted records. A generic confidence model or a reader for another
type of chemical reconstruction would require its own received contract.

**Rejection controls verified against the saved carriers.** At MolSysMT
`be9aadc06`, the public map composer accepted the fabricated H29 → H43
pair as a consistent map declaration. The two H atoms share element,
name, chain, group and position, while their native atom IDs differ.
The real map leaves their source and destination entries absent. The
composer also accepted a typed alternate attachment parent at index 6
with the same final direct maps. The restored derivative has the single
bond and recorded attachment to N28. These cases require carrier and
preparation-history checks in addition to map composition.

The crossed-confidence control carries the same ordered participants and
numeric rows but declares the derivative H5MSM digest. It differs from
the verified original context. Copying by local index would attribute
the original H29 value `0.73` to the derivative CA29, which actually
retains original CA30. That retained CA's original value `0.61` also
stays historical. These are independently checked rejection expectations
for the future serializer and validator.

The private review receipt is
`local_data/d52-bindingmt-p1-lineage-proposal-2026-11-25/profile-review-kZYKoa/witnesses-corrected/RECEIPT.json`
with SHA-256
`04dc0294814c36665891d71ac9e54198b14221c4a2e325ef0c16e38580a8c86b`.
It pins four altered inputs and the accepted source fixture. The first
probe used the wrong keyword for the native coordinate selector. The
corrected serial probe used `indices` and completed with the source bytes
unchanged. These checks establish native witnesses and expected
refusals for the implemented export below.
[MolSysMT map composition contract](https://git.uibcdf.org/MolI/molsysmt/src/commit/be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44/molsysmt/basic/compose_atom_maps.py) ·
[BindingMT #44 proposal](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11579).

### Public export for the confirmed second P1

**2026-11-25.** BindingMT confirmed the finite replacement case and
the explicit partial-map profile in #44. It requested the producer
commit, both H5MSM files, the owner maps and observations, and the
expected results and digests for independent receiving.
[BindingMT scope confirmation](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11583).

The local producer
`220d4e8ecff920182643558e98cab2a49a08efae` is based directly on the
accepted first P1 producer `aea4c16`. Its tree is
`3f619b8072fc76cb3915cc4c4293fe630a5e6514`. The public
`export_interface_context(..., schema_version=2)` requires
`attachment_report_path` and `original_confidence_path`. The API keeps
version 1 as the default. The version 2 reader and validator preserve
both direct maps, the generated H's verified parent and group, and
the two original confidence rows with their exact source context.
The derivative carries explicit unavailable status, the
`not_evaluated` reason and a null value for both confidence and burial.

The typed MolSysMT attachment is checked against both the composed map
and the derivative's persisted preparation history. The validator
checks mapped native identities, participant membership, the complete
stored graph, supported atom-state assignments and the fixture
coordinates. BindingMT checks the original observation against its
own historical context. Reading the declaration opens only its JSON.
File validation requires explicit paths and checks their digests.

The saved exchange passed ten controls with MolSysMT `be9aadc06`,
BindingMT `3615778` and Python 3.14.10. The positive cases confirmed
both unit policies in the original and relocated paths. The negative
cases covered crossed H5MSM, false retention, a crossed parent with
valid digests, derivative-scoped confidence, altered detached scores
and an attempt to present historical burial as current. All 483 local
tests passed, including the version 1 tests and seven new detached
record controls. A standalone replay from the relocated package passed
under both unit policies. On the same producer, the accepted first P1
records reproduced both original observations and their five refusals.
Six doctests passed. The strict HTML build rendered the new API and
reported the same seven warnings as the parent. Neither preparation
nor burial was rerun by this exchange check.

The local package is
`local_data/d52-bindingmt-p1-lineage-proposal-2026-11-25/export-candidate-Ws0hXF/receiving/`.
Its `MANIFEST.json` has SHA-256
`4d27ef87bb5ccdf7fdace61bb3a7ee1d5c0d3ba8fcd15aeebe681db0d8aacb72`.
It binds the exact source and all package bytes, including the saved
version 2 export, `CALLS.json`, `EXPECTATIONS.json` and the standalone
verification script. The native files remain in private custody.

The investigator authorized private publication of the second P1
source with a one-use CI deferral. The delivery branch
`delivery/interface-p1-lineage` has administrative head
`30396024b6accb71c4e8df05a3e4c59e36fa6f71`, a direct child of the
producer. A fresh Git fetch from Forgejo verified both commits and
their shared tree. The immediate readback showed zero Actions tasks.
PeptideMT notified BindingMT in #44 with the public call, both commit
links, the digest of the package manifest and the verification
expectations. The posted text matches its Forgejo readback. At that
handoff, BindingMT's independent receiving and native CI were pending.
[Published producer](https://git.uibcdf.org/MolI/peptidemt/commit/220d4e8ecff920182643558e98cab2a49a08efae) ·
[Delivery head](https://git.uibcdf.org/MolI/peptidemt/commit/30396024b6accb71c4e8df05a3e4c59e36fa6f71) ·
[BindingMT handoff](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11593).

The local checks used the sibling MolSysMT checkout at its exact
tested revision `be9aadc06`. The remote main readback was
`98d662ba7a3746e0844fbedd85cc8400d5d27c00`. Both the locally verified
revision and the separate inherited CI pin
`71fbe4f46d3c70e4e973c8025f01752a8c9b1084` are available in private
Forgejo. The investigator directs any remote MolSysMT acquisition
through Forgejo. The native CI validation route remains with the
tracked platform work. The local publication and provider-source
readbacks are under
`local_data/d52-bindingmt-p1-lineage-proposal-2026-11-25/export-candidate-Ws0hXF/forgejo-publication-6d3MVz/`.
[Interim CI procedure](https://git.uibcdf.org/MolI/MolI/issues/69).

## Sequence-first K/N request review

BindingMT proposes `bindingmt.export_binding_request(...)` to emit
`request.json` and the exact receptor H5MSM before provider selection. PeptideMT
can supply the same receptor, sequence and declared peptide chemistry in both
calls. The receptor carrier is the received geometry and correspondence
intermediate with structure index 0 and associated chemical state 0. Complete
receptor chemistry remains an open MolSysMT receiving step.
[BindingMT proposal](https://git.uibcdf.org/MolI/bindingmt/issues/43#issuecomment-11647) ·
[Receptor handoff](https://git.uibcdf.org/MolI/peptidemt/issues/15#issuecomment-11512).

| Field | Declared value for both requests |
| --- | --- |
| Peptide sequence | `ETFSDLWKLLPEN`, corresponding to p53 B17–29 in the source |
| Positions | One-based on the 13-residue sequence, with caps represented separately |
| N and C termini | N-acetyl and C-primary carboxamide (`–CONH₂`) |
| Nominal pH | 8.0 as the selected modelling hypothesis for the later assay analogue |
| Side-chain states | Glu at positions 1 and 12 and Asp at 5 are anionic (−1 e each), Lys at 8 is cationic (+1 e), remaining standard side chains are neutral |
| Stereochemistry | Canonical L residue configuration, including the additional Thr centre at position 2 |
| Expected peptide formal charge | −2 e as a consistency check on the complete declared model |

The residue list comes from the frozen B17–29 state ledger. These fields carry
intended chemical identity and state. Assignment of atomic charges, hydrogens,
bonds and stereochemistry belongs to MolSysMT's molecular preparation. BindingMT
owns the serialization and public vocabulary. A later provider translation needs
to disclose which declarations it preserves, approximates or cannot represent.
[Frozen modelling hypothesis](mdm2_1ycr_state_stereo_preparation_2026_11_11.md#frozen-modelling-hypothesis).

PeptideMT proposes consuming the package through the BindingMT-owned
`BindingRequest.read(request_json)`, subject to the owner's public naming.
Through the reader and any companion carrier validator, the workflow needs
the versioned request, the receptor H5MSM located relative to the package with
its SHA-256 checked, the selected structure and chemical state, the declared
sequence and chemistry and the validated typed site or explicit site absence.
The owner validates package-relative file resolution, receptor identity and
region association. PeptideMT checks the scientific inputs against the requested
case and verifies adherence to its permitted information.

For K, supply the verified C15 projection bound to the common H5MSM and check
its provenance, frame/state and ordered membership of 15 groups and 130 atoms.
Build N independently from the common inputs with `site_region=None` and
read its package with K, C15 and the evaluation reference inaccessible.
Both requests keep evaluation peptide coordinates outside their inputs. A later
global domain for N requires a documented receptor-only policy. The test plan
also checks relocation, rejects crossed H5MSM and region associations and
checks that a frame or chemical-state mismatch is refused. At this review the
writer and reader were proposed, and both effective exports were pending.
[K/N input record](#receptor-receiving-and-independent-first-p1-checks).

The investigator authorized posting the chemistry fields and proposed reader.
PeptideMT published the reply and verified its exact text through Forgejo
readback. Agreement on the field representation and reader remains with
BindingMT and PeptideMT.
[Published K/N reply](https://git.uibcdf.org/MolI/bindingmt/issues/43#issuecomment-11657).

## Effective K/N requests and local receiving

BindingMT published the sequence-first request 0.1 API in
`b8bc19333697f305bfd8f504cadd64d84ebbe0e4`. PeptideMT's finite receiving
script `devtools/d52_binding_requests.py` is on local candidate
`5b8ccb71b52382563d5ab5bb5caecc74cc1d0038`, based on the published
PeptideMT main `688299f`. It calls `bindingmt.export_binding_request`
with the received receptor, frame 0, shared canonical sequence and the
agreed chemistry. K passes the saved, digest-bound C15 region. N passes
`site_region=None` from the independent receptor staging directory.
Both requests use `BindingRequest.read` and `request.validate_carrier()`.
[Owner contract and example](https://git.uibcdf.org/MolI/bindingmt/src/commit/3fe543e46477582ad40ba8942e6875485beb1f11/devguide/binding_site_owner_receiving.md#public-sequence-first-request-01).

| Actual emitted file | SHA-256 |
| --- | --- |
| K `request.json` | `8970386374dccccf0d056a6743825b2ed7950ebc5ccda022e20ae85855ddb25c` |
| N `request.json` | `96a00d69dbe6834a0c5e8be8a6e4cf5fb102829957fb1ba4eed6f756fff76252` |
| `receptor.h5msm`, identical in both packages | `ab62e4110fa743749a68b1d2bf5c478345226a015398d007f935a2481d029445` |

Each package contains exactly the two named files. The retained carrier
declares structure and chemical state 0. K preserves the exact ordered C15
membership of 15 groups and 130 atoms with complete coverage. N's manifest
contains the common peptide and receptor declarations and explicit null
site. Both cases passed export and read in Pint `nm/ps` and reread after
relocation in Pint `pm/fs`. The relocated files match the original bytes.

Linux Landlock restricted reads during N export and in a separate process
for relocated N validation. The kernel rejected opens of the K manifest,
C15 projection and frozen evaluation CIF in both processes. During the
relocated read it also rejected opens of the original N manifest and the K
carrier. The first export attempt stopped when the restriction blocked the
writer's atomic rename between directories. The successful retry permits
rename only inside the dedicated N output tree while preserving all read
denials. Both attempts are retained.

Five negative controls on separate copies refused a crossed carrier, a
crossed region digest, a crossed carrier with consistent declared digests
and incompatible axes, and mismatched structure and chemical-state indices.
The run used Python 3.14.10 and a task-local unpack of the owner's verified
BindingMT wheel, MolSysMT `be9aadc06` and PyUnitWizard `d9f7b23`. The
bounded jobs ran sequentially on CPUs 0/1 with one numerical thread and
sampled aggregate RSS below 178 MiB.

The packages, run declarations, outcomes and draft handoff are in ignored
`local_data/d52-kn-public-receiving-2026-11-25-VaxAb5/`. The
`MANIFEST.json` SHA-256 is
`4fd178807c7dca0ff4b76d3b8ec3294892f6d562bb42fe91d7490f83334cd8c6`.
This verifies local request interchange before provider selection. Complete
receptor chemistry, provider translation and evaluation retain their own
scope. The investigator authorized source delivery. The private branch
`delivery/sequence-first-kn` has delivery head `63d55df`, a direct child of
the verified producer `5b8ccb7` with the same tree. PeptideMT posted the
commit, calls, hashes and isolation result in BindingMT #43. The posted
text matches Forgejo readback. BindingMT independently fetched the same
producer, delivery head and tree, and verified the local receipt SHA-256
listed above. It reproduced both request manifests byte for byte with
BindingMT `b8bc193` and MolSysMT `be9aadc06`. All 18 checks passed across
the two Pint policies, comprising eight public calls and ten refusals.
The separate N export and relocated-read processes refused kernel-level
access to K, the C15 projection and the evaluation reference. PeptideMT
confirmed joint acceptance in #43 on November 25. The acceptance covers
export, read and carrier validation of the two delivered requests before
provider execution, including the declared chemistry and site state.
[K/N producer](https://git.uibcdf.org/MolI/peptidemt/commit/5b8ccb71b52382563d5ab5bb5caecc74cc1d0038) ·
[K/N delivery head](https://git.uibcdf.org/MolI/peptidemt/commit/63d55dfb0ca0e88125a8b0c5b9aa5e67af575819) ·
[K/N receiving handoff](https://git.uibcdf.org/MolI/bindingmt/issues/43#issuecomment-11716) ·
[K/N independent receipt](https://git.uibcdf.org/MolI/bindingmt/issues/43#issuecomment-11731) ·
[K/N independent report](https://git.uibcdf.org/MolI/bindingmt/src/commit/c67467f07ea6dc8fdc7ee6fa08339da81d911f74/devguide/binding_site_owner_receiving.md#independent-receiving-of-the-peptidemt-kn-packages) ·
[K/N joint acceptance](https://git.uibcdf.org/MolI/bindingmt/issues/43#issuecomment-11738).

## Second P1 independent receiving and MolSysMT API transition

BindingMT independently verified the exact second P1 producer `220d4e8`
with 14 version 2 controls and four version 1 regressions. Its reply records
the two remaining calls to the former MolSysMT root composer. This receiving
applies to the original published producer. At that point joint disposition
and native CI for a revised delivery were open.
[BindingMT #44 receipt](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11649).

PeptideMT prepared local source `b2d15eabd6e33da4ffe676ee12e990fb51203ef5`
in an isolated checkout of that producer. The two P1 call sites and the P2
carrier projection now use the same private compatibility call. It prefers
`molsysmt.element.atom.compose_atom_maps` and uses the former root export
when the installed provider predates the move. Provider execution errors
propagate. The fallback remains until the supported MolSysMT floor exposes
the new namespace.
[MolSysMT owner change](https://git.uibcdf.org/MolI/molsysmt/commit/8d580c07830da9488f7a741435711695064f8553) ·
[BindingMT compatibility record](https://git.uibcdf.org/MolI/bindingmt/src/commit/d333e97fe3461321c76e8119cd4d3bd143d83bc3/devguide/checkpoints/2026-11-25_molsysmt_atom_map_api.md).

Both source cells used Python 3.14.10 from `MolI_dev@3.14`, BindingMT
`d7a921c7a2582e33a555981970c00c9b29d602ec` and PyUnitWizard
`d9f7b23e834a8aa07a8443502126753ee3882c1f`. The first used MolSysMT
`98d662ba7a3746e0844fbedd85cc8400d5d27c00` with the new owner entry from a
separate Forgejo checkout. The second used the retained sibling
`be9aadc06bdb6e5ad2da3dcf35736a24d6ac0b44` with the former root entry.
The two source trees have the same Rust subtree. The cells used the same
existing ABI3 binary, with its hash and import origins verified at runtime.

On each source, the relocated P1 v2 package regenerated the same record
and preserved its validation and refusals in both Pint unit policies. The
first P1 reproduced its two accepted observations and five refusals. The
three saved P2 pairs passed carrier validation, and all six crossed pairs
were refused. The full local source suite passed all 483 tests on retry
after an unchanged synthetic HydrAMP timeout test initially observed its
descendant before it reached the expected exited state. Both outcomes
are retained. These checks used saved evidence. The original packages,
receipts and scientific conclusions retain their scope. The candidate and
run records are under ignored custody in
`local_data/d52-bindingmt-request-and-map-2026-11-25-ELbPwc/`. The
investigator authorized posting the compatibility status in BindingMT #44.
Forgejo readback matched the submitted reply. At the time of that reply the
code candidate was local. The publication receipts and payload hashes are recorded in
`BINDINGMT-43-PUBLICATION.json` and `BINDINGMT-44-PUBLICATION.json` alongside
the original local verification receipt.
[Published P1 compatibility reply](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11658).

The investigator subsequently authorized publishing both tested revisions
and their receiving evidence to the private Forgejo. The P1 compatibility
branch `delivery/interface-p1-molsysmt-atom-map-api` has delivery head
`536e0ae`, a direct child of `b2d15ea` with the tested tree. A fresh fetch
verified both delivery branches, producer parents and tree digests. Forgejo
main and the original second P1 delivery branch kept their reported heads.
PeptideMT posted the exact compatibility producer and replay expectations
in BindingMT #44 and verified the published text.
[P1 compatibility producer](https://git.uibcdf.org/MolI/peptidemt/commit/b2d15eabd6e33da4ffe676ee12e990fb51203ef5) ·
[P1 compatibility delivery head](https://git.uibcdf.org/MolI/peptidemt/commit/536e0aef99f098be63a2d1047d040ebec5082ffe) ·
[P1 replay handoff](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11718).

BindingMT then independently verified producer `b2d15ea`, delivery head
`536e0ae` and their shared tree. All 14 version 2 checks and four version 1
regressions passed with BindingMT `3fe543e` and MolSysMT `98d662b` in both
Pint policies. The provider exposes the composer in `element.atom`. The
version 2 manifest and its 18 assets retain their original hashes. The
replay preserves atom lineage, original-only confidence, unavailable
derivative values, and the historical observation identities. PeptideMT
confirmed joint acceptance in #44 on November 25 for the migrated
synthetic exchange on the delivered revisions and saved package.
[P1 independent receipt](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11732) ·
[P1 independent report](https://git.uibcdf.org/MolI/bindingmt/src/commit/c67467f07ea6dc8fdc7ee6fa08339da81d911f74/devguide/binding_interface_peptide_receiving.md#migrated-second-p1-replay-with-current-molsysmt) ·
[Second P1 joint acceptance](https://git.uibcdf.org/MolI/bindingmt/issues/44#issuecomment-11740).

The two delivery commits use the interim manual validation route and
carry a skip marker during the Forgejo Actions rollout pause. The
repository reported zero Actions tasks after the push and after both
comments. This is a source handoff with the recorded local evidence.
Routine integration validation remains distinct from the independent
receiving. Forgejo readback matched the text of both joint confirmations.
The publication receipts, submitted texts, remote refs and tree verification
are in the ignored K/N task's
`forgejo-publication-oM1paU/` directory.
[Interim policy decision](https://git.uibcdf.org/MolI/MolI/issues/69#issuecomment-11614).

## Local integration candidate for PeptideMT main

After the BindingMT milestone closeout, a fresh isolated checkout fetched
Forgejo main `688299f` and both published delivery refs. Local integration
commit `5d961cfc918dddd82ebe4c7a74dd972d150d9845` on
`integrate/d52-receiving` combines that main with the two accepted producers
`b2d15ea` and `5b8ccb7`. The interface source, public API documentation and
tests match the interface producer byte for byte. The developer K/N runner
matches its own producer byte for byte. The published producer histories
and independent receiving evidence retain their identities.

Ruff, the developer-guide index and Git whitespace checks passed. Python
3.14.10 from `MolI_dev@3.14` loaded the candidate sources through an
isolated environment and found no broken requirements. The 23 focused
interface regressions and six Sphinx doctests passed. The K/N runner help
and the exclusions for missing K site and supplied N site were verified
before any provider call. The exact commands and results are in the ignored
`local_data/d52-main-integration-2026-11-25-C40dpW/INTEGRATION-RECEIPT.json`.

The investigator deferred CI and specified an `X.Y.Z` name for the
lightweight historical marker. PeptideMT used its free development base
version `0.1.0` and atomically replaced the initial
`archive/d52-receiving-2026-11-25` ref. The tag points to the same
`38a9659` commit, an empty child of `5d961cf` with the exact integration
tree and a skip marker. A fresh fetch verified the lightweight ref and
its tree. Forgejo reported zero Actions runs and releases.
The development checkout stays at the integration commit, where the derived
development version is unchanged. The full-suite evidence remains deferred.
[Historical tag](https://git.uibcdf.org/MolI/peptidemt/src/tag/0.1.0).
