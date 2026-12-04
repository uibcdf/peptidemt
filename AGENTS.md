# peptidemt contributor instructions

## Mandatory MolSysSuite instructions

Read and follow `MOLSYSSUITE_GUIDE.md` before working in this repository.

Within their stated scope, its common rules take precedence over this file
and any nested `AGENTS.md`. Local instructions may refine them; deviations
require the documented policy exception process.

The synchronized guide is owned by `uibcdf/molsyssuite`. It includes the
[reusable-tool ownership rules](MOLSYSSUITE_GUIDE.md#modular-reusable-tools)
and [working-instruction rules](MOLSYSSUITE_GUIDE.md#durable-working-instructions).
For work under `devguide/`, also read `devguide/AGENTS.md` and its local
reporting protocol. Keep repository-specific instructions below.

## Current restart checkpoint — 2026-11-28

Start with the [current restart checkpoint](devguide/restart_checkpoint_2026_11_28.md) and the maintained
catalogue in `devguide/scientific_resources/`. Retain exact scientific
contracts, worker and receipt identities, private custody and spent
allowances. GitHub access remains prohibited. Consult the applicable
Forgejo and interim manual validation gates before each handoff.
The private `RESTART_CHECKPOINT_2026_11_28.json` and
`DEVELOPMENT_CONTEXT.json` are in the
[shared development data directory](devguide/README.md#shared-development-data).

## Current Forgejo development context

The investigators resume development in this Forgejo checkout. Read `devguide/forgejo_continuity_2026_11_19.md`, `devguide/ISSUE_TRACKING.md` and the sibling `../MolI-git/AGENTS.md` and `../MolI-git/MOLI_GIT_GUIDE.md` before internal operations. Use full Forgejo URLs for new records; historical GitHub numbers keep their original meaning. GitHub remains unavailable: no GitHub requests, fetch/pull/push, authentication probes or account switching to bypass the restriction.

Routine development uses **`MolI_dev@3.14`** with PeptideMT installed editable from this checkout. Verify the interpreter and import origin; tool shells may inherit an older profile. Select the new interpreter explicitly when needed. The shared `DEVELOPMENT_CONTEXT.json` records the checkout, profile and private receipt for its receiving environment. Keep detailed host inventory and native data outside Git. Exact historical workers, environments, scientific bases and receipts retain their original identities; copied environments are evidence, not relocated qualification. The old dated restart locator and pause remain historical. No models, GPU, training, new scientific case or provider admission follows from this operational receiving. Preserve accepted campaigns and spent ledgers.

## Local working context

Read `devguide/governance.md` for PeptideMT's local scientific scope and W0
receiving. Select the applicable local commands and test scope:

```bash
ruff check .
ruff format --check .
python -m pytest --receptor=llm
python devtools/devguide_index.py --check
```

Before catalogue work, read `devguide/scientific_resources/AGENTS.md` and the
relevant section instructions. `devguide/tools_catalog.md` preserves the earlier
Discussions routing and publication history.

Generated member Conda environments remain CI/bootstrap/clean qualification
fixtures. Routine work uses the authorized named shared profile; the original
W0 engineering baseline does not qualify Macrel or M1–M8.

## Shared development data

Keep code, tests, examples and documentation intended for version control in
the checkout. Publish those changes through the appropriate Forgejo branch.

On Ixtlilton, store reusable untracked test inputs, benchmark data and retained
validation evidence in `/fast_data_2/MolI/peptidemt/local_data/`. Resolve current
`local_data/...` references there and use the existing shared files across
checkouts and developer accounts. Verify access, provenance and checksums
before using a snapshot or retiring a local copy. Preserve the custody and
recorded identities of historical artifacts. Follow the
[shared development data procedure](devguide/README.md#shared-development-data).

## Temporary development resources

Give task-created caches, builds, extractions and disposable environments an
explicit scratch path and owner. Regenerable files for local use may stay in
an ignored path in the checkout while useful and within the site's scratch
policy. At closeout, retain and verify the necessary evidence, check that
the task processes have exited and remove disposable paths after their
last use. Apply this review after success, failure and
interruption. For anything still needed, record its path, owner, purpose and
next review or removal trigger. Preserve shared development profiles, exact
historical workers and retained artifacts within their existing custody.
Follow the [cleanup procedure](devguide/README.md#temporary-development-resources).

## Standing execution authority and shared-host resources

The investigator delegates routine tests, measurements, debugging and reasonable
diagnostic retries within the already approved work. Proceed without requesting
permission for each invocation or retry. This standing authorization supersedes
historical per-run resource-confirmation pauses; consuming an earlier call or
process allowance does not by itself require another human confirmation.
Keep earlier receipts and spent allowances unchanged. Record a fresh bounded
run and its authority rather than relabeling old budgets as unused or claiming
that the investigator reviewed a run-specific plan they did not review.

This machine is shared. Inspect available RAM, load and disk before substantial
runs; reserve headroom, run heavy workers sequentially and limit CPU/thread use.
For the current HydrAMP work, retain the conservative envelope: logical CPUs
0/1, one numerical thread, 4 GB task-RAM intent, a sampled 2 GiB aggregate
controller/worker RSS stop, and at least 8 GiB RAM available before each worker.
The 8 GiB address-space ceiling is a virtual-memory limit, not permission to use
8 GiB of physical RAM. Keep bounded wall/CPU/output limits; reduce or defer work
if the shared host is under pressure. Do not saturate all CPUs or exhaust RAM.
GPU use remains unauthorized until explicitly approved.

For D50 synthetic data and packaging checks only, the investigator approves a
serial lightweight profile: one job at a time on CPUs 0/1, one numerical thread,
a sampled 512 MiB aggregate supervisor/worker RSS stop and at least 4 GiB RAM
available before and throughout each job. Keep bounded wall/CPU/output and
8 GiB virtual-address-space limits. This scoped profile supersedes the 8 GiB
host reserve above for these checks; it authorizes no GPU, weights, PCA loading
or neural evaluations. Other work retains its existing resource envelope.

Choose and record suitable per-run resource/call limits autonomously, preserve
input/source/environment identities and failures, and stop on a breached limit.
Retry only for a diagnosed reason; preserve successful evidence and avoid
repeating accepted checks without a new question, source change or unresolved
failure. Use the MolSysSuite components and existing supervision/diagnostics.

Ask when the scientific scope, chemistry, preprocessing, acceptance criteria or
other agreed contracts materially change, or a substantially larger resource
allocation is needed. This delegation does not authorize new scientific models,
families, targets, training, feedback, package publication or third-party contact.
Record the applicable scientific and resource authority before model work;
routine execution consent within that scope is already delegated under D49.

## PeptideMT scientific working agreement

Read `README.md`, `devguide/README.md`, `devguide/decisions.md` and the
canonical [MolSysSuite component guide](https://github.com/uibcdf/molsyssuite/blob/main/MOLSYSSUITE_GUIDE.md)
before making changes. D36 authorizes the W0–W4 increment-1 work order. Central
registration is accepted at `8a94e16f`; official W0 engineering receiving is
recorded in `devguide/archive/complete_w0.md`. Before continuing W1–W4, read that
receipt and the component-owned work order; engineering checks do not establish
scientific execution. Preserve the existing scientific design history.

Use English for maintained documentation and commits. Keep changes focused,
preserve human work and do not publish secrets, private attachments or raw
conversation transcripts.

The user has authorized maintaining `devguide/` as the design source of truth
when important scientific or architectural matters are discussed. Update related
documents consistently and preserve the reasoning and sources behind changes.
Do not convert an assistant recommendation, hypothetical API or research
hypothesis into an accepted decision without explicit investigator approval.
A provisional definition remains provisional.
Follow the investigator-approved responsibilities and implementation-readiness
agreement in `devguide/design_methodology.md`; major design changes return to discussion.

Follow D35, M1–M8 and the authorized W0–W4 work order. W1 begins only after W0
completes through accepted published central registration and the official
staged starter. Report actionable bugs, limitations and improvements in the
owning component, or update an existing issue, under the canonical feedback
policy. Cross-link consumer evidence and any workaround/removal condition. The
earlier W0-only issue restriction no longer limits this reporting duty. Reporting
a need does not authorize its implementation, a scientific scope change or
publication. Preserve confidentiality and existing declined/deferred disclosures.
Publishing issues or comments in repositories outside the investigators' own
projects requires their explicit permission for that external publication.
The owning-issue reporting duty alone does not grant this permission. Keep
findings in authorized local/PeptideMT records while awaiting it; if repository
ownership or prior external-publication authority is unclear, ask first.
Do not treat a proposed registration branch as accepted admission or fabricate
an admission SHA. D38 now commissions the single HydrAMP increment-2
qualification recorded under PeptideMT #8: read its maintained work record
before continuing. D39 additionally authorizes the local native PyTorch inference
port in the investigator-owned HydrAMP fork; read `devguide/hydramp_pytorch_review.md`.
Preserve the legacy reference and distinguish synthetic port tests from pretrained
qualification. D41 accepts the exact modern HydrAMP bundle for experimental AMP
generation; read `devguide/hydramp_dev3_acceptance.md` for its scope and the
separate future-work ownership in PeptideMT #32. D42 approves deterministic
encoder E1 with artificial weights only; read `devguide/hydramp_encoder_E1.md`
before continuing HydrAMP #8. Preserve accepted dev3; read
`devguide/hydramp_encoder_E2.md` for the later separately approved real encoder
comparison and its exhausted allowance. D43 authorizes the first analogue A1
contract and artificial-weight implementation/tests; read
`devguide/hydramp_analogue_work_order.md` and its authorization/pause evidence.
The investigator's implementation instruction after the audit resumes that
unchanged A1 scope and the continuation plan's first cycle. Preserve dev3/dev4;
real analogue A2 and a new consumer redesign API remain separate reviewed work.
The subsequent exact A2 execution authorization is recorded in
`devguide/evidence/hydramp_analogue_A2_authorization.json`; read
`devguide/hydramp_analogue_A2.md` for the executed outcome and exhausted allowance.
D44 subsequently accepts the exact dev5 native-score analogue route for
experimental AMP proposals; read `devguide/hydramp_dev5_acceptance.md` for its
limits. The consumer contract in `devguide/hydramp_redesign_work_order.md`
is approved for R1/R2 under D45, recorded in
`devguide/evidence/hydramp_redesign_authorization.json`. Implement data receiving,
the owner codec and isolated artificial execution within that unchanged contract.
R3 real consumer qualification requires its own review and fresh limits. Resource
acceptance does not supply missing provider APIs or fresh execution authority.
R1/R2 now have local source/installed artificial evidence; read
`devguide/hydramp_redesign_implementation.md` before further consumer work.
The separately authorized R3 case now passes finite technical receiving; read
`devguide/hydramp_redesign_R3_qualification.md` and its execution receipt.
Its 27-evaluation allowance is exhausted. Its sole child scores worse than its
parent under Macrel; do not infer useful optimization or new dev6 scientific
acceptance, repeat models, or transfer its budget to another experiment.
D46 approves the finite historical experimental-entity/unchanged-sequence view
and E. coli ATCC 25922 review scope. Read
`devguide/hydramp_historical_work_order.md` before continuing that comparison.
D46 initially commissioned model-free work-order/fixture design. The subsequent
investigator continuation commissions its data-only receiver/replay cycle; read
`devguide/hydramp_historical_data.md` for delivered behavior and exact authority.
General chemistry admission and all native input/model execution remain separate.
D47 approves the finite reported-MIC endpoint and paired descriptive ROC-AUC
policy, with data-only implementation and artificial score controls. Read
`devguide/hydramp_historical_evaluation.md` before continuing that work. Its
synthetic-score comparator does not receive learned-model evidence or authorize
native inputs, models, equivalence claims or changes to the accepted bundles.
D48 subsequently approves separate historical learned-score receiving,
scalar/method-double tests and two bounded owner-codec children, with zero
weights or network evaluations. Read
`devguide/hydramp_historical_real_implementation.md` for the actual checkpoint:
the initial modern codec passes and the original initially fails during startup.
Both D48 codec allowances are spent; preserve those facts and the successful
artifact. The D49 continuation qualifies original encoding and paired native
inputs, reusing the modern artifact. The fixed historical learned comparison
has now executed; read `devguide/hydramp_historical_real_comparison.md` before
further work. Preserve its complete raw outputs, finite interpretation and
consumed twelve-evaluation declaration; no general equivalence or new bundle
acceptance follows.
D49's standing execution authority above now governs
reasonable continuation/retries and resource-bounded execution in the approved
historical comparison. Qualify paired native inputs and freeze exact code,
bundle/use conditions and host/call limits before scoring; partial input
qualification does not establish model readiness or scientific equivalence.
Further real analogue work, increment 3/feedback,
target-conditioned generation, other scientific models, publication and a new
architecture remain outside this commission.
Material changes to chemistry, preprocessing, attribution, selectors or scientific
acceptance return to the investigators. Routine internal technical choices are
delegated to Codex within these contracts.

D50 commissions the approved first independent HydrAMP generation-result
contract in `devguide/hydramp_result_contract.md`: owner profile, faithful
save/read and optional saved-result Recorda/Ackredit integration, qualified with
synthetic data only. Preserve accepted resources and the dev7 source baseline
in a separate worktree/candidate. No neural evaluation, learned parameter/PCA
loading, live attribution, other portable operation, release or commit/push is
authorized by this data-only commission. D49 governs reasonable bounded checks.

D51 commissions the approved single MDM2–p53 T0 structural-reference case.
Read `devguide/mdm2_t0_work_order.md` and `devguide/mdm2_t0_qualification.md` before
continuing. Exact source/profile admission precedes real geometry; artificial
interpretation checks are separate evidence. T1 prediction remains uncommissioned.
The later investigator-directed T0 resource correction sets a 4 GiB available
host-RAM reserve and a 2 GiB aggregate task RSS stop while retaining the other
limits; read `devguide/evidence/mdm2_t0_resource_correction.json`. This does not
change the HydrAMP/D50 resource profiles.

D52 commissions the longer-horizon target-directed demonstrator preparation.
Read `devguide/target_directed_demonstrator.md` before continuing. Evidence/provider
review and a concrete scientific proposal precede any new T1 model, chemistry,
evaluator or generation implementation; preserve component ownership.

D53 approves and commissions the data-only MDM2 T1a reported-affinity contract.
Read `devguide/mdm2_t1a_work_order.md`, `devguide/mdm2_t1a_qualification.md` and
the approval/execution receipts before continuing. Its finite receiving and
saved replay are now qualified; do not repeat accepted checks without a new question.
The earlier T1a review holds are historical. Preserve the original proposal and
source identities; use owner quantity/measurement tools and keep all missing
chemistry/unquantified outcomes. The scoped serial envelope is 512 MiB aggregate
task RSS and a 4 GiB available-host-RAM reserve, with the order's other bounds.
This authorizes no molecular preparation, predictive method, generation or public
API/release. Routine technical checks remain delegated under D49.

D54 approves the common family-extensible assessment receiving contract and
commissions its additive data-only implementation with invented AMP/CPP-shaped
profiles and extensibility/refusal/replay controls. Read
`devguide/common_assessment_receiving_implementation_2026_11_12.md` before
continuing. Preserve the legacy AMP schema/readers/selectors and original
scientific evidence. Source/artificial receiving does not qualify a CPP model,
actual native transport, new selector, physical-quantity route or installed
artifact. No weights/PCA, model evaluations, GPU, engine/environment changes,
publication or author contact are authorized; the later six CPP predictions
remain unapproved. D49 governs bounded ordinary technical checks.

D55 commissions the first source-only LightCPPgen Python 3.14 compatibility
phase. Read `devguide/lightcpp_py314_compatibility_2026_11_13.md` before
continuing. Its isolated modern worker passes native imports/CLI and synthetic
20-feature checks without source patches; this is not pretrained-model or CPP
scientific qualification. Preserve both provider snapshots and the shared profile.
No model/pickle/PCA acquisition/loading, predictions, anomaly fitting, training/GA,
GPU, scientific feature/preprocessing changes, remote fork/commit/push/publication
or author contact is authorized. Actual artifact receiving and model preflight
remain separately reviewed work; the earlier six predictions are unapproved.
D49 governs bounded diagnostics within this unchanged scope.

D56 commissions passive reception of the exact historical LightCPPgen artifact
and bounded static inspection. Read
`devguide/lightcpp_artifact_receiving_2026_11_13.md` before continuing. Its original
bytes are now received in separate ignored custody; preserve D55 sources, receipt
and environment. This later scope authorizes byte acquisition only, with no
pickle/object deserialization, scientific-engine loading, predictions, training,
GA, GPU, source/environment changes, publication or author contact. The concrete
load-only preflight and later six predictions remain unapproved. Keep technical
artifact identity separate from CPP scientific acceptance.

D57 commissions the single exact-artifact LightCPPgen load-only preflight. Read
`devguide/lightcpp_load_preflight_2026_11_13.md` before continuing. The actual
Python 3.14 load passes with eleven native Boosters and the original refit model
selected. Preserve explicit top-level best_iteration=547; do not substitute all
601 refit trees, its own zero/default field or CV averaging. The initial load
attempt is spent; retain its result and do not repeat without a new question or
diagnosed failure. This receives loading only: predictions, features, training,
GA/GPU, source/environment changes, model reset/export, publication and author
contact remain outside this scope. The live consumer and six predictions are
still unapproved. Preserve all original D55/D56 evidence and model bytes.

D58 commissions additive saved-LightCPPgen-CSV receiving and invented-data
checks. Read `devguide/lightcpp_saved_receiving_2026_11_13.md` before continuing.
Preserve explicit occurrence/view correspondence, original CSV/values/failures
and unchanged common/legacy schemas; do not infer biological labels or concealed
execution success from imported values. The data receiver does not run a command
or model. First real-output receiving and independent execution parity remain
distinct unapproved proposals, with no model/prediction budget supplied here.
Preserve D55-D57 evidence, original model and explicit 547-iteration policy; no
weights/model/PCA loading, training/GPU, environment changes or publication
authority follows. D49 governs bounded ordinary source checks.

D59 commissions the finite first-real-LightCPPgen receiving case. Read
`devguide/lightcpp_first_real_receiving_2026_11_13.md` before continuing. The one
native batch, three predictions and same-output receiving/replay are complete;
all three calls are spent. Preserve original data and exact refit/547 policy.
Saved reading must not rerun a model or claim another scientific observation or
credit. Do not infer scientific CPP acceptance, an independent consumer run, a
public execution API, calibrated uptake/affinity or further prediction authority.
The older six-call comparison remains unapproved; a new scientific question or
execution route requires its own review/ledger. Preserve source, environments,
original receipts and raw private artifacts; publish no native data or inventory.

D60 accepts the exact received LightCPPgen resource for experimental CPP
classification of explicit compatible canonical sequence views. Read
`devguide/lightcpp_experimental_acceptance_2026_11_13.md` before continuing.
Preserve the exact source/artifact/runtime and original refit/547, twenty-feature,
no-anomaly policy, chemistry unknowns and receiving contract. This is not
independent accuracy, calibrated uptake/delivery or optimization acceptance.
D59 remains exhausted; no new inference allowance, API implementation, selector,
training/GA/GPU, runtime change or publication follows. The investigator-requested
five-or-six-tool CPP portfolio is documentary discovery/planning; read
`devguide/cpp_ml_portfolio_review_2026_11_13.md`. Other named resources remain
candidates, and the public assessment API remains under discussion. Preserve
existing families/contracts, owner responsibilities, environments and receipts.

D61 accepts the revised configured functional-assessment direction and commissions
the initial common API, explicit adapter extension, LightCPPgen source adapter and
model-free verification. Read `devguide/assessment_execution_implementation_2026_11_14.md`
before continuing. Preserve original profile-version-1/legacy AMP behavior and
receipts; profile version 2 is opt-in. Source/artificial and installed-layout
preflight evidence do not qualify real numerical inference. D60 resource scope
and exhausted D59 calls remain unchanged. Real worker receiving/inference, other
providers, typed quantity/residue outputs, scientific selectors/training/GPU and
publication remain separate reviewed work; ordinary bounded checks follow D49.

D62 commissions and completes separate installed-worker receiving for the D61
LightCPPgen adapter, using exact existing artifacts and private frozen source
wheels. Read `devguide/lightcpp_installed_worker_receiving_2026_11_14.md`. The
worker is received for the examined model-free package/import/API/preflight and
saved-data uses only. Preserve original prefixes, source, model and native
receipts; new paths belong in the new local relocation record. No pickle/model
load, scientific feature vector or prediction was executed. The concrete next
one-load/three-score adapter qualification remains proposed, with no model-call
authority or reused D59/six-call budget. Scientific/GPU/publication boundaries
and other candidate reviews remain unchanged; routine bounded checks follow D49.

D63 commissions and completes the finite installed LightCPPgen public-adapter
qualification against retained D59 output. Read
`devguide/lightcpp_installed_adapter_qualification_2026_11_14.md`. One original
artifact load and three scalar predictions complete with exact CSV/binary64
agreement, actual bounded host attribution and fresh engine-free saved replay.
Its new three-call ledger is exhausted; preserve D59/six-call histories, exact
D60 resource, D61 source and D62 runtime without repeated accepted campaigns.
No independent biological validation, calibration, chemistry/selector/provider
admission, GPU/training/GA, source/environment change or publication follows.
Address the documented child source-cache/diagnostic hygiene follow-up with
model-free checks before further native use; preserve the archived cache bytes.
Then continue the requested portfolio through documentary readiness review.
Installation, new adapters/providers and model execution remain reviewed work.
Routine bounded technical handling stays delegated under D49.

D64 commissions and delivers the model-free child cache/diagnostic correction.
Read `devguide/lightcpp_worker_hygiene_2026_11_14.md`. Use explicit no-bytecode
flags for the isolated LightCPPgen child; inherited Python variables are ignored.
Retain bounded diagnostic bytes/text with truncation/termination facts and preserve
raw/private log confidentiality. The revised source has artificial/temporary
installed-layout evidence only; frozen D62 and exact D63 numerical identities
remain unchanged. Receive a matching worker model-free before future native use;
do not inherit numerical qualification or repeat accepted scores automatically.
All spent model ledgers remain spent. Documentary portfolio readiness continues
within its request; new provider integration/inference remains reviewed work.

A later documentary PerseuCPP audit is recorded in
`devguide/perseucpp_readiness_2026_11_14.md`. Read it before further PerseuCPP
work; its source findings/F0 contract are review proposals, not model admission
or implementation/execution authority. Preserve original native conventions
and all occurrence/chemistry uncertainty; external reporting/contact remains
subject to the existing explicit-authorization boundary.

D66 commissions and delivers the finite PerseuCPP F0 development pilot. Read
`devguide/perseucpp_F0_2026_11_14.md`. Development-only artificial tables/doubles
and exact-source controls do not qualify real artifacts, native descriptors,
scientific input admission or a public provider method. Preserve original feature
functions and all earlier scientific/environment/receipt identities. F1 passive
two-file model-byte/metadata receiving remains proposed; F0 authorizes no real
model/array/PCA load, prediction, training/GPU, publication or author contact.

D67 commissions and delivers passive two-file PerseuCPP F1 receiving. Read
`devguide/perseucpp_F1_2026_11_14.md`. Keep exact original bytes read-only and
separate from F0/source/results. Static class/version/feature tokens do not
receive live attributes, runtime compatibility, descriptor validity or scientific
admission. No object/array reconstruction, native features, inference, fitting/
training/GPU, environment/source change, conversion or publication follows.
Discuss the isolated reference/runtime/terms/trust and older-interpreter exception
before installation or loading; the exception and both runtime routes remain
proposals. Preserve original models/environments/receipts and exhausted ledgers.

D68 commissions and delivers the investigator-preferred modern PerseuCPP local
fork and bounded real load/feature/inference feasibility. Read
`devguide/perseucpp_py314_fork_2026_11_14.md`. A historical runtime is not a
prerequisite or automatic provider veto. Preserve the exact original descriptors,
models, warnings, failed temporary-path attempt, diagnosed retry and spent new
ledger. Native source functions are unchanged; only interactive tail is guarded.
Do not infer scientific admission, historical numerical equivalence, calibrated
uptake or a public adapter. Preserve original prefixes/F0/F1/custody and all spent
D59/D63 budgets. New integration/source/runtime questions need their actual
receiving; no automatic reruns, GPU/training, publication, commit/push or contact.

D69 commissions and delivers the first common native PerseuCPP receiving
integration. Read `devguide/perseucpp_assessment_receiving_2026_11_14.md`. Use the
explicit native-record/occurrence mapping and retain complete inputs/raw values,
conditional and field-local partial outcomes; fan-out creates no evaluations.
The configured method requires an explicit trusted adapter and adds no built-in
live worker. Reuse retained native evidence with original provenance/ledgers;
receiving/replay must not run models or create new scientific credit. Preserve
native sources/fork/models, original prefixes and scientific limits. Built-in
CPU adapter receiving and scientific admission remain separate; no automatic
model reruns, GPU/training, environment change or publication follows.

D70 commissions and technically receives the built-in modern PerseuCPP CPU
adapter through `assess`. Read `devguide/perseucpp_cpu_adapter_2026_11_15.md`.
Require exact bundle/consumer/runtime identities, independent native-view maps
and separate load/unique-sequence-stage ledgers. Preserve conditional, empty and
partial outcomes and completed stage checkpoints. Original native scientific
functions/model bytes remain unchanged. The task-owned worker has a diagnosed
warning-capture refresh and finite real receiving; older prefixes and both spent
cases stay intact. Reading saved results must not run models or create credit.
Technical receiving does not accept biological accuracy, calibration, full
chemistry, a new selector or scientific resource admission. Historical runtime
reconstruction remains optional for a concrete question. Prepare the next
scientific-use review without automatic model repetition; no open inference
allowance, GPU/training, external publication or release follows.

D71 accepts the exact received native PerseuCPP resource for experimental CPP
supporting evidence, with conditional efficiency retained as an auxiliary
unvalidated hypothesis. Read `devguide/perseucpp_experimental_acceptance_2026_11_15.md`
and `devguide/perseucpp_provenance_review_2026_11_15.md`. Preserve native source/
model/runtime/feature identities, original thresholds, complete occurrence/views,
chemistry unknowns and conditional/partial results. Efficiency is not a primary
eligibility gate or optimization objective. No paper-metric inheritance,
calibrated uptake/delivery/full chemistry, new selector/consensus or historical
runtime prerequisite follows. Future concrete cases retain scientific questions,
inputs/interpretation and fresh bounded stage/load ledgers under D49; no old
allowance is reused or unspecified model campaign commissioned by acceptance.
The static continuation has zero model/feature/prediction calls and preserves
partial SI/assay provenance and both failed supplementary-download receipts.
No source/environment change, GPU/training, external publication or release
follows. Original acceptances, models, custody and receipts stay intact.

D72 accepts and completes the bounded C1 CPP-classification case. Read
`devguide/cpp_C1_2026_11_15.md` before further C1 work. Preserve three canonical
queries, distinct unassessed modified specimens, original source/method/runtime
identities and two saved LightCPP observations. Model-assigned CPP scores may
be displayed as percentages with original values retained; biological calibration
and quantitative physicochemical/uptake prediction remain unestablished. No new
LightCPP cutoff, selector, consensus/winner or efficiency objective follows. Three
artifact-file loads and seven sequence-stage evaluations are spent; fresh saved
replay adds no model/feature/prediction/credit operation. Keep the separate current
LightCPP receiving fixture, exact D70 Perseu worker, original prefixes and all
failed model-free attempts/relocations intact. The optional Arg-fraction heuristic
is not adopted. C1 grants no new open allowance or independent benchmark; new
cohort/metric/chemistry/selector scope returns to scientific discussion, while D49
continues to delegate routine technical checks inside approved work. No GPU,
training, source commit/push, release or external publication/contact follows.

Preserve demonstrated modern numerical improvements. Explain legacy/modern
differences with independent reference and functional evidence; do not modify the
port solely to reproduce legacy approximations. This does not waive faithful
same-provider result receiving, scientific acceptance or execution limits.

Follow the common domain-owner map when selecting providers. PeptideMT owns
its peptide-specific scientific question, design/selection policy, orchestration
and interpretation. Preserve the separate responsibilities of Praxis, Recorda,
Sabueso, Nextia and MolSys-AI and identify cross-component scientific source
links by repository and preferably immutable commit.

For documentation changes, check relative links, navigation, status consistency,
citations and whitespace. Do not claim scientific tests or CI qualification from
a documentation check. The official reporting checker and baseline package tests
are present; they do not qualify Macrel or execute the scientific M1–M8 gates.

Before scientific implementation, complete official W0 receiving. The integrated
starter supplies policy workflows, package metadata, development environments and
guide synchronization; retain its real gates and applicable release controls. Do not fabricate policy pins, admission commits, badges or support
claims. This initial repository publication is not a versioned software release.

For work in `devguide/`, also read `devguide/AGENTS.md`.

Use the published GH Run Receptor for the first inspection of Actions, then
verify required native job/step conclusions. Record both surfaces in the W0
evidence issue. Never infer scientific execution from the baseline CI.

## Registered integration guides

Read the registered consumer guides when working on their respective boundaries:

- `GH_RUN_RECEPTOR_GUIDE.md`
- `PYTEST_RECEPTOR_GUIDE.md`

- `SMONITOR_GUIDE.md`
- `DEPDIGEST_GUIDE.md`
- `ACKREDIT_GUIDE.md` for portable scientific attribution; central consumer
  registration is tracked in `uibcdf/molsyssuite#152`.
