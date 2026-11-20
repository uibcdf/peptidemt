# Point 2 discussion report: fixed-sequence poses and complex-prediction providers

Status: **D52 discussion report with accepted provider-inclusive chemistry
direction and selected first pair; placement and execution remain under review**, 2026-11-11. Parent:
[PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
Reading: [point-1 recipe/intermediate](mdm2_1ycr_state_stereo_preparation_2026_11_11.md),
[earlier pose proposal](mdm2_comparative_pilot_proposal.md),
[infrastructure review](complex_prediction_infrastructure_review_2026_11_10.md),
[source/authority record](evidence/d52_point2_discussion_2026_11_11.json).

## P1-A accepted: two ordered tests — 2026-11-11

The investigator begins P1 and explicitly chooses two separate scientific tests: K with the site supplied first, then N without supplied site information. The [P1 information ledger](d52_p1_information_contract_2026_11_11.md) records the accepted P1-A decision. P1 remains partial: exact site source/list/granularity, templates/forcing/flexibility, starts, MSAs and between-test controls are pending. Next is P1-B, defining the site information for K. Neither two-test sequencing nor this documentary review supplies execution budgets or a blind-benchmark claim. This supersedes the earlier open choice about supplying a site, without freezing all information details or commissioning either test.

## Current stepwise continuation plan — 2026-11-11

The investigator requests the [detailed P1–P10 plan](d52_continuation_plan_2026_11_11.md). It separates scientific preparation available now, independent owner receiving and later specifically commissioned technical/scientific work. P1 permitted information is next; known-site/holo assistance remains a proposal. Existing chemistry and selected first providers retain their accepted scopes, with no new execution authority.

## Published owner proposals — 2026-11-11

The investigator requests three dedicated owner proposals. They are published and read back: [name/scope #108](https://github.com/uibcdf/dockingmt/issues/108), [HADDOCK3 public docking API #109](https://github.com/uibcdf/dockingmt/issues/109), and [Boltz-2 public complex-prediction API #110](https://github.com/uibcdf/dockingmt/issues/110). Both provider proposals specify general researcher APIs, with PeptideMT as one consumer, distinct scientific operations and traceable completion toward full target chemistry. They cross-reference existing #33 without changing its body or 84 comments. All three are open proposals awaiting owner triage, without assigned milestones/assignees or a new release gate. The name, exact APIs and implementation remain unaccepted; no engine/model/GPU execution follows. [Verified publication record](evidence/d52_dockingmt_proposals_2026_11_11.json).

This is the subsequent explicit publication phase. Earlier no-new-issue statements below describe their original inspection phase; their scientific/implementation limits remain. Point 1 continues waiting for its owner team.

## First pair selected; placement under discussion — 2026-11-11

The investigator agrees to HADDOCK3 and Boltz-2 for preparation. The [public-operation placement proposal](haddock3_boltz2_placement_proposal_2026_11_11.md) recommends distinct physical-docking and fixed-identity complex-prediction operations in DockingMT, consumed by PeptideMT. This supersedes the earlier open first-pair choice. Exact interfaces, owner implementation, method qualification and execution remain pending.

## Accepted provider-inclusive chemistry direction — 2026-11-11

The investigator settles the representation-policy question: **use providers
at their supported representation level and work toward predictions on the
declared chemically complete target system**. Missing native support for caps,
protonation or other chemical detail is not by itself a reason to exclude a
provider. Use full chemistry directly where supported. Otherwise receive the
prediction, document the approximation and define a traceable route to chemical
completion, suitable refinement and/or evaluation on the complete system.
[Decision/authority record](evidence/d52_provider_chemistry_direction_2026_11_11.json).

This accepts a scientific integration direction, including sequence-based or
otherwise reduced representations in principle. It does not claim every model
supports every molecule or task, or that any particular conversion succeeds.
Each concrete provider still needs applicability and technical receiving.
Specific engines, mappings, refinement/evaluation protocols and run budgets
remain to be agreed; no implementation or model/GPU execution follows.

The working flow has distinct evidence states, rather than one undifferentiated
"prediction":

1. **Declared target system:** preserve the selected complete chemical hypothesis
   and its uncertainties. For 1YCR this is the already approved capped/state/stereo
   analogue, not a newly chosen terminal or protonation model.
2. **Native provider prediction:** retain submitted representation, omissions,
   implicit/default chemistry, unmodified outputs, scores and confidence. Record
   source/checkpoint/input identities and mappings at the supported resolution.
3. **Chemically completed derivative:** use MolSysMT-owned operations to compose
   the target chemistry, with explicit removed/generated atoms, identity maps and
   recorded coordinate changes. Unsupported or ambiguous correspondence remains
   an explicit outcome; retain the native prediction even if completion fails.
4. **Subsequent refinement/evaluation:** select appropriate owner-supported
   operations and evaluate the complete-system derivative. Preserve pre/post
   structures, methods, conditions and outcomes. Chemical completion alone does
   not establish improved pose quality, affinity or biological function.

The final desired scientific endpoint is a prediction assessed on the declared
complete chemical system. A raw reduced prediction remains a useful intermediate
with its limitations. Reconstructed chemistry does not retroactively make the
provider's original input chemically equivalent to the target. Original confidence
and scores refer to their native result; new atoms, modified coordinates or
refined derivatives do not automatically inherit those claims.

MolSysMT owns molecular reconstruction/preparation and structural operations;
DockingMT owns pose providers and applicable refinement routes; PeptideMT owns
scientific eligibility, orchestration, selection and interpretation. Other
evaluation operations retain their domain owners. Implementation of point 1
continues with the MolSysMT team. No new component, universal compatibility
promise, force field or scientific acceptance threshold is adopted here.

The practical next discussion is the smallest initial provider pair and its
specific native-to-complete-system route. This policy settles the earlier choice
about allowing reduced chemical representations. The first pair is subsequently
selected for preparation; exact profiles, placement, prior information and execution remain open.

## Architecture clarification after central issue review — 2026-11-11

The investigator requests review of the existing scientific-model integration decisions. The [dedicated ownership note](scientific_model_integration_architecture_review_2026_11_11.md) retrieves MolI #84 / Praxis #18: integrate through existing owners, share technical contracts and keep folding, fixed-sequence poses, binder design and ensemble sampling scientifically distinct. MolSysSuite #62 supplies the optional-engine policy. Exact adapter placement is owner work; this report is not an order to build a new AI component or cofolding backend.

## Recommendation for discussion

The investigator selects **HADDOCK3 and Boltz-2** as the first pair for
preparation. Proposed DockingMT placement and actual scientific/runtime profiles
remain under review. Boltz-2 on one existing RTX 2080 Ti remains an unqualified
feasibility profile; AF2-Multimer/ColabFold is a later reviewed alternative.
Selection does not commission engine installation, inference or an automatic fallback.
Chemical completion and subsequent assessment are part of the accepted
integration direction. Exact refinement protocols and binder generation remain
separate later decisions.

The representation-policy decision is now accepted above: receive the native
chemical detail each provider supports and define a traceable route to the full
target system. A protein sequence does not automatically represent the selected
N-acetyl/primary-amide peptide and capped receptor. Record that approximation
and receive completion/evaluation rather than excluding the provider solely
for incomplete native chemistry. Information comparability and exact routes
still require review before execution.

Point 1 remains waiting for the **MolSysMT team**, as the investigator directs.
This report opens point-2 discussion, not implementation in MolSysMT/DockingMT,
engine installation, weight acquisition, GPU compute or a scientific campaign.

## 1. Question and distinct operations

For the fixed MDM2–p53 identities, can a received provider generate and natively
rank mapped structural hypotheses, under declared molecular representation,
prior information and sampling? First establish technical operation/replay;
then discuss a finite structural demonstration. A successful 1YCR reconstruction
is not an independent benchmark, an affinity evaluator or completion of D52.

| Operation | What it answers | Boundary for this discussion |
| --- | --- | --- |
| Physical peptide docking | Where/how a peptide conformation binds a supplied receptor, allowing declared flexibility | HADDOCK3 is the proposed first CPU candidate; a sequence-derived conformer ensemble is part of the method |
| Learned complex prediction / cofolding | Joint complex geometry from fixed sequences, alignments and optional structural priors | Boltz-2 or AF2-Multimer; both sequence identities remain fixed |
| Complex-template transfer | An interaction hypothesis from an identified related complex | Must record template exposure and transferred information; copying 1YCR's answer is not independent prediction |
| Local/hybrid refinement | Whether a supplied predicted pose improves under a declared physical model | Downstream completion/assessment is part of the accepted direction; the actual refinement method and paired pre/post experiment remain to be reviewed, separately from independent pose search |
| Binder design | New sequences/backbones selected for a target | BindCraft, RFdiffusion, ProteinMPNN, BoltzGen and the peptide-generator lists remain a separate future commission; no new sequence generation here |

The [binder shortlist](binder_model_shortlist_2026_11_10.md) and
[peptide-specialist shortlist](peptide_specialist_shortlist_2026_11_10.md)
retain those broader candidates. Their existence does not add arms to this pilot.

The earlier peptide review also identifies **PepGLAD's fixed-sequence
binding-conformation route**, and the infrastructure review covers
**DiffPepDock** separately from DiffPepBuilder generation. These are relevant
specialist pose alternatives for a later declared pocket/sampling question;
their distinct checkpoints, preprocessing and chemistry still need receiving.
They do not automatically enlarge the first two-family pilot.

## 2. Current scientific inputs and information policy

The point-1 hypothesis is fixed: observed A25–109/B17–29, nominal pH 8.0,
receptor ACE/NME, peptide N-acetyl/C-primary-amide, selected residue states and
canonical stereo. The derivative removes deposited OXT and needs a new terminal
N. Expected complete heavy inventory is 826; expected formal charge is +3 e.
These model checks do not establish that the incomplete 829-atom intermediate
has complete chemistry. It contains the native peptide pose and **must not be
used as prediction initialization or a whole-complex structural template**.

Keep three physically separate information carriers:

| Carrier | Permitted proposed use | Required exclusion / unresolved decision |
| --- | --- | --- |
| Immutable full reference and original maps | Evaluation only | No native peptide seed, template coordinates, answer-derived torsions or candidate-specific restraints |
| Receptor-only mapped preparation/template | Declared holo-assisted input | File must physically exclude the reference peptide, not depend on automatic template-chain matching |
| Fixed peptide identity/chemistry; optional approved MSA | Predictive input; physical starts built independently through MolSysMT | No reuse of the reference peptide coordinates. Initial extended/helical/PPII conformers, if chosen, are new declared sampling priors |

Call this **holo-receptor-assisted, exposed-reference modelling**. Receptor
coordinates already contain structural information. A known-site profile also
needs a frozen receptor-residue list and a stated source: literature annotation,
an independently received receptor-only prediction, or an explicitly acknowledged
reference-informed prior. No list is selected here and no native contact array
is calculated to supply an undisclosed answer. A no-restraint profile is another
choice, not automatically a blind or matched-information comparison.

MolSysMT owns molecular preparation/conformers/maps; DockingMT owns provider
operations and faithful outputs; PeptideMT owns the question, permitted
information, selection and interpretation. If receptor topography is selected,
TopoMT owns it. OpenCASTp remains pending globally and is not needed merely
to receive a declared-site input.

## 3. Shortlist, peptide evidence and limits

| Candidate | Useful complement / inputs and outputs | Peptide evidence and main limitation | Disposition |
| --- | --- | --- | --- |
| **HADDOCK3** | Prepared receptor plus independent peptide conformers and approved site/restraints → sampled/refined complexes, native phase scores and clusters | The [official peptide guide](https://www.bonvinlab.org/haddock3-user-manual/bpg/peptides.html) recommends ensembles. [Trellet et al.](https://doi.org/10.1371/journal.pone.0058769) provides peptide-specific conformational-selection/induced-fit evidence. Historical protocols and information-rich test cases do not establish current v3 performance or affinity for this capped analogue | First CPU provider candidate, after chemistry/CNS/profile receiving |
| **Boltz-2** | Fixed chains, supplied MSAs, optional receptor-only templates/constraints → complex structures and native confidence | The [primary technical preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC12262699/) describes structure/affinity training, including MHC-peptide distillation. That is not independent evidence for this flexible 13-residue MDM2 case. Small-molecule affinity claims do not transfer to peptide Kd | Conditional present-2080-Ti admission candidate; precision, caps and 11 GiB fit unreceived |
| **AF2-Multimer via ColabFold** | Fixed chains/MSAs, with explicitly admitted structural information → complex structures and native confidence | [Johansson-Åkhe and Wallner](https://doi.org/10.3389/fbinf.2022.959160) report 66/112 acceptable-or-better complexes in a historical peptide benchmark, with sampling/ranking effects. This is not qualification of current multimer-v3 parameters, caps or the present device | Alternative learned arm; useful peptide-specific evidence, still no local model receiving |
| Template transfer / later refinement | Related complex templates, or an already generated pose → transferred/refined geometry | Different starting information and search scope. Native-pose refinement can look successful without solving placement | Keep separate from the first two-arm question; no automatic extra run |

[Guan and Keating's 509-complex study](https://doi.org/10.1002/pro.70331)
examines AF2-Multimer, AF3, Boltz-1 and Chai-1, finding training-site and MSA
effects, including confident incorrect structures. It does not benchmark Boltz-2.
Its peptide-interface evidence is more relevant than general protein–protein
success rates, but length, flexibility, interface class and version still matter.
Date separation alone does not remove homologous-site exposure. 1YCR predates
the Boltz-2 preprint's reported structural-data cutoff; exact training membership
has not been audited, so do not call this an independent or unseen case.

The HADDOCK guide also links a p53–MDM2 tutorial. That is useful workflow
documentation, not independent validation: audit its input conformers and
restraints before reusing anything in our permitted-information profile.

## 4. Provider representation and staged chemical receiving

| Representation | What is known | What must be received or explicitly changed |
| --- | --- | --- |
| Physical capped molecule | The selected point-1 chemistry is defined; full preparation awaits MolSysMT #685 | Exact CNS/force-field topology, terminal/residue patches, H handling and loss/conflict policy; no engine-default protonation substitution |
| Boltz protein-chain input | [Pinned format](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/docs/prediction.md) supports modified components, covalent constraints and protein templates within stated limits | Receive exact chemistry where supported, or document the supported reduced input and its route to the full target chemistry with source/returned mappings. General modification support does not certify this capped polymer composition |
| AF2/ColabFold sequence input | Ordinary amino-acid chain input is available | Sequence-based predictions are admitted in principle as native intermediates; record caps/state omissions and receive the exact projection, mapping and full-chemistry completion/assessment route |
| Peptide typed as a non-polymer ligand | Potentially a separate atomized representation | Do not change modality to bypass a missing protein-chain contract. This is a different hypothesis/provider profile, not a validated affinity route |

Boltz's [current prediction contract](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/docs/prediction.md)
restricts its affinity request to one small-molecule ligand. The primary preprint
filters affinity-training ligands above 50 heavy atoms; our selected peptide
has 116 heavy atoms. A parser limit or successful structure prediction would
not establish this peptide's affinity applicability. **No affinity head is
included in the proposed pilot.** Reduced native representations are now allowed
in principle under the accepted direction. Report their differences, completed
derivatives and subsequent assessment separately, preserving original outputs.
A same-target endpoint does not establish identical native inputs or a matched
information/sampling comparison.

## 5. What DockingMT already supplies, and what remains unreceived

Read-only inspection uses local/remote
`uibcdf/dockingmt@7b1139178ebad827e7b433cadbb34fc0f5467dad`.
Its tracked sources are preserved; its untracked migration material is untouched.
At closeout the owner team advances its checkout to
`3fe790e005c13160b8c79eec38707e207038ba0d`. The inspected one-commit diff
changes qualification documentation/support tests, with no `dockingmt/` runtime
change. Preserve that concurrent work. Its ongoing qualification is not run or
claimed passing by this report; the runtime observations remain bound to the
inspected source above.

| Existing contract | Useful starting point | Remaining owner question |
| --- | --- | --- |
| [DockingBackend / capability validation](https://github.com/uibcdf/dockingmt/blob/7b1139178ebad827e7b433cadbb34fc0f5467dad/dockingmt/engines/base.py), [DockingProtocol](https://github.com/uibcdf/dockingmt/blob/7b1139178ebad827e7b433cadbb34fc0f5467dad/dockingmt/core/protocol.py) | Declared capabilities, resolved protocol parameters and explicit incompatibility | Inspected exports provide base and VinaBackend; no received HADDOCK3, Boltz-2 or AF2-Multimer profile for this case. Do not force cofolding into Vina/PDBQT assumptions |
| DockingResult / DockingPose / saved outcomes | Native ranks/scores, provenance, saved receiving and failures | Receive multichain predicted-receptor coordinates, frame changes, atom/group maps and original confidence files through the actual owner-supported route |
| [Score definitions](https://github.com/uibcdf/dockingmt/blob/7b1139178ebad827e7b433cadbb34fc0f5467dad/dockingmt/core/_scores.py) | Method/version/component, preferred direction and context; dimensionless or energy-per-mole semantics | Verify native weighted HADDOCK scores and confidence semantics. Do not invent kcal/mol units for a composite or treat ipTM as a common affinity score |
| MolSysMT preparation/projection/reconstruction maps | Reuse molecular operations and explicit operation domains | Receive every admitted method-specific conversion and unsupported outcome; generated/removed atoms cannot gain false source identity |

[DockingMT #33](https://github.com/uibcdf/dockingmt/issues/33) is the **broader
native-format/chemical-preparation issue**, already carrying the
[peptide-profile request](https://github.com/uibcdf/dockingmt/issues/33#issuecomment-6772377034)
and [destination clarification](https://github.com/uibcdf/dockingmt/issues/33#issuecomment-6776919557).
It is not an accepted cofolding implementation order. [#4](https://github.com/uibcdf/dockingmt/issues/4)
owns broader molecular-state/preparation decisions. Bounded searches for peptide,
HADDOCK/Boltz/cofold issues found those existing routes, not a dedicated delivered
backend. Reuse owner triage before proposing another issue. No new issue/comment
is published by this report; engineering Vina evidence does not qualify peptides.

Minimum provider dossier, before any executable pilot: exact source/runtime and
weights/terms; admitted molecular representation and maps; MSA/template/site
provenance; all resolved sampling/recycles/steps/seeds; isolated work directory;
CPU/RSS/VRAM/time/output supervision; faithful native outputs, score meaning and
ranking; refusal/failure categories and fresh saved replay. A supported CLI can
be used by an owner route; no invented public Python API or PeptideMT-local
adapter/parser/builder/scorer is required or proposed.

## 6. Destination fit, runtimes and terms

Fresh **passive local measurements** confirm twenty exposed logical CPUs,
about 60.5 GiB RAM, and three separate 11 GiB RTX 2080 Ti/compute capability 7.5.
Current headroom, driver and filesystem details are in ignored local records.
They are snapshots, not reserved capacity. The secondary data volume has room
for a bounded model cache; isolate future weights/results from historical
custody. Planned 5070/5070 Ti cards remain unreceived, and cluster nodes are
not admitted for these jobs. Three cards do not make a single 33 GiB device.

Metadata inspection of the routine Python 3.14 profile finds neither Torch/JAX
nor the three candidate engine distributions. This is metadata-only evidence,
not a search of every historical environment or an import/runtime test. Use
separate owner-qualified runtimes; do not change the shared development profile.

| Route | Published contract / terms | Inference for this destination and unknowns |
| --- | --- | --- |
| HADDOCK3 CPU | [Apache-2.0 code](https://github.com/haddocking/haddock3/blob/29a37103bb4648f3e4c3245cefa8c7ffadc1c431/LICENSE); [CNS terms](https://github.com/haddocking/haddock3/blob/29a37103bb4648f3e4c3245cefa8c7ffadc1c431/DISCLAIMER.md) separately apply. [Execution settings](https://www.bonvinlab.org/haddock3-user-manual/global_parameters.html) default to four cores and permit per-module overrides | CPU candidate without new GPU hardware. Pin CNS executable/topology/profile, set local one-core execution in every module. Case RAM/time/storage remain unmeasured; the conservative task limit is not proof of fit |
| Boltz-2 / one 2080 Ti | [MIT code and weights](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/README.md). Pinned [CLI](https://github.com/jwohlwend/boltz/blob/b1ebfc46ecf57f5414e0d1a6f9027bbb122c53bc/src/boltz/main.py) selects BF16 mixed precision for Boltz-2; `--no_kernels` disables optional kernels, not that precision | Turing lacks native BF16 Tensor Cores ([NVIDIA](https://docs.nvidia.com/cuda/ampere-tuning-guide/index.html)). Exact framework/emulation behaviour, numerical validity and 11 GiB fit are unknown. Keep a bounded feasibility candidate; do not declare impossible or silently switch to FP16/FP32. Any fallback profile needs owner review/receiving |
| AF2-Multimer/ColabFold / one 2080 Ti | [ColabFold MIT](https://github.com/sokrypton/ColabFold/blob/eb061aa6706959fdffe15e86d27ca08083d6ed8d/LICENSE), AlphaFold code Apache-2.0 and [parameters CC-BY-4.0](https://github.com/google-deepmind/alphafold#model-parameters); data/MSA terms are separate. [JAX CUDA support](https://docs.jax.dev/en/latest/installation.html) includes this device generation | Plausible alternative without making BF16 a prerequisite. Freeze compatible ColabFold/AF2 parameter/JAX/CUDA versions; hardware eligibility is not tested model execution or a memory guarantee |

The [current ColabFold guidance](https://github.com/sokrypton/ColabFold/blob/eb061aa6706959fdffe15e86d27ca08083d6ed8d/README.md)
documents roughly 128 GB RAM for its full local batch database-search route;
that does not fit this host. Prefer already prepared, provenance-bound MSAs,
or separately review a serial public-server acquisition. Sequence disclosure,
database date, server terms, pairing and crop policy must be agreed. No MSA
query was sent here. Peptide single-sequence mode is an explicit reduced-input
choice, not assumed equivalent to a homologous-context MSA.

No model RAM/VRAM/runtime was measured. Published workstation sizes and small
98-residue core inputs do not guarantee fit: caps/atomization, padding, MSA depth,
precision, compilation, recycles and parallel samples matter. No multi-node or
multi-GPU distribution is proposed for the first admission.

## 7. Two bounded technical pilots proposed for review

These are **proposals**, not running instructions or allocated budgets. Exact
provider input/topology/parameter/weight identities and stop supervision precede
execution. A reduced test receives plumbing/resources, not scientific accuracy.

| Proposal | Finite workload | Proposed outer resource envelope and prerequisites |
| --- | --- | --- |
| **T-CPU: HADDOCK3 transport/operation admission** | One admitted receptor, one independently built non-native peptide conformer, one seed, one rigid-body candidate followed by one flexible-refinement candidate; preserve all stages/native scores. No ensemble campaign | One CPU worker/thread; CPU0, no GPU; 2 GiB aggregate RSS stop, at least 8 GiB available-host reserve, 8 GiB virtual limit, at most 30 min wall/CPU and 512 MiB run output. Fit is unknown. Requires completed point 1, CNS terms/topology, approved site policy and owner-verified effective module counts |
| **T-GPU: Boltz-2 Turing admission** | One admitted two-chain representation, seed 17, batch one, three recycles, 200 diffusion steps, one sample, maximum one parallel sample, affinity off. Proposed supplied receptor MSA capped at 128 rows and peptide single sequence; only a receptor-only template, no automatic template/MSA acquisition | One named available 2080 Ti, one process/numerical thread, no DDP; proposed 8 GiB host task-RSS stop, 16 GiB available-host reserve, 9 GiB per-process VRAM stop with at least 10 GiB free before launch, 90 min wall and 512 MiB run output. These exceed existing small CPU profiles and need explicit approval. BF16/kernel/runtime, exact native representation/completion route and template-force policy remain admission decisions |

For T-GPU, exact source flags can express the listed sampling limits, but they
are not an executed/configuration-qualified profile. Weight/environment cache
sizes must be inventoried before acquisition; propose a separately bounded
cache on the secondary volume rather than unlimited downloads. The existing
8 GiB CPU address-space ceiling must not be copied blindly to CUDA: its virtual
mapping requirements need a separate reviewed policy. A CPU RSS supervisor
does not bound VRAM; receive owner-supported GPU monitoring and stop behaviour
before launch. A limit breach is a recorded admission outcome, not authority
to increase limits, change precision or switch methods automatically.

If the investigators choose AF2-Multimer instead, an alternative T-GPU profile
would use **one named multimer-v3 parameter set, one seed, three recycles,
dropout off and relaxation off**, with supplied bounded MSAs and reviewed
receptor-template information. Use it **instead of**, not automatically in
addition to, the Boltz-2 test. Its own exact runtime/chemistry/resource receiving
is required; Boltz's results or allowance do not transfer.

After technical receiving, a scientific pose study needs a new complete
sampling/ranking contract. A single conformer/sample cannot test flexible
search or selection. The earlier outer proposal of three seeds and up to five
final candidates per launch is still unapproved; underlying HADDOCK stage and
neural forward/diffusion budgets must be explicit. Equal final output counts
are not equal sampling effort or independent molecular replicates.

## 8. Evaluation and interpretation for a later structural study

| Quantity | Proposed reporting | What it does not establish |
| --- | --- | --- |
| **Structural geometry** | Peptide backbone RMSD after receptor C-alpha alignment, explicit nm; receptor deviation and coverage alongside it | Binding, affinity, independent generalization or superiority on other targets |
| **Native confidence / native score** | Keep names, native units/definitions, rank direction, pose-versus-cluster semantics and failures. Report native top-1 separately from best-within-top-5, if five actually exist | Confidence is not geometric correctness or binding probability by default; best-of-five is an evaluation oracle |
| **Experimental affinity** | Keep T1a/source specimen, chemistry, assay and units separate | Neither RMSD, ipTM/pLDDT nor a docking energy supplies a measured peptide Kd/IC50 |

Reading the saved owner T0 maps, without molecular computation, confirms **52
peptide backbone atoms** (13 each N/CA/C/O) and **85 receptor C-alpha fit atoms**.
These are a concrete proposed common evaluation domain, subject to output
coverage/mapping receiving. Exclude caps/new terminal N/removed OXT from this
backbone domain; do not silently reduce it when a candidate lacks an atom.
Use MolSysMT for selections, alignment and RMSD; never independently fit the
peptide. T0's original heavy/contact populations and acceptance remain intact.

Keep raw unrelaxed predictions separate from any later repair/refinement. A
predicted structure, a chemically usable structure and a correct binding pose
are different receiving claims. PDB B-factor fields used for pLDDT must retain
their confidence meaning rather than become experimental displacement factors.
Provider/mapping/resource failures remain failures, not biological negatives.
Reuse accepted T0 controls; add only controls for the new provider boundary.

Recommend **no scientific accuracy pass/fail cutoff for the first technical
admissions**. The earlier proposed 0.2 nm in two of three runs is still a
discussion item, not an accepted criterion. A later independent benchmark needs
chemically admitted specimens, explicit training/template/site exposure and
prespecified missing/ranking policies; this one known complex cannot supply it.

## 9. Decisions to take in the discussion

| Decision | Recommendation / open choice |
| --- | --- |
| Immediate objective | Technical provider/resource receiving, followed by an explicitly exposed 1YCR structural demonstration; not affinity or independent method benchmarking |
| Methods | HADDOCK3 and Boltz-2 selected for preparation; exact profiles, placement and execution remain under review. AF2-Multimer is a later reviewed alternative |
| Molecular representation | Accepted: use full chemistry where supported; otherwise preserve the native approximation and work toward the complete target system. Exact provider projection, mapping, completion and refinement/evaluation contracts remain to be received |
| Prior information | Agree receptor-only template use, template forcing, exact site list/source and physical starting conformers; no answer-peptide coordinates |
| MSA acquisition | Supplied archived files preferred; review peptide context, pairing, row cap and any server disclosure separately |
| Ranking / observables | Native top-1 primary; backbone RMSD/coverage separate from confidence and affinity. No result-driven threshold selection |
| Resources / execution | Review each proposed envelope and exact inner call counts; GPU use and any larger allocation require their own explicit authority |
| Component work | MolSysMT team retains point-1 implementation. DockingMT owns route selection/contracts and any future provider work; no such implementation order is created here |

**Accepted now:** the provider-inclusive chemistry direction above.
**Authorized activity now:** discuss the remaining choices and maintain the report. Point 1
remains on its owner-team wait. Existing #33/#4 requests are sufficient for
triage; no new issue, comment, source update, model import, weight download or
scientific execution occurred. Passive driver telemetry and distribution
metadata are recorded locally. D35–D36/M1–M8 and prior scientific acceptances
are unchanged. The independently evaluated D52 demonstrator remains incomplete.
