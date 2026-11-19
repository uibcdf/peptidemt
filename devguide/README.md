# PeptideMT design guide

[Issue tracking](ISSUE_TRACKING.md) records the internal tracker,
GitHub issue mappings and recovery status.

Updated: **2026-11-10**. This is the maintained design source of truth.
It supports scientific discussion rather than replacing it with a completed
specification. The bounded W1 core is implemented; one installed Macrel CPU
bundle is accepted for exploratory assessment/ranking under D37, with its
recorded scientific limits and exact execution evidence retained. The provisional
[user documentation](../docs/index.md) follows the suite component conventions.

## Reading path

**Current transfer instruction:** [GitHub source synchronization and private ZIP](migration_transfer.md).
The investigator now authorizes publishing the reviewed PeptideMT source to
leave this clone clean/synchronized, with non-GitHub data and fork worktree state
in a private ZIP. Raw `.git` copying is unnecessary; the ZIP's manifest and
placement instructions preserve what cannot be recovered from GitHub.

**Resuming on another machine:** start with the
[2026-11-10 migration checkpoint](migration_checkpoint_2026_11_10.md).
It gives the completed work, actual authority, open questions, exact local
source/worktree identities, non-Git evidence custody and the first destination
steps. The latest hardware measurements describe the old/source machine;
the intended destination has not been measured. A fresh GitHub clone alone
does not contain the present uncommitted work or local HydrAMP commits.

Latest continuation: [current-node/five-node feasibility](mdm2_node_feasibility.md)
and the [1YCR input-profile preparation](mdm2_input_profile_preparation.md)
separate CPU work we can start from later GPU qualification. A new bounded
read-only MolSysMT coverage inspection uses about 201 MiB; it does not qualify
docking chemistry or a model. The investigator reports five similar nodes,
with two 5070 Ti and three 5070 planned across them. Only this node was measured;
the GPU route and the proposed chemical/scientific pilot remain unaccepted.
The investigator subsequently corrects the hardware referent: those measurements
are source-machine evidence, not specifications of the migration destination.

Latest preparation: the [BindCraft–MDM2 source review](bindcraft_mdm2_source_review_2026_11_10.md)
now receives the actual ACS supplement and NLM article text, preserving specimen,
endpoint and reproducibility limits. The [fixed-peptide pose-pilot proposal](mdm2_comparative_pilot_proposal.md)
separates known-reference structural evaluation from the unresolved experimental
affinity arm and later generation. It remains proposed; no model or molecular
execution, chemical recipe or new geometric criterion is accepted by preparing it.

Current scientific discussion: [protein–peptide docking and binder-design
alternatives](peptide_protein_binding_survey_2026_11_10.md), requested on
2026-11-10 before starting docking. It compares classical docking, cofolding
and generators, including the directly relevant short-peptide BindCraft/MDM2
study. Recommendations and T1b remain unaccepted; no new engine or chemistry
has run. Prior qualified cases retain their exact scopes.

