# Optional CPP2Vec CPU adapter proposal

The [model-free implementation](#model-free-implementation-received) and
[installed-worker parity](#installed-worker-parity) are complete for the
recorded historical `C=1.0` pair. The [scientific-use proposal](cpp2vec_scientific_use_review_2026_11_26.md)
awaits investigator disposition.

**2026-11-26. Proposed for review.** Implement a model-free integration
candidate for the exact May 2025 classification pair with `C=1.0`. The
[executed CPU pilot](cpp2vec_readiness_2026_11_26.md#executed-first-cpu-inference-pilot)
establishes same-runtime parity for three technical inputs. A source
implementation, an installed worker and scientific admission each need
their own evidence and disposition.
[Versioned deposit](https://zenodo.org/records/15401029).

## Method and execution

Use `assess` with an explicit configured method. Consider
`cpp2vec_method(bundle=…)` and `CPP2VecBundle` following the existing
[LightCPPgen and PerseuCPP pattern](assessment_execution_implementation_2026_11_14.md).
Reuse `PythonAssessmentExecution` and `AssessmentLimits`. The configuration
identifies the exact provider revision, original helper and artifact SHA-256,
runtime versions and permitted-use reference. Local paths locate the resources
outside the scientific fingerprint. Construction and inspection remain data-only.

The sole proposed route is a bounded Linux CPU worker. It uses explicit paths
for the two received artifacts and the owner helper. Check origin and exact
identity before loading. Keep the verified restricted unpicklers and filesystem
and network isolation from the pilot. Use the existing process supervisor,
bounded diagnostics, DepDigest checks and SMonitor event catalogue. Guard
Gensim and scikit-learn only in the selected worker. A missing or mismatched
worker, dependency or artifact returns an explicit failure. Keep installer
hints disabled pending a received installation route. The shared development
profile and normal PeptideMT imports require no new engine dependency.

The development candidate is for this classification pair. The v2
Word2Vec–PCA–SVM chain needs its own identity and remains unresolved.
Uptake efficiency and PMO delivery have separate scientific endpoints and
remain outside the proposed adapter.

## Input and result contract

| Boundary | Proposed behavior |
| --- | --- |
| Admission | Explicit canonical sequence views of 1–36 residues. Retain chemistry-bearing, incomplete or unsupported inputs with the applicable failure. A supplied occurrence is preserved even when the selected view is refused. |
| Preparation | Right-pad with `X` in the worker and preserve the 35 ordered, overlapping dipeptides. Use the received owner helper and the actual historical Word2Vec model. A missing dipeptide is an occurrence-local refusal. Require 7,000 ordered values and explicitly restore a one-row input's batch axis. The historical source retains its original behavior. |
| Dispatch | Preserve admitted occurrence order and one result row per scored occurrence, including duplicates. Count actual scored rows as evaluations. An empty admitted subset skips scoring. Retain any preceding artifact opens in their own ledger. |
| Native output | Check fitted class order `[0, 1]` and preserve both raw probability columns. Expose column 1 as `cpp_probability` with model-assigned CPP meaning. A class-order, shape or numeric mismatch fails visibly. No default scientific threshold or derived label is proposed. |
| Detached result | Reuse `AssessmentSet` and `peptidemt.assessments@1`, with explicit views, tokens, native fields, actual package versions, artifact identities, warnings and started/returned/validated counters. Keep the saved reader engine-free. |

The pilot's saved result already contains the required score and native
columns in the common envelope, with native provenance and no scientific
qualification reference. A new CPP2Vec-specific saved schema or importer
would duplicate that boundary. Use the saved result as reference data for
future authorized receiving. Detailed native files and host records remain
in private custody.
[Historical readiness and pilot](cpp2vec_readiness_2026_11_26.md).

## What would qualify the candidate

1. **Model-free source and installed-layout controls.** Verify that method
   construction, inspection and saved replay need no engine. Cover identity
   and runtime refusals before deserialization, exact occurrence mapping,
   duplicates, one-row shape, empty and mixed admission, missing dipeptides,
   invalid class/score output, interrupted workers and retained diagnostics.
   Use doubles and deliberately mismatched asset metadata. Preserve existing
   accepted providers, profiles and readers. This is the proposed immediate
   implementation scope.
2. **Finite installed-worker parity after separate approval.** Use the three
   original technical views in their original order, the exact received pair
   and the proposed installed source. Compare against the saved native
   result from the first pilot. Propose at most two artifact loads and one
   three-row scoring batch. Reuse the reference data and carry forward the
   same exact feature and probability comparison. Record a new envelope
   and ledger for this source change. The earlier two-load, six-row budget
   remains spent.
3. **Scientific-use review.** The exact artifact is the historical `C=1.0`
   classifier. Its training and evaluation membership are unresolved.
   Biological discrimination needs a defined cohort with assay and
   experimental-negative provenance, exposure review and metrics agreed in
   advance. Any future calibration or selector is a distinct question. The
   [data-resource review](cpp_dataset_resources_2026_11_15.md) holds the
   available evidence and its limits. Code, artifact and dataset
   redistribution retain their own terms review.

The pilot used scikit-learn 1.9.1, the stable release listed by PyPI on
2026-11-26. Its persisted estimator carries a 1.0.2 marker and emitted
`InconsistentVersionWarning`. Retain the exact qualified runtime as the
next engineering baseline, with the warning visible. Historical numerical
equivalence would require original per-input output or a separately
received historical runtime. It remains an open scientific-use question.
[PyPI release history](https://pypi.org/project/scikit-learn/) ·
[scikit-learn persistence policy](https://scikit-learn.org/stable/model_persistence.html).

The current preparation inspected saved metadata, implementation boundaries
and existing evidence. It acquired no artifacts and used zero loads,
features or predictions. The source implementation awaits review.

## Model-free implementation received

**2026-11-26.** The investigator directed the model-free implementation.
`CPP2VecBundle` and `cpp2vec_method(bundle=…)` are lazy exports. The bundle
takes the absolute paths `embedding_helper`, `word2vec` and `svc`, with
`svc` pointing to the extracted original estimator. It also takes
`python_version`, `expected_versions` and `use_reference`. The factory
binds the fixed revision and three received SHA-256 values. It uses the
same `assess`, `PythonAssessmentExecution` and `AssessmentLimits`
interfaces as the existing optional CPU providers. A missing dependency
or invalid worker identity fails explicitly. Gensim is an optional
DepDigest dependency with installer hints disabled.
[Source adapter](../src/peptidemt/cpp2vec.py).

The worker checks the installed PeptideMT source, exact files, Python and
distribution versions before importing the selected numerical runtime.
It restricts model execution to Linux x86-64 with Landlock ABI 3 or later
and libseccomp. Read access is scoped to the exact artifacts and runtime
library directories, with process launches, new sockets and writes
restricted. It rechecks each loaded byte buffer, uses reviewed pickle
globals and the exact owner embedding function, and restores the batch
axis for one supported occurrence. The stdout journal preserves the
last valid call checkpoint after an interruption. Both columns, original
row mappings and diagnostics flow into the existing detached result.
[Worker](../src/peptidemt/_cpp2vec_worker.py).

The final targeted run passed **113 model-free tests**, including 21
CPP2Vec cases and existing common assessment, LightCPPgen and PerseuCPP
regressions. A real isolated installed-layout child refused invented text
artifacts at identity validation. An independent Linux containment
control denied an out-of-scope read, a write and socket creation. The
tests also cover optional imports, saved replay, occurrence-local refusals,
bad output and interrupted journal recovery. The first combined run
failed three LightCPPgen tests because its outer 1 GiB address-space
ceiling was below their 8 GiB child configuration. The corrected run
uses their declared ceiling. The earlier attempts remain in ignored
local custody. No model was deserialized or evaluated during this phase.
[Targeted tests](../tests/test_cpp2vec_execution.py).

## Installed worker parity

**2026-11-26.** The investigator continued with the proposed single-batch
qualification. The private worker used staged source matching the model-free
candidate byte for byte. Gensim 4.4.0 and Smart Open 7.3.0 came from verified
local Conda archives. The worker inherited the numerical base from
`MolI_dev@3.14`, including Python 3.14.10, scikit-learn 1.9.1, NumPy 2.5.5
and SciPy 1.18.1. This receipt covers that installed layout. A wheel-based
installation and a fully independent dependency closure remain unqualified.

Preflight verified exact import origins, one thread per numerical pool,
and active filesystem and network restrictions. The containment control
denied model reads, writes and socket creation. The actual public adapter
also refused an invented text artifact at identity validation. Those checks
used zero model loads and predictions.

The single public `assess` run loaded each original artifact once and scored
the three recorded technical views in one batch, preserving their order.
Its `3 × 7000` feature matrix matched the saved reference digest. Both raw
probability columns matched the reference bit for bit at binary64 precision
with class order `[0, 1]`. The adapter exposed the second column as
`cpp_probability` and applied no decision threshold. The supervisor recorded
6.34 s elapsed time and 256.1 MiB peak sampled aggregate RSS on one logical
CPU. Fresh re-reading preserved the exact assessment JSON and all three rows
with numerical engine imports and model reads blocked. The two loads and
three rows exhaust the new allowance. The earlier pilot reference was read
from disk with no additional score calls.

The executed worker retained the scikit-learn `InconsistentVersionWarning`
for the 1.0.2 estimator in untruncated stderr. Its structured warning field
was empty because dependency initialization took over warning routing. The
working source now reinstalls the journal capture after runtime import and
journals each warning immediately. All 22 targeted model-free tests passed,
including a reproduced warning-hook takeover. The original numerical worker
and saved result retain their executed identities. The corrected source has
model-free evidence. [Targeted tests](../tests/test_cpp2vec_execution.py).

This comparison establishes agreement between the first CPU pilot and the
installed adapter for three technical views in the received modern runtime.
Equivalence with the original scikit-learn 1.0.2 runtime, biological calibration
and scientific admission remain open. The next review can use the saved
evidence to assess experimental use of this exact pair. It confers no new
inference allowance. The detailed receipt and native files stay in private
custody. [Executed CPU pilot](cpp2vec_readiness_2026_11_26.md#executed-first-cpu-inference-pilot).
