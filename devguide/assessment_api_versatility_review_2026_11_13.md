# Assessment API: versatility review beyond AMP and CPP

Status: **revised direction accepted and initial source implementation delivered
under D61**, updated 2026-11-14 local date.
Owner: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[Source/review record](evidence/assessment_api_versatility_review_2026_11_13.json) ·
[earlier API proposal](lightcpp_admission_api_proposal_2026_11_13.md#public-api-alternatives) ·
[D60 resource acceptance](lightcpp_experimental_acceptance_2026_11_13.md) ·
[accepted family concepts](functional_families.md) ·
[D54 receiving implementation](common_assessment_receiving_implementation_2026_11_12.md).

## Later D61 disposition — 2026-11-14

D61 accepts and implements the [configured functional-assessment API](assessment_execution_implementation_2026_11_14.md): inspectable method configuration separate from execution, explicit user adapters, complete occurrence/partial-output receiving and a source LightCPPgen installed-worker adapter. Profile version 1 and legacy AMP APIs remain compatible; opt-in version 2 adds native comparison operators and conditional output reasons. The final selected model-free suite passes 166 controls, including provider-free replay and artificial installed-worker preflight. No real model is loaded or scored; live installed-adapter qualification, typed quantities/residue outputs and other scientific providers remain separate. D60 and exhausted D59 calls are preserved. The original review below retains its proposal-phase wording. D61 implements its bounded initial contract, not every future quantity/tensor/provider.

## Original assessment and recommendation

Keep the common functional-assessment entry and thin optional provider adapters.
The earlier flat signature is a useful first LightCPPgen sketch, but should not
be frozen as the general public contract. Its model bundle and Python worker
arguments overrepresent one execution route; a shared function name alone does
not establish scientific interchangeability or long-term extensibility.

Recommend an inspectable configured method, separated from execution settings,
with explicit typed output definitions and native-to-function associations.
The user should be able to ask what a method evaluates and requires before
loading its engine. Keep ordinary sequence use small; support expert controls
without requiring every call to supply paths, manual view maps and bookkeeping.
Exact constructors, classes, signatures and registry mechanisms remain open.

Power should come from composable, inspectable scientific contracts: one peptide
can have many functions, one predictor many outputs, and one function several
providers. Adding an ordinary scalar/categorical profile should not require
rewriting the core. A new kind of scientific output may require a reviewed
extension; no present schema can honestly promise to interpret every future model.

The investigator requests this deeper review before deciding the API. D60 accepts
only the exact experimental LightCPPgen resource. No D61, public API acceptance,
code change, new model admission, inference, GPU, installation, training,
optimization, publication or third-party contact follows from this review.

## Existing conceptual decisions already supply the foundation

D09 separates scientific problem, computational plan and actual execution.
D10-D13 and D17-D20 keep function concepts independent of model names, permit
multifunctional peptides and retain qualified source-to-concept associations.
D27-D32 separate evaluation, feasibility, selection and claims. D54 implements a
bounded shared receiving representation. Preserve these decisions; the issue is
how to expose and extend their actual contracts, not whether to reopen them.

The [current MolI #84](https://github.com/uibcdf/moli/issues/84) and
[Praxis #18](https://github.com/uibcdf/praxis/issues/18) retain distributed ownership:
Praxis owns methodology/capability/protocol bindings; scientific members expose
their operations; adapters isolate optional runtimes; existing record/attribution
owners remain authoritative. No universal AI framework is commissioned. This
functional-assessment result does not replace molecular structures, complexes,
generated candidates or equilibrium ensembles with one universal result class.

## Concrete evidence beyond the first two families

[MultiPep](https://doi.org/10.1093/biomethods/bpab021) describes hierarchical
multi-label classification into twenty bioactivity classes. Its pinned
[native README](https://github.com/scheelelab/MultiPep/blob/57bf69e4f5ec4d72a4fd8f94e791ba07452a326d/README.md)
documents different mean/max aggregation choices, with a separate voting route;
the inspected prediction script implements mean/max. Thus output aggregation is
part of the scientific method configuration, not merely execution scheduling.
[PrMFTP](https://doi.org/10.1371/journal.pcbi.1010511) and its pinned
[README](https://github.com/xialab-ahu/PrMFTP/blob/42488d2e1a2cc2855375717fa926d21c8887783e/README.md)
describe simultaneous prediction across twenty-one functions, including several
outside AMP/CPP. These are documentary contract examples, not adopted providers,
verified artifact distributions or locally qualified predictions.

The [official scikit-learn task guide](https://scikit-learn.org/stable/modules/multiclass.html)
distinguishes mutually exclusive multiclass prediction, multilabel prediction
and multioutput regression. Its [predictor API guidance](https://scikit-learn.org/stable/developers/develop.html)
also distinguishes class labels, decision values and probability outputs, with
explicit class ordering. These are useful interface precedents, not a reason
to require every provider to inherit scikit-learn objects or support fitting.

## Six contract improvements

### 1. Keep the scientific request distinct from the selected method

An antihypertensive-function label, ACE-inhibition classification and a predicted
ACE IC50 are different outputs. A requested cell line or pH must not silently
become a condition used by a sequence-only model. Distinguish intended context,
actual model inputs/conditions, fixed training-domain context and unsupported or
unknown context. A proxy can remain useful without claiming to answer the entire
request. No complete ontology or mandatory protein target is needed.

Names must be qualified by their source/definition. For example, native Macrel
`ADP` is not automatically the PrMFTP antidiabetic label. Broad/narrow/proxy or
unresolved associations retain provenance and their direction. Function names
remain open concepts; neither AMP/CPP nor a published twenty-one-label taxonomy
becomes a closed enum. A requested function can remain unassessed.

### 2. Configure methods separately from execution

The configured method should identify its operation, source/artifacts, trained
preprocessing, output definitions, supported scientific options and applicability
limits. Keep fitted scalers, embeddings, feature order and native ensemble policy
with that method. Changing mean to max, a threshold, output head, preprocessing
or a checkpoint can change scientific identity. Do not hide these choices inside
a generic unvalidated options dictionary or a runtime setting.

Execution specifies the actual supported access route, environment, device,
resources, seed handling where relevant and supervision. An in-process library,
CLI and service need different settings. A universal `worker_python` or weights
argument is not appropriate for every method. Do not require a new scheduler or
central environment manager. Keep direct researcher use independent of an agent
or project system, while permitting references to owner methodological records.

### 3. Make output semantics richer than a generic score

Describe each output's endpoint, value kind, scale/transform, class vocabulary
and order when relevant, native label/threshold relationship, context and actual
evaluated view. Preserve raw values and their original source alongside interpreted
values. A signed decision margin, logit, native probability and calibrated
probability are different objects. No universal zero-to-one restriction applies.

Multiclass and multilabel outputs must not be confused: classes can be exclusive
in one task and overlapping in another. Independent output names can represent
ordinary multi-head scalar results without introducing an array framework. Fixed
class order must be recorded when translating arrays. Do not normalize multilabel
scores to sum to one. Parent/child labels require the provider's actual relation,
not inferred biological implication or duplicate independent evidence.

For regression, distinguish a scalar index from a physical quantity. Unit-bearing
predictions and transforms such as log concentration need explicit reference
units and endpoint definitions. Use PyUnitWizard/owner measurement contracts at
that boundary. Intervals, distributions, censoring and residue-aligned outputs
need their own reviewed semantics. Confidence, ensemble dispersion, applicability
and structural quality must not be collapsed into one mandatory confidence field.

### 4. Preserve conditional outputs and precise coverage

One native operation may return CPP classification and uptake only for sequences
called CPP. An absent conditional uptake result is neither low uptake nor failure
of the available classifier output. Distinguish missing native data, unsupported
output, model abstention, unmet native condition, execution failure and an output
not requested. Retain the smallest supported scope: field, occurrence or operation.
No blanket successful/valid/eligible status should erase those distinctions.

Requesting fewer displayed columns is not necessarily requesting fewer native
model evaluations. Record requested versus actually executed branches, raw extra
outputs and actual call accounting; a multi-head invocation is not evidence of
several independent experiments. Scientific scope and budgets must describe the
native route that really runs. No implicit fitting, training, warm-up or fallback.

### 5. Keep use ergonomic and scalable without changing the science

For an unchanged ordinary sequence, the adapter can record a direct identity
view without making the researcher construct a map by hand. Ambiguous or lossy
chemical projections need an explicit owner-supported map/assumptions; no silent
trimming, uppercase repair or default chemistry. D60's present chemistry findings
remain unchanged. General molecular preparation and correspondence stay in MolSysMT.

Allow caller-supplied IDs and inspection, while ordinary run IDs can be created
by the library. Generated bookkeeping does not infer scientific inputs or supply
experimental evidence. Method construction should be data-only; named presets
must resolve to inspectable exact conditions recorded in the result. A name is
not an artifact identity, and no missing method is silently substituted/downloaded.

Large pools need bounded batches, complete occurrence identity, deterministic
reassembly and inspectable partial failures. Do not deduplicate identical sequences
or silently change native batch composition: the pLM4CPPs source concern shows
why batch independence cannot be assumed. Capability description must distinguish
declared batching, stochastic controls and reuse from locally qualified behavior.
Any future cache key must include the effective view, relevant context, method,
preprocessing/configuration and stochastic conditions. Automatic caching, streaming
and parallel execution are not initial implementation requirements or authorizations.

### 6. Make new adapters testable and keep interpretation composable

Define a small documented adapter contract for preflight, native invocation,
faithful output receiving and diagnostics, reusing owner tools. Declared output
coverage, local availability and qualified applicability remain separate facts.
An explicit extension point can later support independently maintained optional
providers; choose its mechanics when a concrete extension needs it. A supported
user-supplied adapter/resource must be able to retain an explicitly unqualified
status: this project's accepted bundles are not a global scientific allowlist for
other researchers. Software contract checks do not certify a user's model or
authorize this project to run it. Saved profiles remain detached data and never
load arbitrary plugins or callbacks.

Keep one configured scientific method per primitive assessment call. It may
have several native heads or ensemble members. Multiple methods can be composed
over the same occurrence pool using retained evidence; a future convenience
operation need not change the primitive result contract. Merge/reindexing policy
must check subject/view/context identities rather than join by sequence text.
Repeated conditions or replicates need separately identified request subjects or
runs; do not present repeated rows for one token as independent valid observations
under the present one-row-per-token receiving contract.
Do not require a new campaign engine. Ranking, thresholds, Pareto policies,
consensus, optimization and independent benchmarking remain explicit separate
scientific operations, preserving current AMP selectors.

## What the current implementation supports and what it does not

This is static source review, not a newly executed test suite. Exact source hashes
and AST-derived field/operation references are retained in the private receipt.

| Existing source boundary | Observed support | Limit requiring attention |
| --- | --- | --- |
| `AssessmentSet` / `AssessmentRun` | Multiple profiles/runs, original input occurrences, explicit views, native rows, raw failures and saved replay. | No delivered live generic facade, combination/reindexing API or conditional-output execution planner. |
| `OutputDefinition` / `_interpret` | Scalar number/integer/boolean/category/text checks, arbitrary output keys/bindings, optional ranges and exact original values. | No typed quantity/interval/distribution/residue-axis interpretation; rich raw data can survive without being scientifically interpreted. |
| Declarative label checks | Existing Macrel strict `score > threshold` is represented. | `_label_issues` hardcodes `>`; a future provider using `>=` needs a reviewed comparison contract. Do not change Macrel's rule or assume threshold equality never occurs. |
| Per-output `AssessmentValue` | Presence/availability and scoped findings; one missing field need not erase another. | Conditional reason semantics are not a complete typed current contract; token/operation failures cannot represent every output-local failure. |
| Input/view receiving | Shared receiving deliberately avoids legacy `InputRecord.issues` gates. | New dispatch must not use legacy `provider_sequence` globally: leading M, AMP length gates and chemistry restrictions are method-specific. |
| Saved data format | `peptidemt.assessments@1` preserves supported detached data and refuses unknown common versions; unknown profile versions stay uninterpreted. | Future meaning/check extensions need compatibility/version review; metadata capacity alone is not implemented validation. |

These are bounded design gaps relative to future providers, not failures of
accepted D54 controls or grounds to rerun accepted campaigns. Keep original
schemas, label rules, profile behavior and existing evidence unchanged in this
phase. An unsupported interpretation must be explicit rather than presented as
supported because a JSON field can hold it.

## Documentary stress matrix

The following are review scenarios and expected contracts, not scientific pilots,
new models or executed tests. Numeric values in examples are invented boundary
values only.

| Scenario | Required behavior | Present disposition |
| --- | --- | --- |
| Binary score without a native label, as in the received LightCPPgen route | Preserve the score and absent anomaly; do not create a CPP cutoff. | Existing receiving; public invocation pending. |
| One sequence, twenty or twenty-one functional outputs | Keep label identity/order, hierarchy and all requested/actual native heads; one family is not required. | Several scalar fields fit D54; exact provider profile/adapter not admitted. |
| Multiclass versus multilabel model | Preserve exclusivity or overlap according to the native task. | Task/relationship description and checks still to specify. |
| Exact invented score 0.5 with native `>=0.5` label rule | Preserve the native rule and label without applying Macrel's strict comparison. | Declarative comparison extension required before that provider profile. |
| Conditional uptake is absent after a native CPP-negative label | Retain classifier evidence and the reason uptake was not evaluated. | Raw absence representable; full conditional contract pending. |
| Hypothetical ACE-inhibition IC50 or serum-stability regression | Keep units, scale, endpoint, assay domain and any limitations; no CPP/AMP fields required. | Unit-aware receiving requires reviewed owner integration. |
| Same sequence requested under two organisms or cell contexts | Record what the method actually uses; keep unknown coverage. | Context can be retained; live contextual capability must be declared/qualified. |
| Canonical sequence begins with M, or a future method accepts two residues / more than 99 | Apply only the selected provider's actual limits. | Common receiving avoids AMP gates; future dispatcher must do likewise. |
| Chemically distinct capped/stapled forms share one sequence view | Preserve parent chemistry, mapped partial evidence and limits; no chemical equivalence claim. | General mapping and current profile-admission changes remain separate. |
| Duplicates, reordered rows and partial worker failure | Preserve every occurrence and available output, with explicit correspondence and failure scope. | Existing receiving foundation; each adapter still needs actual receiving. |
| Native ensemble mean versus max, or non-batch-independent preprocessing | Record the choice/batch and treat changes as method changes. | Requires provider-specific method identity and controls. |
| Hypothetical residue-level signal or embedding payload | Preserve artifact reference, axes/mapping and endpoint meaning where qualified. | Not a typed result promised by current scalar receiver. |
| Saved replay with engines absent; later reranking under another policy | Read original evidence without new computation or rewritten historical interpretation. | Existing replay; general policy/composition APIs remain proposed. |
| Rule-based assessor with no weights, or a CLI/service instead of Python SDK | Same occurrence/output obligations, route-specific execution requirements. | No mandatory model bundle/Python interpreter should be baked into the universal signature. |

## Revised public shape for discussion

Prefer a small call with a reusable configured method and separate execution
settings. This is pseudocode; it defines no constructor, accepted parameter type
or implemented public symbol:

```text
method = <inspectable, configured assessment method>
execution = <selected supported route and bounded execution settings>

result = peptidemt.assess(inputs, method=method, execution=execution)
```

Detailed views/context/options can be supplied when the selected method needs
them, with explicit requested/effective distinctions. Exact placement remains
to decide. A convenience name such as `method="lightcppgen"` may resolve a known
configuration; it must expose the resolved artifact, options and runtime rather
than silently choosing whatever happens to be installed. Keep the earlier
explicit bundle/worker/limits route as an expert/provider-specific possibility,
not mandatory fields for every future assessor.

Compare three choices: the flat all-provider signature is easy initially but
grows incompatible parameters; separate provider functions are explicit but
fragment common usage; a common call over configured methods preserves shared
contracts with provider-specific options. Recommend the third as the direction
to discuss, without requiring a public class hierarchy or registry before the
first adapter. `AssessmentSet` remains the current functional-result foundation;
typed extensions need their own reviewed compatibility rules.

## Decision scope and implementation readiness

First agree the six semantic improvements, the supported initial output kinds,
configured-method/execution separation, partial-output/input obligations and
legacy compatibility. Then prepare one bounded LightCPPgen work order using
model-free controls; use invented multi-label, conditional-output and third-
function examples to check that dispatch does not encode AMP/CPP. Resolve a
representation gap before claiming support for the corresponding provider.

Do not require every future quantity, tensor or optional plugin feature to be
implemented before the first useful adapter. Do require honest unsupported states,
stable extension boundaries and no silent changes to accepted meanings. Keep
`assess_macrel(...)->ResultSet`, both selectors and saved readers compatible.
Reuse its actual result if later exposed through the new facade; never predict
twice merely to translate containers. Generation/redesign and downstream
selection retain their own operations.

No implementation is yet commissioned and no live call ledger is added. The
existing owner issue remains #33; no duplicate issue, public post or external
contact is made. Detailed source captures, failures, host facts and preservation
hashes remain in the private local receipt. D60, M1-M8, all prior acceptances,
sources, environments, native artifacts and historical custody remain intact.