Current target-directed work: [D52 preparation](target_directed_demonstrator.md),
[experimental evidence/provider review](target_directed_evidence_review.md) and
[proposed T1a reported-evidence contract](mdm2_t1a_proposal.md). The review identifies
existing owner tools and a finite historical source; T1a implementation and a
new peptide evaluator remain separate. D53's [approved T1a work](mdm2_t1a_work_order.md)
now has [actual receiving/replay qualification](mdm2_t1a_qualification.md):
22 artificial tests, one source receiving and a fresh saved-data inspection.
The original proposal is retained as reviewed history. Preserve the [completed T0 scope](mdm2_t0_qualification.md).
The [bounded evaluation-method review](target_directed_method_review.md) records
current candidate-source, chemistry, licensing and validation limits separately
from the unchanged T1a proposal; no docking/model execution is qualified by it.
The [2026-11-09 provider refresh](target_directed_evidence_review.md#provider-refresh-on-2026-11-09)
records new DockingMT reference evidence, the still-bounded MolSysMT contracts
and current source availability. The subsequent D53 approval supersedes T1a's
earlier review hold for the bounded data-only work.

The next [T1b molecular-admission proposal](mdm2_t1b_proposal.md), 2026-11-10,
defines a bounded source/chemistry eligibility step and the later pose/affinity
questions. It remains proposed. MolSysMT has acknowledged #685 into its backlog;
no delivered capped/stereochemical factory or qualified DockingMT peptide profile
is inferred. No new method or molecular case has been executed.

The dated [2026-11-04 scientific software audit](audit_2026_11_04.md) records the
HydrAMP/integration assessment and its limits. The subsequent
[PeptideMT-focused audit](peptidemt_scientific_audit_2026_11_04.md) maps the
library's primary scientific goals to implemented capabilities, evidence gaps
and prioritized improvements under [#33](https://github.com/uibcdf/peptidemt/issues/33).
The investigator has now commissioned the reviewed plan's first implementation
cycle. The earlier audit recommendations retain their stated scientific limits.
Audit revision 2 adds controlled API probes, a quantitative saved-pool analysis
and a confirmed malformed-receipt diagnostic defect under
[#34](https://github.com/uibcdf/peptidemt/issues/34), without executing models.
The [continuation plan](continuation_plan_2026_11_04.md) combines the audit's
priorities with resumed artificial analogue work and full HydrAMP modernization.
Plan revision 2 defines a bounded first cycle, actual dependencies and a separate
PeptideMT redesign-workflow milestone after provider qualification.
Current first-cycle outcomes are the [artificial A1 candidate](hydramp_analogue_A1.md),
[worked AMP report](amp_worked_report_2026_11_04.md),
[comparison proposal](amp_comparison_brief_2026_11_04.md) and
[analogue receiving brief](hydramp_analogue_receiving_brief.md). The receipt
diagnostic fix is delivered locally under #34. Real A2 and new consumer scientific
execution remain separately reviewed; the original pause record is historical.
The [executed analogue A2 comparison](hydramp_analogue_A2.md) consumes its separately
approved 42-evaluation CPU budget. Tokens, joint improvement decisions, ordered
results and repeats agree; the unchanged probability diagnostic fails. Saved
analysis additionally exposes standalone AMP comparisons sensitive to batch
context near ties. D44 now [accepts the exact dev5 route for experimental analogue
proposals](hydramp_dev5_acceptance.md), preserving those limitations. The
[consumer redesign contract](hydramp_redesign_work_order.md) is now approved
under D45. Its [implemented R1/R2 outcome](hydramp_redesign_implementation.md)
adds data-only receiving, an owner codec and an isolated analogue route with
259 source/101 installed tests and 21 artificial network evaluations. The
[real R3 case](hydramp_redesign_R3_qualification.md) now executes its separately
authorized 27 evaluations once with exact receiving/replay. One candidate improves
native HydrAMP scores but scores worse than its parent under Macrel. Technical
receiving passes; scientific usefulness remains unqualified and the allowance
is exhausted. Eight model-free operator guards preserve authority and budgets.
The subsequent [scientific comparison protocol](hydramp_scientific_comparison_protocol.md)
is a review proposal under HydrAMP #3 / PeptideMT #32: data/exposure/chemistry
qualification first, then separately reviewed fixed-input and analogue pilots.
Its proposed endpoints, similarity policy and sample sizes are unapproved;
no independent cohort, equivalence margin or fresh model budget is asserted.
The [preparation receipt](evidence/hydramp_scientific_comparison_protocol.json)
records source inspection, the finite MolSysMT probe and remaining review gates.
The subsequent [C0 data audit](hydramp_C0_data_audit.md) verifies thirteen
archive/starter file identities and exact source-pool overlaps. Deep_AMP's
thirty functional designs exceed the current 25-residue route; the original
HydrAMP measured panel retains its documented C-terminal amide annotation and
requires a reviewed chemical-entity/model-view relation. No independent cohort,
changed admission rule or new model execution is qualified.
The investigator now approves the finite historical chemistry/model-view
relation and ATCC 25922 scope under D46. The current
[model-free work order](hydramp_historical_work_order.md) records that authority,
data obligations and controlled-fixture design. The investigator subsequently
commissions its [data-only implementation](hydramp_historical_data.md): 38
controlled tests and actual receiving/autonomous saved replay pass, with zero
native model inputs/calls. Model work remains separately uncommissioned.
The [proposal v1](hydramp_historical_view_proposal.md)
retains its pre-approval bytes. All 42 observations and repeated values remain
separate; the D46 receiver makes no class-label or independent-case claim. General admission
and exhausted model allowances remain unchanged; C0 is still partial.
The subsequent [endpoint review](hydramp_historical_endpoint_review.md) traces
the complete published MIC aggregate to logged molar GRAMPA values, exposing a
unit discrepancy with the article's training description. Its distinct
historical reported-activity endpoint and paired ROC-AUC policy are now approved
under D47. The [implemented comparator](hydramp_historical_evaluation.md) retains
42 observations, uses 38 stable groups (12 active / 26 inactive) for the primary
summary, and reports both shared-class scenarios for the ambiguous group.
32 artificial-score tests plus the reporting check pass; guarded actual-source
preparation and synthetic saved replay also pass. These are statistical controls,
not model performance. The proposal keeps its exact pre-approval bytes. Native
inputs/model calls remain separately uncommissioned; no mass/unit conversion or
receiver/source-label change occurs.

The next [real-score receiving and execution work order](hydramp_historical_real_work_order.md)
is now prepared for review. Static source/artifact/metadata checks identify the
exact original and dev6 routes; the modern public API necessarily computes AMP
and MIC together. The proposal uses MIC as its sole scientific endpoint, with
39-row primary/repeat contexts and fixed 20+19-row batch diagnostics, totaling
12 proposed neural evaluations. No model is imported/loaded/run and no native
input or learned-score receiver is implemented by this preparation. Contract
implementation and later exact host/call authorization remain separate gates.

The [D48/D49 implementation checkpoint](hydramp_historical_real_implementation.md)
contains separate learned/control receiving, guarded native composition and
exclusive attempt accounting. Preserve the original D48 startup failure and
successful modern encoding. Under the investigator's D49
[standing execution delegation](evidence/shared_host_execution_delegation.json),
two bounded original-only attempts diagnose isolated-site startup metadata and
then qualify the original codec. The paired owner-produced values agree for
all 39 groups; their native int32/int64 representations remain distinct. The
data-only plan froze both inputs and current code with zero neural evaluations.
Routine bounded continuation within the approved scope uses recorded D49
authority without another per-run permission round; scientific contracts persist.

The subsequent [fixed real comparison](hydramp_historical_real_comparison.md)
now completes in twelve charged evaluations. Primary ROC-AUC is 0.653846 for
both versions; all 741 pair relations across the 39 groups agree despite small
FP32 score differences. Repeats match exactly. Splitting batches changes four
original values by at most 1.19209e-7, without rank/AUC changes; modern values
remain identical. Model-free replay and cache-tamper rejection pass. This is
finite MIC-head agreement on a selected historical panel, with unresolved
training/selection exposure and chemistry/assay limits, not general equivalence,
independent validation, generation validation or new scientific acceptance.

The [external-data gap review](hydramp_external_data_readiness.md) now identifies
a concrete later-source candidate: 35 sequence-view-compatible AMP-Diffusion
peptides, with zero full-string overlap against the thirteen retained corpora.
Their E. coli data use ATCC 11775 and µM, with incomplete chemistry/assay
metadata; none supplies the unchanged ATCC 25922 endpoint. AMPSphere also
requires a different assay/selection interpretation. No independent cohort,
new endpoint, labels or model execution is qualified by this model-free audit.
Primary-table verification and a reviewed external-assay question precede any
later cohort; current C0 remains partial. Product review remains separate.

The [current independent-product review](hydramp_product_readiness_20261105.md)
now verifies nine dev6 runtime modules against the wheel/installed profile,
maps sixteen public exports and preserves the original implementation/licence.
Owner documentation now distinguishes current capabilities from dev3 history.
That review changes no runtime or packaging bytes. The subsequent consolidation
below supplies a source/package baseline; an independent result/workflow contract
remains product work under HydrAMP #4. No new scientific acceptance or public
installer is claimed.

The [consolidated baseline](hydramp_product_baseline.md) is now locally committed
on an isolated owner branch as private dev7, preserving all nine dev6 runtime modules.
Directory/source-archive builds produce an identical wheel; a fresh controlled
installation without PeptideMT passes seventeen codec-only checks with zero
neural evaluations. Package presentation/profile/source artifacts are bound
to exact hashes. Historical private receipts stay outside the committed source.
The separately authorized local commit is
`a77baff9de97e8ab4ae101b9b0c79122dea22ce3`; its tree matches the reviewed preparation
exactly. There is no push or release.

The later [clean public-dependency installation](hydramp_public_installation.md)
retrieves and hash-verifies all seventeen locked base/test wheels, then installs
them offline with the private dev7 wheel in a fresh Linux/Python 3.14 environment.
Native dependency checking passes for eighteen distributions; seventeen installed
codec-only tests pass with zero neural evaluations or learned-asset reads.
Public HydrAMP distribution, clean public build-toolchain qualification and
other platforms remain separate. Independent result/provenance design under
#4/#32 remains the next product question, not an already accepted new API.

The investigator now approves the
[independent generation-result contract](hydramp_result_contract.md) under D50.
Its [isolated implementation](hydramp_generation_result_implementation.md)
adds owner profile/save/read, a light vocabulary/import boundary and explicit
optional Recorda/Ackredit adapters in private dev8. The initial 47 source
controls pass across the retained run/retry and five actual SDK controls pass.
The resumed qualification now passes all 52 final source controls, 52 exact
installed-wheel controls and five actual SDK controls with zero neural evaluations.
The wheel reproduces from its sdist; all fourteen installed runtime modules and
native dependency closure verify. Private dev8 source is consolidated by separately authorized local commit
`6a3ff905635a4bd744854cd540f8513916aa99f0`; the
[commit receipt](evidence/hydramp_dev8_local_commit.json) verifies the reviewed
21-path tree and clean owner worktree. The [final source review](hydramp_dev8_source_review.md)
corrects the stale owner product map and documents the unchecked direct dataclass
constructor. Scientific acceptance and all broader work retain their scope;
no push, merge or publication occurs.

The subsequent [constructor-invariant correction](hydramp_result_invariants.md)
now qualifies private dev9 on a separate uncommitted branch: 73 source and 73
exact installed checks, five actual SDK controls and actual dev8-archive cold
reading pass. Direct construction/replacement enforce the same schema and
immutable snapshots; the clean dev8 commit and all accepted resources remain
preserved. No new model execution, Git action or scientific acceptance follows.

The [final dev9 source review](hydramp_dev9_source_review.md) now prepares the
exact twelve-path local commit without further source changes or qualification
runs. Separately, [the MDM2 structural-reference proposal](target_case_mdm2_reference_proposal.md)
completes the bounded target-case feasibility analysis under #33. It recommends
an investigator decision on a narrow reference-preparation stage; target-aware
design, peptide docking and biological effectiveness remain unqualified.

The [concrete MDM2 T0 order](mdm2_t0_work_order.md) now specifies a proposed
observed-atom reference, receptor-fitted geometry controls, explicit numerical
criteria, source-profile admission and resource bounds. D51 now approves this finite
implementation/execution scope; profile/source admission and actual results
remain separate gates. See the [authorization](evidence/mdm2_t0_authorization.json).
The D50 lightweight reserve exception is not silently transferred to this case.
The [T0 qualification](mdm2_t0_qualification.md) now passes exact isolated
profile/source receiving, 29 real three-view geometry checks, saved inspection
and 15 selected artificial/process regression tests. The
[earlier checkpoint](mdm2_t0_implementation.md) retains the interrupted attempts.
The current scoped host reserve/task RSS stop is 4/2 GiB; neither T1 prediction
nor biological utility follows from this one-reference geometry result.

D52 now commissions the [target-directed demonstrator preparation](target_directed_demonstrator.md):
experimental evidence, provider capabilities and a reviewable concrete T1 study,
with no automatic model/chemistry/generation approval.

For implemented W1 tools, see [sequence inputs, saved results and selection](w1_core.md).
The core works without Macrel. The [W2 native boundary](w2_macrel.md) uses
in-memory inputs and MolSysMT transport. The [W3 assessment](w3_assessment.md)
records the actual native execution, exact comparisons, limits and saved replay.
The [acceptance record](increment_1_review.md) records the investigator
disposition and bounded bundle under D37. Central #152 receiving is complete.
FASTA ingestion now delegates to MolSysMT's source-preserving development API;
in-memory inputs and saved-result replay remain independent of that provider.
The [W3 preparation](w3_qualification.md) records candidate bytes, upstream
fixtures, optional scientific attribution and proposed host execution bounds.

The [nonexclusive generative-resource survey](generative_resource_survey.md)
extends the inventory beyond HydrAMP/PLUM, including AMP, CPP/ACP, chemistry and
search resources. It records inspected source/asset/runtime limits and proposed
qualification priorities; it does not commission all listed integrations.
The [scientific-resource catalogue](tools_catalog.md) records the implemented
organization: three resource-type categories, one discussion per resource and
independent family/role labels. All nineteen discussions are retained; fourteen
cards are labelled and five indexes provide filtered navigation. The
[reorganization receipt](evidence/discussion_reorganization.json) verifies retained
identities, unchanged card texts and thirteen actual search views. The investigator
has completed the category configuration; API-verified names/slugs, renamed forms
and corrected index filters are recorded in the
[configuration closeout](evidence/discussion_category_closeout.json).
The investigator has confirmed visual form validation; optional index pinning
remains unverified. For curation, start with the catalogue's
[routing rules](tools_catalog.md#where-each-conversation-belongs) and
[label vocabulary](tools_catalog.md#labels-and-reviewed-scope).
The first [AMP resource cards](amp_resource_cards.md) reuse existing exact
evidence. The [bounded CPP survey](cpp_resource_survey.md) adds source-pinned
generation, classification, uptake/escape and data resources with explicit
receiving limits; it introduces no scientific execution or new dependencies.
Their fourteen resource conversations are published and linked from the existing
family/data indexes; [publication evidence](evidence/resource_card_discussions.json)
retains the exact card and index body hashes.

The 2026-11-03 [OmegAMP follow-up](omegamp_review.md) reuses its existing resource
conversation. The [peptide-design challenge watchlist](peptide_design_challenges.md)
adds AMP Challenge 2027 as a future participation-review opportunity under the
existing Datasets and Benchmarks index. Source intake changes no scientific
commission or execution authority.

The [increment-2 qualification/disposition](archive/qualify_hydramp_increment_2.md)
is resolved under D41: the [exact modern HydrAMP resource is accepted for
experimental AMP generation](hydramp_dev3_acceptance.md). Future consumer work
is owned in [#32](https://github.com/uibcdf/peptidemt/issues/32) and its
[active record](pending_proposals/hydramp_scientific_followup.md). Earlier
preparation checkpoints below remain historical. The [H0–H1 review](hydramp_environment_review.md)
now records a successful locked isolated installation and guarded native imports,
with eight explicit native metadata discrepancies from the official starter's
inference profile. The investigator-authorized local fork packaging now reduces
those to three modlAMP-only discrepancies, with an unchanged scientific source
tree and successful isolated build/install/import checks. Its local, uncommitted
state and producer evidence are recorded in the
[handoff](evidence/hydramp_fork_packaging.json). That packaging milestone loaded
no model; its deployment-profile limitations are preserved. The subsequent
checkpoint comparison received separate bundle/use and host/call authorization.
The investigator now commissions a native PyTorch inference port under D39.
The [port review](hydramp_pytorch_review.md) records the separate local worktree,
isolated Python 3.14 CPU candidate and synthetic mathematical checks. Real
checkpoint probability fidelity and full native-result/consumer integration remain pending.
The [real-checkpoint comparison](hydramp_pytorch_comparison.md) now records six
authorized evaluations within the 4 GB task budget, peaking around 0.5 GiB RAM.
PCA, exact tokens/strings and native heads pass on twelve rows; decoder
probabilities fail the unchanged tolerance. No automatic retry or scientific
acceptance follows; decoder localization and full integration remain pending.
The [decoder intermediate diagnostic](hydramp_decoder_trace.md) has completed
two approved forwards: instrumentation leaves both endpoints bitwise unchanged,
and the earliest observed numerical difference is already in the GRU. A separate
[joint-product GRU candidate](hydramp_gru_candidate.md) passed twenty-nine
artificial-weight tests but failed its separately approved real forward too.
The [independent NumPy/float64 reference](hydramp_numeric_reference.md) completed
its separately approved two-forward diagnostic on 2026-11-02. Both formulations
agree to approximately 4e-14 in probabilities; native and port float32 errors
against that reference are similar and all 300 tokens match. The later D40 decision accepts the observed deviation only on these twelve
inputs for continued dev0 qualification; no threshold is relaxed and the complete
generator is not qualified.
The [limited acceptance record](hydramp_behavioral_acceptance.md) adds
unchanged saved-score ordering and four bitwise-matched raw RNG fixtures, plus
the remaining prospective qualification cases. D40 accepts its finite-fixture
disposition; broader scientific acceptance and fresh model execution remain pending.
A separate [generation candidate](hydramp_generation_preparation.md), dev2 built
on dev0, now composes sampling, numeric PCA, original-token scoring and native
result views. Its exact installed wheel passes 74 artificial tests. The descriptor
provider is explicit and unqualified in Python 3.14; real execution and complete
PeptideMT integration remain pending.
The [original-resource inventory](hydramp_upstream_test_resources.md) identifies
published data, saved results and evaluation notebooks for candidate regression
fixtures, with method/configuration and training-scope limits explicit.
The [full native/modern comparison](hydramp_full_comparison.md) executed its
separately approved 22 network evaluations on 2026-11-03. All 900 tokens, 36
paired strings/occurrence indices and five descriptors match; head scores pass
and same-seed returns repeat exactly. The strict internal probability criterion
remains failed (58/18900), with no tolerance change. This covers twenty distinct
latent inputs, not global equivalence or accepted dev3/H0–H4 receiving. Modern
public calls were faster in this observation, but whole-worker time was longer;
source, environments, full evidence and exhausted-call limits are preserved.
The later [confidence expansion proposal](hydramp_behavioral_acceptance.md#proposed-confidence-campaign-after-the-dev3-comparison--2026-11-03)
recommended broader paired coverage and batch/decision-sensitive checks before
wider port acceptance. Its candidate fixture/budget were initially unapproved;
the investigator then commissioned preparation. The
[prepared confidence campaign](hydramp_confidence_campaign.md) fixes the inputs
and proposed 132-forward budget, with 31 artificial checks and exact model-free
raw-input agreement across the two retained NumPy versions. The investigator
subsequently approved that exact budget, now executed once: all public batch
sequence/order/descriptor views and 7,700 token positions agree, but global AMP
pair relations have one reversal, two split ties and seven new ties near score 1.
The numerical and global observable diagnostics remain FAIL; no actual public
batch return order changed. The allowance is exhausted; broader acceptance and
consumer qualification remain pending. See the campaign's executed outcome.
The [ranking relevance review](hydramp_rank_relevance.md) inspects every saved
global AMP-only cutoff: seven k values replace one occurrence, with a maximum
two-position rank displacement. These are hypothetical HydrAMP-AMP rankings;
the unchanged PeptideMT selectors use Macrel AMP/hemolysis fields. Eighteen
guarded artificial checks pass and no model runs. A bounded dev3 fixture-deviation
disposition for continuing consumer qualification is proposed, not yet accepted.
The investigator then requests causal explanation and explicitly commissions
reporting in the owned fork, preserving demonstrated modern numerical improvements.
The [AMP numerical investigation](hydramp_amp_numerics.md) is owned by HydrAMP #1
after Issues were enabled. Artificial constant probes and independent FP64/
80-digit references identify different sigmoid kernels and a legacy monotonicity
artifact; modern is more accurate on much of this fixed operator sample. The approved
36-forward trace has now completed with bitwise endpoint reproduction: switching
only the final sigmoid reproduces all ten changed AMP relations. It corrects one
native reversal and splits two ties, but creates seven ties; whole-head precision
and biological superiority remain unestablished. The exact allowance is spent.
The [full AMP-head FP64 reference](hydramp_amp_reference.md) subsequently
completed its separately approved 24 forwards in 3.75 s / 81.3 MiB sampled worker
RSS. Modern has lower maximum/mean/RMS error at all nontrivial recorded stages
on these retained inputs; AMP is closer in 91 cases, original in 58, with 43 ties.
The two FP64 layouts agree bitwise. Seven modern rank ties remain; no general
equivalence, biological superiority, scientific acceptance or H0–H4 receiving
follows. Both exact allowances are now spent.
The [58-case saved-error attribution](hydramp_amp_error_attribution.md) now
distinguishes 39 native-closer logits, 12 modern-closer logits and 7 identical logits
among native AMP wins. Native/modern match the full-head FP64 cast to float32
in 48/47 cases. This refines the numerical assessment without new model/activation
evaluation or scientific acceptance.

The [finite activation attribution](hydramp_amp_activation_attribution.md)
now explains upstream/activation error, compensation and the seven new ties.
Modern aggregate improvements are preserved; no precision change or scientific
acceptance is inferred. The [private data receiver](hydramp_receiving_preparation.md)
passes exact replay of 272 retained occurrences. The
[prepared integrated H3/H4 plan](hydramp_h4_qualification.md) fixes two 16-row
batches and three Macrel calls with both existing selectors. Thirty-four guarded
artificial receiver/controller tests and model-free actual-profile compatibility
pass. The investigator subsequently approved that exact plan, and the
[executed private composition](hydramp_h4_qualification.md#approved-execution-and-independent-review--2026-11-03)
now receives 32 proposals exactly, assesses 30 compatible generated strings plus
four exact W3 controls and replays both unchanged selectors. Two leading-M
incompatibilities are retained. Stage time totals 55.76 s, maximum sampled
process-tree RSS 553.5 MiB; the allowance is exhausted. All nine generated
Macrel AMP-positive rows are Hemo-positive. Functional execution passes; joint
utility, broad dev3 scientific acceptance and a public installed adapter remain
unestablished.

The [public HydrAMP data-receiving milestone](hydramp_public_receiving.md)
now exposes `peptidemt.HydrAMPReceipt` with its existing v1 semantics and strict
shared JSON integrity checks. The exact local installed wheel passes 41 selected
checks, old H4 saved replay, dependency closure and warning-free documentation
builds. It executes no model and adds no generation execution API or scientific
acceptance. The [user page](../docs/content/user/generation_results.md) explains
actual use, preservation and the remaining limits.

The [isolated HydrAMP execution adapter](hydramp_execution_adapter.md) now exposes
`generate_hydramp`, explicit bundle/limits and a separate installed CPU worker.
Fifty-five installed controlled checks, a missing-engine round trip and two
approval controls pass, alongside warning-free HTML and six memory-input
doctests. The exact single real-adapter case (16 proposals, three neural forwards,
no Macrel) is prepared and requires fresh approval. No new real scientific call
has run. [HydrAMP #2](https://github.com/uibcdf/hydramp/issues/2) owns a separate
nonblocking descriptive-profile metadata proposal; dev3 calculations remain fixed.

The first approved installed-adapter attempt then stopped **before all model/
PCA/descriptor operations** because the qualifier's parent hard 1 GiB ceiling
blocked the worker's 8 GiB setting. The [correction and exact new plan](hydramp_execution_adapter.md#first-approved-attempt-and-parent-limit-correction--2026-11-03)
retain the failed receipt, enforce parent soft 1 GiB/hard 8 GiB, and pass four
model-free guards. Both scientific/consumer wheels remain unchanged. The old
no-retry API attempt is preserved; a new attempt needs fresh approval.

The investigator then approved the corrected single installed-adapter case.
It completed with **16 proposals**, exact retained native results/order/indices/
trace, exact saved replay and captured parent attribution (seven records).
The [execution record](hydramp_execution_adapter.md#corrected-installed-public-case-completed--2026-11-03)
reports 8.358 s / 432.2 MiB sampled aggregate RSS and the consumed three-forward
budget. No Macrel, legacy or retry was run; broader scientific disposition is
still pending. The earlier failed startup remains preserved.

The [consolidated dev3 acceptance review](hydramp_dev3_acceptance_review.md)
now brings together exact artifact identities, sequence/return fidelity,
retained numerical/rank FAILs, H0–H4 scope and the observed lack of a joint
Macrel AMP-positive/NonHemo hit. Its original recommendation and conditions
are preserved as review history; the subsequent D41 decision below accepts
experimental AMP use. Preparing the report itself performed no new model run.
The [existing issue summary](https://github.com/uibcdf/peptidemt/issues/8#issuecomment-6618984173)
was fetched back and verified exactly in its
[publication receipt](evidence/hydramp_dev3_acceptance_review_issue_update.json).

D41 now records the investigator's **acceptance for experimental AMP generation**.
The [current acceptance record](hydramp_dev3_acceptance.md) preserves the exact
bundle, original failures and evidence limits. [HydrAMP #3–#6 and PeptideMT #32](pending_proposals/hydramp_scientific_followup.md)
retain the future questions; no new execution or author contact is authorized.

The [saved-workflow tutorial](../docs/content/user/hydramp_workflow.md) now
walks through retained generation/assessment receipts and both selectors.
Its [verification record](hydramp_workflow_tutorial.md) covers two exact original
rankings and three mismatched-file/provenance rejections with engines blocked.
The local H4 receipts remain unredistributed; no new scientific call occurs.

The [independent-product review handoff](hydramp_product_review.md) now records
owner-side current documentation, model card and a standard-library retained
native-record example. It distinguishes the usable expert Python core from
pending portable-result, workflow and delivery work under HydrAMP #4.

The investigator has now requested a [strategic pause/review](hydramp_strategy_review.md)
before designing the independent result/workflow contract: compare collaboration-
oriented modernization, autonomous maintenance and a possible scientific successor.
Recommendations remain proposed; D41 acceptance stands and implementation waits
for this discussion's disposition.

Subsequent investigator steering prioritizes [full original-function HydrAMP
modernization for our own use](hydramp_full_modernization.md), with possible
author contact deferred until the end. The staged module order remains proposed;
no new scientific module or execution is silently commissioned. The source-level
filter findings are retained in our fork's #7 before porting those behaviors.

The [first encoder work order](hydramp_encoder_work_order.md), owned in
HydrAMP #8, now has D42 approval for deterministic mean/raw log-variance and
E1 artificial-weight implementation. The [installed E1 outcome](hydramp_encoder_E1.md)
records 95 passing synthetic/regression tests on separate dev4. Accepted dev3
is unchanged. Earlier preparation statements retain their historical scope.

The subsequent [encoder E2 comparison](hydramp_encoder_E2.md) has completed
under separate exact-plan approval: all ten real-weight evaluations pass the
prospective numerical criterion on 32 distinct token rows and layout controls.
Constructor noise is counted, modern RNG state is preserved, total supervised
time is 8.127 seconds and peak sampled RSS is 367.45 MiB. The instrument's eight
model-free tests/artificial control remain separate evidence. The allowance is
exhausted; wider scientific adoption and later modules remain unapproved.

The next [analogue work order](hydramp_analogue_work_order.md) is prepared for
review under HydrAMP #4: native-score improvement, explicit latent perturbation,
occurrence-preserving results and no optional filters/descriptors in the first
scope. Source/doc/filter inconsistencies are retained under #4/#7. A1 artificial
implementation and later real qualification remain unapproved; no model is run.

1. [Scientific vision and scope](vision_scope.md): the current provisional
   definition, boundaries and the computational role of functional families.
2. [Integration audit](integration_audit.md): preserved findings from all eleven
   MolSysSuite repositories and six MolI repositories, pinned to inspected source.
3. [Bioactive functional families and multifunctional datasets](functional_families.md):
   verified 20/21/47-label precedents and accepted P08 conceptual separation of
   functions, source labels and qualified resources.
4. [Literature and learned functional spaces](literature.md): primary references,
   public implementations, negative-data caveats and inference-time guidance.
5. [Architectural alternatives](architecture_alternatives.md): alternative B
   accepted conceptually; P07 alternative III accepted as semantic responsibilities.
6. [Five worked design problems](design_examples.md): the original four
   conceptual cases plus a published-evidence-anchored intracellular CPP-like,
   MDM2/MDMX-directed anticancer peptide case (ATSP-7041); not a V0.1 gate.
7. [Preliminary roadmap](roadmap.md): incremental capabilities without selecting
   a definitive model or experimental demonstrator.
8. [Decisions and discussion history](decisions.md): accepted working directions,
   proposals, hypotheses and the correction of earlier recommendations.
9. [Open questions](open_questions.md): prioritized scientific and technical
   decisions for discussion, one at a time.
10. [Design and implementation methodology](design_methodology.md): scientific
    discussion and approval, implementation readiness and technical freedom.
11. [Generative strategy comparison](generative_strategies.md): five approaches,
    mathematical limits, actual engine access, cost, diversity and training needs.
12. [Capabilities and composition](capabilities_and_composition.md): conceptually
    resolved P09, accepted seven principles and context-sensitive semantic meaning;
    RFD4/Chaperone/short-peptide probes and deferred concrete contracts.
13. [Protein and peptide design engines](protein_peptide_design_engines.md):
    expanded evidence matrices, Chaperone/RFD4 source review, short-peptide
    benchmarks, optional integration routes and the evidence underlying P09.
14. [Future scientific horizons — V0.2](future_horizons.md):
    long-term peptide engineering, combinatorial libraries, TCR–pMHC design,
    pharmacokinetics, proteolytic transformations, massive screening and
    nontherapeutic applications, with architectural triage, S1–S12 stress tests
    and a bounded library/state/transformation review after P09 approval.
15. [Evaluation, feasibility, selection and claims](evaluation_and_selection.md):
    accepted P04 alternative 2 and seven principles, bounded MOLI responsibility,
    A/B/C cases and accepted X/Y requirement/check/evidence separation (D29).
16. [Multiobjective optimization](multiobjective_optimization.md): scalar, Pareto,
    hierarchical/constrained, uncertainty-aware and diversity alternatives; invented
    X/Y/CPP/hemolysis examples and reproducible policy versus search comparisons.
    Accepted search/results/selection separation (D30), a three-purpose operational
    case, accepted scoped-restriction reasoning (D31) and proposed scientific
    obligations for future implementable components.
17. [Uncertainty, diversity, budget and P04 synthesis](uncertainty_diversity_budget.md):
    F/I evidence limits, optional diversity measures, decision-relevant evaluation
    allocation and cost/reuse accounting. C1–C5 and conceptual P04 closure are
    accepted under D32; concrete capability contracts remain to be specified.
18. [PeptideMT V0.1 alternatives and minimum contracts](v0_1_alternatives.md):
    A/B/C compared, actual candidate resources/terms/environment evidence, proposed
    capability contracts, acceptance cases and bounded P02/P03/P05/P06 decisions.
    B with A as its first increment is now accepted under D33; no model selected.
19. [V0.1 bounded scope and implementation proposal](v0_1_scope.md): accepted
    increments versus pending resource/domain choices; targeted feasibility,
    generation/selection/feedback controls, shared-bias limits, failure contracts,
    acceptance cases, ownership and the priority target-directed milestone.
20. [Increment 1 specification and HydrAMP qualification](v0_1_increment_1.md):
    D35 accepts the Macrel scientific contract, conservative leading-M treatment,
    provisional chemistry/length scope, two exact selectors and M1–M8. H0–H4
    remains a bounded generator qualification proposal; executed Macrel gates
    and their scope are recorded separately in the W3 assessment.
21. [Increment 1 commissioning and readiness brief](increment_1_work_order.md):
    scientific closure versus operational prerequisites; draft central admission,
    staged starter integration, W0–W4 deliverables, engine-free/live test lanes,
    Codex discretion and required evidence. Authorized under D36; W0 engineering
    received, W1–W4 delivered and the exact bundle accepted under D37.
22. [Scientific north star and milestone trajectory](scientific_trajectory.md):
    original target+functional-family hypothesis, differentiating value, risks,
    evidence-based progress milestones and no-implementation-scope guardrails.
23. [Case-guided CPP-like anticancer binder: ATSP-7041](case_study_cpp_anticancer_mdm2_mdmx.md):
    published MDM2/MDMX-p53 mechanism, PDB 4N5T chemical/construct caveats,
    separate access, recognition and cellular endpoints, plus E0–E7 future tests.
24. [Representative CPP case-guided project pool](cpp_guided_projects.md):
    twelve complementary guides spanning arginine-rich/penetratin CPPs,
    cargo delivery and endosomal escape, p28 anticancer target engagement,
    iRGD tissue penetration, pHLIP pH dependence, cyclic CPPs, stapled binders,
    joint CPP+AMP guidance, oligonucleotide delivery and proteolytically
    activatable CPPs; future references, not V0.1 commitments.
25. [Supplementary CPP guide cases](cpp_case_portfolio.md): four non-overlapping
    extensions to the canonical twelve: Pep-1 noncovalent protein cargo,
    GALA acid-fusogenic helper, mitochondrial peptide targeting, and
    buforin II bacterial intracellular AMP behavior.

## Engineering receiving and reporting

- [Development governance map](governance.md): required tools, direct-push/PR
  routes, release identities, owning issues and component responsibility boundaries.

- [W0 integration and qualification](archive/complete_w0.md): genuine
  admission/starter provenance, applicability reviews and executed evidence.
- [Local reporting protocol](reporting_protocol.md) and generated
  [pending proposals](pending_proposals/README.md), [pending bugs](pending_bugs/README.md)
  and [archive](archive/README.md). Scientific topical discussions remain outside
  those issue-backed queues.
- [Optional-engine review](optional_engine_review.md): no implemented route in W0;
  revisit with W2. [Release titles](release_titles.md) apply only when commissioned.

## Evidence and status

- **Accepted direction:** explicitly requested/approved by the investigators.
- **Pending proposal:** recommendation or alternative awaiting approval.
- **Research hypothesis:** a claim to test, not an established capability.
- **Verified observation:** bounded source/document inspection, with its scope.
- **Open question:** an unresolved choice or missing evidence.
- **Superseded recommendation:** retained to explain a change in reasoning.

Code presence is not runtime success; runtime success is not scientific
validation. A published paper's claim, an inspected implementation and a
PeptideMT integration are separate evidence levels.

## Current discussion

The investigators approved separating scientific design intent, computational
plan and execution evidence, with functional families independent of their
models (D09–D13). Desired bioactivity remains distinct from operational score
criteria; no complex ontology is required.

The [worked examples](design_examples.md) test this separation. A newer
[literature-grounded function review](functional_families.md) expands beyond the
three frequently discussed labels (CPP, AMP, ACP) to many potentially overlapping
functions. P07 alternative III and explicit hypothetical-realization evaluations
are accepted (D15–D16), with traceability, no automatic score transfer and no
mandatory stages. Canonical identity, state grouping, identifiers, persistence,
concrete interfaces and initial chemistry support remain open; see
[Q3](open_questions.md#q3-candidate-chemistry-and-representation).

[P08 alternative 2](functional_families.md#p08-conceptual-alternatives-and-generative-use)
is accepted (D17–D20): an extensible scientific catalog, qualified source/resource
associations and relations, justified indirect/exploratory guidance, and distinct
reward versus independent assessment roles. No formal ontology, evidence-state
enum, API or definitive model is adopted.

The [strategy comparison](generative_strategies.md) under P05 remains relevant;
the investigators endorse potentially complementary strategies and simple
comparison references. [P09's capability/composition organization](capabilities_and_composition.md)
is now **resolved conceptually**.
Provider availability, strategy requirements, plan selection and actual use are
accepted responsibilities (D21); operational/runtime/scientific compatibility are
accepted dimensions (D22). D23–D24 accept origin-independent, domain-aware support
and optional individual/composite access without inherited internal capabilities.
No mandatory Chaperone dependency or obligation to implement both routes follows.
D25–D26 adopt alternative B, all seven principles and sufficient fundamental/
contextual/optional information for actual use. Unknown operations remain unknown;
exploratory applicability cannot supply a missing operation. Concrete contracts,
interfaces, schemas and implementation remain deferred. The [three semantic cases](capabilities_and_composition.md#8-three-tests-of-minimum-capability-meaning)
and [expanded engine evidence](protein_peptide_design_engines.md) preserve the
reasoning. No model, universal interface or mandatory execution stages are selected.

The [future horizons](future_horizons.md) are strategic research opportunities,
not accepted specifications, a revised implementation roadmap or new mandatory
work before the first useful release.
The [bounded review](future_horizons.md#9-bounded-extensibility-review-after-p09-approval)
proposes only a collective-design distinction (P10); it does not adopt library,
ensemble or reaction capabilities. P10 remains pending as explicitly requested.
The current [P04 analysis](evaluation_and_selection.md) distinguishes evaluation,
feasibility, selection purpose and bounded scientific claims without classes or
mandatory states. Alternative 2 and all seven principles are accepted under
D27–D28, including the boundary with global project interpretation and Nextia.
The [X/Y selectivity case](evaluation_and_selection.md#7-selectivity-case-bind-x-while-avoiding-homolog-y)
compares requirements, checks, evidence and eligibility for three actions. Its
alternative 2 and all seven qualifications are now accepted under D29. The
[multiobjective discussion](multiobjective_optimization.md) advances to concrete
policy effects and alternative optimizers without choosing one. D30 accepts
preserving original objectives/evaluations while separating exploration,
results/tradeoffs and purpose-specific selection. Pareto membership is contextual,
and an archive is optional. The [operational extension](multiobjective_optimization.md#11-operational-stress-test-four-candidates-three-purposes)
compares missing Y, contradictory CPP, a chemical violation and adverse hemolysis
evidence for generation, further evaluation and synthesis/experimental selection.
D31 accepts the scoped-restriction reasoning with seven qualifications: no
reward compensation against applicable required conditions, authorized relaxation,
honest guarantees and valid empty/failed/unresolved outcomes. Concrete policies
and the entire future contract table are not thereby adopted. The
[bounded integrated synthesis](uncertainty_diversity_budget.md) now examines
uncertainty, diversity and budget, finds no unresolved conceptual contradiction
in the current cases. **The investigators have accepted C1–C5 and closed P04
conceptually under D32.** No universal threshold, fitness, confidence scale,
diversity metric, probabilistic model or general decision system is adopted.
Concrete contracts are specified for the capabilities selected next rather than
reopening the general architectural block.

The current task is the [bounded PeptideMT V0.1 proposal](v0_1_scope.md).
**D33 accepts B with A as its first internal increment**. Real generation/redesign,
functional evaluation and reproducible selection constitute the minimum useful
increment 2; genuine feedback is a priority extension conditional on viability.
C structural integration is deferred. Target/family-directed design stays central,
with an explicit priority target milestone after the functional core; target
conditioning does not itself establish recognition. **D34 accepts the first bounded
coverage (AMP compatibility plus adverse hemolysis) and qualification order
(Macrel, then HydrAMP).** D37 subsequently accepts the exact qualified Macrel
1.6.1 bundle for increment 1; HydrAMP remains outside this assignment. The
[increment-1 specification](v0_1_increment_1.md) is now **accepted under D35**:
conservative sequence preservation, native output/precision/mapping, both exact
selectors, M1–M8 and provisional canonical single-peptide/<100 operational scope.
Its scientific design is closed within those limits. **D36 authorizes
W0–W4**. W0 engineering is
received in [MolSysSuite #146](https://github.com/uibcdf/molsyssuite/issues/146).
W1–W3 have their actual source/installed, native and controlled evidence; D37
records scientific acceptance, with provisional user documentation completing W4.
The [work order](increment_1_work_order.md) tracks the handoff and required evidence.
H0–H4, package publication and horizon expansion remain outside this assignment.
Normal owning-issue feedback follows [the governance map](governance.md).

De novo generation and redesign remain equally in scope. No first experimental
demonstrator has been chosen. Completion of a computational campaign does not
require demonstrating a complete biological mechanism.

## Repository status

PeptideMT is registered as a primary incubating scientific Python component at
`uibcdf/molsyssuite@8a94e16f1ba26122304df264e89c4eca15afaf5a`. The official
starter is integrated and W0 engineering receiving is complete in
uibcdf/molsyssuite#146 and the expressly authorized uibcdf/peptidemt#1. Routine development uses the
shared `molsyssuite@uibcdf_3.14` environment; member Conda recipes remain clean
qualification fixtures. The [governance map](governance.md) explains normal owning-issue reporting,
authorized internal direct pushes, required PRs and domain owners. Reporting
is not restricted to W0; scientific scope changes and publication retain their
own authorization.
