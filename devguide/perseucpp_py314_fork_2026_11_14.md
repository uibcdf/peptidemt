# PerseuCPP: modern Python 3.14 fork feasibility

Status: **D68 local Git fork, real loading and finite native inference pass**,
2026-11-14 local date. Capability home:
[PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[Authority](evidence/perseucpp_py314_fork_authorization_2026_11_14.json) ·
[Execution record](evidence/perseucpp_py314_fork_2026_11_14.json) ·
[Passive artifact receiving](perseucpp_F1_2026_11_14.md).

## Investigator decision and result

The investigator explicitly requests a fork and actual testing with Python 3.14
and our ecosystem. D68 adopts **the modern feasibility route now**; a historical
Python/sklearn environment is not a prerequisite. The earlier recommendation to
construct a historical reference first is superseded as the immediate next step.
An independent historical reference can still answer a later numerical question,
but a cross-version warning alone is not an automatic provider veto.

The exact original models **load and execute** in the existing modern stack.
One native classification batch returns four rows; its two positive rows enter
one efficiency batch, which also completes. Original descriptors and inference
functions are unchanged. No retraining, model conversion, scientific repair,
GPU or shared-environment modification is needed for this finite result.

This is real pretrained-model execution on prespecified technical inputs, rather
than an F0 estimator-double result. The four inputs have no assigned biological
truth labels. It receives technical feasibility for this exact route, without
claiming independent accuracy, calibrated uptake, full-chemistry coverage,
historical numerical equivalence or scientific resource admission.

## Actual fork and exact source

An actual shallow/filtered **local Git fork** starts from
[goalmeida05/PERSEU `e838b63`](https://github.com/goalmeida05/PERSEU/tree/e838b63fdb8125ac155048e75ef7df00b03e059b),
on local branch `peptidemt/python314`. Its upstream is recorded and its push URL
is disabled. No GitHub fork, commit, push or publication occurs. Sparse checkout
receives the four reviewed source/documentation files; models remain separately
in read-only F1 custody and native case directories reference those exact bytes.
The full dataset/history is not acquired or asserted qualified.

The only source patch wraps the interactive script tail in `main()` and a
`__main__` guard. Importing the module no longer launches its menu. **All twelve
pre-existing function definitions remain byte-identical**, including the seven
feature/training definitions and the complete original `process_cpps` function.
Utility tables and the four original received texts remain intact. The candidate
source used by the passing run has SHA-256
`0ea42b510231edb27bd9f8373ca5aa50072e5ccb172cc6034a65a2f26f59fc6c`.

The private receipt freezes the original source, qualified candidate/patch,
Git identity/layout, inputs, native feature CSV, raw prediction CSV, full warnings
and attempt ledgers. Paths belong in that new local record; historical receipts
are not rewritten. Live Git metadata is not an immutable receipt inventory.

## Received modern runtime and actual model metadata

| Component | Measured version |
| --- | --- |
| Python | 3.14.10 |
| NumPy | 2.5.4 |
| pandas | 3.1.1 |
| SciPy | 1.18.1 |
| scikit-learn | 1.9.1 |
| BioPython | 1.88 |
| joblib / threadpoolctl | 1.6.0 / 3.7.0 |

The already authorized named profile is used read-only in isolated sequential
`-I -B` workers, with exact package origins recorded locally. No new dependency,
engine environment, global-prefix migration or historical interpreter is
installed. This does not qualify a public distribution, another Python minor,
platform or full environment cohort. The currently pending central development-
prefix migration and OpenCASTp remain separate owner work.

Both exact F1 artifacts reconstruct as `ExtraTreesClassifier`, each with 100
received trees and `n_jobs=None`. Classification receives 546 ordered features
and 69,912 total tree nodes; efficiency receives five ordered features and 6,378
nodes. Both actual `classes_` arrays are `[0, 1]`, receiving the original source's
column-1 positive-class mapping. The loaded feature lists match the previously
received static/source lists. A load-only worker makes zero predictions.

The native run imports the guarded module, reads one four-record FASTA, calls
original feature generation once, and uses each model's feature names without
substitution. All four canonical views and 547 selected columns including `seq`
are present. Probability arrays have the expected two columns, finite values in
[0,1] and row sums of one; the native CSV contains all four unique sequences.
CPP labels follow the original inclusive 0.5 rule. Efficiency is evaluated only
for the two positives; the other two preserve native missing-value/hyphen fields.
Raw row order remains the native set-derived order, with correspondence retained
by the unique original sequence. This is not general occurrence/ID preservation.

Only the selected native descriptor/Extra Trees route is used. The source's
broader requirements mentioning torch/fair-esm do not imply those engines were
installed, imported or qualified by this test. Neural/GPU imports and fitting are
blocked. Artifact loading permits only the seven statically received class
references, resolves exact read-only paths/hashes and retains all warnings;
these controls are not a general untrusted-code sandbox or a scientific trust
certification.

## Diagnosed attempt, retry and observed resources

The first native attempt loads both models and computes four original feature
rows. It then fails during joblib/multiprocessing initialization, before any
probability array returns: Python 3.14 rejects the long task temporary path for
Unix sockets, probes system `/tmp`, and the worker's task-only write guard refuses
that probe. This is a controller path failure, not an observed incompatibility of
the estimator or descriptor formulas.

The diagnosed retry uses a short `/tmp` alias resolving to the owned task's
temporary directory. No installed Python/sklearn code, native source/model or
scientific policy changes. The same resource bounds apply. Both attempts and
all spent operations remain recorded under D68/D49; no D59/D63 allowance is reused.

| Actual job | Outcome | Wall time | Peak sampled aggregate RSS |
| --- | --- | --- | --- |
| Source fork preparation | Pass | 1.65 s | 75.1 MiB |
| Two-model load-only receiving | Pass | 2.07 s | 196.4 MiB |
| First native attempt | Controller temporary-path failure | 2.30 s | 215.2 MiB |
| Diagnosed native retry | Pass: 4 CPP rows and 2 efficiency rows | 2.31 s | 215.4 MiB |

Resource intent: serial CPU0, one numerical thread, 2 GiB sampled aggregate RSS
stop, at least 8 GiB host RAM available, 8 GiB virtual limit, 180 s wall/120 s CPU
per job and 32 MiB retained output. The existing supervisor counts referenced
model bytes through each local symlink; its output count is conservative relative
to unique stored bytes. No limit breach, GPU, training or fitting occurs.
Detailed hardware/load/disk inventory remains local.

Across the three model workers: **six exact artifact deserializations complete**;
two CPP batches/eight rows start, with only the retry's four rows completing;
one efficiency batch/two rows completes; eight feature rows are constructed
across the failed and passing attempts. Failed dispatches are not relabelled as
unused calls. The original finite declaration and fresh diagnosed-retry limits
are separate records. Earlier D59/D63 remain exhausted.

Each model worker retains 204 `InconsistentVersionWarning` observations from
sklearn 1.4.2 artifacts under 1.9.1. Warnings are not suppressed or converted into
proof of failure/equivalence. The passing native run additionally retains four
`ResourceWarning` observations: two native model streams, the native FASTA
iterator and the controller CSV reader are unclosed at their observed points.
These do not prevent this execution, but explicit stream ownership is a follow-up
before a maintained provider adapter. Actual execution passes despite the warning;
scientific equivalence remains a different question.

## Later D69 common receiving — 2026-11-14

D69 [implements the first common native PerseuCPP receiving integration](perseucpp_assessment_receiving_2026_11_14.md): a data-only profile, exact saved-CSV reader with explicit native-record/occurrence fan-out, and a configured-method factory using the existing trusted adapter extension. All 117 selected controls pass; retained real D68 output receives as four original occurrences and six declared occurrences over the same four native rows, with exact fresh engine-free replay and no new models/features/predictions/credit. Raw fields, headers, views, conditional absence and partial failures remain explicit. Shared CSV transport is reused without changing LightCPP semantics; original fork/models/resources/environments/receipts and spent ledgers remain intact. This is source/native-data receiving, not a built-in live worker or scientific admission. Next implement/receive the isolated modern CPU adapter; historical reconstruction remains optional for a concrete later question. This receives the retained native operation rather than rerunning it; the earlier D68 execution/source identity and limits below remain unchanged.

## Preservation, limits and next work

PeptideMT production/API/test source and the F0 development files are unchanged.
Original model bytes, F0/F1 receipts, accepted resources, all original prefixes
and historical custody stay intact. The main clone remains clean at the migration
checkpoint; active development and the local fork patch remain uncommitted.
Maintained documentation/link/index and passive identity checks receive these
changes; there is no new CI/platform-matrix or public package qualification.

This finite success does not fix the original no-positive failure, duplicate
collapse/order/ID loss, input-file reader conventions, source descriptor
alignment/grouping questions or missing full chemistry. The prior F0 artificial
corrections and raw biological interpretation limits remain distinct. The
composition-only efficiency representation and unknown original dependency lock
remain as recorded in F1. Code/model/data terms are not settled by execution.
No raw prediction, model file or detailed private inventory is published.

The next useful engineering front is a **reviewed native receiving/adapter
contract for this modern candidate**, reusing the existing common `assess` and
`AssessmentSet` APIs: complete occurrence/chemistry views, conditional efficiency,
valid-empty and partial-failure handling, original native values and attribution.
Reuse F0 evidence and the native result now obtained; do not repeat model runs
merely because a later wrapper exists. Any additional execution needs its exact
source/runtime/question and bounded receipt. Scientific admission, equivalence,
calibration and selection utility remain their own decisions. A historical
comparison is optional when it answers a concrete unresolved question, not an
automatic gate blocking modern provider work.
