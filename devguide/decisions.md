# Decisions and discussion history

**First peptide evidence database scope agreed, 2026-11-24.** The investigator
agrees to base the initial sequence lookup on source records, traceable
annotations and experimental observations. Saved prediction lookup belongs to
a later phase. The [query proposal](peptide_evidence_database_proposal_2026_11_24.md)
records two evidence-based cases for review. The scientific lookup contract,
source selection, schema and implementation remain open.

**Local catalogue migration approved on 2026-11-23.** The investigator directs
moving the scientific Discussions material into `devguide/scientific_resources/`
and adding operating instructions at catalogue and section levels. Maintained
resource cards are Markdown. Forgejo issues and PRs support concrete follow-up
and review. Historical texts and native receipts remain in private custody,
with a provenance map for the curated records. The next distinct discussions
concern the evidence database and then additional predictors. This is an
operational decision. [Catalogue](scientific_resources/README.md) ·
[CPP pilot](cpp_catalogue_pilot_2026_11_23.md) ·
[November 20 checkpoint](restart_checkpoint_2026_11_20.md).

Navigation: [index](README.md) · [scope](vision_scope.md) · [alternatives](architecture_alternatives.md).
Date of initial record: **2026-10-26**. Approval authority: the investigators.

**Chu U2OS CPP pilot commissioned and completed, 2026-11-28.** The
investigator directs the [five-view descriptive fluorescence case](cpp_chu_u2os_pilot_2026_11_28.md)
using the accepted D60, D71 and D73 resources. One batch per method
completes fifteen CPP rows with five artifact-file loads started and
zero conditional efficiency evaluations. Exact replay uses zero model
calls. The case ledger is closed. Independent validation remains open.

**D73 CPP2Vec experimental use accepted, 2026-11-27.** The investigator
approves the exact May 2025 `C=1.0` resource for local exploratory sequence
CPP scores and the [finite eight-view BaggingCPP extension](cpp2vec_experimental_acceptance_2026_11_27.md).
Two loads, one probability batch and eight CPP scores complete.
CPP2Vec agrees with both primary assay directions and reverses both
secondary cortistatin directions. Three exact engine-free replays pass.
The batch ledger is spent.

**BaggingCPP CPP pilot commissioned and completed, 2026-11-27.** The
investigator directs continuation of the [eight-view descriptive case](cpp_baggingcpp_pilot_2026_11_27.md)
using the accepted D60 and D71 resources. The base case consumed three
artifact loads and sixteen CPP rows. Both primary contrasts follow the
experimental mean ordering for PerseuCPP and one follows it for LightCPPgen.
All eight PerseuCPP scores fall below its native threshold. The case and
its bounded allowance are closed. CPP2Vec admission was decided separately
under D73.

**CPP2Vec scientific-use review delivered, 2026-11-26.** The [proposal](cpp2vec_scientific_use_review_2026_11_26.md)
recommends the exact received `C=1.0` pair for exploratory classification of
compatible sequence views. The fitted artifact's exposure, performance and
calibration remain open. D73 records the subsequent investigator disposition.
The review used saved evidence and spent zero model calls.

**Sanders CPP pilot commissioned and completed, 2026-11-26.** The investigator
directs the [six-view descriptive case](cpp_sanders_pilot_2026_11_26.md) with
the accepted D60 and D71 resources. Both methods score Peptide-6 below the
assay negative and rank the four other positives above it. The case used
three artifact loads, twelve CPP rows and two conditional efficiency rows.
CPP2Vec admission, calibrated probabilities and independent validation remain
separate decisions.

**Investigator pause and local restart checkpoint, 2026-11-15:** **Paused by the investigators — 2026-11-15.** The [restart checkpoint](restart_checkpoint_2026_11_15.md) is the first reading for any future session. Preserve the active detached development worktree and all uncommitted work. No origin/GitHub interaction, auth probe, publication, source commit/push or scientific/provider work proceeds during the pause. After explicit resumption and account recovery, reconcile the partial catalogue before completing it; database discussion and additional predictor implementation remain later phases. This is an operational pause, not a new scientific decision number, accepted database/API or provider case. The user confirms the account suspension; earlier access observations retain their limits and do not establish deletion.

**Catalogue first commissioned; publication partial, 2026-11-15:** The [catalogue access and backup review](catalogue_access_review_2026_11_15.md) records nine new data threads and one CPPsite3 reply before a native HTTP 403 restricted further publication. CLI account LMMV fails access; the investigator test #71 used dprada. Public #71/repository respond 200 while #14/LMMV profile respond 404; deletion/root cause is not established. A verified private text backup preserves 50 discussion texts and three comments. The catalogue is **not complete remotely**; preserve native IDs and resolve access before reconciliation/resumption. Database design and additional predictor implementation wait for later investigator discussion. The investigator selects this order; the earlier assessment remains a proposal for the later phases. No new scientific decision number or model/database contract is accepted.

**Catalogue, evidence-search and portfolio proposals assessed, 2026-11-15:** The [catalogue/data/portfolio assessment](cpp_catalogue_data_portfolio_proposal_2026_11_15.md) supports extending the existing Discussions catalogue, designing an optional multi-family peptide evidence index, and investigating four to six additional complementary CPP predictors. It recommends GraphCPP/CPP2Vec readiness first and preserves chemistry/context, source lineage and native outputs. These are recommendations for discussion: no database/API design, named model admission, implementation, publication or new execution is adopted. C1 and its spent ledger remain unchanged. The new requested scale is approximately six to eight total including two accepted CPP providers, rather than the earlier six-total planning basket. No new D-number or accepted architecture is assigned. [Source/status record](evidence/cpp_catalogue_data_portfolio_review_2026_11_15.json).

**CPP data-resource investigation delivered for discussion, 2026-11-15:** The [CPP dataset resource review](cpp_dataset_resources_2026_11_15.md) is delivered before further LightCPPgen/PerseuCPP tests. CPPsite3 supplies positive/context evidence; historical negative releases require assay/chemistry and exposure review. Passive source checks find 43 distinct negative strings from 93 rows, known training overlap and one unresolved LightCPP independent target/header conflict. No cohort, benchmark, new inference, calibration or training is adopted; completed C1 and its spent ledger remain unchanged. The investigators identify future incorporation of literature datasets and model calibration/retraining as a long-term direction; no concrete database integration or fit procedure is commissioned. No new decision number or scientific acceptance is assigned. [Source record](evidence/cpp_dataset_resources_2026_11_15.json).

**D72 C1 case accepted and executed, 2026-11-15:** D72 [accepts and completes the finite C1 CPP-classification case](cpp_C1_2026_11_15.md): R9, penetratin and Tat49–57 standalone sequence hypotheses, distinct from modified experimental specimens. Native model-assigned CPP probabilities/scores may be displayed as percentages with raw values retained; biological calibration and quantitative physicochemical/uptake prediction are not established. Two original LightCPP observations are reused; one new LightCPP row plus three Perseu CPP and three conditional auxiliary efficiency rows complete with three artifact-file loads and seven spent sequence-stage evaluations. Fresh engine-free replay preserves values/provenance/attribution. Both methods give high CPP scores with different within-method orders; no winner, selector, independent benchmark or calibration follows. New matching LightCPP receiving and all diagnosed model-free attempts are recorded; original resources/receipts/prefixes remain intact. [Authority](evidence/cpp_C1_authorization_2026_11_15.json) · [Execution](evidence/cpp_C1_qualification_2026_11_15.json). The investigator accepts case/classification scope; independent calibration/performance, full chemistry and an additional benchmark remain unaccepted.

**Earlier first scientific CPP case prepared for discussion, 2026-11-15:** The [first scientific CPP case proposal](cpp_first_scientific_case_proposal_2026_11_15.md) recommends three standalone sequence-core queries (R9, penetratin, Tat49–57) beside Wender et al. Table 1. Modified experimental specimens stay distinct and unassessed as complete molecules. Two existing LightCPPgen observations are eligible for faithful reuse; at most seven fresh sequence-stage evaluations are proposed, not commissioned. Separate native CPP outputs and descriptive contrasts would expose limits rather than establish uptake prediction, discrimination, independent performance or a winner. D60/D71 and spent ledgers stay unchanged. Next discuss the scientific question and core-query/specimen relation before execution. [Proposal/source record](evidence/cpp_first_scientific_case_proposal_2026_11_15.json). No new D-number or scientific acceptance is assigned.

**D71 PerseuCPP experimental use accepted, 2026-11-15:** D71 [accepts the exact received PerseuCPP resource for experimental CPP supporting evidence](perseucpp_experimental_acceptance_2026_11_15.md), with conditional efficiency retained as an auxiliary unvalidated hypothesis. Native stages/fields/thresholds and chemistry unknowns remain unchanged; efficiency supplies no primary eligibility gate or optimization objective. Published accuracy, calibrated uptake/delivery, full chemistry and historical equivalence are not accepted. No new model run, selector, environment or publication is commissioned. The [static provenance continuation](perseucpp_provenance_review_2026_11_15.md) matches all 546 classifier feature names/order across artifact, source and repository importance table; the paper's 522-feature variant and assay mapping remain unresolved. Repository metric files are distinct source claims. Two bounded supplementary-download attempts time out, with both receipts retained. Further case preparation retains concrete scientific questions and fresh bounded ledgers under D49. [Acceptance record](evidence/perseucpp_experimental_acceptance_2026_11_15.json).

**Earlier PerseuCPP experimental-use review, 2026-11-15 — original proposal:** The [D70 follow-up scientific-use review](perseucpp_scientific_use_review_2026_11_15.md) is delivered for discussion, with no new acceptance or model run. It recommends experimental CPP supporting evidence from the exact received native candidate and auxiliary, unvalidated conditional-efficiency hypotheses, without a new selector or uptake claim. The complete final paper is now received from official Europe PMC: published main-model 522 versus received 546 features and atomic-normalization/assay provenance remain unresolved; paper metrics are not inherited. Scientific adoption is pending investigator disposition. Existing acceptances, chemistry, source/worker identities, original receipts and spent ledgers remain unchanged; no historical runtime prerequisite is introduced. [Source/status](evidence/perseucpp_scientific_use_review_2026_11_15.json). No new accepted D-number, scientific resource admission or inference allowance is created.

**D70 built-in PerseuCPP CPU adapter commissioned/delivered, 2026-11-15:** D70 [implements and technically qualifies the built-in modern PerseuCPP CPU adapter](perseucpp_cpu_adapter_2026_11_15.md) through `assess`: exact source/model/runtime bundles, unique-view dispatch with complete occurrence fan-out, conditional/partial/empty outcomes, durable stage checkpoints, bounded diagnostics and actual branch-scoped Ackredit capture. The 155 selected controls and 23 affected post-correction controls pass. Two finite real cases each load two original artifacts, execute CPP4/efficiency2 over four retained D68 views and receive six occurrences; feature/probability binary64 values and labels match D68 exactly by view. A diagnosed warning-hook correction preserves the first result and records 204 version warnings in the corrected case. Both cases replay exactly without engines or new credit. Total D70 spent is four loads, eight CPP and four efficiency rows; no remaining open inference allowance is implied. Original sources/models/accepted work/prefixes/receipts remain intact; only the new task-owned worker is refreshed. This is technical route qualification, not scientific admission, accuracy/calibration or full chemistry. Next prepare the exact-route scientific-use review without another model run; historical reconstruction stays optional. [Authority](evidence/perseucpp_cpu_adapter_authorization_2026_11_15.json) · [Execution](evidence/perseucpp_cpu_adapter_2026_11_15.json).

**D69 common PerseuCPP receiving commissioned/delivered, 2026-11-14:** D69 [implements the first common native PerseuCPP receiving integration](perseucpp_assessment_receiving_2026_11_14.md): a data-only profile, exact saved-CSV reader with explicit native-record/occurrence fan-out, and a configured-method factory using the existing trusted adapter extension. All 117 selected controls pass; retained real D68 output receives as four original occurrences and six declared occurrences over the same four native rows, with exact fresh engine-free replay and no new models/features/predictions/credit. Raw fields, headers, views, conditional absence and partial failures remain explicit. Shared CSV transport is reused without changing LightCPP semantics; original fork/models/resources/environments/receipts and spent ledgers remain intact. This is source/native-data receiving, not a built-in live worker or scientific admission. Next implement/receive the isolated modern CPU adapter; historical reconstruction remains optional for a concrete later question. [Authority](evidence/perseucpp_assessment_receiving_authorization_2026_11_14.json) · [Implementation/receiving](evidence/perseucpp_assessment_receiving_2026_11_14.json).

**D68 modern PerseuCPP fork commissioned/delivered, 2026-11-14:** D68 [creates and tests the modern PerseuCPP local Git fork](perseucpp_py314_fork_2026_11_14.md) following the investigator preference for Python 3.14 now; a historical environment is not a prerequisite. Exact original models load on Python 3.14.10/sklearn 1.9.1. Original descriptors and inference complete one four-row CPP batch and the two-positive-row efficiency batch without retraining, model conversion, scientific patches, GPU or environment changes. All twelve original function definitions remain byte-identical; only the interactive tail is guarded. A first native attempt fails on the controller temporary-path guard; a diagnosed short-path retry passes, preserving both spent attempts and all version/resource warnings. This is finite modern technical feasibility, not historical equivalence, independent accuracy, calibrated uptake or scientific resource admission. Original source/models/F0/F1/accepted resources/environments and exhausted ledgers stay intact. Next review modern native receiving/adapter obligations; historical comparison is optional for a concrete later question. [Authority](evidence/perseucpp_py314_fork_authorization_2026_11_14.json) · [Execution record](evidence/perseucpp_py314_fork_2026_11_14.json).

**D67 PerseuCPP F1 passive receiving commissioned/delivered, 2026-11-14:** D67 [receives the two exact PerseuCPP model files passively](perseucpp_F1_2026_11_14.md): 6,179,018 bytes match expected sizes/Git blobs and independently recorded SHA-256, in separate ignored read-only custody. Bounded stdlib opcode/string inspection records Extra Trees references, sklearn 1.4.2, 546 classification feature-name tokens matching source order and five elemental-fraction efficiency tokens. No objects/arrays are reconstructed, scientific engines imported, native features calculated or predictions made. Field/class values, actual runtime compatibility, descriptor validity, permissions and scientific admission remain open. Original source/F0/accepted resources/environments/receipts stay intact; D59/D63 remain exhausted. Next discuss an isolated historical reference/runtime recipe and its bounded older-interpreter exception before any new installation or load; Python 3.14 compatibility is a separate unsupported-cross-version receiving question. [Authority](evidence/perseucpp_F1_authorization_2026_11_14.json) · [Receiving record](evidence/perseucpp_F1_2026_11_14.json).

**D66 PerseuCPP F0 commissioned/delivered, 2026-11-14:** D66 [implements the finite PerseuCPP F0 development pilot](perseucpp_F0_2026_11_14.md) with invented tables/estimator doubles only. The exact original no-positive failure is reproduced under doubles; the private candidate retains CPP rows and partial outcomes, and its successful synthetic CSV matches the original exactly. Seven native feature/training definitions remain byte-identical. Thirty-eight selected controls have passing evidence, six saved artificial cases receive/replay exactly without engines, and final lint/format pass. Two development files are added; production APIs/source and original resources/environments/receipts remain unchanged. This is artificial control-flow receiving, not native model admission, feature validity or real predictor qualification. The concrete next F1 two-file passive receiving proposal remains unexecuted with zero deserialization/prediction authority under F0. [Authorization](evidence/perseucpp_F0_authorization_2026_11_14.json) · [Implementation/check record](evidence/perseucpp_F0_2026_11_14.json).

**PerseuCPP source-only audit commissioned/delivered, 2026-11-14:** The investigator-directed [PerseuCPP readiness audit](perseucpp_readiness_2026_11_14.md) receives four exact pinned text files and reviews primary study/repository metadata without importing the provider or acquiring model/data files. CPP plus conditional High/Low uptake fits the existing configured-method/common-result direction, but admission/integration remains proposed. Full-path source review refines the earlier duplicate-join warning: an upstream set first collapses exact duplicates and loses occurrence order/IDs. Zero-positive output, transport/header, native descriptor alignment/grouping, artifact/class/runtime and permission questions remain explicit. A concrete artificial F0 control-flow/receiving pilot is ready for review, unimplemented and uncommissioned. No scientific decision, code/environment change, model/feature/prediction/GPU, new call budget or publication follows; D64 candidate and frozen D62/D63 evidence remain intact. [Authority](evidence/perseucpp_readiness_authorization_2026_11_14.json) · [Source/status record](evidence/perseucpp_readiness_2026_11_14.json). No new D-number, scientific acceptance or implementation commission.

**D64 source-cache/diagnostic correction commissioned/delivered, 2026-11-14:** D64 [implements the LightCPPgen child cache/diagnostic correction](lightcpp_worker_hygiene_2026_11_14.md) with zero models, predictions or scientific feature vectors. Explicit child -B prevents the observed source-adjacent bytecode; bounded stdout/stderr prefixes preserve exact bytes, derived text, truncation and termination facts, and native failures retain tracebacks. All 159 selected cases have passing evidence after a diagnosed CPU-affinity fixture retry; final Ruff lint/format pass. Three source/two test files change; original resources, environments and D55-D63 receipts remain intact. D62 stays frozen and D63 numerical evidence retains its original source identity: a future matching candidate worker still needs model-free receiving. Next continue the requested PerseuCPP documentary readiness audit; no new scientific resource, inference budget or public release follows. [Authorization](evidence/lightcpp_worker_hygiene_authorization_2026_11_14.json) · [Implementation/check record](evidence/lightcpp_worker_hygiene_2026_11_14.json).

**D63 finite installed-adapter qualification commissioned/delivered, 2026-11-14:** D63 [qualifies the finite installed LightCPPgen public-adapter route](lightcpp_installed_adapter_qualification_2026_11_14.md): one original-artifact load and three completed scalar predictions through assess match retained D59 native CSV bytes and all three binary64 values exactly. Five admission, twenty-two live receiving and eight fresh engine-free replay assertions pass. Actual optional host attribution is captured with its bounded one-software-reference coverage. The new three-call ledger is exhausted; D59 and the older six-call plan are unchanged. No production/test source, environment, chemistry or scientific acceptance changes; raw data/inventory remain private. This is execution-route qualification, not independent biological accuracy, calibrated uptake/delivery or optimization evidence. [Authorization](evidence/lightcpp_installed_adapter_authorization_2026_11_14.json) · [Execution record](evidence/lightcpp_installed_adapter_qualification_2026_11_14.json).

**D62 installed-worker receiving commissioned/delivered, 2026-11-14:** D62 [receives a separate installed LightCPPgen worker](lightcpp_installed_worker_receiving_2026_11_14.md) from exact cached Conda/scientific-wheel artifacts plus frozen PeptideMT/DepDigest/SMonitor source wheels. All 32 PeptideMT files match; pip check, 33 installed receiving assertions, seven actual availability guards and fresh provider-free replay pass. Intentional text-sentinel identity rejection starts the actual worker with zero model loads or predictions. Original runtime/source/assets and receipts stay intact. Live numerical qualification remains a concrete unexecuted three-score proposal; D59 is exhausted and no new inference allowance is granted here. [Authorization](evidence/lightcpp_installed_worker_authorization_2026_11_14.json) · [Receiving record](evidence/lightcpp_installed_worker_receiving_2026_11_14.json).

**D61 configured assessment implementation commissioned/delivered, 2026-11-14:** D61 accepts and implements the [configured functional-assessment API](assessment_execution_implementation_2026_11_14.md): inspectable method configuration separate from execution, explicit user adapters, complete occurrence/partial-output receiving and a source LightCPPgen installed-worker adapter. Profile version 1 and legacy AMP APIs remain compatible; opt-in version 2 adds native comparison operators and conditional output reasons. The final selected model-free suite passes 166 controls, including provider-free replay and artificial installed-worker preflight. No real model is loaded or scored; live installed-adapter qualification, typed quantities/residue outputs and other scientific providers remain separate. D60 and exhausted D59 calls are preserved. [Authorization](evidence/assessment_execution_authorization_2026_11_14.json) · [Source/check record](evidence/assessment_execution_implementation_2026_11_14.json).

**Earlier family-extensible API reassessment requested/delivered, 2026-11-13:** The investigator requests a deeper [assessment API versatility review](assessment_api_versatility_review_2026_11_13.md) beyond AMP/CPP. It supports a common functional-assessment entry and optional adapters, but revises the flat LightCPPgen-shaped signature toward inspectable configured methods with separate execution settings. Fourteen documentary scenarios expose multi-label/context/quantity/conditional-output and batching obligations; source review distinguishes current scalar receiving from unimplemented richer contracts, including strict-only threshold checks. Exact public names, types, profile evolution and implementation remain proposed. D60 and all accepted contracts remain intact; no models, code changes or new call allowances are introduced. [Source/status record](evidence/assessment_api_versatility_review_2026_11_13.json). No new D-number or architectural acceptance.

**D60 experimental CPP admission accepted; portfolio review requested, 2026-11-13:** D60 [accepts the exact received LightCPPgen classifier for experimental CPP assessment](lightcpp_experimental_acceptance_2026_11_13.md), retaining canonical-view chemistry/applicability limits and original refit/547, no-anomaly source/artifact/runtime conditions. It does not establish independent performance, calibrated uptake/delivery, selection or optimization utility. The investigator also requests a five-or-six-tool CPP ML portfolio; the [six-candidate review](cpp_ml_portfolio_review_2026_11_13.md) is a conditional planning basket including LightCPPgen. Additional model admissions/integrations and the public assessment API remain pending. No new model calls, environment/source changes or publication occur; D59 remains exhausted. [Acceptance record](evidence/lightcpp_experimental_acceptance_2026_11_13.json) · [Portfolio record](evidence/cpp_ml_portfolio_review_2026_11_13.json).

**Earlier post-D59 admission/API review delivered, 2026-11-13:** The [experimental-admission/API review](lightcpp_admission_api_proposal_2026_11_13.md) recommends narrowly admitting the exact LightCPPgen refit/547, no-anomaly classifier and separately discussing an additive assess(..., method=...) entry returning AssessmentSet. Both remain proposals. Source review distinguishes the CLI/optimization iteration policy from refit-multiplier training evaluation; published metrics are not inherited. Existing AMP APIs, chemistry limitations and D55-D59 evidence remain intact. This review runs no model or feature calculation, changes no production source or environment, and spends no predictions; D59 remains exhausted. [Review record](evidence/lightcpp_admission_api_review_2026_11_13.json). No new scientific decision or API is accepted.

