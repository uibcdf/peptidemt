# 1YCR molecular recipe and pose-provider contracts for review

**Current continuation, 2026-11-11:** [state/stereo choices and an actual incomplete intermediate](mdm2_1ycr_state_stereo_preparation_2026_11_11.md) are received under explicit investigator authority. The model includes OXT removal followed by a future new primary-amide N, receptor ACE/NME, peptide N-acetyl/primary-amide, pH 8.0 and the selected residue/stereo baseline. Full owner chemistry and peptide completion remain pending. Point 2 now has a [separate discussion report](mdm2_pose_provider_discussion_2026_11_11.md); provider execution stays held. The dated proposal below preserves its earlier options and limits.

Original proposal status, before the later point-1 selection: **concrete D52 preparation proposal; chemistry/provider execution not
commissioned**, 2026-11-10. Parent:
[PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
This extends the [input-profile preparation](mdm2_input_profile_preparation.md)
using current source/issue inspection and existing saved T0 metadata only.
No molecular system was newly prepared, parsed for a new geometry question,
chemically assigned, repaired or passed to an engine.

## Exact case and permitted information

Retain 1YCR revision 1.5, model identifier `1`, native structure index `0`,
coordinate SHA-256
`03f62994ea1ff55d98c0d9d835b706319e523367fce56d9deb51b850c83e47a8`.
The saved MolSysMT T0 maps identify receptor chain A with 85 observed groups /
705 heavy atoms and peptide chain B with 13 groups /113 heavy atoms. Reading
the saved JSON maps, without recalculating molecular geometry, locates observed
author-numbered endpoints A:Glu25–Val109 and B:Glu17–Asn29; these are source
labels, not a terminal-detection algorithm. The source-described constructs
extend beyond these observed fragments. No missing segment is commissioned.

Separate three carriers: immutable full-source/reference coordinates and maps;
receptor-only structural information admitted as a holo-assisted template/site;
and fixed peptide identity without its native pose. Reference peptide coordinates
are evaluation-only. No native peptide seed, template, motif coordinates or
restraint may pass into the candidate pose operation. A receptor-site residue
set still needs an explicit scientific definition and information provenance;
it is not automatically obtained from native contacts.

The 818-atom source has no explicit H, incompletely declared charge/stereo and
partial connectivity. The earlier no-heavy-name-gap comparison against residue
templates **did not assess terminal OXT or docking readiness**. Preserve that
accepted result rather than repeating it or enlarging its claim.

## Available owner operations and their boundaries

Static local inspection used MolSysMT
`9df62445e49a1e268cf4c13d1ebbdd06b2088674`; read-only remote-main inspection
identified `5d8dae0da5893c037bb2541f6a2cfa48c2bdfdc1`. Neither replaces the
T0-qualified `ed09f64539a5af6c1dbe9bd352c7ef65dcd4a7a6` composition.
Current source capability is not installed case qualification. Relevant owner
paths at the inspected local source are linked below.

| Available contract | Preconditions / outputs | What it does not decide |
| --- | --- | --- |
| [`physchem.get_peptide_chemical_template`](https://github.com/uibcdf/molsysmt/blob/9df62445e49a1e268cf4c13d1ebbdd06b2088674/molsysmt/physchem/get_peptide_chemical_template.py) | Explicit residue-state names, N-terminal `ammonium`/`amine`, C-terminal `carboxylate`/`carboxylic_acid`, optional declared disulfide pairs → coordinate-free linear-peptide chemistry including OXT and stored H counts | No automatic pH, coordinates, caps/cycles/general modifications or declared residue stereo. `HIS` requires a specific supported state such as HID/HIE/HIP |
| [`physchem.assess_chemical_template`](https://github.com/uibcdf/molsysmt/blob/9df62445e49a1e268cf4c13d1ebbdd06b2088674/molsysmt/physchem/assess_chemical_template.py) and [`apply_chemical_template`](https://github.com/uibcdf/molsysmt/blob/9df62445e49a1e268cf4c13d1ebbdd06b2088674/molsysmt/physchem/apply_chemical_template.py) | Declared template/provenance and exhaustive template→source atom correspondence; explicit `require_same_graph` or `complete_from_template` policy and optional context → assessment or independent system with compatible missing assignments/bonds completed | No implicit atom matcher, new coordinates, conflict overwrite or undeclared chemical-state inference. Extra terminal atoms need their own mapped operation; identical existing heavy names are insufficient |
| [`chemical_states.get_peptide_termini`](https://github.com/uibcdf/molsysmt/blob/9df62445e49a1e268cf4c13d1ebbdd06b2088674/molsysmt/chemical_states/get_peptide_termini.py) | Stored backbone chemistry, full-chain context, `on_ambiguous='raise'` available → label-invariant endpoints or explicit ambiguity/refusal | No bond reconstruction from numeric IDs or coordinates, no protonation/stereo inference. The partial source graph must first satisfy the query's chemical preconditions |
| [`build.add_missing_terminal_cappings`](https://github.com/uibcdf/molsysmt/blob/9df62445e49a1e268cf4c13d1ebbdd06b2088674/molsysmt/build/add_missing_terminal_cappings.py) | Explicit terminal choice on supported context → independent system, OXT/optional ACE/NME addition with original heavy coordinates retained | New chemical fields can remain unknown/partial. Its inspected signature supplies no detached `return_report`; identity/mapping completeness must be received, not assumed. Default pH/ID behaviour is not a scientific prescription |
| [`build.add_missing_hydrogens`](https://github.com/uibcdf/molsysmt/blob/9df62445e49a1e268cf4c13d1ebbdd06b2088674/molsysmt/build/add_missing_hydrogens.py) | `mode='fixed_chemical_state'`, `engine='RDKit'`, `pH=None`, single declared supported state/structure and valence/bond/H-count assignments → H addition with `return_report=True` and owner maps/history | No heavy-atom conformer/refinement or general pKa prediction. The alternative pH mode is not equivalent to a reviewed residue-state list. Multi-component composition requires actual receiving |
| Existing correspondence/CIP/source-preserving tools | Owner-declared graph/identity/stereo information → mappings or assessments within supported contracts | No PeptideMT-local graph assembly, name matcher, stereochemical guess or molecular-file parser is justified by an unresolved composition |

These pieces support a serious owner-led recipe; there is no evidence that all
composition routes are absent. There is also no executed proof that this exact
partial source, added terminal atoms, declared stereo and H route compose
without an additional owner capability. In particular, do not assume an
OXT-containing complete template is immediately bijective with a source lacking
OXT, or that terminal detection can repair its own missing graph preconditions.

## Current issues and precise remaining owner questions

Issues and their comments were read on 2026-11-10; no new issue or comment was
published during this documentary phase.

| Existing issue | Current disposition / question to reuse |
| --- | --- |
| [MolSysMT #558](https://github.com/uibcdf/molsysmt/issues/558) | Initially open; subsequently **delivered/closed** at `20054c5e2`. [Selected source-level map/history receiving passes](mdm2_1ycr_recipe_receiving_2026_11_10.md); complete real-case chemistry remains separate |
| [MolSysMT #685](https://github.com/uibcdf/molsysmt/issues/685) | Open, accepted design/backlog: explicit caps and stereochemical reference construction, including additional centres. Existing template/CIP/correspondence pieces are the starting point; no factory delivery promised |
| [MolSysMT #686](https://github.com/uibcdf/molsysmt/issues/686) | **Closed/fixed**, owner receipt `da45bb569`, regression `test_get_peptide_termini.py`. ID-invariant stored-backbone recognition is available; this is not a remaining open bug or qualification of the 1YCR graph |
| [MolSysMT #447](https://github.com/uibcdf/molsysmt/issues/447) | Open identity/exposure annotation boundary for later benchmark receiving; do not equate sequence similarity with chemical identity |
| [DockingMT #33](https://github.com/uibcdf/dockingmt/issues/33) | Open peptide-profile/cofolding boundary. Need provider-supported inputs, transformations/maps, configuration, native score semantics, outputs and explicit unsupported/refusal outcomes |

The inspected DockingMT source at
`00415b15e16093dfa57d8eb1b492b980cf5f38a7` exports the backend base and Vina
family. Concurrent qualification changes in its checkout were preserved.
There is no received HADDOCK3, FlexPepDock or cofolding operation for this case;
Vina/small-ligand evidence does not transfer. This is a provider contract gap,
not authority to add a local adapter to PeptideMT or promise an owner API.

## Proposed molecular prescription, still requiring scientific decisions

Recommend the **observed-fragment view** as the smallest first technical case;
keep the full construct relation as an explicit limitation. The following are
review options, not filled-in execution parameters.

| Field | Concrete proposal / choice | Acceptance question still outstanding |
| --- | --- | --- |
| Fragment boundaries | Use the frozen observed A/B groups and source maps; no missing-loop/construct reconstruction | Approve these artificial fragment endpoints as a model, distinct from solution constructs |
| Terminals | First consider free-fragment ammonium/carboxylate termini for each chain; keep neutral free termini or explicit caps as separate hypotheses | Which terminal model is scientifically intended? OXT is additional heavy geometry if absent; caps add different chemistry and may require #685 support |
| Environmental model | A stated nominal pH (e.g. 7.4 as a modelling convention) plus an explicit per-residue state table, **not an inferred assay condition** | Approve pH/state policy or choose a different one; pH alone does not specify every residue state |
| Residue states | Review standard acidic/basic residue states, neutral thiol/tyrosine and histidine tautomers explicitly; saved receptor maps contain His73 and His96 | HID/HIE/HIP at each histidine remains unresolved. No automatic pKa/tautomer selection, new disulfide or residue substitution |
| Stereo | Preserve source polypeptide(L) evidence, request owner-supported explicit assignments and CIP assessment, retaining unknowns | Source polymer class is not an atom-level stereo table. Cys77 and Ile/Thr centres need correct handling; “all L = all S” is false. No coordinate inversion is authorized |
| Heavy atoms / bonds | Preserve observed heavy coordinates; separately declare missing-bond template completion and any OXT addition, with generated-atom provenance | Receive a supported map-aware order satisfying graph/template/terminal preconditions, or explicit unsupported outcome; no silent connectivity repair |
| H geometry | After declared chemistry is complete, prefer the owner fixed-state H route with a report; no heavy minimization in preparation | Receive component-wise mapping, naming, generated-H parent links and recombination via MolSysMT, not local assembly |
| Force field / patches | Provider must name exact topology/parameter/terminal patches and any conversion of the declared state | Resolve disagreement rather than accepting the engine's default protonation/neutralization |
| Cofolding representation | Protein-chain sequence with explicit source-group correspondence, plus only approved receptor information | Receive terminal/state/stereo representation limits. If it cannot encode the physical input state, use a separate method stratum; do not claim chemically identical inputs |

No numeric charge or H-count table is fabricated from missing source fields.
No operation is executed to settle a scientific choice. Free termini are a
possible technical-fragment hypothesis, not a claim about the original specimen.
The capped/full-construct alternatives remain visible rather than silently
normalized away.

## Reviewable owner-led sequence of work

1. Investigators decide the fragment/terminal/pH/residue/stereo hypothesis and
   permitted receptor-only information. Freeze the complete prescription and
   exact source/profile identities before changing molecular data.
2. MolSysMT receives a **map-aware composition plan**: source/context/template
   correspondence, missing-graph assessment, endpoint recognition, separately
   admitted terminal heavy addition, declared assignments/stereo, then H addition
   where supported. The actual order must satisfy each API's preconditions;
   it is not a promise that a particular untested call chain already works.
   Any ambiguity/conflict/unsupported state stops with an owner outcome.
3. For every executed transformation retain old→new and generated-atom maps,
   source/template/parameter hashes, state transitions, warnings/refusals and
   preserved original-heavy coordinates. New atoms never become part of the
   deposited reference. Receive these contracts with controlled inputs before
   a separately authorized real preparation; do not repeat T0 geometry tests.
4. DockingMT receives one exact provider profile, isolated runtime and faithful
   saved result: admitted input identities/maps, method-specific sampling and
   failures, native coordinates/score names/units/ranks/confidence, transformation
   history and replay. Unknown confidence/chemistry is explicit. A supported
   CLI is sufficient in principle; invented public Python methods are unnecessary.
5. PeptideMT freezes the scientific comparison and observables using those owner
   contracts. The [resource/method review](complex_prediction_infrastructure_review_2026_11_10.md)
   proposes a CPU physical baseline, a present-Turing cofolding candidate and
   later specialist/new-GPU options. Review chemistry, priors, MSA acquisition,
   weight/data terms and resource envelopes before admitting a pilot.

The present authorized next step is documentary resolution of those choices,
using the existing issues. New molecular operations, engine installation,
weight acquisition, model/GPU execution, a peptide-Kd endpoint and sequence
generation are not authorized by completing this proposal. Existing T0/T1a,
AMP acceptances and D35/M1–M8 remain unchanged.