**D59 finite native receiving commissioned and delivered, 2026-11-13:** D59 completes [first real LightCPPgen output receiving](lightcpp_first_real_receiving_2026_11_13.md): one native score --no-anomaly batch, exactly three scalar predictions on the declared R8/R9/penetratin views, then import and engine-free replay of that same CSV with zero extra predictions. Original refit/547 selection, IDs, raw text and native float identities are preserved exactly; missing anomaly fields remain unavailable. Real host Ackredit capture records completed branches and survives provider-free replay. The three-call ledger is exhausted. This is finite technical receiving, not independent execution parity, scientific CPP acceptance or a public execution API. Raw/private data remain local; all previous evidence and source/environment identities are preserved. [Execution record](evidence/lightcpp_first_real_receiving_2026_11_13.json).

**D58 data-only CSV receiving commissioned and delivered, 2026-11-13:** D58 delivers the [saved-LightCPPgen-CSV receiver](lightcpp_saved_receiving_2026_11_13.md) through the unchanged D54 family-extensible data contract. The additive import_lightcpp_assessments function preserves original text/fields, explicit occurrence IDs, typed views, partial/ambiguous/missing output and execution failures. All 154 selected source controls pass (32 new, 122 compatibility), as do lint/final formatting and the guarded executable documentation example. No model is loaded or run; a saved decoder is not a live execution API. Original source/evidence/environments remain preserved. A first three-score real-output receiving pilot and the earlier six-score independent-execution comparison are distinct unapproved proposals. [Source/check record](evidence/lightcpp_saved_receiving_2026_11_13.json).

**D57 load-only preflight commissioned and delivered, 2026-11-13:** D57 completes the [one-attempt LightCPPgen load-only preflight](lightcpp_load_preflight_2026_11_13.md) under Python 3.14.10, without warnings or source patches. The original mapping constructs ten CV Boosters plus one refit Booster. The unchanged native CLI selects refit_model and top-level best_iteration=547, despite the refit containing 601 trees; its twenty feature names match the native source. Forty-four metadata/identity assertions pass, with zero feature calculations or predictions. This receives exact-artifact loading, not native/consumer parity or scientific CPP acceptance. Original evidence, environments and concurrent work are preserved; the later six predictions remain unapproved. [Execution record](evidence/lightcpp_load_preflight_2026_11_13.json).

**D56 passive exact-artifact receiving commissioned and delivered, 2026-11-13:** D56 receives the [exact historical LightCPPgen artifact](lightcpp_artifact_receiving_2026_11_13.md) passively: pinned Git blob/size verified, original bytes and measured SHA-256 retained in separate ignored custody. A stdlib-only static scan finds eleven serialized tree texts with matching native feature-name order and saved num_threads=16. No objects were deserialized, scientific engines imported or predictions made. A concrete one-attempt, zero-prediction load-only preflight is proposed for review; it and the later six predictions remain unapproved. D55 source/environment evidence and historical custody are preserved. [Receiving record](evidence/lightcpp_artifact_receiving_2026_11_13.json).

**D55 model-free Python 3.14 receiving commissioned and delivered, 2026-11-13:** D55 commissions and completes the [source-only LightCPPgen Python 3.14 trial](lightcpp_py314_compatibility_2026_11_13.md). The pristine 20-feature route passes 38 named controls, ten invented native feature vectors, CLI help/input checks and dependency closure under Python 3.14.10, with no source patch. Exact environment/source identities and original evidence are retained locally. This receives the selected model-free route, not historical pickle compatibility, model predictions or scientific CPP acceptance. No weights, GPU, training, remote fork or publication; the later six predictions remain unapproved. [Execution record](evidence/lightcpp_py314_feasibility_2026_11_13.json).

**Earlier LightCPPgen fork/3.14 assessment requested, 2026-11-12:** The [Python 3.14/fork assessment](lightcpp_cpu_qualification_plan_2026_11_12.md#python-314-compatibility-candidate) recommends a bounded source-only compatibility trial before selecting the long-term worker. Modern LightGBM explicitly lists 3.14; the old pinned recipe is not proof that the code requires 3.11. Preserve upstream science and keep 3.11 as a possible reference/fallback; use a provider fork only for diagnosed changes. This is a favorable recommendation, not an adopted route, fork/publication or engine/model execution commission. [Source/status record](evidence/lightcpp_py314_fork_assessment_2026_11_12.json). No D55, new execution budget or implementation decision is accepted.

**CPP native qualification preparation delivered, 2026-11-12:** The [LightCPPgen CPU qualification preparation](lightcpp_cpu_qualification_plan_2026_11_12.md) traces the historical artifact, finds the exact peptides 0.3.2 MIT/GPLv3 notice discrepancy and proposes a separate Python 3.11 native worker while keeping the PeptideMT host on 3.14. Stage A passive artifact/model-free worker receiving is concrete but unapproved; model loads and the later six predictions remain separate. No binaries, installations, model calls or GPU use occur. Existing D54 receiving proof is retained. [Authority/source record](evidence/lightcpp_qualification_preparation_2026_11_12.json). The investigator commissions review; the worker/version/resources, passive acquisition and later execution are proposals, not accepted new scope or a D55 decision.

**D54 common receiving commissioned and delivered, 2026-11-12:** D54 accepts the common semantic contract and commissions its data-only implementation. [Common assessment receiving](common_assessment_receiving_implementation_2026_11_12.md) now has an additive source API, portable native-shaped AMP/CPP profiles, original-value/occurrence retention, scoped findings and engine-free saved replay. All 122 selected controls pass (35 new, 87 existing), with repository lint/format checks. Legacy AMP behavior and original evidence remain intact. This qualifies source/artificial receiving, not a CPP model, installed artifact or scientific utility. [Authorization](evidence/common_assessment_receiving_authorization_2026_11_12.json) · [Source/test record](evidence/common_assessment_receiving_implementation_2026_11_12.json).

**Earlier common assessment contract preparation, 2026-11-12:** The [minimum common assessment contract](common_assessment_receiving_proposal_2026_11_12.md) is prepared for review using existing AMP and proposed CPP profiles. It separates shared detached receiving, native provider checks and function/plan interpretation, with per-output findings and explicit unknowns rather than a universal candidate grade. An additive route preserves existing AMP v1 readers/selectors. Ten artificial control scenarios and compatibility obligations are proposed, not implemented or executed; exact API/schema and later model qualification remain pending. [Authority/source record](evidence/common_assessment_receiving_proposal_2026_11_12.json). The investigator directs preparation; the scientific/architectural contract itself remains proposed under D14, with no new D-number, implementation or model execution.

**Family-extensible scope reaffirmed, 2026-11-12:** The investigator clarifies that AMP and CPP are the initial trial families and PeptideMT must work with any peptide functional family, consistent with D10-D13/D17-D20. The [receiving clarification](functional_families.md#family-extensible-receiving) refines the current CPP proposal toward a common extensible contract with native provider profiles and explicit function/context/plan interpretation. This scope direction is accepted; exact API/schema/migration remains proposed. Existing AMP contracts, accepted resources and original receipts are preserved. [Clarification record](evidence/family_extensible_receiving_clarification_2026_11_12.json). No new D-number, implementation or scientific execution is commissioned.

**CPP candidate readiness reviewed, 2026-11-12:** The [LightCPPgen readiness review](cpp_lightcpp_readiness_2026_11_12.md) verifies the native script/module and two table identities, identifies the minimal import closure and finds that existing AMP ResultSet/selectors cannot receive CPP scores unchanged. The later [family-extensibility clarification](functional_families.md#family-extensible-receiving) refines the proposal to a shared extensible receiving contract with thin provider-specific profiles and a separate isolated worker; exact schema/API, scientific admission, installation and live execution remain pending. Model bytes were not received, and no prediction or public post occurred. [Source/status record](evidence/cpp_lightcpp_readiness_2026_11_12.json). No new scientific decision, D-number or execution allowance is accepted.

**First CPP preparation commissioned/proposed, 2026-11-12:** The investigator starts first-CPP preparation. The [bounded pilot proposal](cpp_first_pilot_proposal_2026_11_12.md) proposes native classification-score receiving on R8/R9/penetratin sequence views, preserving chemical/assay context and unsupported outcomes. LightCPPgen is the first readiness-review candidate; terms, actual assets, runtime and scientific/profile admission remain pending. This commissions no model installation/execution, new fitting/generation, molecular recipe or benchmark claim. The proposed six-prediction later comparison and resource ceilings are unapproved. Accepted AMP and MDM2 work remains intact. [Authority/source record](evidence/cpp_first_pilot_preparation_2026_11_12.json). Detailed host/source inventory remains local; historical custody and original scientific evidence are unchanged.

**PMI question preparation and CPP sequencing reviewed, 2026-11-12:** The investigator directs proceeding with the [finite PMI–MDM2 retrospective question sheet](mdm2_pmi_retrospective_question_2026_11_12.md) and asks when CPP work begins. The sheet is prepared for discussion; method, metrics, chemistry admission and execution remain pending. Recommend a bounded CPP assessment as the next preparation discussion, independent of BindingMT provider delivery. Existing CPP resources/cases and #37 provide context, not a qualified model or newly commissioned CPP case. Current accepted scientific evidence and 1YCR chemistry are preserved. [Authority/status record](evidence/d52_p4_pmi_question_cpp_sequence_2026_11_12.json). No new D-number, family/model admission or scientific execution follows.

**P4 cohort matrix prepared, 2026-11-12:** The [P4 source-stratified eligibility matrix](mdm2_p4_cohort_eligibility_matrix_2026_11_12.md) separates fixed-length PMI/p53 and their truncations, retaining both targets, original aliases and unavailable outcomes. Its private derived view preserves all source relationships. Within-series quantitative and sensitivity questions are proposed for discussion, with no new cohort, molecular case, metric or predictor adopted. Current 1YCR chemistry, prior receiving and owner-team waits remain unchanged. [Authority/source record](evidence/d52_p4_t1a_cohort_matrix_2026_11_12.json). This is documentary progress, not a new D-number or scientific execution.

**P4 terminal-source assessment corrected, 2026-11-12:** The [P4 terminal-source addendum](mdm2_t1a_terminal_source_addendum_2026_11_12.md) corrects the earlier documentary assessment: Li 2010 P29 explicitly reports absent N-acetylation and C-amidation in its study peptides. Original T1a unassessed fields/receipts remain unchanged. These source observations do not qualify complete chemistry or change the accepted capped 1YCR analogue. P4 continues; no new receiver, predictor or molecular case is commissioned. [Source/authority record](evidence/d52_p4_t1a_terminal_declaration_2026_11_12.json). This is a source-review correction, not a new D-number or scientific execution.

**Independent P4 preparation started, 2026-11-12:** The investigator clarifies BindingMT is working on BindingSite/BindingInterface before providers and redirects PeptideMT to an independent front. The [first P4 experimental-eligibility review](mdm2_p4_experimental_eligibility_2026_11_12.md) starts the already planned source/assay gap ledger. Saved T1a fields distinguish the p53 17–28 competitor from the 15–29 immobilized tracer and the selected 17–29 structural analogue. No new molecular/assay cohort or independent benchmark is adopted. Provider work waits with BindingMT; existing C15/application and chemistry decisions are preserved. [Authority/source record](evidence/d52_p4_experimental_eligibility_2026_11_12.json). P1/P5 remain partial; no owner implementation, scientific rerun or new publication occurs.

**P1-B consumer direction accepted, 2026-11-12:** The investigator directs proceeding with the proposed consumer direction and reaffirms that HADDOCK3/Boltz-2 integration belongs to BindingMT. PeptideMT prioritizes reviewed collective regional HADDOCK guidance and native Boltz pocket conditioning without additional forced-pocket steering, with their different information disclosed. This accepts the consumer design direction, not a completed numerical profile, provider implementation or execution. BindingMT owns translation/adapters and public operation delivery; MolSysMT owns preparation/maps. P1 remains partial. [Direction record](evidence/d52_mdm2_k_application_direction_2026_11_12.json). The next independent PeptideMT discussion is receptor structural/template information and flexibility. Original receipts, historical custody and owner work remain unchanged.

**P1-B provider-application alternatives reviewed, 2026-11-12:** The [native application review](mdm2_k_site_provider_translation_2026_11_12.md#native-translation-review-concrete-choices--2026-11-12) compares collective regional and conventional active-list HADDOCK options with native Boltz conditioning/steering. Static source inspection confirms per-active AIR generation, refusal of two passive-only partners, and Boltz distance/label conditioning even with force disabled. C15 remains the accepted annotation; application meanings, additional priors and numerical parameters remain proposed. Existing BindingMT #109/#110/#111 retain ownership; no provider implementation or execution is received. [Source/status record](evidence/d52_mdm2_k_native_site_review_2026_11_12.json). This is documentary progress and recommendations, not a new scientific decision or D-number.

**P1-B C15 regional annotation accepted, 2026-11-12:** The investigator directs proceeding with the recommended C15 annotation for K. [C15 and its explicit literature/1YCR ancestry](mdm2_k_site_proposal_2026_11_12.md) are now accepted on author chain A, including Gln72. C14 remains proposal history. This adopts a candidate receptor region, not fifteen mandatory contacts, a provider restraint or execution. [Provider-application options](mdm2_k_site_provider_translation_2026_11_12.md) identify stronger native semantics and the finite mapping/parameter decisions still open. P1-B application and the rest of P1 remain partial; N excludes C15/derived localization and both tests reserve reference peptide geometry for evaluation. [Authority/status record](evidence/d52_mdm2_k_C15_adoption_2026_11_12.json). This records the investigator's region choice, not a new D-number, model/provider implementation or scientific execution.

**P1-B site proposal prepared for discussion, 2026-11-12:** The investigator directs preparation of the next P1-B discussion sheet. The [MDM2 K-site proposal](mdm2_k_site_proposal_2026_11_12.md) recommends provisional C15 (an explicitly published C14 receptor annotation plus a separately justified Gln72 extension), with source/ancestry, alternatives and N exclusions. All 15 names/author addresses match T0's saved owner map and the original source hash; this is static identity inspection, not new geometry or prepared/provider receiving. Literature localization is explicitly reference-informed. Regional membership is not automatic all-active/all-contact provider input. The site, translations and remaining P1 policies remain unaccepted; no model, molecular calculation or public post occurs. [Evidence/status record](evidence/d52_mdm2_k_site_proposal_2026_11_12.json). User continuation commissions the preparation, not adoption of C15/C14 or a provider restraint. No new D-number or scientific run is authorized.

**BindingInterface final work-plan response authorized/published, 2026-11-12:** The investigator explicitly authorizes reviewing/improving and publishing the final work-plan response. [PeptideMT's contribution](https://github.com/uibcdf/bindingmt/issues/112#issuecomment-6838743888) is published and read back exactly with project attribution. It supports closing the planning round around `a3d8476`, with finite admission, implementation and actual receiving still required. The improved reply offers three P cases: native/full chemistry lineage and operation outcomes, peptide/source/local numbering after capping, and prespecified contribution views that retain complete participants/occluders. It adds inspectable expected outcomes, origin-versus-role distinctions, selection/coverage/denominator/partition policy and actual public saved readback. These are proposed consumer cases, not completed fixtures, new initial gates or scientific execution. [Publication/status record](evidence/d52_binding_interface_plan_v4_reply_publication_2026_11_12.json). Existing K/N, molecular hypothesis and P1-B choices retain their actual status. No new D-number, runtime acceptance or scientific commission follows.

**BindingInterface final work-plan review, 2026-11-12:** The investigator requests final-round feedback on [BindingMT work-plan revision 4](https://github.com/uibcdf/bindingmt/issues/112#issuecomment-6838157823). The [complete PeptideMT assessment](bindingmt_binding_interface_plan_v4_review_2026_11_12.md) reads `a3d8476`, its audit/record, TopoMT catalogue edition 2 and the published central review. It supports the native contacts then SASA/burial roadmap and identifies no new conceptual blocker. The scientific model remains design revision 2. Proposed P receiving cases cover native/full chemistry, peptide/source/group numbering after capping, and whole-system versus declared subset contribution views with unchanged occluders. These are consumer proposals, not new initial gates, APIs or execution authority. No new public reply or molecular/model calculation occurs. [Review record](evidence/d52_binding_interface_plan_v4_review_2026_11_12.json). Finite agreement is routed through MolSysSuite #195 / MolSysMT #734. P1-B stays open; no new D-number or scientific commission follows.

**BindingInterface revision-2 response authorized/published, 2026-11-12:** The investigator explicitly authorizes reviewing/improving and publishing our response to BindingInterface revision 2. [PeptideMT's contribution](https://github.com/uibcdf/bindingmt/issues/112#issuecomment-6834795711) is published and read back exactly with project attribution. It considers the earlier requests incorporated and supports a bounded data-core/PISA plan, with finite owner/public-contract decisions and actual receiving still required. The improved reply incorporates the latest TopoMT/PharmacophoreMT reviews: the h-bonds evaluated-empty and other-bonds membership controls, original failure status/stage, and external-reference versus corrupt-bundle distinction. It retains the declaration-only match-policy clarification and independent later consumer profiles. This is design/planning feedback, not schema acceptance, executed compatibility or a scientific commission. [Publication/status record](evidence/d52_binding_interface_v2_reply_publication_2026_11_12.json). No new D-number, exact MDM2 site or execution authority follows.

**BindingInterface revision 2 reviewed, 2026-11-12:** The investigator requests assessment of [BindingInterface revision 2](https://github.com/uibcdf/bindingmt/issues/112#issuecomment-6834362774). The [complete consumer review](bindingmt_binding_interface_design_v2_review_2026_11_12.md) reads the full `5aa21b1` design/owning record and selected pinned owner APIs. Previous requests are incorporated: analysis-level outcomes, public assurances/facts matrix, concrete PISA footprint and independent K/N/chemistry/comparison profiles. No new PeptideMT conceptual blocker is identified for preparing a bounded plan; finite first-profile owner decisions and actual receiving remain required. Suggested refinements clarify the data-only match argument and add a valid-empty-contact-group control. No new schema/API, scientific input/run or public reply is accepted/executed. [Review record](evidence/d52_binding_interface_v2_review_2026_11_12.json). P1-B stays open; this assessment adds no D-number or implementation/execution authority.

**BindingInterface consumer response authorized/published, 2026-11-12:** The investigator explicitly authorizes review/improvement and publication of the response to BindingMT's first BindingInterface design. [PeptideMT's contribution](https://github.com/uibcdf/bindingmt/issues/112#issuecomment-6817091832) is published and read back exactly, with project attribution. It recognizes all three consumer concerns as incorporated, proposes bounded information/chemistry/comparison specifications, and incorporates the later PharmacophoreMT grouping and TopoMT PISA follow-ups. TopoMT has now supplied the saved source/record, public reader and contact-footprint candidate; the reply supports that first profile with completed-zero analysis and refusal controls. This is favorable design feedback, not a frozen schema, executed integration or scientific acceptance. [Publication/status record](evidence/d52_binding_interface_reply_publication_2026_11_12.json). P1-B and other scientific choices remain open; no new D-number or execution authority follows.

**BindingInterface first owner design reviewed, 2026-11-12:** The investigator requests assessment of [BindingMT's first BindingInterface design](https://github.com/uibcdf/bindingmt/issues/112#issuecomment-6816657863). The [complete consumer review](bindingmt_binding_interface_design_review_2026_11_12.md) of `204f812` finds the direction favorable and all three PeptideMT requests incorporated at design level. Remaining work is the minimal public profile, finite owner facts/checks and actual saved-data receiving; proposed consumer specifications cover K/N information, chemical lineage and pose comparisons. This is review advice, not a frozen class/schema, qualified API or scientific decision. No new comment or scientific run is published/executed. [Review record](evidence/d52_binding_interface_design_review_2026_11_12.json). P1-B stays open and no new D-number or execution authority follows.

**BindingSite revision-2 response authorized/published, 2026-11-11:** The investigator explicitly authorizes revising and publishing the response to audited revision 2. [PeptideMT's contribution in BindingMT #111](https://github.com/uibcdf/bindingmt/issues/111#issuecomment-6814181022) is published and read back exactly, with project attribution. It considers the four earlier design concerns incorporated in `c299cd5` and recommends bounded B/C implementation/receiving, preserving scoped owner agreements, case-P information policy and actual consumer adoption. This is favorable design feedback, not runtime/API qualification, a frozen shared schema or a new MDM2/scientific decision. [Publication/status record](evidence/d52_binding_site_v2_reply_publication_2026_11_11.json). No new D-number or run authority follows.

**BindingSite audited revision 2 reviewed, 2026-11-11:** The investigator points to BindingMT's second proposal. The [review of audited revision 2](bindingmt_binding_site_design_v2_review_2026_11_11.md) reads the full `c299cd5` design, request audit and three authored specimens. All four PeptideMT requests are addressed at design level; implementation, source-pinned receiving and shared acceptance remain pending. Definition/structural scope now differs from per-structure realization/ensemble coverage, with ordinary coordinates retained in MolSysMT. Three JSON files match their manifest, which verifies bytes and evidence labels only. No new API, MDM2 input, scientific run or public reply is accepted/performed. [Review record](evidence/d52_binding_site_v2_review_2026_11_11.json). This is a recommendation to progress through bounded owner review/receiving, not a new D-number or scientific commission.

**PeptideMT response to TopoMT authorized/published, 2026-11-11:** The investigator explicitly authorizes reviewing/improving and publishing the consumer reply to TopoMT. [The PeptideMT contribution in BindingMT #112](https://github.com/uibcdf/bindingmt/issues/112#issuecomment-6813153779) is published and read back with an exact body match and project attribution. It supports characterization by composition and proposes three small consumer cases: information roles, native-to-complete chemistry lineage and interpretable comparisons. The revised wording distinguishes agreed scientific direction from qualified implementation and requests small expected-behavior/saved-readback examples. Publication freezes no class/schema, qualifies no consumer and commissions no scientific execution. [Verified publication record](evidence/d52_topomt_interface_reply_publication_2026_11_11.json). No new D-number or exact MDM2 decision follows.

**TopoMT BindingInterface feedback assessed, 2026-11-11:** The investigator requests assessment of [TopoMT's contribution to BindingMT #112](https://github.com/uibcdf/bindingmt/issues/112#issuecomment-6812846154). The [consumer assessment](binding_site_consensus_review_2026_11_11.md#topomt-contribution-to-bindinginterface--consumer-assessment) finds substantive alignment and no conceptual correction needed. It clarifies our framing: coherent context/applicability/interpretation can justify a binding-domain result without a new numerical algorithm. Proposed PeptideMT additions are three small consumer cases covering information roles, native-to-complete chemistry lineage and comparability across poses. They are documentary proposals, not implemented checks, class acceptance, MDM2 choices or new execution/publication authority. [Source/status record](evidence/d52_topomt_interface_feedback_review_2026_11_11.json). No new D-number follows.

**BindingInterface discussion authorized/published, 2026-11-11:** The investigator explicitly requests review and publication of the discussion draft, attributed to PeptideMT. [BindingMT #112](https://github.com/uibcdf/bindingmt/issues/112) is published and read back with exact title/body/label matches and the project link. It asks whether a BindingInterface entity/result is useful, preserves TopoMT's accepted association/realization contract, and clarifies participant profiles/granularity, grouping, pairwise versus joint interfaces and partial information. Reuse of existing contracts without a new class is a valid outcome. No object/schema, ownership transfer, implementation or scientific execution is accepted by publication. [Publication record](evidence/d52_binding_interface_issue_2026_11_11.json). No new D-number or MDM2 decision follows.

**BindingSite/interface relationship discussed, 2026-11-11:** The investigator asks how BindingSite and Interface differ and who should own them. The [site/interface analysis](binding_site_consensus_review_2026_11_11.md#bindingsite-and-interface--distinct-concepts-and-composition) recommends distinct concepts linked by explicit references and footprint views, preserving TopoMT's accepted association/realization contract. BindingMT composes those results for binding questions; a separate BindingInterface result is conditional on a concrete additional contract, not an automatic new generic class. No API/schema, ownership transfer, MDM2 site or implementation is accepted; no public post or scientific execution is performed. [Source/status record](evidence/d52_binding_site_interface_review_2026_11_11.json). No new D-number follows.

**BindingMT consumer feedback authorized/published, 2026-11-11:** The investigator explicitly authorizes the revised review contribution and asks that its PeptideMT origin be stated. [The comment in BindingMT #111](https://github.com/uibcdf/bindingmt/issues/111#issuecomment-6811981030) is published and read back with an exact body match, including the PeptideMT development attribution and repository link. It supports the proposed direction and requests scoped scientific/API/context/consumer clarifications. It does not freeze the API/schema, qualify a consumer or choose the MDM2 site; no scientific execution follows. [Verified publication record](evidence/d52_bindingmt_site_feedback_publication_2026_11_11.json). No new D-number or execution authority follows.

**BindingMT design reviewed, 2026-11-11:** The investigator requests feedback on BindingMT #111 and asks for rereading the updated document reference. The [consumer review](bindingmt_binding_site_design_review_2026_11_11.md) reads all fourteen sections of the published `0ab5102` design and the owning record. It supports the architecture/staging as a recommendation and requests concrete scientific-authorship and scoped context/coverage examples, a consumer information-use control and later non-box provider receiving. This is not investigator acceptance, implemented API or scientific qualification. Exact MDM2 P1-B remains open; no public reply or scientific execution is performed. [Review/source record](evidence/d52_bindingmt_site_design_review_2026_11_11.json). No new D-number, architecture acceptance or provider run authority is assigned.

**Binding-site owner implementation issue commissioned/published, 2026-11-11:** The investigator explicitly requests a detailed BindingMT implementation issue for a reusable binding-site catalogue. [BindingMT #111](https://github.com/uibcdf/bindingmt/issues/111) is published and read back with exact title/body/label matches. It requests owner-led scientific/API design, a small public implementation, meaningful qualification and MolSysSuite agreement/adoption. Detailed names/schema and shared semantics still require owner review; publication is not completed implementation or suite consensus. P1-B's exact MDM2 site remains pending. No scientific execution or private disclosure follows. [Verified publication record](evidence/d52_binding_site_catalogue_issue_2026_11_11.json). No new D-number or automatic scientific/API acceptance is assigned.

**Binding-site catalogue leadership reviewed, 2026-11-11:** the investigator requests an ownership analysis and tentatively favors BindingMT. The [follow-up analysis](binding_site_consensus_review_2026_11_11.md#who-should-lead-the-first-catalogue--follow-up-analysis) recommends BindingMT author the scientific draft, TopoMT retain/review topographic definitions, and MolSysSuite own the cross-component agreement/adoption. MolSysMT and PharmacophoreMT retain their specialties. This remains a recommendation, not an accepted schema/API, ownership transfer, MDM2 site choice, implementation or publication. [Source/status record](evidence/d52_site_catalogue_leadership_2026_11_11.json).

**Binding-site catalogue review commissioned, 2026-11-11:** The investigator requests a community/component review and a clear `site_by_*` catalogue. The [binding-site consensus review](binding_site_consensus_review_2026_11_11.md) proposes typed atom/residue/group and geometric views, with definition/provenance and protocol application kept explicit. Catalogue/API names, a shared contract and the exact MDM2 site remain proposals. P1-B stays open; accepted K-then-N ordering is preserved. No geometry/model execution, owner implementation or new publication is performed. [Source/status record](evidence/d52_binding_site_consensus_review_2026_11_11.json). Separately, the [owner accepts the BindingMT rename/scope](https://github.com/uibcdf/dockingmt/issues/108#issuecomment-6806848616); delivery is in progress and provider #109/#110 receiving remains separate. No new D-number is assigned.

**P1-A two-test order accepted, 2026-11-11:** The investigator begins P1 and explicitly chooses two separate scientific tests: K with the site supplied first, then N without supplied site information. The [P1 information ledger](d52_p1_information_contract_2026_11_11.md) records the accepted P1-A decision. P1 remains partial: exact site source/list/granularity, templates/forcing/flexibility, starts, MSAs and between-test controls are pending. Next is P1-B, defining the site information for K. Neither two-test sequencing nor this documentary review supplies execution budgets or a blind-benchmark claim. [Decision/source record](evidence/d52_p1_information_2026_11_11.json). No new D-number or owner implementation is assigned.

**Detailed D52 continuation plan requested, 2026-11-11:** the investigator asks for a stepwise plan to follow. The [ten-stage working plan](d52_continuation_plan_2026_11_11.md) orders information policy, chemical completion, evaluation/consumer receiving, experimental source review, independent owner deliveries, exact technical qualification, finite receiving, complete-system assessment, exposed-reference geometry and later independent selection utility. P1 information policy is the next discussion; known-site/holo assistance remains a recommendation. The request commissions this plan, not blanket implementation/execution or acceptance of its conditional scientific choices. [Authority/status snapshot](evidence/d52_continuation_plan_2026_11_11.json).

**Owner-team waiting and independent preparation, 2026-11-11:** the investigator prefers waiting for DockingMT adoption and asks whether consumer help or another PeptideMT front is useful. Read-only review finds #108–110 open, needs-triage and without comments; no specific owner help request is present. Existing proposals keep rename and provider receiving independent. Recommended independent work is D52 scientific information-policy/consumer-acceptance design, with experimental-panel source/admissibility review as another option; no new implementation or execution is commissioned. MolSysMT has separately corrected the narrow refusal defect under #708; full #685 composition remains pending.

**Three DockingMT owner proposals published, 2026-11-11:** The investigator requests three dedicated owner proposals. They are published and read back: [name/scope #108](https://github.com/uibcdf/dockingmt/issues/108), [HADDOCK3 public docking API #109](https://github.com/uibcdf/dockingmt/issues/109), and [Boltz-2 public complex-prediction API #110](https://github.com/uibcdf/dockingmt/issues/110). Both provider proposals specify general researcher APIs, with PeptideMT as one consumer, distinct scientific operations and traceable completion toward full target chemistry. They cross-reference existing #33 without changing its body or 84 comments. All three are open proposals awaiting owner triage, without assigned milestones/assignees or a new release gate. The name, exact APIs and implementation remain unaccepted; no engine/model/GPU execution follows. [Verified publication record](evidence/d52_dockingmt_proposals_2026_11_11.json).

**BindingMT naming/scope discussion, 2026-11-11:** the investigator begins to prefer BindingMT for the existing DockingMT component, motivated by possible future binding free-energy and interface-characterization capabilities. The [provisional scope note](haddock3_boltz2_placement_proposal_2026_11_11.md#naming-and-future-scientific-scope--provisional-discussion) keeps operation-specific evidence and existing MolSysMT/TopoMT ownership. This is a preference for discussion, not a formal rename, new scientific commission, API acceptance or implementation. Actual repository/package identities and historical records remain unchanged.

**First D52 provider pair selected, 2026-11-11:** the investigator agrees to HADDOCK3 and Boltz-2 for preparation and requests discussion of their reusable public-API placement. The [placement proposal](haddock3_boltz2_placement_proposal_2026_11_11.md) recommends distinct physical-docking and fixed-identity complex-prediction operations in DockingMT, consumed by PeptideMT. Placement/API details remain under discussion; selecting the pair commissions no implementation, installation, model/GPU run, release or publication. [Selection record](evidence/d52_haddock3_boltz2_selection_2026_11_11.json).

**D52 provider-inclusive chemistry direction accepted, 2026-11-11:** the investigator directs us to use predictions at each provider's supported chemical resolution and work toward the declared chemically complete system. Partial native chemistry alone does not exclude a provider; full chemistry is used directly where available. Preserve native outputs and approximation records, then receive owner-supported chemical completion, suitable refinement and/or complete-system evaluation with traceable transformations. [Accepted principle and evidence states](mdm2_pose_provider_discussion_2026_11_11.md#accepted-provider-inclusive-chemistry-direction--2026-11-11); [authority record](evidence/d52_provider_chemistry_direction_2026_11_11.json). This settles the representation-policy choice under D52 without changing the approved 1YCR chemistry, assigning a new D-number or commissioning specific providers, implementation, models/GPU runs or publication. Point 1 remains with the MolSysMT team.

**Existing scientific-model architecture retrieved, 2026-11-11:** the investigator requests review of MolI/MolSysSuite issues before discussing model integration. The [ownership clarification](scientific_model_integration_architecture_review_2026_11_11.md) retrieves the accepted 2026-11-05 MolI #84 direction: existing owners, shared technical contracts and distinct scientific capabilities; no new top-level component by default. Praxis #18 remains design/review work, while MolSysSuite #62 supplies the optional-engine policy. Folding/sampler adapter placement and the concrete DockingMT cofolding contract remain open. This review adopts no new architecture or implementation and keeps point 1 on its owner-team wait.

**Point-2 documentary commission, 2026-11-11:** the investigator requests a
[pose/provider discussion report](mdm2_pose_provider_discussion_2026_11_11.md)
while point 1 waits for the MolSysMT team. The report compares HADDOCK3 CPU,
Boltz-2 on present Turing hardware and AF2-Multimer as an alternative; it
separates chemistry/information strata, technical admission and scientific
comparison. All method choices, larger/GPU envelopes, sampling and accuracy
criteria remain proposals. No implementation, installation, model/GPU run,
publication or new scientific D-number follows.

**Owner-team handoff, 2026-11-11:** the investigator leaves MolSysMT
implementation to the MolSysMT team and directs PeptideMT to wait for its
delivery under the existing #685. This agent does not take over that owner
implementation. Preserve the fixed recipe, received intermediate and evidence;
resume PeptideMT consumer receiving when the team supplies the supported
composition. Point 2 remains held for investigator discussion. No automatic
monitoring, further publication or new scientific execution is commissioned.

**Latest D52 point-1 choices and receiving, 2026-11-11:** the investigator
explicitly keeps the amidated analogue after source OXT inspection and adopts
ASP/GLU anionic, LYS/ARG cationic, Cys77/Tyr neutral, HIE73/HID96 neutral and
canonical L/Ile/Thr stereo as the uncertain modelling baseline. [Actual receiving](mdm2_1ycr_state_stereo_preparation_2026_11_11.md)
passes three isolated CCD stereo references plus source-preserving OXT
projection/receptor ACE–NME geometry and native replay. Complete capped chemistry
and peptide amide remain pending #685; the states are selected but not applied
to that incomplete intermediate. No alternative campaign or point-2 authority
is added. [Scoped authority](evidence/d52_1ycr_state_stereo_authorization_2026_11_11.json).

**Earlier D52 point-1 continuation, 2026-11-10:** the investigator directs
work as proposed: observed fragments, receptor ACE/NME, peptide
N-acetyl/C-primary-amide and pH 8.0 as a later experimental-analogue hypothesis.
[Actual bounded owner receiving](mdm2_1ycr_recipe_receiving_2026_11_10.md)
receives #558 maps/history on artificial controls and the real source boundary;
primary-amide/full-state composition and proposed residue/stereo states remain
pending. Scientific input selection is not acceptance of a completed preparation
or predictive method. Point 2 is explicitly held. After an initial automatic
publication rejection, the investigator explicitly authorizes the reviewed
technical feedback; [the exact draft is published in #685](https://github.com/uibcdf/molsysmt/issues/685#issuecomment-6788187086)
and read back successfully. Earlier rejection receipts remain unchanged; this
disclosure approval adds no scientific execution authority or new D-number.

**Earlier D52 sequencing clarification, 2026-11-10:** work on point 1, the 1YCR molecular recipe, first; hold point 2, pose providers, for investigator discussion. The investigator requests [terminal advantages/disadvantages](mdm2_1ycr_terminal_review_2026_11_10.md) before choosing caps or free ends. Their accepted pH policy prioritizes a documented relevant experiment, with 7.4 as the modelling fallback. Terminal/residue/stereo assignments and new scientific operations are not accepted by this review. No new D-number is created.

**Destination/D52 documentary continuation, 2026-11-10:**
[receiving](destination_receiving_2026_11_10.md) now separates active development
from historical custody and classifies all 837 missing links. The
[expanded infrastructure/method review](complex_prediction_infrastructure_review_2026_11_10.md)
and [1YCR recipe/provider proposal](mdm2_1ycr_preparation_proposal_2026_11_10.md)
are delivered for review. Actual destination resources, global-profile gaps,
owner capabilities and conditional pilots are explicit. The user commissions
inspection/documentation only: no new scientific D-number, chemistry, engine
adoption, model/GPU execution, training, commit/push or publication follows.
The following handoff/publication entries retain their original dated scope;
the earlier source-sync authority is not a new instruction to publish this work.

Current operational handoff, **2026-11-10**: the investigator requests a
[complete migration checkpoint](migration_checkpoint_2026_11_10.md), correcting
the intended host to another machine. Earlier hardware observations belong to
the source machine only. This commissions checkpoint review/preservation and
issue synchronization, not a new scientific decision, engine/chemistry adoption,
model/GPU execution, commit/push or package publication. D49 and the existing
scope-specific resource contracts persist; actual destination admission is pending.

Subsequent explicit instruction commissions a private ZIP with placement
instructions and **reviewed PeptideMT source synchronization to GitHub with a
clean local clone**. See [transfer instructions](migration_transfer.md). This
supplies that source commit/push authority; it does not authorize a package
release, new science or publishing HydrAMP's private branches. Portable bundles
and overlays remove the need to copy raw `.git`; older checkpoint statements
about local-only PeptideMT source are historical. No new scientific D-number follows.

Latest resource disposition: **D44 accepts the exact modern HydrAMP dev5 route
for experimental native-score analogue generation**, 2026-11-04. See its
[acceptance record](hydramp_dev5_acceptance.md). D41's accepted dev3 de novo
bundle and the earlier chronological entries retain their original scopes.

Latest work direction: **D53 approves and commissions the data-only T1a
reported-affinity reference**, under the [approved work order](mdm2_t1a_work_order.md).
D52's full independently evaluated target-directed demonstrator remains the
longer-horizon objective; new molecular/evaluator/generation contracts retain
their review boundary.

Next proposed work, **not an accepted decision**: [T1b molecular admission](mdm2_t1b_proposal.md),
2026-11-10. Its source/chemistry question precedes a qualified peptide-pose
profile and independent affinity/selection assessment. D53 is not extended by
this proposal or by the investigators' instruction to continue preparation.
That earlier T1b/3EQS proposal is an optional source-admission branch, not the
mandatory next step. The latest preparation instead describes a proposed
[1YCR pose comparison](mdm2_comparative_pilot_proposal.md) and its
[input-profile questions](mdm2_input_profile_preparation.md); neither is approved
for scientific execution. Resume in the order specified by the checkpoint.

Subsequent investigator clarification, 2026-11-10: protein–peptide docking has
not begun and its alternatives, including binder design, must be discussed and
explored properly. The [comparative review](peptide_protein_binding_survey_2026_11_10.md)
is delivered under D52 preparation. T1b/3EQS and HADDOCK3 are possible choices,
not accepted requirements or a new implementation commission.

The subsequent investigator instruction commissions **source/method/data review
and comparative-protocol preparation**, delivered in the
[BindCraft–MDM2 audit](bindcraft_mdm2_source_review_2026_11_10.md) and
[pose-pilot proposal](mdm2_comparative_pilot_proposal.md). This is D52 preparation,
not acceptance of the proposed methods, chemical recipe, geometric tolerance or
model-run budget. No new scientific decision ID is assigned by this delivery.

Latest completed finite commission: **D53 T1a reported-affinity receiving**,
with the [actual qualification](mdm2_t1a_qualification.md), 2026-11-09.
All source occurrences, repeated-display links, quantities and unknowns survive
one actual receiving and fresh replay. This does not qualify a predictive method
or complete D52's independently evaluated selection objective.

The earlier **D51 single MDM2–p53 T0 structural
reference** retains the [approved work order](mdm2_t0_work_order.md) and its
[authorization](evidence/mdm2_t0_authorization.json). This commissions finite
identity/geometry work, not a predictive target model. The
[actual T0 qualification](mdm2_t0_qualification.md), 2026-11-06, now completes
its prescribed source/profile/geometry gates; biological acceptance remains
separate. The investigator subsequently sets the scoped host reserve/task RSS
stop to 4/2 GiB in the [resource correction](evidence/mdm2_t0_resource_correction.json).

Latest HydrAMP module commission: **D50 approves the independent HydrAMP generation-result
contract and data-only implementation**, 2026-11-05. See the
[approved contract](hydramp_result_contract.md) and its
[authorization](evidence/hydramp_generation_result_authorization.json).
The investigator also approves a [scoped serial resource profile](evidence/hydramp_generation_result_serial_authorization.json)
for D50 data-only/package checks: 512 MiB sampled aggregate RSS stop, 4 GiB
available-host-RAM reserve, CPU0/1 and one numerical thread. Other work retains
its envelope. The [final qualification](hydramp_generation_result_implementation.md)
passes source and installed synthetic checks. The investigator subsequently
authorizes exactly one local consolidation commit,
`6a3ff905635a4bd744854cd540f8513916aa99f0`, matching the reviewed 21-path tree;
its [authorization](evidence/hydramp_dev8_commit_authorization.json) and
[execution receipt](evidence/hydramp_dev8_local_commit.json) keep this separate
from D50's original no-Git commission. No push, merge, publication or scientific
scope change follows.
The earlier **D45 analogue consumer contract and R1/R2 implementation with
controlled data/artificial parameters** retains its 2026-11-04 scope.
See [the work order](hydramp_redesign_work_order.md) and
[implemented outcome](hydramp_redesign_implementation.md). D43/A1 retains its
original contract and scope.
D42/E1 and the later finite E2 encoder evidence retain their separate scope.

Updated: **2026-10-27**. P07/P08 remain accepted within their limits. P09 is
**resolved conceptually** under D21–D26: alternative B, all seven principles and
context-sensitive semantic obligations are accepted. Concrete contracts,
interfaces, schemas and implementation remain deferred. A bounded V0.2 horizon
review proposes a collective-design distinction without adopting it; P10 remains
pending by explicit request. P04 alternative 2 and its seven minimal principles
are accepted under D27, with the MOLI interpretation boundary under D28. P04
now also accepts the X/Y requirement/check/evidence separation under D29 and
distinct search, preserved results/tradeoffs and purpose-specific selection
under D30. D31 now accepts scoped restrictions, provisional exploration,
uncheckable requirements and contextual Pareto results with seven qualifications.
**P04 is now closed conceptually under D32**, accepting C1–C5 on the basis of
D27–D31. Concrete capability contracts/interfaces remain pending; no universal
algorithm, fitness, uncertainty scale or diversity metric is adopted. General
conceptual design now gives way to [V0.1 scope](v0_1_scope.md): **B is accepted
under D33**, with A as its first internal increment, real generation/redesign as
the minimum useful increment and feedback as a priority conditional extension.
Target-directed capability follows the first functional core as an explicit
priority; C remains a later option. **D34 accepts AMP compatibility plus adverse
hemolysis as the first bounded coverage, with Macrel then HydrAMP as qualification
candidates.** D35 now accepts the conservative sequence-preserving Macrel contract,
both reference selectors and M1–M8, closing increment 1's scientific design within
its provisional chemistry/length scope. D36 authorized W0–W4; official W0 receiving is complete. **D37 now accepts the
specific executed Macrel 1.6.1 bundle for exploratory assessment/ranking within
D35**, with its recorded chemical, preprocessing, length and biological-applicability
limits. Central optional-client receiving is accepted under MolSysSuite #152.
Macrel is one optional evaluator in the extensible resource catalog. Initial
user documentation follows the suite's Sphinx/MyST/PyData conventions; its
layout remains provisional. No later increment or publication is authorized.
See the [authorized work order](increment_1_work_order.md).

## Accepted working directions

These are explicit user instructions, not approval of a final architecture.

| ID | Direction | Basis |
| --- | --- | --- |
| D01 | Library name PeptideMT; repository uibcdf/peptidemt; devguide is the design source of truth. | Investigator requests in the design discussion. |
| D02 | Build a versatile computational design tool; practical utility has priority over algorithmic novelty. | Investigator clarification. |
| D03 | Preserve target-directed and target-free family design, multifunctionality, de novo generation and redesign in conceptual scope. | Investigator clarification. |
| D04 | Treat functional families as reusable learned computational knowledge; distinguish predictors, distributions and generation conditions. | Investigator clarification. |
| D05 | A computational campaign can finish without experimental validation; maintain distinct prediction/evidence/activity statuses. | Investigator clarification. |
| D06 | No scientific implementation, fixed API, definitive generator or first experimental demonstrator now. | Investigator clarification. |
| D07 | No development issues without prior agreement; preserve pending proposals locally during this phase. | Investigator instruction. |
| D08 | Reuse existing ecosystem responsibilities and retain audit evidence, uncertainty and alternatives. | Investigator instruction. |
| D14 | Scientific design and approval precede implementation of a capability; investigators/ChatGPT/Work lead design, Codex leads later implementation within approved contracts. | Explicit investigator methodology instruction; see [working agreement](design_methodology.md). Major design changes return to discussion. |

The provisional definition in vision_scope.md is adopted only as a **working
formulation for discussion**, not as an immutable scientific or API contract.
Initial MIT licensing and English documentation follow existing suite conventions;
they are repository setup choices, not scientific decisions.

### Current development priority

**Investigator direction, recorded 2026-12-28.** PeptideMT's current
scientific priority is AI-assisted peptide binder design for a supplied
protein target with an additional functional requirement. Cell penetration
is the motivating example. The investigator may also have a particular
region or interaction in mind.

The [scientific questions](design_pilot_plan_2026_12_26.md#two-distinct-questions)
concern both the proposals a method makes and the interpretation of
proposals already available. Evidence about one question does not settle
the other. Benchmarking, infrastructure and tutorials support this priority.

The [specific pilot](#pending-proposals), choice of method, scientific
criteria and any new execution remain open.

**Investigator request, 2026-12-28.** PeptideMT will keep a [review of
fifteen methods](scientific_resources/literature/peptide_model_review_2026_12_28.md). The investigators
asked [ModelMT](https://git.uibcdf.org/MolI/modelmt/issues/12) to manage their
common records. Provider decisions remain with ModelMT. PeptideMT records
the [open questions about evidence](design_pilot_plan_2026_12_26.md#questions-about-the-evidence)
and tracks [reverse target search](https://git.uibcdf.org/MolI/peptidemt/issues/23)
separately. This request adopts no model, scoring rule or redesign policy.

## Accepted conceptual architecture

Earlier rows' statements that P04 remained open describe their approval stage.
D32 closes that conceptual question without retroactively changing those decisions.

| ID | Decision | Scope and limits |
| --- | --- | --- |
| D09 | Separate scientific design intent, the computational plan used to address it, and the evidence produced by each execution (alternative B). | Explicit investigator approval on 2026-10-26. No class names, API, serialization, storage or implementation approved. |
| D10 | Functional families remain scientific/computational concepts independent of predictors and generative models. | P08 refines conceptual semantics under D17; concrete interfaces/bindings remain to be designed. |
| D11 | Distinguish a desired functional property from operational criteria used to select candidates. | A score threshold does not define or establish bioactivity. A scientifically meaningful numerical requirement can still belong to the problem. |
| D12 | Keep family representation initially simple and extensible. | No complex family ontology is authorized. |
| D13 | Simultaneous target- and family-conditioned design remains central, while target-free tasks stay in scope. | Target-free support does not dilute the central joint-design objective. |
| D15 | Adopt P07 alternative III: admit potentially incomplete peptide proposals explicitly related to chemical realizations, representations, molecular states and evaluations. | Explicit investigator approval. Semantic responsibilities only; no mandatory stages, class hierarchy, API or persistence schema. Preserve convergent generation provenance. |
| D16 | Allow evaluations of explicit hypothetical chemical realizations when a method needs information absent from the original proposal. | The plan may branch into several realizations; retain actual inputs, chemistry, assumptions, transformations, model and attribution limits without retroactively completing the original. Computational reuse needs justified equivalence and does not by itself establish scientific transfer. |
| D17 | Adopt P08 alternative 2: a simple extensible catalog of scientific functional concepts explicitly associated with source labels and computational resources. | Functions can lack qualified models; one multi-label predictor remains one resource with multiple outputs. Distinguish scientific relations, database co-annotations and model correlations; retain justified context/provenance without automatic biological implication or a general inference engine. No closed catalog or formal ontology. |
| D18 | Permit justified indirect predictors and exploratory use beyond validated empirical scope to guide generation/optimization. | Keep desired function, actual predicted property, search signal and result evidence distinct. Declare input compatibility, extrapolation limits and whether utility is a hypothesis. Perfect calibration is not required for useful search rankings; scores are not automatically real bioactivity probabilities or comparable across models. |
| D19 | Distinguish guidance/reward/selection roles from candidate assessment and independent evaluation. | One model may serve several roles, but improved reward is not independent confirmation. Preserve direct prediction, indirect/partial support, absent evaluation and doubtful applicability as conceptual distinctions, without a fixed state taxonomy or universal confidence scale. No experimental validation is required for computational completion. |
| D20 | Preserve independent computational capabilities and compatible adapters. | Distinguish predictors, learned distributions, conditioned generators, rewards, search/guidance and datasets/evidence. No common internal representation, differentiability or ML architecture is required; no concrete interface or model selection is approved. |
| D21 | Providers and adapters declare effective capabilities; search strategies define requirements; computational plans select/configure compatible compositions; executions record actual operations, results and limitations. | Initially approved as responsibilities, not mandatory stages or objects. D25–D26 subsequently resolve P09's conceptual organization; no schema, API or automatic planner is approved. |
| D22 | Distinguish operational, runtime/resource and scientific compatibility. | Explicit conceptual agreement in the same request. Technical input acceptance and successful execution do not establish scientific validity. No fixed compatibility taxonomy, scoring rule or admission threshold is approved. |
| D23 | Admit design engines independently of their original architecture/purpose, with explicit chemical/scientific domains, effective capabilities and access-route evidence. | Explicit investigator approval following the expanded review. Associate support with an identifiable engine, version, checkpoint, adapter, configuration and conditions of use; a short-peptide input is not validated short-peptide design. PeptideMT's peptide-design scope is unchanged. No declaration schema or initial chemistry envelope is approved. |
| D24 | Permit individual and composite providers, with native, adapted or explicitly composed capabilities; distinguish underlying operations from actually exposed access. | Internal capabilities are not automatically inherited through workflows, services or adapters. Chaperone is an optional workflow/execution provider, not a mandatory dependency or replacement for PeptideMT's scientific responsibilities. Direct access to generative internals remains conceptually possible; no obligation to implement both adapter routes, export all states, reimplement engines or adopt concrete contracts. |
| D25 | Adopt P09 alternative B: small optional capabilities, evidence-linked semantic declarations and explicit compositions, including all seven principles in capabilities_and_composition.md. | Explicit investigator approval closes P09's conceptual organization. Preserve information/preservation meaning, optional specialized access, three compatibility dimensions, explicit mismatches/substitutions, provenance/attribution and ecosystem ownership. No Python interfaces, classes, schemas, registries, automatic composition or scientific implementation approved. |
| D26 | A capability declaration must justify the concrete use without a universal field inventory; distinguish fundamental, contextual and optional information. | Explicit investigator approval. Unknown restrictions do not demonstrate support. Required operations must actually be established; scientific uncertainty can permit justified exploration but cannot replace missing operations. Detailed attributes/checks are specified with particular implementable capabilities rather than reopened as separate conceptual approvals. |
| D27 | Adopt P04 alternative 2 and all seven minimal principles in evaluation_and_selection.md: evaluation, feasibility knowledge, purpose-specific selection and bounded scientific claims have distinct meanings. | Explicit investigator approval. No four classes/services/stages, state machine or mandatory global grade. Selection is purpose-relative; strictness and checkability are independent; preserve established violations, cutoff failures, missing/failed evaluations, contradiction and applicability limits without universal penalties. Retain original evidence, policies, operational criteria and selection reasons; different policies can address the same problem without rewriting results. P04 remains open for concrete restrictions and optimization/selection policies. |
| D28 | PeptideMT retains evaluations, selection grounds and computational conclusions scoped to their evidence; it is not a general scientific-interpretation or project-claim management engine. | Explicit investigator qualification of D27. Global interpretation and project decisions belong to investigators and, eventually, appropriate MOLI components, especially Nextia. This boundary must preserve scientifically interpretable native results; no dependency on a currently implemented Nextia runtime or automated claim adjudicator is approved. |
| D29 | Adopt X/Y alternative 2: distinguish scientific requirements, operational checks and explicit evidence links for assessing compliance, with all seven investigator qualifications. | Requirements exist independently of available evaluators. An exact score predicate is not an exact biological check. Preserve original subjects, representations, conditions, models, uncertainty and provenance. Many-to-many evidence links imply no automatic sufficiency. Distinguish favorable, adverse, contradictory, insufficient and absent evidence without a universal state scheme. Eligibility is action/policy-specific; absent Y evidence is not demonstrated selectivity. Comparisons respect meaning, units, conditions and domains; structural scores are not arbitrarily converted to affinities or selectivity ratios. No universal thresholds, rejection rules, Python classes or formal constraint engine. P04 remains open for optimization and selection. |
| D30 | Preserve original objectives and evaluations, and permit different optimization, exploration and selection policies on the same scientific problem. Distinguish generation/exploration, evaluated results/tradeoffs and selection for a concrete purpose. | Explicit investigator approval. Scalar search may coexist with nondominated results and a different subsequent selector, without redefining scientific intent. No universal algorithm, fitness or mandatory Pareto archive. Nondominance is derived relative to objectives, evaluators, contexts, comparable candidate subset and evidence snapshot, not an absolute scientific property. Preserve original evaluations, actually explored/observable sets, qualified derived fronts and action-specific selections distinctly; no fabricated scores for incomplete/incompatible/pending results. Compensatory exploration does not authorize compensation against every scientific restriction. Treatment of restrictions, uncertainty, diversity and budgeted policies remains open under P04. No API, classes or persistence schema approved. |
| D31 | Accept the proposed conceptual treatment of scoped restrictions, provisional exploration, uncheckable requirements and contextual Pareto results, with all seven investigator qualifications. | Scope belongs to problem/procedure/action, not a permanent candidate classification. Required conditions within an operation cannot be compensated by reward. Solution-acceptance requirements may differ explicitly and justifiably from exploratory criteria. Provisional relaxations need authorization and scope without silently changing science. Guarantees require actual operations/evaluators; checking final candidates does not establish all internal states' compliance. Empty selections, failed evaluations and inability to establish a requirement can be valid reported outcomes, without making failures successful predictions. Fronts are relative derived results retaining original evaluations and comparison provenance. No universal restriction policy, fitness, algorithm or implementation interface; P04 remains open. |
| D32 | Adopt all five C1–C5 principles and close P04 conceptually on the basis of D27–D31 and the agreed qualifications. | Explicit investigator approval. Preserve specific uncertainty meanings/dependencies without a universal confidence scale or unjustified aggregation; optional purpose/view-relative diversity; distinct score/diversity/uncertainty/decision-impact acquisition grounds; honest estimated/observed cost, failures, reuse and observability; reward optimization distinct from activity evidence with model bias/limitations retained. No particular algorithm, universal uncertainty policy, diversity metric, probabilistic model or general decision system. Concrete contracts/interfaces are specified for the selected capabilities. V0.1 capability/model/demonstrator selection and implementation remain unapproved. |
| D33 | Adopt B as PeptideMT V0.1's conceptual direction, using A as the first internal increment. A real generation/redesign route, real qualified functional evaluation and reproducible selection constitute the minimum useful second increment; simulated-only demonstrations do not suffice. | Explicit investigator approval. Retain supplied-proposal evaluation, all evaluations/failures and explicit policies. Functional feedback that changes later proposals/parents/edits/allocation is a priority third increment, with exact inclusion conditional on actual generator viability; postfiltering alone is not feedback. Joint target/family design stays central; initial target-free work is allowed without requiring recognition assessment or structural generation. Target-directed capability is an explicit priority after the first functional core. C is deferred, not rejected. Preserve target context/actual conditioning and distinguish conditioning, compatibility and independent recognition. No engine, initial family subset, chemistry, API, deployment or implementation is approved. Review applicable resource terms, particularly PepMLM's additional access commitments; Work-shell checks are not laboratory audits. |
| D34 | Adopt AMP compatibility as the desired function and hemolysis as the adverse property for the first bounded V0.1 coverage; qualify Macrel first and HydrAMP second. | Explicit investigator approval on 2026-10-27. Preserve predictive/native meanings; neither score is measured antimicrobial activity, percent hemolysis or safety. Core responsibilities stay independent of these functions/resources. Qualification order does not select a version/checkpoint or establish execution, applicability or permission. The initial HydrAMP de novo candidate uses filter_out=False, n_attempts=1 and bounded proposal count, retaining conditioning, internal scoring/order, external Macrel evaluation and PeptideMT selection distinctly. Do not require Python 3.8 in the main host; assess isolation if needed. No implementation/installation/issues authorized. Chemistry/lengths, preprocessing policy, exact selectors, fixtures, concrete interfaces and qualification acceptance remain to approve. |
| D35 | Approve increment 1's scientific Macrel contract and M1–M8, including strict sequence preservation, both exact reference selectors and provisional single-peptide canonical-symbol/<100-residue operational scope. Close its scientific design within those limits, subject to actual provider qualification and indispensable operational decisions. | Explicit investigator approval on 2026-10-27. Leading-M originals remain valid proposals but incompatible with a native route that clips them. Derived-clipped and unchanged-sequence feature routes are deferred and need separate qualification; AMP training also uses native normalization. Preserve per-occurrence correspondence, negatives, both scores, labels/categories, precision, evidence/provenance, original chemistry/unknowns and explicit empty/unavailable/failed/anomalous outcomes. AMP-descending/Hemo-ascending or Hemo-ascending/AMP-descending ordering uses original occurrence as final tie; neither is biological acceptance, safety, selectivity or synthesis approval. No universal fitness/cutoffs or empirical validation of every <100 length. H0–H4 remains a suitable proposal, not execution permission or definitive HydrAMP adoption; retain the stated native candidate/isolated legacy-runtime boundary. No implementation, installation or issues authorized. Prepare the bounded commissioning/admission brief; actual bundles, terms, environment/budget and execution evidence remain pending. |
| D36 | Authorize W0–W4 within D35 and M1–M8, starting formal admission. Propose primary scientific-component/incubating/active/python-package classification, subject to central acceptance. W1 starts only after W0 completes correctly. | Explicit investigator authorization on 2026-10-27. Allow the necessary central admission issue if none exists, as a specific exception to the no-issues rule; no general development-issue authority. Name the responsible owner and preserve ecosystem boundaries. Use accepted published central registration, immutable policy and genuine admission SHA when required, official starter in an empty temporary target and reviewed preservation of existing content/history. Core works without Macrel; one real Macrel 1.6.1 qualification candidate on Linux CPU/Python 3.14 must resolve and execute both ONNX models, with assets/terms/fixtures/effective limits identified first. Native integration cannot pass on mocks/skips or reduced criteria. Codex owns routine internal implementation; scientific changes return to review. No HydrAMP, increments 2/3, target-conditioned generation, new scientific models, package publication or new architecture. Delivery requires identifiable commit, admission and package/model evidence, and executed M1–M8 with engine-free/live distinctions; partial work remains partial. |
| D37 | Accept the exact executed Macrel 1.6.1 bundle for D35 exploratory computational assessment/ranking and document its use, limits and qualification evidence. | Explicit investigator acceptance on 2026-10-29 after the in-conversation report and clarification that Macrel is one optional evaluator among extensible bioactive-family resources. Preserve D35/D36 and M1–M8; predictions are not experimental activity/safety, score calibration or universal family-membership probabilities. Exact numerical package 7a299d1, driver a1b5e3a, model/provider/environment hashes and live/control evidence remain identified in w3_assessment.md and evidence/w3_summary.json. Central #152 is received at b12f7230. The investigator also requests provisional documentation informed by MolSysMT/MolSysViewer; implementation choices are routine and do not add a new scientific architecture. No new model call, host allowance, HydrAMP/later increment or package/site publication is inferred. |
| D38 | Commission preparation and qualification/integration of the single proposed native HydrAMP de novo route for increment 2, using H0–H4 and the existing Macrel assessment/selectors. | Explicit investigator authorization on 2026-10-29 after the scope explanation and proposal at 52c32e1 / PeptideMT #8. Permit artifact/use preflight, an isolated legacy environment and adapter preparation. Preserve native softmax, amp conditioning, filter_out=False, n_attempts=1, properties=True, explicit seeds, occurrence fidelity and distinct native/Macrel scores. The four-generation-call/52-requested-output test design includes direct/adapter repeatability; actual model loading/inference still requires the exact bundle/use conditions and a fresh shared-host resource/call envelope, including separate Macrel calls. No scientific acceptance of HydrAMP, GPU, retries/refill, analogue route, feedback, target conditioning, training, redistribution, publication or general architecture is granted. D35–D37 and M1–M8 remain unchanged. |
| D39 | Authorize a local native PyTorch inference port in the investigator-owned HydrAMP fork, preserving the legacy reference and testing mathematical fidelity before adoption. | Explicit investigator instruction on 2026-10-30 to move to PyTorch if feasible, following the authorized fork/packaging preparation. Implement the selected de novo computational path in a separate worktree; isolated Python 3.14 CPU installation and synthetic-weight tests are preparation evidence. Preserve checkpoint equations, chemistry, conditioning, native token/score meanings and D35–D38. Real checkpoint/PCA loading and legacy-versus-port execution still require exact bundle/use review and a fresh host/call envelope. No pretrained parity, scientific acceptance, full generator replacement, new training, family generalization, GPU, publication or commit/push authority is inferred. |
| D40 | Accept the measured numerical deviation only for the twelve compared HydrAMP inputs and continue qualification of the original dev0 PyTorch port. | Explicit investigator acceptance on 2026-11-02 of the limited behavioral-review proposal. Bind this disposition to the dev0 wheel and retained evidence in hydramp_behavioral_acceptance.md / evidence/hydramp_limited_acceptance.json. Preserve original numerical FAIL reports, exact tokens/strings, source/assets/environments and unchanged diagnostic tolerances. Dev1 is not adopted as a correction. D38/D39 local preparation continues; complete native properties/provenance/adapter and H0–H4 qualification remain partial. No unseen-input equivalence, full HydrAMP acceptance, larger tolerance, new scientific scope, model/PCA execution allowance, GPU, training or publication follows. |
| D41 | Accept HydrAMP modernized with PyTorch, exact dev3 bundle, for experimental AMP generation in PeptideMT. | Explicit investigator acceptance on 2026-11-03 of hydramp_dev3_acceptance_review.md after its full report. Bind the scope to hydramp_dev3_acceptance.md / evidence/hydramp_dev3_acceptance.json, provider wheel 81761e0d…ed7 and consumer wheel 18b1cb18…e83. Preserve the seeded unfiltered native route, exact assets/definitions, D35/M1–M8, both Macrel-based selectors, all probability/global-rank FAILs and unresolved use/provenance limits. D40 retains its original dev0 scope. Accept experimental use, not universal equivalence, biological efficacy, other-family capability or a release. Existing calls are exhausted; no new execution, training, GPU, new method or external contact/publication follows. Record future scientific comparison, standalone-product review, family-extension/successor feasibility and possible original-author handoff in HydrAMP #3–#6 and PeptideMT #32. |
| D42 | Approve the deterministic encoder contract and E1 implementation/testing with artificial weights in the owned HydrAMP fork. | Explicit investigator instruction to continue on 2026-11-04 directly answers the concrete E1 approval question. Bind the reviewed proposal SHA-256 064848b3832d65f462c86cf347f74b534fccb4044e803c156b5a04e2832a926e and evidence/hydramp_encoder_E1_authorization.json. CPU int64 tokens [N,25] yield CPU float32 mean/raw log-variance [N,64], preserving occurrences/zeros, with no posterior sampling/RNG mutation. Separate dev4 candidate; installed synthetic outcome in hydramp_encoder_E1.md. Preserve D41/dev3, D35/M1–M8 and selectors. E2 real weights/reference execution requires its own exact artifacts, prospective criteria and fresh host/call approval. No pretrained encoder acceptance, analogue/training/filter-fix/other-family work, GPU, release or author contact follows. |
| D43 | Approve the first native-score analogue-improvement contract and A1 implementation/testing with artificial parameters in a separate HydrAMP candidate. | Explicit investigator continuation before the audit pause, retained in evidence/hydramp_analogue_A1_authorization.json, contract SHA-256 11c1a85ec9233ba5a09ee18be377d41a577831793b9d7b7a2eef817a3415d360. Preserve attempt/prototype occurrences, local explicit seeded noise, strict native AMP/low-MIC-class score comparison, raw tokens and no-hit/empty diagnostics; no optional filters, discovery, descriptors or PCA. The subsequent instruction to implement the reviewed continuation plan lifts the audit pause for this unchanged artificial scope. Preserve accepted dev3/dev4, D35/M1–M8/selectors and old FAILs. Real analogue A2, new consumer redesign/feedback/target capabilities, training, GPU and publication retain their own review; no new real model allowance. |
| D44 | Accept the exact dev5 HydrAMP route for experimental native-score analogue generation, retaining all A2 diagnostic failures and finite coverage limits. | Investigator agreement to continue on 2026-11-04 follows the A2 report and recommendation to accept this route. Bind to hydramp_dev5_acceptance.md / evidence/hydramp_dev5_acceptance.json, provider wheel f6b9e306…433e and executed receipt def2a831…7cd8. Preserve the token/latent/native-score/bucket semantics, experimental AMP scope, probability FAIL, standalone near-tie batch sensitivity, sparse real candidate/duplicate-pool coverage and unresolved use conditions. D41/dev3, dev4/E2, Macrel, M1–M8 and both selectors remain separate. This accepts a resource, not the new consumer redesign contract/API or biological/general numerical equivalence. All real allowances are exhausted; no new calls, training, GPU, feedback, family/target expansion, release, commit/push or author contact follows. Prepare the concrete consumer work order for review under #32 and report the missing reusable codec to owner #4. |
| D45 | Approve the concrete analogue consumer contract and commission R1/R2: data-only receiving/composition and owner codec/isolated artificial execution. | Investigator explicitly directs continuing in response to the R1/R2 approval question, contract SHA-256 876ef80c5629dc74cf9e541bcf5f1d257ed37f28a0148f5e435a738c8a47fd71, authorization evidence/hydramp_redesign_authorization.json. Preserve operation-specific admission, original chemistry, parent/attempt mapping, all failure/no-hit evidence, separate native/Macrel meanings, existing selectors and accepted dev3/dev4/dev5. Implement the reusable native codec in HydrAMP in a new identified candidate. No real learned weights/Macrel, R3 call allowance, GPU, training, feedback, targets, new families, release, commit/push or author contact. |
| D46 | Approve the finite historical experimental-entity/unchanged-sequence model view and E. coli ATCC 25922 MIC review scope for original–modern comparison preparation. | Investigator explicitly directs proceeding in answer to the finite-view approval question on 2026-11-04. Bind approved proposal SHA-256 30f8b637c4c8dde4949c9080381a002dc98f38f5e2e4f5f1c03273ba02463376 and evidence/hydramp_historical_view_authorization.json. Preserve experimental amidation, original strings, every table observation, unknowns, censoring and provenance; the model-view omission does not assert chemical equivalence. Commission the next model-free work order and controlled-fixture design. No implementation commission, general admission/API change, native payload, model/artificial-network allowance, biological endpoint/class truth, mass/unit conversion, independent cohort, equivalence, GPU, generation, release or external contact. D35/M1–M8, D41/D44/D45 and exhausted budgets remain unchanged; current authority is in hydramp_historical_work_order.md. |
| D47 | Approve the finite historical reported-MIC endpoint and descriptive paired ROC-AUC policy, and commission the data-only endpoint/comparator with artificial score controls. | Explicit investigator approval and continuation on 2026-11-05 after the endpoint proposal and model-free implementation question. Bind proposal SHA-256 e7bf019ec410bb02ef5a01ee12fba625159d7c71e9b76b704787d9005ed223ed and evidence/hydramp_historical_endpoint_authorization.json. Use displayed E. coli ATCC 25922 MIC ≤32 µg/mL: retain all 42 observations/39 literal-string groups, primary 38 stable groups (12 positive/26 negative), and both 39-group ambiguity scenarios with the same class choice in both engines. This is reported activity, not the native pooled molar target or calibrated probability. Preserve source bytes, raw score precision, exact ties and paired sensitivity without adopting a conflicting value or confidence interval. Qualify an existing statistics provider; no learned-score receiving, native input/model call, new budget, mass/unit conversion, 128 µg/mL endpoint, independent cohort/equivalence/quality verdict, public API/admission change, release or third-party contact. Read hydramp_historical_evaluation.md for the controlled implementation outcome; D35/M1–M8, accepted bundles and exhausted allowances remain unchanged. |
| D48 | Approve the finite historical learned-score receiving/native-input contract implementation, scalar/method-double tests and two bounded codec-only children. | Explicit investigator approval on 2026-11-05 in direct response to the implementation/codec question. Bind contract SHA-256 1b08e464261a3190bff886e26fe42dd826903ec89a09a9beb91d0de611fc5972 and proposal 8ecf7787f48bd5eb29ca693ffa0f2c4f439e639635e6c8c461f2bd1c01ecf89a through evidence/hydramp_historical_real_implementation_authorization.json. Reuse owner codecs, preserve all D46/D47 source/endpoint/precision/pairing obligations, separate real and control evidence, use truthful detached attribution and model-free saved replay. Codec children are sequential on CPU0/1, one numerical thread, ≤180 s each/360 s total, 4 GB RAM intent with sampled 2 GiB aggregate RSS stop and 8 GiB virtual ceiling. Zero learned weights, neural/artificial-weight evaluations, Macrel/PCA/descriptors/GPU/training/generation or new model allowance. Preserve accepted bundles, selectors/M1–M8 and exhausted earlier budgets. Read hydramp_historical_real_implementation.md: modern codec passes, original import stops before encoding; the two-child allowance is spent. A further original-codec attempt needs new exact single-use approval. The twelve model evaluations and public API/admission/release/third-party contact remain unapproved. |
| D49 | Delegate reasonable routine execution and diagnostic retries within approved work, with shared-host stewardship instead of per-invocation permission rounds. | Explicit investigator direction on 2026-11-05 that reasonable resource use should not require repeated permission, followed by the request to persist the guideline in AGENTS.md. Record evidence/shared_host_execution_delegation.json and root AGENTS.md standing execution authority. Inspect available RAM/load/disk; keep small bounded batches, one heavy worker, CPU0/1 and one numerical thread for current HydrAMP work, 4 GB RAM intent with sampled 2 GiB aggregate RSS stop and 8 GiB RAM reserve. No GPU. Declare fresh bounded run/call limits and preserve every historical spent ledger and failure; a new record cites standing delegation and must not claim per-plan investigator review. This supersedes resource-confirmation pauses, including the pending original-codec retry and routine bounded continuation of the approved D46-D48 historical comparison once inputs/bundles qualify. Scientific scope/contracts, preprocessing/chemistry, acceptance, new models/families/training/targets/feedback, publication and third-party contact still need their applicable separate authority. |
| D50 | Approve the first independent HydrAMP generation-result/provenance contract and commission its bounded data-only implementation. | Explicit investigator approval on 2026-11-05 after the concrete contract review. Bind original proposal SHA-256 ce32baaa65cdce9a6474f95bac3a65ec5425fd3601bbdeb8f6e8983f4f4ed70b through evidence/hydramp_generation_result_authorization.json. Implement an owner descriptive profile, faithful completed-generation save/read, a light model-free reader and optional caller-owned Recorda references/detached Ackredit metadata. Preserve original tokens, occurrences/order, scores/descriptor values, producer versus exporter identities and explicit unknown provenance; reuse NumPy and supported providers. Qualify synthetic data only with zero neural evaluations or learned weights/PCA; preserve dev7 and accepted bundles separately. No analogue/encoder persistence, live attribution, new science/chemistry/acceptance, models, GPU, training/feedback/families/targets, package publication, commit/push or author contact. D49 delegates ordinary bounded technical checks. |
| D51 | Approve the single MDM2–p53 T0 structural-reference work order and its finite implementation/execution. | Explicit investigator approval after the concrete implementation explanation on 2026-11-05. Bind the reviewed order through evidence/mdm2_t0_authorization.json. Receive 1YCR revision 1.5 and qualify an exact isolated MolSysMT application profile before observed-heavy-atom geometry. Implement the case-specific coordinator and original/rigid-transform/peptide-displacement controls with the fixed criteria and serial CPU/resource limits in mdm2_t0_work_order.md. Preserve provenance, observation/inference distinctions, failures and saved outputs. This checks identity and geometry, not predictive recognition or biological utility. D49 delegates reasonable technical checks/retries. No T1, learned models, docking, generation, GPU, new public API/selector, commit/push/publication or external-author contact. |
| D52 | Pursue one independently evaluated target-directed peptide design/selection demonstrator, starting with evidence/provider review and a concrete prospective T1 proposal. | Explicit investigator direction on 2026-11-06 to attempt the proposed objective and respect negotiated scientific-readiness and component-ownership rules. See evidence/target_directed_demonstrator_authorization.json and target_directed_demonstrator.md. PeptideMT owns the question/policy/orchestration/interpretation; reusable molecular operations remain with MolSysMT and other capabilities with their owners. MDM2–p53 is conditional on suitable evidence/evaluation, not an accepted undefined T1 model/chemistry/assay contract. Preserve D14, D35/M1–M8, accepted AMP scopes and D49. No new models, generation/docking, training, GPU, scientific thresholds or Git/publication authority is inferred for this preparation package. |
| D53 | Approve the source-scoped MDM2 T1a reported-affinity contract and commission its private data-only implementation/qualification. | Explicit investigator approval on 2026-11-09 in direct response to the concrete T1a question. Bind original proposal SHA-256 069247bf4b46e8fafba553ecb5311f67b0bfd6748ea4a06822053c3285c05e56 through evidence/mdm2_t1a_authorization.json and mdm2_t1a_work_order.md. Preserve every original source occurrence, WT alias, Kd/SD unit and precision, unavailable result, chemical unknown, source discrepancy and prior exposure; use supported quantity/measurement records and model-free saved replay. Serial CPU0/1/one thread, 512 MiB aggregate task RSS, 4 GiB host reserve, 180 s wall/120 s CPU/8 GiB address space/64 MiB output per job. D49 delegates routine checks and diagnosed retries. No molecular-state admission, new model/evaluator, docking, sequence generation, GPU, training/feedback, public API or Git/package/dataset publication. |
| D54 | Approve the common family-extensible assessment receiving contract and commission additive source implementation with artificial AMP/CPP profiles and synthetic extensibility/refusal/replay controls. | Explicit investigator direction on 2026-11-12 after the concrete contract review. Bind original proposal SHA-256 5c90a74ae4a9ee2102b59c4d0465eac27cc91dda1bf0a6ba88e68c0ea9d4972c through evidence/common_assessment_receiving_authorization_2026_11_12.json. Preserve original outputs/views/occurrences, independent field findings, applicability/provenance and unknowns; separate provider profiles and purpose-specific selection. Keep legacy AMP schema/readers/selectors and accepted resources unchanged. Read common_assessment_receiving_implementation_2026_11_12.md: source implementation passes 122 selected synthetic/compatibility controls; installed artifact, actual CPP runtime/model/terms, scientific applicability and later six predictions remain unqualified/unapproved. D49 governs bounded technical checks; no weights/model/GPU/engine installation, new selector, scientific campaign or publication is commissioned. |
| D55 | Commission the first source-only LightCPPgen Python 3.14 compatibility phase: isolated modern dependencies, native imports/CLI and synthetic 20-feature controls, with only diagnosed minimal compatibility fixes. | Explicit investigator procede after the concrete fork/3.14 feasibility recommendation, recorded on 2026-11-13. See evidence/lightcpp_py314_feasibility_authorization_2026_11_13.json and lightcpp_py314_compatibility_2026_11_13.md. Unmodified upstream route passes 38 named assertions and ten synthetic feature vectors in Python 3.14.10; no source fork patch is needed. CPU0, one numerical thread, 2 GiB sampled aggregate RSS stop, 8 GiB available-host reserve, 8 GiB virtual ceiling, 600 s wall/300 s CPU, 64 MiB output and 10 GiB task-disk cap. Preserve original source/evidence/shared profile. No model/pickle/PCA acquisition or loading, prediction, anomaly fitting, training/GA, GPU, scientific feature/preprocessing changes, remote fork/commit/push/publication or author contact. Actual artifact/model preflight and the later six predictions remain separate unapproved work. D49 governs bounded routine diagnostics. |
| D56 | Commission passive reception of the exact historical LightCPPgen artifact, immutable identity/terms recording and bounded stdlib-only static inspection. | Investigator continua immediately after D55 outcome and the concrete next-step recommendation for unchanged-byte reception without deserialization, recorded 2026-11-13. See evidence/lightcpp_artifact_authorization_2026_11_13.json and lightcpp_artifact_receiving_2026_11_13.md. One 2,263,608-byte artifact matches pinned commit 4834b074 and Git blob ceadadec; locally measured SHA-256 496583aca6d0237179cfb58e7f78331785c8aa3538ce0c77c233e785f8fe7799. Preserve original bytes, D55 environments/source and all scientific evidence. CPU0, one thread, 512 MiB aggregate RSS stop, 8 GiB host reserve/virtual limit, 120 s wall/60 s CPU/16 MiB output. Zero deserializations, scientific imports, predictions, training/GA, GPU, source/environment changes or publication/contact. The load-only preflight and later six predictions remain separate unapproved work; no CPP resource/scientific acceptance follows. |
| D57 | Commission one initial exact-artifact, restricted load-only LightCPPgen preflight in the received Python 3.14 runtime, with metadata inspection and zero predictions. | Investigator continuation on 2026-11-13 immediately after the concrete D56 preflight proposal; original proposal SHA-256 and bytes are bound by evidence/lightcpp_load_authorization_2026_11_13.json. See lightcpp_load_preflight_2026_11_13.md: one deserialization succeeds, constructing eleven Boosters and one CV container; 44 named assertions pass. Preserve original refit selection with explicit top-level best_iteration=547, distinct from 601 refit trees and own best_iteration=0. CPU0/one numerical thread/OMP_THREAD_LIMIT=1 before imports, 512 MiB aggregate RSS stop, 8 GiB available-host reserve/virtual ceiling, 120 s wall/60 s CPU/16 MiB output. No prediction, feature calculation, training/anomaly fit, GA/GPU, new assets/dependencies, source/environment changes, model reset/export/rebuild, publication or author contact. No CPP scientific resource acceptance, live consumer parity or cross-runtime equivalence; the later six predictions remain unapproved. Retain spent attempt and failures on any separately declared diagnosed continuation under D49. |
| D58 | Commission the additive LightCPPgen saved-CSV receiver through the unchanged D54 common contract, with invented-data/source/replay/legacy compatibility checks. | Investigator continuation after the concrete D57 data-only next step, 2026-11-13; original proposal bytes/hash bound by evidence/lightcpp_receiving_authorization_2026_11_13.json. Read lightcpp_saved_receiving_2026_11_13.md: import_lightcpp_assessments delivers CSV/explicit occurrence correspondence, original raw/typed views, partial/duplicate/unknown/failed outputs and engine-free replay. All 154 selected source controls pass (32 new, 122 compatibility). Preserve legacy AMP/common schemas/profiles and original receipts. CPU0/one thread, 512 MiB sampled aggregate RSS stop, 8 GiB host reserve/virtual ceiling, 180 s wall/120 s CPU/16 MiB output. No model/weights/PCA loading or evaluation, training/anomaly fit, GA/GPU, native scientific changes, new dependencies/environments, live execution facade, publication or author contact. Three-score first real receiving and earlier six-score independent-execution proposals remain distinct unapproved work; no CPP scientific acceptance or inherited model budget. D49 governs routine bounded technical checks. |
| D59 | Commission one three-score native LightCPPgen batch on the declared R8/R9/penetratin canonical views, then receive/replay that same saved output with zero extra predictions. | Investigator procede after the concrete D58 smaller receiving recommendation, 2026-11-13. Bind original proposal through evidence/lightcpp_first_real_authorization_2026_11_13.json; read lightcpp_first_real_receiving_2026_11_13.md. Exact native source/artifact and received Python 3.14.10 runtime, original refit and explicit 547 iterations, --no-anomaly, one artifact load/eleven Boosters, three started/completed scalar predictions and feature vectors; allowance fully consumed. Exact float/CSV/ID receiving and provider-free replay pass; real host attribution is retained without new replay credit. CPU0/one thread/OMP_THREAD_LIMIT=1, 512 MiB aggregate RSS stop, 8 GiB host reserve/virtual limit, 120 s wall/60 s CPU/16 MiB output. No warm-up/extra/independent-consumer or cross-runtime predictions, anomaly fit, training, GA/GPU, new assets/dependencies/production API/environment changes, model reset/export, publication or author contact. No accuracy/calibrated uptake/affinity/design-utility or scientific resource acceptance follows. The separate earlier six-call comparison remains unapproved and unused. |
| D60 | Accept the exact received LightCPPgen resource for exploratory CPP-classification assessment of explicit compatible canonical sequence views. | Investigator explicitly agrees to the narrow admission proposal, 2026-11-13. Read lightcpp_experimental_acceptance_2026_11_13.md and its acceptance record; preserve original source/artifact/runtime, native twenty features, refit/547 and no-anomaly policy, raw/typed occurrence receiving and unknown chemistry/applicability. Admission is not independent accuracy, calibrated uptake/cytosolic delivery, affinity, safety or optimization/selection evidence. Future use is not permanently restricted to the three D59 references; actual campaigns retain their scope and bounded resource/call ledger. D59 remains exhausted; no fresh calls, source/environment changes, public API implementation/acceptance, new model admission, GPU/training/GA, publication/redistribution or author contact follows. The separately requested five-or-six-tool CPP portfolio is discovery/planning; candidate membership and integrations remain proposed, with API decision 2 still open. |
| D61 | Accept the revised family-extensible assessment direction and commission the initial common configured-method/execution API, LightCPPgen source adapter and model-free controls. | Investigator explicitly requests implementation after the versatility review, 2026-11-14. Read assessment_execution_implementation_2026_11_14.md and its authority/source receipts. Preserve D60 exact resource, D54/D58 version-1 receiving, legacy AMP APIs/selectors and original evidence; optional profile version 2 carries native comparison and conditional-field declarations. Source controls cover explicit adapters, multiple outputs/functions, occurrence/context attribution, resource/call guards, actual installed-layout preflight and replay without engines. No real model/weights/PCA load or prediction, new scientific provider/selector, chemistry projection, typed quantity/residue result, GPU/training/GA, environment installation, commit/push/release/publication or author contact. Live installed-adapter numerical qualification requires its own actual worker receiving and fresh scope/call ledger; D59 remains exhausted. Routine bounded technical work follows D49. |
| D62 | Commission model-free receiving of a separate installed worker for the D61 LightCPPgen API and a concrete later live-qualification proposal. | Investigator continua after D61 and its concrete worker-receiving next step, 2026-11-14. Read lightcpp_installed_worker_receiving_2026_11_14.md and its authority/receiving records. Reuse exact forty-one Conda artifacts/two scientific wheels; build/install private frozen PeptideMT/DepDigest/SMonitor wheels, preserving old prefixes and source. Thirty-three installed assertions, seven real availability-only guards and fresh engine/support-free saved replay pass; intentional text-sentinel identity refusal records zero model loads/predictions. Exact source/artifact/runtime bytes, interpreter-prefix relocation and resources are documented. No scientific feature vectors, pickle/model loads, predictions, GPU/training/GA, other model/selector admission, commit/push/release/publication or contact. The proposed next one-load/three-score installed-adapter case reuses D59 saved output without repeating the direct-native batch and remains uncommissioned; D59 and earlier six-call allowances are not replenished. |
| D63 | Commission the concrete finite installed public LightCPPgen adapter qualification against retained D59 native output. | Investigator continua after D62 one-load/three-score proposal, 2026-11-14. Read lightcpp_installed_adapter_qualification_2026_11_14.md and its authority/execution records. One exact original-artifact load and three started/completed scalar calls via assess match D59 CSV bytes and binary64 values exactly; fresh engine/support-free replay passes, and actual optional attribution retains its bounded software-reference coverage. Preserve exact D60 resource/native refit/547/no-anomaly policy, original occurrences/views/unknown chemistry, D61 source and D62 installed runtime. The fresh three-call ledger is exhausted; no old D59/six-call budget is refilled or direct-native batch repeated. No new biological validation/acceptance, provider/selector/chemistry, source/environment change, GPU/training/fitting/GA, publication/release/commit/push or contact. Final preservation diagnosed two new source-adjacent bytecode files; original seven source files stayed unchanged and the exact generated files were archived/removed without new inference. Next address cache prevention/diagnostic coverage model-free, then continue the documentary PerseuCPP readiness audit; engine integration/inference remains separately reviewed. |
| D64 | Commission the concrete source-cache/diagnostic hygiene correction and model-free regression checks after D63. | Investigator vamos a continuar after the model-free next step, 2026-11-14; routine bounded work under D49. Read lightcpp_worker_hygiene_2026_11_14.md and its authority/check records. Implement explicit isolated-child -B, opt-in existing supervisor stream handles, bounded lossless-byte/derived-text/truncation/termination diagnostics and native traceback receiving. Four red regressions reproduce original faults; 159 distinct final selected controls pass using retained broad successes and a focused CPU0/1 retry for an unchanged affinity fixture. Preserve scientific policy, original D62 runtime/D63 numerical source identity, earlier receipts and all spent allowances. No model/pickle/PCA load, scientific feature/prediction, GPU/training/fitting/GA, new provider/selector/chemistry, original-environment change, publication/release/commit/push or contact. Current candidate has source/artificial/temporary installed-layout receiving only; a future matching worker needs model-free receiving. Continue the already requested documentary PerseuCPP readiness study; no new engine integration or inference authority. |
| D66 | Commission the concrete finite PerseuCPP F0 artificial control-flow/result receiving pilot. | Investigator continua after the reviewed tables/doubles proposal, 2026-11-14. Read perseucpp_F0_2026_11_14.md and its authority/check records. Add development-only candidate/adapter controls with original scientific functions unchanged; no public provider method, scientific resource or real model admitted. Thirty-eight selected controls pass with retained diagnosed attempts, original synthetic-success CSV parity, no-positive characterization/correction, explicit occurrence/unique/batch/row accounting, partial receiving and six exact engine-free saved replays. Preserve production package, D64 candidate, frozen D62, original sources/models/receipts and exhausted D59/D63 ledgers. No real model/array/PCA load, native descriptors, predictions, training/fitting/GPU, scientific preprocessing/chemistry/selector change, original-environment modification, publication/fork/commit/push/release or contact. Next F1 two-file passive model-byte/opcode receiving is concrete for review, not executed or authorized here; later load/inference and terms/source/runtime/admission remain separate. |
| D67 | Commission exact passive two-artifact PerseuCPP F1 receiving and bounded static metadata inspection. | Investigator continua after the concrete 6,179,018-byte proposal, 2026-11-14. Read perseucpp_F1_2026_11_14.md and its authority/receiving records. Both pinned file sizes/Git blobs/SHA-256 pass in separate ignored read-only custody. Stdlib opcode/string inspection records sklearn 1.4.2 Extra Trees, 546 source-matching ordered CPP feature tokens and five elemental-fraction efficiency features. Metadata is not reconstructed object/class/numeric validation or scientific acceptance. No object/array load, scientific imports, native descriptors, predictions, training/GPU, engine/source/environment changes, artifact conversion, publication/fork/commit/push/release/contact. Preserve original source/F0/accepted models/runtimes/receipts and spent D59/D63 ledgers. Next documentary runtime/terms/trust/older-worker-exception discussion remains proposed, with no installation or model-load authority. |
| D68 | Prefer and commission the modern Python 3.14 PerseuCPP local fork and bounded actual feasibility test now. | Investigator explicitly requests a fork and testing with our ecosystem; historical-reference-first is not a prerequisite, 2026-11-14. Exact original models load and original descriptors/inference execute on Python 3.14.10/sklearn 1.9.1. Local Git branch at pinned source retains twelve original function texts; only interactive tail guarded. Load-only receiving and a diagnosed native retry pass: four CPP and two conditional efficiency rows. Preserve failed temporary-path dispatch, warnings, six total loads and fresh retry accounting; no D59/D63 budget reuse. No retraining/model conversion/scientific repair, GPU, global environment change, scientific admission, remote/public fork, commits/push/releases or contact. Original source/models/F0/F1/accepted evidence and custody intact. Next native receiving/adapter discussion; historical numerical comparison remains an optional later question, not an automatic gate. |
| D69 | Commission first model-free common native PerseuCPP receiving integration after modern feasibility. | Investigator vamos a continuar after D68 identifies assess/AssessmentSet integration as next front, 2026-11-14. Add native output profile, exact CSV receiving with required record/occurrence correspondence/fan-out and explicit-adapter method factory. Preserve source-native thresholds/fields, complete inputs/raw values/conditional and partial failures; no universal scientific gate/admission. 117 selected controls pass, retained real D68 CSV receives with four/six occurrences over four native rows and exact fresh engine-free replay. Shared CSV transport retains LightCPP behavior; original native source/fork/models/environments/evidence and spent ledgers preserved. No new model/feature/prediction/credit, training/GPU, environment change, external/publication/commit/push/release/contact. Built-in isolated CPU worker, actual live adapter qualification and scientific admission remain separate next work. |
| D70 | Commission built-in isolated modern CPU PerseuCPP assessment adapter and finite public-route receiving. | Investigator continua after D69 identifies this next concrete front, 2026-11-15. Explicit bundle/factory, exact worker identity before loading, unique canonical view dispatch and complete occurrences, conditional/empty/partial outputs, durable stage recovery, bounded diagnostics and actual Ackredit. 155 selected model-free controls pass; 23 affected controls pass after diagnosed warning-hook correction. Initial/corrected real cases each load two original artifacts and execute CPP4/efficiency2, matching retained D68 features/results exactly by view and projecting six occurrences; fresh engine-free replay passes. Total spent 4 loads/8 CPP/4 efficiency, no automatic remaining budget. Original source/models/prefixes/receipts and scientific acceptances preserved; only new private worker refreshed. No GPU/training/conversion, historical-runtime requirement, new scientific admission/selector, external publication/commit/push/release/contact. Next prepare scientific-use review without another model run. |
| D71 | Accept the exact received native PerseuCPP resource for experimental CPP supporting evidence, with auxiliary unvalidated conditional efficiency. | Investigator explicitly agrees with the detailed scientific-use recommendation and directs continuation, 2026-11-15. Retain exact source/original models/546-and-5 feature order and D70 corrected modern worker/runtime, native inclusive thresholds/conditions, complete occurrences/views/chemistry unknowns and saved replay. No independent accuracy, calibrated uptake/delivery/full chemistry, paper-metric inheritance, efficiency eligibility/optimization objective, selector/consensus or historical-runtime prerequisite. Future bounded cases are not limited to four technical controls; concrete questions/inputs/interpretation and fresh stage/load ledgers precede execution under D49. This acceptance/static provenance step executes zero models/features/predictions; old spent ledgers unchanged. Six pinned text records establish exact 546-name/source/artifact correspondence and distinct repository metrics; supplementary receiving times out twice and label/publication provenance remains partial. No scientific source/environment change, new cohort, GPU/training, external post/contact/commit/push/release. |
| D72 | Accept C1 as a bounded three-core CPP-classification case, with model-assigned percentage display and explicit calibration/chemistry limits. | Investigator accepts the C1 proposal and clarifies sequence CPP-class probability rather than quantitative physicochemical prediction, 2026-11-15. Two original LightCPP rows reused; one new LightCPP Tat and three Perseu CPP/three conditional efficiency rows complete with three artifact-file loads and seven spent sequence-stage evaluations. New matching LightCPP route received model-free without engine installation or old-prefix changes; D70 Perseu worker unchanged. Exact fresh engine-free saved replay and original provenance/attribution retained. Model-free output-alias/admission/replay diagnostics preserved with diagnosed corrections, zero scientific retry. Both providers give high CPP scores with differing descriptive orders; no calibration, independent benchmark, quantitative uptake/full chemistry, threshold/selector/consensus/winner or new resource acceptance. Optional Arg-fraction heuristic omitted. No new open allowance, GPU/training/publication/commit/push/release/contact. |
| D73 | Accept the exact May 2025 CPP2Vec resource for local exploratory sequence CPP scores and commission the finite eight-view BaggingCPP extension. | The investigator explicitly approves both decisions on 2026-11-27. [Acceptance and results](cpp2vec_experimental_acceptance_2026_11_27.md). Preserve the original helper, Word2Vec and `C=1.0` SVC, the exact received CPU worker and the native class-1 continuous score. The approved two loads, one probability batch and eight rows complete with the scikit-learn warning preserved. Exact replay of CPP2Vec and the two saved comparators adds zero calls. Independent validation, calibration, thresholds and the later CPP2Vec variants retain separate scopes. The case allowance is closed. |
| D74 | Approve the first P4 retrospective affinity-ordering comparison and proceed with data-only verification. | On 2026-11-29 the investigator approves the 12 full-length PMI–MDM2 evidence records in Li et al. Table 1, the reported SPR competition Kd and descriptive Kendall τ-b. Retain the A4 repeat as an alias, use exact central-value ties and withhold the full-panel statistic when any score is unavailable. [Approved comparison and artificial qualification](mdm2_pmi_retrospective_question_2026_11_12.md#d74-approval-and-data-only-qualification). Method selection, chemical admission and real scoring remain separate decisions. |
| D75 | Start with a descriptive fixed-panel benchmark using coverage and paired ROC-AUC. | On 2026-12-27 the investigator directs proceeding with this recommendation. The [development comparison](benchmark_statistics_2026_12_27.md#run-the-fixed-panel-comparison) uses invented records and existing assessment checks. The contrast concerns shared labelled observations. No scientific panel, provider execution, calibration, independent validation, confidence interval or selection policy follows. |
| D76 | Audit the archived Sanders panel and extend descriptive benchmarking to several methods on invented data. | On 2026-12-27 the investigator agrees to both priorities. The [Sanders audit](benchmark_reference_panel_2026_12_27.md#retrospective-audit-of-sanders) checks the existing record. The [development example](benchmark_statistics_2026_12_27.md#compare-several-methods) applies D75 per pair. The investigators intend to work with several well-supported predictors and [develop their own in future](benchmarking_2026_12_27.md#future-predictors-developed-by-the-team). No general ranking, model development, training, new predictions, scientific acceptance or change to prior allowances follows. |
| D77 | Continue the benchmark with reproducible reports and accounting for recorded execution costs. | On 2026-12-27 the investigator directs proceeding with this step. The [development tools](benchmarking_2026_12_27.md#reproduce-a-comparison-and-inspect-costs) check saved reports and separate observed costs, missing measurements, failures and reuse on invented data. The D75 and D76 comparisons and prior allowances stand. Actual resource measurements for scientific methods, provider execution, training and selection rules remain separate work. |
| D78 | Audit the recorded computational costs of Chu U2OS, BaggingCPP and Sanders. | On 2026-12-27 the investigator directs proceeding with the retrospective documentary audit. The [cost report](benchmark_cost_audit_2026_12_27.md) reconciles eight original operations and four closed receipts, keeping the BaggingCPP follow-up separate. This covers historical accounting only. No new calls, method ranking, independent validation or change to scientific contracts follows. |
| D79 | Combine the benchmark plan, review of independence, coverage, results, costs and limitations in one report. | On 2026-12-27 the investigator directs continuing with the [unified report](benchmark_report_2026_12_27.md). The development tool checks the full planned review on replay, preserves the original descriptive comparisons and keeps D78 in a separate optional appendix. This leaves scientific admission, provider execution, selection and the public API open. |

On 2026-11-05, following the D49 paired-codec checkpoint, the investigator
directs continuing the unchanged fixed historical comparison. A separate
bounded declaration under standing D49 authority is fully consumed in twelve
neural evaluations. The [executed outcome](hydramp_historical_real_comparison.md)
records equal primary descriptive AUC and ordering, small retained native score
differences, repeat/batch diagnostics and guarded saved replay. This is execution
evidence, not a new scientific acceptance decision or a change to D46-D48.
Earlier codec-only and preparation allowances/statuses remain historical.

On 2026-11-05 the investigator's continuation after the D46 work-order report
commissions its first data-only receiver and saved inspection/replay cycle.
[Implementation authority](evidence/hydramp_historical_data_authorization.json)
preserves the exact pre-implementation work order. The
[local outcome](hydramp_historical_data.md) records 38 controlled tests and
actual-source saved replay, with unchanged public admission and zero native
model inputs/calls. D46's finite scientific view is unchanged; neither a new
biological endpoint nor a model execution allowance follows.

On 2026-10-30 the investigator separately authorized the D39 real-checkpoint
comparison after clarifying a 4 GB task RAM budget. Its six evaluations completed
within roughly 0.5 GiB observed worker-plus-supervisor RAM. The
[execution report](hydramp_pytorch_comparison.md) preserves the failed decoder
probability criterion despite exact tokens and passing PCA/heads. No scientific
adoption, tolerance relaxation or further model budget follows.
The separately approved two-forward [intermediate diagnostic](hydramp_decoder_trace.md)
then reproduced both earlier endpoints bitwise and localized the first observed
difference to the autoregressive GRU. An isolated [joint-product candidate](hydramp_gru_candidate.md)
is prepared as a numerical-layout hypothesis, without real candidate evaluation
or adoption at preparation. Its separately approved single forward then also
failed the original probability criterion; it is not adopted. On 2026-11-02 the
investigator separately authorized the prepared two-forward NumPy FP64
[independent numerical reference](hydramp_numeric_reference.md), which completed
within 0.52 s and 65.63 MiB conservative sampled combined RSS. Both formulations
agree, all 300 tokens match, and native/port FP32 probability errors relative to
that reference are similar. This is diagnostic evidence for the pending numerical
admissibility review in #8 at that execution checkpoint, not acceptance, a tolerance
change or further calls. The subsequent explicit D40 decision now accepts only the
measured deviation on those twelve inputs, allowing continued dev0 qualification.
The [limited acceptance record](hydramp_behavioral_acceptance.md) retains the
exact evidence and wider pending qualification; no additional execution is granted.

On 2026-11-03 the investigator separately approved the exact dev3 full-comparison
execution plan, with 22 network evaluations and sequential CPU/4GB task bounds.
The [execution report](hydramp_full_comparison.md) preserves exact tokens, sequence
occurrence order and five descriptors, passing heads and exact repeats on twenty
distinct latent inputs (36 paired returns). The strict probability diagnostic
remains failed. This execution approval is not a new scientific acceptance decision
or a D40 extension; original bands, failures, source/assets and exhausted quotas
remain unchanged. Broader resource/adaptor acceptance returns to the investigators.

Later on 2026-11-03 the investigator instructed proceeding with broader confidence
qualification, aiming for the confidence warranted by the original on the ported
route. The [prepared campaign](hydramp_confidence_campaign.md) freezes 256 new
latent inputs and proposes 132 network forwards including repeat/layout controls.
Preparation and artificial checks are complete; exact new execution-budget
approval and scientific disposition remain pending. This records commissioning
of preparation, not a new acceptance decision or an extension of D40.

The investigator then explicitly authorized the exact 132-forward CPU plan.
The [campaign outcome](hydramp_confidence_campaign.md) records agreement of all
public batch sequence/order/descriptors and 7,700 paired token positions on 256
distinct latent inputs plus reuses. The probability diagnostic and global AMP
pair check FAIL: one reversal, two split native ties and seven new ties, all
between batches near score 1. No public-batch order changed. Both workers complete
within bounds; the allowance is exhausted. This is execution authority/evidence,
not broader acceptance, a threshold/selector change or a new D40 disposition.

The investigator then commissioned a saved-output ranking relevance review.
The [review](hydramp_rank_relevance.md) finds one member replacement at seven
global HydrAMP-AMP-only cutoffs, with at most two rank positions of displacement;
the actual PeptideMT selectors retain their separate Macrel AMP/hemolysis binding.
A concrete dev3 fixture-deviation disposition for continued consumer qualification
is proposed for investigator decision. No new acceptance, model allowance or D40
extension is inferred from the instruction to perform this review.

The investigator next requires a causal explanation and explicitly authorizes
an issue in the owned fork, retaining justified modern numerical improvements.
[HydrAMP #1](https://github.com/uibcdf/hydramp/issues/1) now owns the provider
investigation after the investigator enabled Issues. The
[numerical record](hydramp_amp_numerics.md) demonstrates different standalone
sigmoid kernel behavior, an original-runtime monotonicity artifact and stronger
modern operator accuracy on the fixed artificial sample. The investigator subsequently authorized the exact prepared AMP-stage allowance,
which completed with all saved endpoints bitwise reproduced. Switching only the
final sigmoid reproduces all ten changed relations: one native reversal and two
ties resolve in the conditional FP64 direction, while seven new ties lose strict
relations. The first recorded upstream difference is the first LSTM.
The [execution receipt](evidence/hydramp_amp_trace_execution.json) preserves the
fully spent 36-forward/24-replay/two-FP64-vector budget. This is causal diagnostic
evidence, not whole-head superiority, biological acceptance, a D40 extension, a
tolerance/selector change or further pretrained execution authority.
A [full AMP-head independent FP64 reference](hydramp_amp_reference.md) was
subsequently prepared with seventeen artificial tests, then explicitly authorized
by the investigator's direction to continue after the concrete plan was presented.
All 24 forwards completed in 3.75 s; both FP64 layouts agree bitwise. Modern has
lower aggregate maximum/mean/RMS error at every nontrivial recorded stage on this
cohort, with AMP closer in 91 cases versus 58 native and 43 ties. The seven new
modern rank ties persist. The [execution receipt](evidence/hydramp_amp_reference_execution.json)
preserves this numerical finding and exhausted allowance; it is not D41, general
equivalence, biological superiority, dev3 acceptance or H0–H4 receiving.
A subsequent investigator question about the 58 native-closer results triggers
[saved-data attribution](hydramp_amp_error_attribution.md), with no new model or
activation evaluation. Of those 58 cases, 39 already have closer native logits,
12 have closer modern logits and 7 have identical logits. Native/modern whole-head
FP64-cast matches are 48/47 across 192 outputs; this metric does not favor modern.
This refines the aggregate numerical conclusion without a new decision or
changed scientific acceptance.

The [four worked examples](design_examples.md) are conceptual stress tests and
conceptual analysis, not selected demonstrators or executed campaigns. Their
individual targets, chemistry envelopes and plans are not approved architecture;
the semantic responsibilities adopted through P07 are recorded under D15–D16.

## Pending proposals

**Modified peptide representation, 2026-12-28.** The investigator prefers
to explore this next. The [terminal chemistry example](modified_peptides.md)
applies D15–D16 to partial source records. The proposed comparison, first
supported chemical forms and implementation remain open under
[Q3](open_questions.md#q3-candidate-chemistry-and-representation).

**Target and CPP pilot, 2026-12-26.** The [development priority](#current-development-priority)
is confirmed. The specific pilot remains a proposal. Region-specific
inhibition of an interaction is one intended use.
The [revised plan](design_pilot_plan_2026_12_26.md) moves C1 penetratin
from the proposed first pilot to a separate attribution check because it
cannot establish binding to a requested region. The [December handoff](pause_checkpoint_2026_12_05.md#first-work-after-the-pause)
left case selection open. The [first joint feasibility review](mdm2_cpp_pilot_feasibility_2026_12_26.md)
applies the proposal to ATSP-7041 and ATSP-7342. It keeps the strict
shortlist empty and assigns ATSP-7041 to document review only. These are
illustrative manual decisions on published evidence.
The [policy control](design_pilot_plan_2026_12_26.md#3-make-two-decisions-on-the-same-evidence)
shows how one assessment can support separate decisions for shortlisting
and requesting evidence. Testing selection on a fixed pool first would
separate its contribution from that of a future generator. The investigator
also asks whether CPP predictors could narrow the search for binders.
The [comparison proposal](design_pilot_plan_2026_12_26.md#can-cpp-predictions-narrow-a-search-for-binders)
records disagreement in two existing panels and a synthetic counterexample
to inferring search quality from the guiding scores. The [coverage review](cpp_binder_coverage_2026_12_26.md)
found a matched affinity and exposure readout on the labelled reference
MP-081, outside the four scored CPP panels. The real pilot,
criteria and use of CPP evidence in selection or generation remain open.
D52, D72 and all existing execution records retain their scope.

**Reference comparison, 2026-12-27.** The [data review](cpp_reference_coverage_2026_12_27.md)
found no exact link from the Li MDM2 displays to the reviewed CPP panels
or indexed CPP records. Published training and evaluation collections
overlap across methods. Their overlap does not resolve the fit history
of an individual model. The [supplement review](cpp_mdm2_supplement_2026_12_27.md)
found 206 peptide IDs with paired measurements. That count establishes
neither chemical correspondence to classifier inputs nor classifier
performance. The question of how CPP evidence should affect selection
remains open.

**CPP classifier coverage, 2026-12-27.** The investigators request inclusion
of graph-based, language-model and modified-peptide classifiers in the
portfolio review. The [literature comparison](scientific_resources/literature/cpp_classifier_comparison_2026_12_27.md)
covers 18 additional records. The [order of study](design_pilot_plan_2026_12_26.md#which-other-classifiers-belong-in-the-review)
is a proposal. Technical integration, scientific acceptance and any use of
combined scores remain open. D60, D71 and D73 retain their original scope.

**Benchmarking beyond the first descriptive comparison, 2026-12-27.**
The investigators want PeptideMT to support reproducible algorithm
comparisons alongside design. D75 resolves the initial metric question.
D76 extends the development examples to several methods and commissions
a separate retrospective audit. D77 adds [report verification and cost
accounting](benchmarking_2026_12_27.md#reproduce-a-comparison-and-inspect-costs).
D78 checks the [historical supervisor records](benchmark_cost_audit_2026_12_27.md)
and preserves the original ledgers and totals. D79 presents the
[review and comparison together](benchmark_report_2026_12_27.md)
with a verifiable plan and a readable summary.
The [study record prototype](benchmarking_2026_12_27.md#check-the-study-before-and-after-results)
and [paired replay](benchmark_statistics_2026_12_27.md#plan-and-replay)
exercise the workflow on invented records. A [new scientific panel](benchmark_reference_panel_2026_12_27.md#decision-for-the-investigators)
still requires its own decision. The
[documentation prototype](benchmark_reference_panel_2026_12_27.md#check-the-documentation-for-an-independent-benchmark)
distinguishes an independent study proposal from a descriptive comparison.
It can identify contradictions and gaps,
[check for cited records](benchmark_reference_panel_2026_12_27.md#check-the-cited-records)
and reproduce the report. The scientific population,
endpoint, criteria for accepting independence, inference and any public
comparison interface remain open.

| ID | Proposal | Decision still needed |
| --- | --- | --- |
| P02 | Refine context, qualified label/resource mappings and evaluator bindings within D10/D17–D20. | Macrel increment-1 scientific meanings/bindings are accepted under D35; concrete encodings/interfaces and other resources remain open. |
| P03 | Keep a small sequence/design core with optional molecular and model adapters. | Compare dependency cost against uniform molecular integration. |
| P05 | Compare and compose filtering, external optimization, sampling-time guidance, functional distributions and learned conditioning through explicit capabilities. | Current [strategy analysis](generative_strategies.md); no definitive generator, common API, capability schema or first comparison experiment selected. |
| P10 | Distinguish collective/distributional library proposals from individual molecular proposals, including incomplete individuals. | Pending bounded recommendation from [V0.2 case A](future_horizons.md#9-bounded-extensibility-review-after-p09-approval). No library support, generic population hierarchy or MVP requirement adopted; concrete semantics can wait until such a capability is prioritized. |

The [V0.1 direction is accepted under D33](v0_1_scope.md), D34 fixes first coverage/
qualification order, and D35 closes increment 1's scientific contract including
M1–M8. The [work order](increment_1_work_order.md) is authorized under D36: W0
receiving and W1–W3 are complete; D37 accepts the executed bundle, and W4 supplies
the requested verified documentation. Central engineering receiving is
accepted in MolSysSuite #152 at b12f7230. Preserve each stage's exact evidence;
do not repeat the scientific/architectural approval. Later feedback is outside scope.
P02/P03/P05 need only the selected capability-specific portions; P10 and future
horizons add no requirement. Earlier unapproved A/B/C records below are history.

### Proposal disposition

P06 is **completed through W0** under D36, with accepted published registration,
the official starter, component qualification and effective central receiving.
The closed [central admission issue](https://github.com/uibcdf/molsyssuite/issues/146)
and [component evidence issue](https://github.com/uibcdf/peptidemt/issues/1)
retain the original admission, source, environment and audit identities.

P01 was proposed in the initial publication and **accepted conceptually as D09**
on 2026-10-26. This resolves the architectural choice without approving names,
schemas or implementation. P02's independence principle is accepted as D10;
P08 adds conceptual semantics under D17–D20, while concrete bindings remain open.

P07 alternative III is **accepted conceptually as D15**, together with explicit
hypothetical-realization evaluation under D16, after the revised analysis.
This approval includes seven principles: useful incomplete outputs and supported
direct evaluation; explicit hypothetical branching; actual-input/assumption/model
traceability; distinct completion, conversion and redesign; no automatic score
attribution and justified reuse; preservation of convergent provenance; and no
mandatory order of stages. MolSysMT continues to own molecular representation
and manipulation; PeptideMT retains design-specific meaning.

Canonical molecular identity, chemical-state grouping, identifier schemes,
persistence, concrete interfaces and the initial chemical support envelope remain
open. These questions are not silently resolved by P07 or P08.

P08 alternative 2 is **accepted conceptually as D17–D20**, including the
investigators' qualifications. Functions, source definitions and resources stay
distinct, with many-to-many associations and a single multi-label resource's
per-output meaning. Scientific relations differ from co-annotation and learned
correlation. Indirect or extrapolative signals may guide exploratory search with
justification and limitations; their practical utility can remain a hypothesis.
Guide and assessment roles may share a model but cannot turn reward improvement
into independent validation. Direct prediction remains computational evidence;
indirect, unavailable and doubtful-applicability assessments remain distinguishable
without a rigid evidence hierarchy. Computational resource types remain separate.

Approval does not adopt storage, API, classes, a formal ontology, fixed evidence
states, reward policies or definitive models. The new [strategy comparison](generative_strategies.md)
is analysis and pending recommendations under P05, not an approved algorithm.

The investigators endorse retaining the five strategy families as potentially
complementary and establishing simple computational references before comparing
more sophisticated procedures. This does not select an engine or implementation
order. The subsequent P09 expansion request explicitly accepts its four-role
responsibility separation and three compatibility dimensions (D21–D22), while
requiring more investigation before closing the organizational decision.

The next explicit approval adopted the domain-aware, origin-independent principle
and its eight qualifications as D23–D24. It preserves optional direct/internal
and composed-workflow use without requiring both implementations. At that stage
P09 remained partially open: the investigators requested minimum capability meaning,
not adoption of the proposed information list as a mandatory schema. Small
optional capabilities with explicit compositions were the preferred pending
organization; no general planner or duplicate MOLI orchestration was requested.

P09 is now **resolved conceptually as D25–D26**, adopting alternative B and all
seven principles within the previous limits. Fundamental/contextual/optional
information distinctions and sufficient evidence for actual required operations
are accepted without approving every illustrative table entry as a mandatory
field. P09 is not left open merely because concrete software contracts remain
unwritten. Those contracts, representations, identifiers, schema/registry details,
deployment and capability-specific checks belong to later specifications under
the accepted organization; P07's chemistry/identity deferrals also remain open.

The bounded library/state/transformation review is design analysis, not a new
accepted architecture. Only the collective-versus-individual distinction is
proposed as P10. No new top-level architecture is recommended for state panels
or precursor/product relationships. None of these horizons becomes an MVP gate.

P04 is **closed conceptually under D27–D32**. Alternative 2 and all seven minimum
principles are accepted with purpose-relative selection, independent strictness/
checkability, preserved evidence and bounded interpretation.
The X/Y requirement/check/evidence alternative 2 is now explicitly accepted under
D29, with its seven qualifications and no software representation selected.
D30 accepts preserving objectives/evaluations and separating search, results/
tradeoffs and action-specific selection; no mandatory Pareto archive follows.
D31 accepts the operational case's scoped-restriction reasoning and all seven
investigator qualifications. It does not adopt every illustrative policy or the
whole proposed contract table. The [bounded synthesis](uncertainty_diversity_budget.md)
proposed five additional principles and closure; both are now explicitly accepted
under D32. C1–C5 retain their labels as subordinate principles, not five new decision
IDs. P04 is not left open because concrete interfaces or algorithms remain unwritten.
Those choices belong to capability specifications, now narrowed to the V0.1
direction accepted under D33. No optimizer, numerical policy, interface or
implementation is adopted.
No later policy can retroactively convert a missing assessment into established
compliance or selection into validated activity.

The dated discussion updates below preserve the status at each revision. Current
approval status is given in the accepted decisions and proposal disposition above.

## Research hypotheses

- H01: learned functional-family knowledge can enrich binder search more efficiently
  than filtering alone under a matched evaluation/computational budget.
- H02: starting from a family-enriched distribution and optimizing target recognition
  can complement starting from a target-conditioned binder generator.
- H03: combining family objectives can discover useful multifunctional candidates
  despite label dependence, multimodality and competing requirements.
- H04: uncertainty/applicability-aware selection can reduce predictor exploitation
  while retaining useful novelty. No universal OOD guarantee is assumed.

## Verified observations

The [integration audit](integration_audit.md) preserves source-level findings.
The [literature review](literature.md) separates primary reports, inspected public
implementations and unimplemented PeptideMT adaptations. No scientific model was
installed, trained, benchmarked or experimentally validated for this repository.

## Superseded recommendations and corrections

1. Earlier assistant wording reduced families to discovery labels. That was
   insufficient: classifiers, learned distributions and conditioning/guidance
   are distinct reusable assets.
2. An earlier framing made complete biological mechanism demonstration central
   to the first campaign. This is not a completion requirement for PeptideMT's
   computational workflows.
3. Redesign of a known binder was recommended as a first demonstrator. The user
   deferred that choice; it must not determine platform boundaries.
4. Protein-target binding is not a universal mechanism for CPP/AMP/ACP/AFP.
5. At initial publication P01 was only a recommendation. The later explicit
   approval adopts the three-way conceptual separation under D09; names such
   as DesignProblem/ExecutionPlan remain illustrative and unapproved.
6. The original P07 wording started with a chemical candidate and omitted useful
   incomplete proposals. The revised analysis includes sequence/backbone-first
   outputs and distinguishes chemical completion from representation conversion.
   At that revision this correction did not approve P07. The subsequent explicit
   approval adopts its semantic alternative III under D15–D16, without a hierarchy.
7. The phrase 'capabilities a plan must declare' obscured provider ownership.
   P09 now distinguishes provider availability, strategy requirements, selected
   composition and actual execution. This corrects the discussion without
   treating the proposed organization or its contracts as approved.

## Discussion update — 2026-10-26

Investigator approval: alternative B plus family independence, the distinction
between functional intent and operational proxies, a simple extensible family
representation, and continued emphasis on joint target/family conditioning.
Updated architecture_alternatives.md, vision_scope.md, roadmap.md, README.md and
open_questions.md consistently. Added design_examples.md to examine three cases,
method substitution, chemical identity, contradictory predictions and traceability.
The audit snapshot is unchanged. No code, development issue or experimental
result is introduced. P07 is a recommendation awaiting approval.

## Additional literature review — 2026-10-26

The investigators requested an expanded survey beyond CPP/AMP/ACP. Added
[functional_families.md](functional_families.md), a source-grounded review of
published 20/21-label multi-label predictors and Xiao et al.'s 15-major/47-label
dataset. Its taxonomies, candidate categories and catalog representation are
**research observations or pending proposals**, not new accepted scientific
architecture or implemented capabilities. No issues or code created.

## Proposal identity and working-method update — 2026-10-26

Reviewed and preserved the investigators' functional-family additions from
repository revision `e3a5e1613b086ccf484e62a6e41883dc343397a3`. The investigators
consider alternative B to have passed its first conceptual test; that is not
empirical validation or approval of the pending refinements.

Reformulated P07 to accommodate incomplete sequence/backbone proposals and
heterogeneous evaluators. Added explicit alternatives and a pending recommendation
in architecture_alternatives.md, the target-free CPP + AMP case and additional
functional probes in design_examples.md. No proposal is required to arrive as a
fully defined molecule; the proposed attribution/realization semantics remain
for discussion. Added the investigator-directed design_methodology.md (D14) and
aligned navigation, scope, roadmap and open questions. P07 and P08 remain pending.
The source-pinned integration audit is unchanged. No scientific code, execution
result, fixed API, selected experiment or development issue is introduced.

## P07 approval and P08 discussion — 2026-10-26

The investigators explicitly adopted revised P07 alternative III and hypothetical
realization evaluation with the seven principles above (D15–D16). Updated current
status and limits across the guide; retained the preceding alternatives and dated
pending records as history. The four examples remain illustrative.

Expanded functional_families.md with pending P08 alternatives, qualified relations,
five resource roles and a 21-label sequence-predictor/structural target-generator
integration exercise. Added source-level PrMFTP observations in literature.md;
no model was executed or adapter implemented. P08, selection rules, concrete
interfaces and the explicitly deferred identity/storage questions remain open.
No scientific code, development issue or new demonstrator is introduced.

## P08 approval and generative-strategy discussion — 2026-10-26

Recorded explicit conceptual approval of P08 alternative 2 with the qualifications
in D17–D20. Updated current status across the guide and preserved earlier pending
records as history. Split rewards from search/guidance resource roles; clarified
that uncalibrated rankings and justified extrapolation can aid exploration without
claiming reliable functional evidence. Applicability is not a universal confidence
score or a fixed evidence taxonomy.

Added generative_strategies.md comparing five reusable approaches, actual engine
access, cost/diversity/training requirements and illustrative mathematical search
targets. Extended the literature with FK steering/correctors and bounded source
observations. The existing integration audit remains unchanged. No scientific
code, issues, new model training, executed benchmark or generator selection.

## Capability and composition review — 2026-10-26

Added capabilities_and_composition.md under pending P09: critical assessment of
the four proposed responsibilities, generative/evaluator capability families,
representation-dependent requirements, three compatibility alternatives, a
source-pinned five-model matrix, seven proposed principles and boundaries of
future implementation freedom. Recommended small capability descriptions and
explicit compositions rather than a universal interface or automatic planner.

Rechecked the public HEAD revisions of PepMLM, DiffPepBuilder, PepTune, HydrAMP
and PrMFTP; they match the earlier pinned revisions. Inspected additional source
for trajectory export versus continuation, target-conditioned rewards versus a
conditioned denoiser, and internal generation/filtering policies. All verification
is source-level; no engine was installed or executed. Updated earlier plan-centric
wording and navigation consistently. The ecosystem audit is unchanged. No new
scientific code, development issue, software contract or architecture approval.

## Expanded engines and partial P09 approval — 2026-10-26

Recorded only the investigators' explicit conceptual agreements as D21–D22.
P09 is **not closed**. The proposed architecture/origin-independent but
domain/capability/evidence-aware principle is being investigated, not treated as
an approved contract. Organizational alternative B remains recommended.

Added [protein_peptide_design_engines.md](protein_peptide_design_engines.md):
general and specialized engine matrices, auxiliary-model roles, costs/terms,
source-pinned Chaperone and RFD4 analyses, direct/composite/hybrid alternatives,
the GyrA and GPCR evidence limits, and implications for functional guidance.
Verified native RFD4 search/metric seams separately from differentiable guidance;
no named RFD4 block was observed in Chaperone's inspected inventory. Preserved
the opposite direction and failed quality gates of its peptide-binder example.

Reused the existing MolSysSuite/MolI audit without changing its snapshots.
Updated navigation, strategy/capability discussion, literature and open questions.
No engine was installed or executed, benchmark reproduced, scientific code
implemented, model/demonstrator selected, issue created or pending interface
decision resolved. Provider-reported execution and published experiments are
explicitly attributed to their producers.

## Domain-aware approval and minimum-semantics discussion — 2026-10-26

Recorded explicit approval as D23–D24, including configuration-qualified support,
non-inherited internal operations, optional Chaperone and conceptually available
direct integration. Preserved the earlier review's dated pending status as history.
Updated the engine review's current disposition, guide index, README, alternatives,
strategy discussion and open questions consistently.

Expanded capabilities_and_composition.md with pending fundamental/contextual/
optional information distinctions; RFD4/external-evaluator, opaque Chaperone and
short-peptide extrapolation cases; alternatives for expressing/matching support;
and investigator versus future implementation decisions. Distinguish native
delegated reward search from PeptideMT-controlled branching: only the latter
necessarily needs externally exposed state-control operations. A record's syntax
and schema remain open, as do P07's explicit chemistry/identity deferrals.

Reused the immutable engine/ecosystem evidence and rechecked selected metric,
search, block and result-schema sources. No model installation/execution,
scientific implementation, benchmark reproduction, issue or selected demonstrator.
The semantic recommendation itself awaits approval.

## Future scientific horizons — exploratory addition, 2026-10-26

At the investigators' request, added [future_horizons.md](future_horizons.md)
as an opportunity inventory and a set of conceptual stress tests: advanced peptide
chemistry, conformational/state-selective design, negative targets, mechanism,
delivery, synthesis/developability, active learning, activatable/multifunctional
constructs, functional atlases, natural-peptide mining and multifidelity evaluation.
This material is **not an accepted decision, fixed roadmap, implementation scope,
new selected demonstrator or additional precondition to a useful MVP**. Current
P09 discussion continues; any core distinction uncovered by stress tests requires
independent scientific discussion and explicit approval. No code or issues created.

## P09 conceptual closure and bounded horizon review — 2026-10-26

Recorded explicit approval of alternative B, all seven principles and the
context-sensitive information obligation as D25–D26. Removed P09 from pending
conceptual proposals and separated concrete contracts/interfaces from that
resolved choice. Retained earlier partial-approval records as dated history.

Before editing, fetched and fast-forwarded through the investigators' GitHub
changes to `e28fbd3`; read future_horizons.md V0.2 and S1–S12. Preserved that
inventory and added a bounded review of implicit combinatorial libraries,
multi-state/antitarget design and precursors/transformation products. Proposed
P10 only for collective-design meaning; no class hierarchy or library feature
was adopted. State panels fit the existing separation; transformation relations
need explicit meaning without becoming a universal reaction engine.

Proposed a progressive P04 discussion beginning with evaluation meaning and
feasibility/evidence, then tradeoffs, uncertainty, diversity and budgeted selection.
No P04 choice is approved by that proposed order. Updated related current-status
documents consistently, without changing the ecosystem/engine audit snapshots,
selecting a demonstrator, implementing scientific code or opening issues.

## P04 evaluation and purpose-specific selection discussion — 2026-10-26

The investigators concur with P09's closure and the horizon review, explicitly
retaining P10 as pending without a library-design MVP requirement. They request
conceptual P04 analysis and further approval before adopting its recommendations;
no D27 or new accepted evaluation/selection bundle is recorded.

Added [evaluation_and_selection.md](evaluation_and_selection.md), comparing direct
selection-specific checks, four explicit semantic responsibilities and a general
decision framework. Recommended the middle approach without four classes/stages,
a global candidate grade or a general decision engine. Compared strict violations,
operational cutoffs, missing/failed evaluation, conflicting predictions and
out-of-domain signals. The A/B/C cases preserve that more complete evidence need
not be favorable, disagreement need not be comparable, and selection alone
adds no functional evidence.

Proposed seven minimal P04 principles for discussion, not approval, and separated
fixed-evidence policy comparison from end-to-end search comparison. Reused the
pinned ecosystem audit; no new runtime capability or empirical result is claimed.
Updated navigation, current discussion and related family/evaluation guidance.
No scientific code, model execution, development issue or selected experiment.

## Partial P04 approval and X/Y selectivity discussion — 2026-10-26

Recorded explicit adoption of alternative 2 and its seven principles as D27,
with the investigators' global-interpretation/Nextia boundary as D28. P04 remains
open for the requested later choices. Retained the earlier pending analysis as
dated history; no selector, API or threshold follows from the approval.

Extended evaluation_and_selection.md with a hypothetical binder for X avoiding
homolog Y: scientific scope independent of evaluators; exact computational checks
versus biological estimation; affinity/structural/proxy meanings; missing Y,
discordance and noncomparability; three selection purposes; and three alternatives
for representing requirements, checks and compliance evidence. Recommended their
linked semantic separation, still pending, without classes or a constraint engine.

Qualified equilibrium-affinity comparison using IUPAC terminology, checked
Boltz-2's documented output/domain limits at the existing audit pin and used NIST's
measurement distinction only as a general conceptual anchor. No new engine was
selected, installed or executed; no peptide sequence, target structure or experiment
was produced. Updated related current-status documents. No scientific code or issues.

## X/Y semantic approval and multiobjective discussion — 2026-10-26

Recorded the investigators' explicit approval of X/Y alternative 2 and all seven
qualifications as D29. Requirements, operational checks and evidence links have
distinct meanings; no classes, universal status scheme, thresholds, rejection
rule or constraint engine follows. Earlier dated pending recommendations remain
history. P04 stays open for optimization and selection.

Added [multiobjective_optimization.md](multiobjective_optimization.md) for the
X-recognition/Y-avoidance/CPP/hemolysis case: weighted utilities, Pareto archives,
hierarchical and constrained policies, uncertainty without compulsory calibrated
probabilities, diversity and cost. Invented candidates expose different choices,
missing/noncomparable results and a chemical-check violation. Verified their
arithmetic separately; these are not scientific data or executed model outputs.
Distinguished search, evaluation acquisition, survival and final action selection;
proposed fixed-evidence and end-to-end comparisons without choosing a policy.

Consulted primary NSGA-II, MOEA/D, scalarization and Bayesian multiobjective papers;
their generic algorithms do not establish peptide-domain effectiveness. Reused
the pinned ecosystem and engine audits without changing their source snapshots.
Updated navigation and current-status documents consistently. No scientific
software, model execution, benchmark reproduction, experiment or development issue.
All new optimization recommendations remain pending investigator discussion.

## Search/results/selection approval and operational case — 2026-10-26

Recorded explicit conceptual approval as D30: preserve original objectives and
evaluations while permitting different exploration/optimization and purpose-specific
selection policies on one scientific problem. Included the investigators' limits:
no universal fitness/algorithm, no compulsory Pareto archive or absolute candidate
Pareto status, and no invented missing scores. P04 remains open for restriction
handling during exploration, uncertainty, diversity and policies under budget.

Extended [multiobjective_optimization.md](multiobjective_optimization.md) with
scope-dependent search invariants, final-solution requirements, temporarily relaxed
operational criteria and scientifically unresolved requirements. These are roles
for a particular use, not a universal restriction taxonomy. An uncheckable strict
requirement cannot silently become satisfied, violated or deleted; a plan cannot
promise verified enforcement without the needed means.

Reused invented A/F/H and added invented I with aligned but opposing CPP
assessments. Compared continued generation, additional computational evaluation
and synthesis/experimental selection under explicit alternative purposes. Kept
the prior incompatible-Y case G distinct. Illustrated how expanding a comparable
pool changes nondominance without rewriting old evidence. Added pending scientific
obligations for future components and investigator versus implementation choices,
without signatures, storage or classes. Prioritized uncertainty, then diversity,
as subsequent discussions; neither is resolved by this update.

Reused the existing literature and pinned ecosystem/engine evidence; no new model
support, installation, runtime behavior, biological result or benchmark is claimed.
Updated related navigation/status documents and checked documentation consistency
and invented dominance arithmetic. No scientific implementation or issues.

## Scoped-restriction approval and bounded P04 closure proposal — 2026-10-26

Recorded explicit approval as D31 with all seven qualifications, including honest
internal-versus-final guarantee scope and valid empty/failed/unresolved execution
outcomes. Kept earlier pending analyses as dated history; no universal restriction
policy or complete contract table is inferred from this approval.

Added [uncertainty_diversity_budget.md](uncertainty_diversity_budget.md): seven
sources/limits of uncertainty, nonprobabilistic versus probabilistic techniques,
F/I counterexamples, shared bias/reward exploitation, seven diversity meanings
across four uses, decision-relevant acquisition and resource/reuse/observability
accounting. Allocation numbers are invented, not benchmark costs. Consulted
primary Ovadia, COMs, CbAS and PESMO papers; no general algorithm is selected or
peptide integration/runtime qualification claimed.

The document synthesizes D27–D31, recommends five explicitly pending principles
(C1–C5), separates later capability contracts from algorithm alternatives and
checks the current cases for conceptual contradictions. It formally proposes
P04 closure without recording it as approved. P04 remains open awaiting investigator
approval; V0.1 capability selection/contracts/cases/acceptance are the next proposed
milestone, not an implemented or frozen scope. No future-horizon expansion.

Updated current statuses and navigation consistently, retaining pinned ecosystem
audits and the investigators' horizon inventory. No scientific implementation,
model execution, benchmark reproduction, experimental protocol or development issue.

## P04 conceptual closure and PeptideMT V0.1 alternatives — 2026-10-26

Recorded explicit adoption of C1–C5 and conceptual P04 closure as D32. Removed P04
from pending conceptual proposals and updated current dispositions, retaining
earlier pending records as dated history. Concrete contracts/interfaces remain
capability-specific, not grounds for another broad conceptual round. No universal
algorithm, probabilistic model, uncertainty policy or diversity metric follows.

Added [v0_1_alternatives.md](v0_1_alternatives.md): A external-proposal assessment,
B real sequence generation/redesign plus functional knowledge, and C structural
generation; scientific/resource/terms comparisons, minimum contracts, meaningful
acceptance cases and the V0.1 portions of P02/P03/P05/P06. Recommended A as an
internal slice of B, not the whole useful generative product, with a bounded
feedback extension distinguished from postselection. No alternative, mandatory
model, chemistry envelope or first demonstrator is selected. P10 stays deferred.

Reused the pinned structural/ecosystem audits. Targeted source refresh confirmed
PepMLM/HydrAMP/PrMFTP snapshots unchanged; inspected Macrel at 8c1f7321 and the
official HydrAMP starter kit at 7804df86. Recorded native filtering/precision,
sequence versus recognition meaning, code/checkpoint/data terms and legacy
environment limits. Official PepMLM model-card metadata and additional conditions
remain unresolved for adoption; no access terms accepted or weights downloaded.

A read-only local interpreter/dependency/driver inspection establishes only the
reported shell state, not CPU/GPU model qualification or absence of other machines.
No scientific model was installed or run, no benchmark reproduced, no scientific
code implemented and no issue created. Documentation checks do not establish
runtime or biological validation. General conceptual design moves to bounded
V0.1 capability selection and specifications under D14.

## V0.1 B approval and bounded implementation proposal — 2026-10-26

Recorded the investigators' approval as D33, including A as increment 1, real
generation/redesign plus functional assessment as the minimum useful increment 2,
and genuine feedback as a priority conditional increment 3. C is deferred; joint
target/family design remains central with an explicit target-directed milestone
after the first functional core. No engine, chemistry, API or implementation is
adopted. Preserved the earlier alternatives/recommendation as dated reasoning.

Added [v0_1_scope.md](v0_1_scope.md): bounded candidate feasibility, proposed AMP/
hemolysis coverage, increment contracts, failure/acceptance behavior, controls,
shared-data/bias limitations, owner boundaries and the remaining approval sequence.
Macrel and a bounded HydrAMP route are candidates to qualify, not selected models.
Rechecked the existing source pins and official PepMLM model-card conditions;
inspected HydrAMP's native/starter quota loops and finite-batch alternative,
starter training provenance, and Macrel's training/export source. Exact cross-model
training overlap is unknown, not inferred from Macrel's internal overlap comment.
No new field-wide survey or laboratory hardware audit was undertaken.

Updated navigation, current statuses, roadmap and open questions. This is source/
metadata/documentation work only: no provider installation/execution, checkpoint
download, access agreement, scientific implementation, issue or runtime qualification.
The proposed acceptance tests are future work; documentation checks cannot pass them.

## AMP/hemolysis coverage and increment-1 specification — 2026-10-27

Recorded explicit investigator approval of the bounded scientific coverage and
Macrel-then-HydrAMP qualification order as D34. The HydrAMP de novo configuration
is the initial qualification candidate, not a selected checkpoint or runtime.
Added [v0_1_increment_1.md](v0_1_increment_1.md): input/view/chemistry/length
obligations; all native outputs, precision, negatives and per-occurrence mapping;
two exact proposed selectors; M1–M8 acceptance cases; H0–H4 bounded HydrAMP gates;
resource adoption/reconsideration criteria; controls and owner/extension boundaries.
These contracts and test budgets remain proposed, not approved implementation.

Rechecked unchanged source pins, normalization, feature/prediction calls, native
tests and dataset preparation. Newly documented native removal of initial M and
terminal stop, header truncation, the <100 stated scope versus >=110 warning,
unestablished empirical lower-length bound, and token/string attribution limits
in HydrAMP. Recommended sequence-preserving admission to the first Macrel route;
alternatives for leading-M inputs require a scientific choice. Read the primary
HemoPI paper and distinguished Swiss-Prot-sampled negatives from experimentally
demonstrated absence of hemolysis. Cross-resource training overlap remains unknown.

Aligned current coverage/status/navigation without rewriting older dated approvals.
Read central suite/optional-engine guidance; formal admission and route qualification
remain future work. No model was installed/run, no weights downloaded, no issue or
scientific implementation created. Documentation checks do not execute M/H gates.

## Increment-1 scientific closure and commissioning preparation — 2026-10-27

Recorded D35: explicit acceptance of the conservative preprocessing policy,
Macrel scientific contract, both reference selectors and M1–M8, with provisional
single-peptide canonical-symbol/<100 scope and no fabricated chemistry or empirical
length guarantee. Deferred clipped-derivative and unchanged-feature alternatives;
retained H0–H4 as an appropriate proposal without execution permission. Approved
science does not establish installed execution, rights, admission or implementation.

Added [increment_1_work_order.md](increment_1_work_order.md): fixed scope, operational
prerequisites, a draft central classification/admission route, non-destructive
starter integration, W0–W4 deliverables, engine-free versus real-provider tests,
Codex discretion/review boundaries and the evidence required for acceptance.
The work order is ready for explicit authorization, not an executed assignment.

The bounded final review confirmed PeptideMT absent from central suite.toml at
14b2e74c; checked official starter/refusal of nonempty destinations and separate
immutable policy/admission route. Published policy-v1.5.10 resolves to 1c38d503.
Confirmed official Macrel v1.6.1 release/tag (19046260); three key source blobs match
the prior audit, without claiming installer/asset equality or installed execution.
No model survey, central registry edit, issue, package bootstrap, installation or
scientific implementation was performed. Updated current statuses without rewriting
older dated decisions; documentary checks do not execute M/H acceptance gates.

## W0–W4 authorization and formal admission initiated — 2026-10-27

Recorded D36: the investigators authorize W0–W4 within D35/M1–M8, starting W0
and gating W1 on actual completed admission/bootstrap. The permitted issue
exception is limited to necessary central admission, not general development
reporting. Scientific scope changes, other models, HydrAMP/increments 2–3/target
generation, package publication and new architecture remain excluded.

No existing appropriate admission issue was found; opened
[uibcdf/molsyssuite#146](https://github.com/uibcdf/molsyssuite/issues/146), identifying
Diego Prada-Gracia (UIBCDF) as accountable owner and preserving ecosystem boundaries.
Submitted registration and truthful pending review/inventory records in
[PR #147](https://github.com/uibcdf/molsyssuite/pull/147), candidate commit
`b652fc9a24158f0ae46c66e70a9b698ca0c2546e`. Central acceptance and publication
remain pending; this candidate is not an admission SHA and has not been used
to generate a PeptideMT starter.

Central offline governance and administrative publication controls pass; full
governance tests passed (544 tests, one documented opt-in Mamba skip) in isolated
Python 3.14.4. The focused 161-test Conda Python 3.14.7 run passed; a full shared-
environment run exposed unrelated dependency conflicts, preserved rather than
silently repaired. No scientific provider/model was installed or executed, no
M1–M8 qualification is claimed and W1 has not started. Hosted PR evidence is
separate. Updated working instructions and current handoff status for D36.

## Change protocol

### Historical real-score work order prepared, not approved — 2026-11-05

Following D47 delivery, the investigator continuation commissions preparation
of the [real-score receiving and execution contract](hydramp_historical_real_work_order.md).
It preserves D47's finite endpoint and proposes source-bound native receiving,
primary/repeat 39-row batches and fixed 20+19 context diagnostics. Static source,
opaque-asset and metadata checks identify the exact installed routes; no model
or codec is imported/called and no native input is prepared. The modern public
API computes both heads, so the proposed budget includes four auxiliary AMP
forwards: twelve neural evaluations total, not eight. This is not a new accepted
decision, receiving implementation or model allowance. Implementation and later
exact executed-artifact/host/call approval remain distinct; all prior allowances
stay exhausted. The [receipt](evidence/hydramp_historical_real_preparation.json)
preserves the proposal and static evidence. Reuse #3/#32 and route the reusable
single-head scoring improvement to our HydrAMP #4, without third-party contact.

### W1 implementation under the existing work order — 2026-10-27

After completed central W0 receiving, the investigators commissioned W1 under
the existing D35/D36 contract. [PeptideMT #4](https://github.com/uibcdf/peptidemt/issues/4)
tracks ordered sequence/FASTA proposal ingestion, attributed saved provider rows,
operation-specific validation and both exact replayable selectors. The
[implementation guide](w1_core.md) documents the small provisional public boundary.
Controlled engine-free tests exercise parts of M3–M8; no native Macrel execution,
M1/M2 qualification, HydrAMP or package publication follows. This is implementation
within the existing decisions, not a new architecture or scientific approval.


For each consequential discussion update, record date, approval or proposal
status, rationale, affected documents and evidence. Preserve superseded reasoning.
Do not manufacture meeting approvals, experiments, issue numbers or consensus.
Git history provides the document revision record; a more elaborate ADR system
is unnecessary at this stage.

## Accepted central registration and component W0 receiving — 2026-10-27

Central maintainers accepted and published registration through PR #147 at
`8a94e16f1ba26122304df264e89c4eca15afaf5a`; checkpoint `784d7cb7` records
partial W0, not scientific implementation. The official starter was generated in
an empty temporary destination from that central checkpoint using immutable
`policy-v1.5.10` (`1c38d50337ffd67e20eb02f5e02b24152073b3b4`) and the real
`--admission-sha`. Its baseline is integrated without replacing scientific history.

The investigators expressly authorized one additional local issue,
[uibcdf/peptidemt#1](https://github.com/uibcdf/peptidemt/issues/1), for W0 evidence
and receiving because the applicable member reviews require member-owned issues.
This is an operational extension of D36's reporting authority, not a new scientific
or architectural decision or authority for other issues. W1 remains gated on W0
receiving. See the [receiving record](archive/complete_w0.md).

## Strategic trajectory and experimental-reference case — 2026-10-27

At the investigators' request, added
[scientific_trajectory.md](scientific_trajectory.md) to preserve the original
**target-directed plus functional-family-guided peptide design** goal, the
distinction between scientific architecture and executable usefulness, the
principal overengineering/reward-model risks, and a proposed four-milestone
progression: faithful real evaluation, real learned generation, functional
feedback affecting later proposals, and joint target/function design.

Expanded [design_examples.md](design_examples.md) with a fifth, published-
evidence-anchored **case E** and added its detailed
[MDM2/MDMX cell-permeating anticancer peptide study](case_study_cpp_anticancer_mdm2_mdmx.md).
ATSP-7041 and PDB 4N5T provide experimental and chemical reference evidence;
the PDB receptor construct is not assumed to be unmodified human MDMX. The
existing case C remains an independent *conceptual* CPP+ACP problem.
The experimental results belong to the cited sources and have **not** been
reproduced in PeptideMT.

**Disposition:** scientific trajectory and future case are contextual
research/design documentation, not new D decisions, accepted model/target
selection, live scientific evidence or expanded W0–W4/M1–M8 contracts.
D33–D36, the W0 engineering/receiving rules and no-new-issues boundaries
are unchanged; the historical W0 pause has since been resolved. The next authorized work remains finishing W0 before W1.

## CPP guided-case coverage expansion — 2026-10-27

At the investigators' request, added [cpp_guided_projects.md](cpp_guided_projects.md)
to build a representative **CPP-specific** case-guided research pool. Twelve
literature-grounded guides span linear arginine-rich/penetratin peptides,
CPP/cargo, endosomal escape, **azurin-derived p28 with direct p53 interaction
and anticancer context**, iRGD-mediated tumor/tissue penetration, pHLIP pH-driven
membrane insertion, cyclic CPP cytosolic delivery, stapled ATSP-7041 directed
to **MDM2/MDMX**, a multifunctional CPP+AMP search hypothesis, **PepFect14
oligonucleotide nanocomplex cargo delivery**, and **protease-activatable
polyanion-masked CPPs (ACPPs)**. The case
pool explicitly distinguishes cell uptake, endosomal escape, cytosolic access,
cargo/tissue delivery, intracellular molecular recognition and anticancer
phenotype, with different chemical species and biological contexts.

Updated [worked cases](design_examples.md), [vision](vision_scope.md),
[scientific trajectory](scientific_trajectory.md), [roadmap](roadmap.md) and
[future horizons](future_horizons.md) as cross-references. The new cases
are literature-anchored future research/project references, **not** newly
approved scientific capabilities, experimental results, automatic benchmark
fixtures or new release obligations. The current V0.1 AMP/Macrel/HydrAMP
direction, D33–D36, M1–M8, W0 central receiving gate and issue authority
remain unchanged. No model installation, new scientific run or code/issue
was authorized by this documentation addition.

## Supplemental CPP project cases — 2026-10-27

The investigator requested a representative case-guided pool beyond the
advanced stapled peptide. The simultaneously published
[canonical twelve-case CPP progression](cpp_guided_projects.md) is retained
as owner of **CPP-01–CPP-12**. A separate
[four-case complementary extension](cpp_case_portfolio.md), with unique
**CPP-S1–CPP-S4** identifiers, covers Pep-1 noncovalent protein delivery,
GALA membrane fusion as an endosomal-escape *helper*,
mitochondria-specific penetrating peptides, and buforin II's
bacterial intracellular antimicrobial mechanism. The existing abstract
CPP+ACP target case and ATSP-7041 detailed case remain linked rather
than duplicated as distinct implementations.

These are scientific development guides using primary published evidence,
not approved model packages, experimental replications, execution,
additional scientific requirements or D decisions. D33–D36, the already completed W0 engineering receiving,
Macrel M1–M8 and the existing issue boundaries are unchanged.

## Investigator governance clarification — 2026-10-27

After W0 engineering receiving, the investigator explicitly requires PeptideMT
to follow the existing suite contributor rules: both receptors, canonical
release/tag identities, the authorized principal-maintainer direct-push route
versus external full-suite PRs, owning-issue feedback and reuse of domain owners.
This clarifies operational governance; it creates no scientific decision number
or additional scientific implementation/publication authority.

The earlier D36/W0-only issue restriction and its dated extensions describe the
bootstrap authorization then in force. They are superseded **for reporting**:
actionable bugs, limitations and improvements in any component must reach its
owning issue with consumer evidence. PeptideMT owns peptide-specific design,
selection and interpretation; MolSysMT owns general molecular-system operations,
MolSysViewer visualization and TopoMT cavities/topography. Existing APIs are
reviewed before adding functionality; missing general capabilities are proposed
to their owners. The [governance map](governance.md) routes the full applicable
policy set. D35/D36's scientific meaning and M1–M8 remain unchanged.


## Macrel resource acceptance and documentation — 2026-10-29

The investigator accepted Macrel after reviewing the exact bundle, actual outputs,
M1–M8 evidence, selector consequences and stated limitations. D37 records this
disposition; [the acceptance record](increment_1_review.md) names the bundle.
Macrel is one optional evaluator for native AMP and hemolysis evidence. Future
resources keep their own scientific roles and qualification; no universal
probability scale or generic plugin architecture is approved by this acceptance.

The investigator requests documented use, limitations and confidence evidence,
and an initial provisional user-documentation structure informed by MolSysMT and
MolSysViewer. The [documentation build guide](../docs/README.md) records those
source references and the Sphinx/MyST/PyData layout. No scientific model runs
or public deployment accompany this documentation work.


## Nonexclusive generator inventory and renewal research — 2026-10-29

D38 commissions bounded native HydrAMP preparation and qualification after the
investigator-approved explanation. Exact bundle/use conditions and a fresh host
envelope still precede model loading/inference. The
[preparation receipt](evidence/hydramp_preparation.json) records verified source/
asset identities, an isolated bootstrap and the unresolved original dependency
closure; no model was loaded or executed.

The investigator subsequently reiterates that HydrAMP, a possible modern
derivative, PLUM and other resources can coexist. This clarifies implementation
priorities within D17–D26 rather than selecting one exclusive architecture.
The [expanded resource survey](generative_resource_survey.md) records source
observations and complementary capabilities; listed integrations remain proposed.
A modern inference fork and a new multi-family trained model are distinct research
directions. Neither has been created, trained, commissioned or accepted through
this discussion. Preserve the approved Macrel and molecular/selection contracts.

## Preserve justified modern results; complete functional receiving — 2026-11-03

The investigator clarifies the current objective: preserve modern numerical
improvements when independently justified, explain nonidentical results and why
they are sound, and avoid degrading the implementation to imitate legacy
approximations. This is a working direction within D38/D39, not a new scientific
acceptance decision, unconditional superiority claim or extension of D40.

The [finite activation attribution](hydramp_amp_activation_attribution.md)
separates upstream and activation errors and compensation; it records benefits
and limits of the unchanged dev3 candidate. A hypothetical precision change is
unimplemented and unaccepted. The [private receiving bridge](hydramp_receiving_preparation.md)
passes saved-data replay. The [exact functional plan](hydramp_h4_qualification.md)
prepares two generated pools, qualified Macrel and both unchanged selectors.
Fresh host/call approval remains necessary before either live stage. No new
model/descriptor/Macrel call, release, commit or push occurred in preparation.

## Authorized private HydrAMP receiving experiment completed — 2026-11-03

The investigator approves the exact H3/H4 plan
`f9b8040897079401d75c6ad3afd3b0cfc499350abfc2943a268b37646ba82c2a`
after its full resource/call request. This grants that finite execution, not
scientific adoption. The [result](hydramp_h4_qualification.md#approved-execution-and-independent-review--2026-11-03)
passes same-operation receipt of 32 proposals, two exact cached dev3 returns,
30 generated Macrel assessments plus four exact W3 controls, and both unchanged
selectors with exact saved replay. Two leading-M incompatibilities remain visible.
Six neural forwards/two descriptor bundles and three Macrel calls are consumed;
no retry or new implementation candidate follows.

All nine generated Macrel AMP-positive rows are Hemo-positive in this fixture.
Functional composition therefore passes while joint AMP/hemolysis utility and
biological superiority remain unestablished. Preserve that outcome and the
original numerical FAIL diagnostics. D35/M1–M8, D40, scientific-disposition
responsibilities and the future public API boundary remain unchanged; no new
accepted scientific decision number is inferred.

## Public HydrAMP data receiving continuation — 2026-11-03

After the bounded private result, the investigator requests continuing. The
[public data-receiving milestone](hydramp_public_receiving.md) implements the
provisional `HydrAMPReceipt` export, shared strict JSON reading, installed local
wheel checks and user documentation. This is engineering within the existing
receiving responsibilities, not a new scientific decision or broad dev3 adoption.
A public generation execution adapter and final scientific disposition remain
pending. No model/PCA/descriptor/Macrel call or publication is authorized or
performed by this data-only continuation.

## Isolated HydrAMP execution engineering continuation — 2026-11-03

The investigator instructs implementing the isolated public execution step after
installed data receiving. The [adapter record](hydramp_execution_adapter.md)
retains the exact local consumer artifact, controlled/installed transport and
parent-session attribution evidence. One real 16-proposal case is prepared with
three neural forwards and its own exact host/call plan; approval is pending.
This grants implementation and controlled verification, not a new scientific
acceptance decision or model allowance. Existing scientific limits and budgets
remain unchanged.

The investigator also reiterates the existing owning-component issue commitment
for sibling bugs/improvements. The actual descriptive-profile need is reported
in [our HydrAMP #2](https://github.com/uibcdf/hydramp/issues/2), cross-linked to #8.
Expected Ackredit deduplication and a test's wrong DepDigest internal reference
do not establish provider bugs. The initial inherited-environment audit failure
was diagnosed and corrected in the new fixture, without altering other components.
No standing rule is duplicated: root AGENTS.md already carries the common reporting
and external-publication boundaries.

## Approved installed-adapter attempt stopped in qualification preflight — 2026-11-03

The investigator approves the exact single-call plan. Its actual invocation
returns an incomplete receipt before provider/model/PCA loading: the qualifier
lowered the parent's hard virtual-address ceiling to 1 GiB, preventing its child
from setting the already requested 8 GiB. The [failure and correction](hydramp_execution_adapter.md#first-approved-attempt-and-parent-limit-correction--2026-11-03)
retain all original evidence. One API attempt was made; every learned/PCA/
descriptor/Macrel count is zero. There is no scientific numerical outcome.

The qualifier is corrected to parent soft 1 GiB/hard 8 GiB and has a real model-free
inheritance regression, plus nonzero status on incomplete case. The underlying
consumer/provider wheels and scientific source remain unchanged. The original
no-retry attempt is not repeated; a new exact single-attempt proposal awaits
fresh approval. This is routine engineering correction, not a new accepted
scientific decision or wider model/call authority.

## Corrected installed-adapter execution completed — 2026-11-03

The investigator then approved the corrected single installed-adapter case.
It completed with **16 proposals**, exact retained native results/order/indices/
trace, exact saved replay and captured parent attribution (seven records).
The [execution record](hydramp_execution_adapter.md#corrected-installed-public-case-completed--2026-11-03)
reports 8.358 s / 432.2 MiB sampled aggregate RSS and the consumed three-forward
budget. No Macrel, legacy or retry was run; broader scientific disposition is
still pending. The earlier failed startup remains preserved.

This is a separately authorized bounded engineering/scientific execution record,
not a new accepted scientific design decision or broad adoption.

## Consolidated dev3 disposition proposed for review — 2026-11-03

The investigator directs preparation of the [bounded-acceptance report](hydramp_dev3_acceptance_review.md)
after the public adapter case completes. The report recommends exact-bundle
experimental AMP use while preserving probability/global-rank FAILs, numerical
limitations, original use conditions and the lack of a joint Macrel hit in the
small H4 pool. It distinguishes private composition from the separately executed
public adapter. No new scientific evaluation occurs. This is a recommendation,
not acceptance or a D40 extension; #8 remains open for investigator disposition.


## Encoder E2 prepared; approval pending — 2026-11-04

Following completed D42/E1, the investigator directs preparing the next
comparison. The [prospective encoder plan](hydramp_encoder_E2.md) freezes the
same dev4 candidate, selected original23-file encoder,32 distinct token rows
and ten evaluations. Its model-free controls and artificial dual-worker case
pass; real parameter bytes are rehashed only. No new D-number, scientific
acceptance or real execution permission is recorded.

The native reference performs one unused eager64 noise draw during model
construction, in addition to initializer RNG/SVD. This is explicitly counted;
the selected executable excludes random operations. Prospective endpoint bands,
exact bundle/use and finite shared-host limits still need investigator approval.
D41/dev3, D42's artificial-only boundary, D35/M1–M8 and selectors remain unchanged.


## Encoder E2 separately approved and executed — 2026-11-04

The investigator explicitly instructs continuing in response to the exact
execution approval question. The [authorization](evidence/hydramp_encoder_E2_authorization.json)
records plan SHA-256 eb6d30fc31217dee57c9200fcfcff982ebbee0facb12fdeff3b6f9da3b92692b,
prospective criteria, ten evaluations, one unused legacy 64-value construction epsilon
vector/native initializer work and the finite CPU/shared-host envelope.

The [executed outcome](hydramp_encoder_E2.md) passes all original/modern raw
posterior and intermediate comparisons, exact retained repeats and layout/
duplicate controls. Both workers complete once, total 8.127 seconds and peak
sampled process-tree RSS 367.45 MiB. The allowance is exhausted. No new scientific
acceptance/D-number, dev4 adoption, later module or model call is inferred.
D41/dev3, D35/M1–M8/selectors, exact source/artifacts and prior FAILs remain.


## Analogue contract prepared for review — 2026-11-04

After the finite E2 encoder outcome, the investigator directs preparing the next
module. The [analogue work order](hydramp_analogue_work_order.md) recommends a
first native-score-improvement route: explicit local seeded latent noise,
original softmax/conditions, both strict native-score comparisons, occurrence-
preserving results and no optional filters/descriptors. The original sequence-
keyed output loses repeated prototypes; optional filters and source documentation
have separate inconsistencies retained under HydrAMP #4/#7.

This is source review and a proposed contract, not scientific acceptance or A1
implementation approval. No new D-number, array/model load, mathematical test
or call allowance is recorded. Before implementation, the investigators review
input/output meanings, seeded sampling, strict decisions, deliberate occurrence-
interface difference, failure behavior and artificial acceptance criteria.
Discovery/descriptors/filters/transport and any trained comparison stay separate.
D41/dev3, dev4/E2 evidence, D35/M1–M8 and both selectors remain unchanged.


## Post-audit first cycle resumed — 2026-11-04

The investigator directs implementing the reviewed continuation plan. This lifts
the audit implementation pause and resumes existing D43/A1 artificial work.
The original draft hashes and the untested pause state were verified before
editing. The first cycle also includes the receipt diagnostic fix under #34,
a worked AMP evidence report/comparison brief under #33, and preparation of
analogue consumer receiving expectations under #32. Actual later scientific
execution remains governed by its concrete bundle/criteria/host-call review.
This records operational commissioning; it is not a new architecture decision,
a repeat of encoder qualification or a broader biological acceptance.


## Analogue A2 separately approved and executed — 2026-11-04

The investigator explicitly directs continuing in response to the exact A2
approval question. The [authorization](evidence/hydramp_analogue_A2_authorization.json)
binds unchanged plan SHA-256
556c917c1937a564ae047d6b30f3cb91311f50c22d55633eed27be1b808c35d4,
prospective criteria, 42 neural evaluations, the pinned native PCA/constructor
noise and descriptor work, and the finite sequential CPU/shared-host envelope.

The [executed outcome](hydramp_analogue_A2.md) records exact tokens, sequences,
joint strict-score decisions, occurrence buckets/mappings and repeats. The
unchanged probability diagnostic fails, and saved-only analysis exposes separate
AMP near-tie batch sensitivity without a joint/returned-result difference.
Both workers complete once in 25.42 seconds total, peak sampled tree RSS
552.13 MiB. Actual original descriptor bundles are six of the maximum 27.

The allowance is exhausted. No new scientific acceptance/D-number, general
equivalence, consumer redesign API, retry or further model/diagnostic allowance
is inferred. Original/reference/source/wheel identities, D41/dev3, dev4/E2,
D35/M1–M8 and both selectors remain unchanged. Narrow experimental disposition
is recommended for investigator review, preserving the sparse structural
coverage and all numerical failures.


## Analogue consumer R1/R2 delivered under D45 — 2026-11-04

The investigator approves the exact R1/R2 contract in response to its concrete
question. The authorization pins original contract 876ef80c…fd71. The
[implementation record](hydramp_redesign_implementation.md) reports 259 source
tests,101 installed cases and21 artificial network evaluations with exact
direct/adapter/repeat traces and parent/attempt mapping. The missing native
codec is implemented in a separate HydrAMP dev6 candidate; accepted dev5 and
seven numerical/runtime modules remain unchanged. The isolated profile has
clean21-package closure; the shared profile retains its seven known AmberTools
findings under central #82. Initial failed checks and their causes are retained.

R1/R2 are implemented, not a real pretrained consumer qualification. R3 and
Macrel use need their own exact plan/use/criteria/shared-host-call review. D44,
D41, D35/M1–M8, existing selectors, old numerical FAILs and source history remain.
No scientific utility/biological claim, new real allowance, GPU, training,
feedback, other family/target, release, commit/push or external contact follows.

## Separately authorized R3 technical receiving — 2026-11-04

After the exact R3 approval question the investigator authorizes executing plan
7a55b24e8c5d2cc105274e54dec83cf442f80b28211d0f297f55d6c2b1216974.
The [authorization](evidence/hydramp_redesign_R3_authorization.json) records its
unchanged case, bundles/use, criteria and finite shared-host/call limits. The
[R3 outcome](hydramp_redesign_R3_qualification.md) passes direct/adapter/repeat
receiving, Macrel controls and separate parent/child assessment, with actual
Ackredit capture and fresh engine-free replay. All 21 HydrAMP and six ONNX
evaluations complete once; the allowance is exhausted.

The sole returned child improves native AMP/low-MIC-class scores but receives
lower Macrel AMP and higher hemolysis probabilities than its parent. Both
selectors return it under the existing ranking-only policies. Saved A2 outputs
contain the same candidate from original HydrAMP; this is not a newly established
modern-port sequence regression or a biological verdict. Technical workflow
delivery does not establish useful optimization, change D44/D45 scientific
acceptance or authorize another run, feedback, training or publication.
