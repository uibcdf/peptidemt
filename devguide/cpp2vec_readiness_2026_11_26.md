# CPP2Vec classification readiness review

**2026-11-26.** The 2025 Zenodo deposit provides a concrete historical
classification route for proposed passive artifact receiving. The newer
classification tutorial calls a different pipeline, with an unresolved SVM
payload. Exact artifact receiving, Python 3.14 qualification and scientific
admission remain separate decisions.
[Portfolio proposal](cpp_catalogue_data_portfolio_proposal_2026_11_15.md) ·
[CPP2Vec tool card](scientific_resources/tools/cpp2vec.md).

## Versions and evidence

The earlier catalogue capture describes repository revision
`49c8f058ca6d8b95b1fc005ad7d38fda281ed3df`. The README's Zenodo DOI
`10.5281/zenodo.15401028` identifies the concept. Two version records were
resolved. The archive footer identifies the source revision for each.

| Version | Source revision in ZIP | Classification evidence |
| --- | --- | --- |
| [v2025-CPP2Vec](https://zenodo.org/records/15401029), 2025-05-14 | `382fe718b6404b1b43826ded3d4939f1c5fa8319` | Evaluation notebook, `W2V_CPP-Classification.pt` (729,567 bytes) and `ML_CPP-Classification.asv.zip` (8,774,552 bytes). |
| [CPP2Vec_v2](https://zenodo.org/records/17884470), 2025-12-10 | `d29352c68d59667ba5b2c7a96f3bfedc8b671359` | Classification tutorial, Word2Vec, PCA and SVM entries. It also lists the older classifier archive. |

This review checked both ZIP directories by HTTP range and the v2 notebooks,
selected scripts, licence and Git LFS rule against their ZIP sizes and CRCs.
The old evaluation notebook has the same listed size and CRC in both deposits.
That supports tracing the documented historical route. Hash equality and
artifact-byte identity need separate receiving. The deposits predate the final
paper. A date, matching filename or matching ZIP CRC does not establish which
trained artifact produced any of the final paper's results.
[Version metadata](https://api.datacite.org/dois/10.5281/zenodo.15401028) ·
[Final paper](https://doi.org/10.1371/journal.pcbi.1014118).

## Historical sequence classifier proposed for receiving

Use the 2025 deposit as the sole source for this proposal. The evaluation
notebook pairs `W2V_CPP-Classification.pt` with
`ML_CPP-Classification.asv`, the expected inner file of the listed classifier
archive. It forms overlapping dipeptides from a 36-residue input view with
right padding using `X`, looks up Gensim Word2Vec vectors and flattens the
ordered embeddings. It sends them directly to the estimator and reads the
second probability column. PCA is used later for visualization in that
notebook. Confirm that the inner file is present, the class at that column is
CPP, and the trained vocabulary, dimensions and thresholds match the native
route. The final paper selects an SVC with `C=5.0` for classification.
The deposited estimator's fitted attributes and its relationship to that SVC
still require verification. [Historical deposit](https://zenodo.org/records/15401029) ·
[Final paper, §§2.3 and 3.1.1](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014118).

The historical helper tests the number of sequences before deciding to slice
each sequence to its length limit. It also squeezes the embedding array, which
can remove the batch dimension for one item. Its vocabulary lookup has no
explicit unknown-token handling. For the initial contract, use explicitly
selected canonical sequence views of at most 36 residues. Verify batch shape,
row order and missing-token handling with artificial vectors and estimators.
Any correction to native behavior needs an explicit record and equivalence
checks on the supported inputs.

## Later tutorial route

The v2 tutorial trims whitespace, truncates overlength inputs to the first
36 residues and right-pads shorter inputs with `X`. It looks up every
overlapping dipeptide, preserves their order in the flattened feature row,
applies a fitted PCA and calls a separate SVM. The tutorial maps probability
column 1 to CPP at an inclusive cutoff of 0.5. Its raw values and label rule
belong to that route. Verification still needs the artifact's `classes_` and
fitted configuration. The source also differs from the paper's high-level
description of zero padding. The weight or vector for any padding token
remains unobserved. [Tutorial source at the v2 deposit](https://zenodo.org/records/17884470) ·
[Paper, §2.3.1](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014118).

| Tutorial artifact | ZIP entry size | Evidence |
| --- | ---: | --- |
| `CPP2Vec-Classification-Embed.model` | 706,829 bytes | Listed. Tutorial uses Gensim's Word2Vec loader. |
| `CPP2Vec-Classification-PCA.pkl` | 43,671,494 bytes | Listed. Tutorial uses Python pickle and calls `transform`. |
| `CPP2Vec-Classification-SVM.pkl` | 133 bytes | Listed. The deposited `.gitattributes` routes `*.pkl` through Git LFS. Size is consistent with a pointer. Payload identity and availability remain unverified. |

Keep the two versions paired as documented. The historical classifier has
no established equivalence to the newer tutorial SVM, which consumes PCA
features. A fitted model's displayed CPP probability can be retained as a
model-assigned score. Estimating experimental uptake, delivery or calibrated
penetration probabilities requires additional evidence.

## Dataset and evaluation limits

The final paper's GenSet derives positives from CPPsite3 and combines generated,
background and inherited negative labels. pLM4CPPs contributes to negative
filtering. This creates possible dependence between their predictions. The
KELM and MLCPP classification tests include assumed negatives. The paper's
usual embedding protocol incorporates test sequences into Word2Vec fitting.
The reported training-only embedding control on MLCPP has similar metrics,
but its correspondence to either deposited inference chain is unverified.
Keep representation fitting, supervised fitting, selection and evaluation
exposure distinct. The exact membership and fit of each deposited artifact
remain open. Use experimental nonpenetration under documented conditions as
its own evidence category when building a future discrimination cohort.
[Paper, §§2.2–2.3](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014118) ·
[CPP2Vec-GenSet card](scientific_resources/datasets/cpp2vec-data.md).

## CPU, reuse and next decision

The paper reports a CPU-only training/evaluation workflow. A local metadata
check in `MolI_dev@3.14` finds Python 3.14.10 and scikit-learn 1.9.1, with no
installed Gensim distribution metadata. Conda-forge lists Gensim 4.4.0 for
Linux x86-64 and Python 3.14. The incubating route can therefore consider a
separate 3.14 CPU worker after review. Compatibility of either historical
serialized estimator with modern scikit-learn remains unverified. The
v2 README lists Python 3.8.8, Gensim 4.0.1 and scikit-learn 1.0.2. The
tutorial notes Gensim 4.3.3 and omits an exact scikit-learn version. The
documented dependencies do not establish the artifact producer environment.
Peak RAM, storage footprint for an isolated worker and per-sequence latency
remain unmeasured. [Paper, §3.3.1](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014118) ·
[Conda-forge files](https://anaconda.org/conda-forge/gensim/files?page=1&version=) ·
[scikit-learn persistence policy](https://scikit-learn.org/stable/model_persistence.html).

Zenodo declares Apache-2.0 for both deposits. The inspected v2 source includes
the matching licence text. Verify the scope and notices for the selected model
files and the terms of any later dataset reuse. An out-of-archive LFS payload
requires its own provenance and reuse check.
[2025 record](https://zenodo.org/records/15401029) · [v2 record](https://zenodo.org/records/17884470).

**Proposed next step.** Authorize passive receiving of only the two
classification entries from the 2025 deposit and the matching source. Verify
the versioned transport, nested archive inventory, sizes and hashes. Require the
expected unambiguous classifier entry. Review artifact trust and provenance
before any deserialization. Keep the initially received bytes unchanged.
A later model-free contract check can cover explicit sequence views, ordered
rows, one or several inputs, unsupported inputs, probability-column mapping
and saved replay. Reuse the existing configured assessment boundary when
commissioned. A live CPU qualification requires separately reviewed inputs,
runtime and bounds. Keep the v2 route pending the exact LFS object, paired
configuration and trust evidence.

The documentary review acquired no model payloads, deserialized no models and
ran no notebook, prediction or GPU workload. Uptake efficiency, PMO delivery and
CPP2LLM are outside this classification review. [C1](cpp_C1_2026_11_15.md)
retains its existing acceptance and spent budgets.

## Authorized passive receiving

**2026-11-26.** The investigator approved receiving the historical pair and
its matching source. The ZIP revision comment matches
`382fe718b6404b1b43826ded3d4939f1c5fa8319`, and the central directory matches
the documentary capture. The original notebook, embedding helper, metrics
source, README, requirements and Apache-2.0 licence came from that same
archive. The evaluation notebook's SHA-256 also matches the earlier v2 source
capture. All original files are in ignored, read-only custody.
[Versioned deposit](https://zenodo.org/records/15401029).

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `W2V_CPP-Classification.pt` | 729,567 | `9330b776958eeee9f2fea09af659c3dc84cd4cce15006a69b197d200617b008c` |
| `ML_CPP-Classification.asv.zip` | 8,774,552 | `e4dbdd1f4604947115ef5c8f4fb0dd457a9eed66f1313cecb998c6a2e4e20d94` |
| `ML_CPP-Classification.asv` | 31,148,323 | `dc67827d838a2399cb43e04ab5e2d454a47602b1dd616af2dfc659479926b572` |

The nested ZIP contains one expected classifier and one macOS metadata entry.
The receiving extracted only the classifier and verified its size and CRC.
The selected source and model entries were read by validated HTTP byte ranges.
The complete outer archive was outside the receiving scope. Its catalogue MD5
is retained as an upstream claim. The receiving run transferred 9,393,783
response-body bytes in 25.73 seconds with a peak worker RSS of 59.7 MiB. These
measurements describe transfer, decompression and checksums.

Two earlier attempts stopped before model transfer. The versioned metadata
uses the `self` field for the same pinned content URL. The outer ZIP also
leaves the Unix type unspecified on `LICENSE`. The successful retry verifies
the exact allowlisted paths, ZIP headers, declared sizes and CRCs. Both stopped
attempts and the successful transport receipt remain in local custody.

### Static artifact identity

Both model files have a pickle protocol 4 marker. Bounded opcode and literal
metadata inspection finds references to `gensim.models.word2vec.Word2Vec`
and `sklearn.svm._classes.SVC`, respectively. The SVC holds a literal
`_sklearn_version` of `1.0.2` and scalar fields for an RBF kernel,
`gamma=scale`, `C=1.0`, probability output enabled and 7,000 features.
The Word2Vec header records 200 dimensions. The 35 ordered dipeptide vectors
in the historical notebook are dimensionally consistent with that feature
count. Vocabulary, fitted classes, numeric state and runtime behavior remain
unverified.

The final paper reports selecting an SVC with `C=5.0`. The received estimator
is identified as the historical `C=1.0` variant. The final paper's
performance and embedding exposure results require their own exact model
provenance. The receive used zero deserializations, native feature calls,
predictions and GPU operations.
[Final paper, §3.1.1](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014118).

The next proposed check uses artificial vectors and an estimator double to
verify the ordered 7,000-feature input, one-row and multi-row shape, unknown
dipeptides, explicit CPP column mapping and engine-free replay. Review that
contract before a separately scoped load-only compatibility check. The
scikit-learn 1.0.2 metadata identifies a concrete compatibility question
for a modern isolated worker. Scientific adoption and new classification remain
separate decisions.

## Synthetic contract receiving

**2026-11-26.** The investigator directed continuation with the synthetic
contract check. The [development fixture](../devtools/cpp2vec_contract.py)
uses the existing `assess` and `AssessmentSet` boundary. The
[targeted controls](../devtools/tests/test_cpp2vec_contract.py) use invented
vectors and supplied scores. The fixture adds no installed provider or
public API.

| Contract | Observed result |
| --- | --- |
| Vector order | Each of the 35 overlapping dipeptides contributes its 200 contiguous components in sequence order. Explicit `X` padding accounts for the final residue-to-padding pair and subsequent padding pairs. A 36-residue view is used intact. |
| Matrix shape | One row stays `(1, 7000)`. A three-row matrix has shape `(3, 7000)`. Both match the corresponding values from the exact historical `w2v_emb_gen` helper with the same invented vectors. The historical helper squeezes a one-row input to `(7000,)`. |
| Occurrence mapping | Repeated sequences retain distinct occurrences, headers and row tokens. An unknown dipeptide receives an occurrence-local failure and valid siblings keep their order. There is no fallback token or silent truncation. |
| Admissibility | The prototype handles explicit canonical sequence views of one to 36 residues and preserves incompatible inputs as failures. The tests cover overlength, empty, lowercase, explicit chemistry and input `X` (reserved for internal padding). These are tested boundaries for this fixture. |
| CPP score | The double must declare classes in order `(0, 1)` before the second column is received as the CPP score. Reversed or incompatible class declarations, wrong output shapes and invalid numeric values are refused. Fitted classes from the historical SVC remain unobserved. |
| Saved replay | The existing JSON reader reproduces original views, both invented probability columns, CPP scores, failures and fixture attribution exactly in a fresh process with array and model-engine imports blocked. |

The original historical module was read as text. The comparison compiled only
the hash-verified `w2v_emb_gen` function and supplied an in-memory invented
vocabulary. The historical files and developer environment retain their
original identities. The historical `Metrics.py` has a default evaluation
threshold of 0.8 in several helpers. The separate v2 tutorial demonstrates
0.5. This pilot receives scores and has no classification decision threshold.

All 18 targeted pytest cases passed. The first run recorded 17 passes and one
test assertion failure. It expected a warning event that SMonitor had already
sent to logging. The corrected tests assert the preserved failure and dispatch
state. Both attempts, the exact-source comparison and the saved artificial
result remain in the ignored local receipt. The successful targeted suite
took 0.84 seconds and reported a peak RSS of 61.2 MiB. These are engineering
measurements from the synthetic suite. The pilot made zero deserializations,
model predictions, training or GPU calls.

**Next proposed step.** Review a single load-only check of each historical
artifact in a separate Python 3.14 CPU worker. Bind it to the two verified
digests, select and record Gensim and scikit-learn versions, review pickle
provenance and capture cross-version warnings. Verify the actual model types,
200-dimensional vocabulary, 7,000-feature estimator and class order. Use no
peptide input and record zero predictions. This proposal requires its own
authorization and runtime receiving.

## Load-only compatibility check

**2026-11-26.** The investigator directed the proposed two-artifact
load-only check. One deserialization of each exact received artifact passed
in Python 3.14.10 on CPU. The worker inspected fitted metadata and supplied
zero sequences. No features, predictions, fitting, training or GPU operations
occurred.

| Artifact | Observed metadata |
| --- | --- |
| `W2V_CPP-Classification.pt` | Gensim `Word2Vec`, 446 vocabulary entries and a `(446, 200)` vector matrix. |
| `ML_CPP-Classification.asv` | scikit-learn `SVC` with 7,000 input features, classes `[0, 1]`, `C=1.0`, RBF kernel, `gamma=scale` and probability output enabled. |

The loaded class order confirms that column 1 is class 1 in the historical
notebook's `predict_proba` expression. The SVC emitted one
`InconsistentVersionWarning` for serialization under scikit-learn 1.0.2 and
loading under 1.9.1. The Word2Vec load emitted no warnings. The observed
attributes establish loading and metadata compatibility within this check.
Numerical parity and stability across versions remain open.
[scikit-learn persistence policy](https://scikit-learn.org/stable/model_persistence.html).

### Worker and provenance

The worker uses the existing Python, NumPy 2.5.5, SciPy 1.18.1 and scikit-learn
1.9.1 from the read-only shared profile. Gensim 4.4.0 and Smart Open came from
two verified Conda-forge archives staged in a private dependency directory.
The original environment was left intact. The Smart Open archive and Conda
index identify version 7.3.0, build `pyhe01879c_0`. Its Python distribution
and module report `0.0.0`. The first preflight stopped on that version
discrepancy with zero artifact reads. The corrected check binds the package
identity to the verified Conda archive and records both version fields. It
uses the same package bytes.
[Gensim builds](https://api.anaconda.org/release/conda-forge/gensim/4.4.0) ·
[Smart Open builds](https://api.anaconda.org/release/conda-forge/smart_open/7.3.0).

The successful model-free preflight denied reads outside the designated
runtime paths, task-directory writes, network socket creation and access to
both artifact files. The load worker used the same Landlock and seccomp
restrictions with read access to the two exact model paths. Restricted
unpicklers accepted only the per-artifact globals reviewed by passive opcode
inspection. Gensim's public `Word2Vec.load` used the restricted unpickler
through its local deserialization hook. The load worker verified each SHA-256
from the same stream before deserializing it. Model prediction and training
entry points were disabled for the check.

The successful load worker used CPU 0, one numerical thread and a 1 GiB
address-space limit. It took 1.98 seconds and reported a peak RSS of 201.1 MiB.
The receipts preserve the dependency archive hashes, exact runtime paths,
warnings, failed preflight and one completed load per artifact. The two loaded
objects remained in the worker. The original files retain their received
hashes and read-only permissions.

**Next proposed step.** Define one finite CPU inference-parity question for
this exact historical pair. Use explicitly approved inputs and preserve
the original sequence view, feature order, batch shape and raw model scores.
Before execution, choose the comparison reference and decide what evidence
would answer the warning about cross-version behavior. Keep the historical
`C=1.0` route distinct from the final paper and the v2 tutorial. This check
supplies no inference allowance or scientific performance claim.

The proposal below retains its review status at preparation. The
[executed pilot](#executed-first-cpu-inference-pilot) records the later
authorization and outcome.

## Proposed first CPU inference pilot

**2026-11-26. Awaiting investigator approval.** The pilot asks whether the
historical `C=1.0` pair scores three explicit sequence views in the received
Python 3.14 worker, and whether PeptideMT preserves those scores, row identities
and warnings. It covers the existing configured assessment boundary using a
development adapter. It leaves public provider integration for later review.

### Reference and scope of the comparison

The received notebook calls `w2v_emb_gen` and `SVC.predict_proba` and writes
`probabilities.csv`. The retained ZIP directory lists aggregate evaluation
files and plots. It has no such per-input score export. The notebook has a
stored metrics table, with no saved output in its probability-export cell.
There is no qualified historical per-sequence reference for this pilot.
[Versioned deposit](https://zenodo.org/records/15401029).

Use the historical helper and original SVC probability call **in the same
modern worker** as the first reference. This compares two execution paths
under one runtime and one fitted model pair. A match would establish finite
PeptideMT transport and receiving parity in that worker. The scikit-learn
version warning remains relevant to both paths. A later numerical-equivalence
study would need exact historical per-input output or a separately reviewed
historical runtime, with its Gensim, NumPy, SciPy and scikit-learn provenance.
Aggregate metrics, the paper's `C=5.0` results and the v2 PCA pipeline each
have their own evidence scope.

### Frozen inputs and procedure

Use these ordered, invented sequence views with no biological truth labels.
The names are occurrence identifiers for the proposed check.

| Occurrence | Literal sequence | Length | Technical purpose |
| --- | --- | ---: | --- |
| `input-0` | `ACD` | 3 | Preserve the terminal residue-to-padding pair and the padding pairs. |
| `input-1` | `CA` | 2 | Keep a distinct short input in its original row. |
| `input-2` | `ACDACDACDACDACDACDACDACDACDACDACDACD` | 36 | Preserve the full length limit and final dipeptide without padding. |

1. Freeze the [received pair](#authorized-passive-receiving), historical
   helper revision `382fe718b6404b1b43826ded3d4939f1c5fa8319`, received modern
   package identities and the development adapter revision. Keep execution
   in one restricted CPU worker with the read-only artifacts. Verify the
   staged helper and adapter imports model-free before granting access to
   the artifact files. Capture the class order and warnings in the new run.
   The earlier two load-only calls remain spent.
2. Check the 1–36 residue canonical scope and membership of the dipeptides
   after right-padding with `X`. If any planned token is absent, preserve
   the input and exact refusal. Stop before scoring, with no substitution,
   truncation or alternative input. No experimental chemistry is projected.
3. Form the native reference matrix using the unchanged `w2v_emb_gen` function
   on the three padded views and the actual Word2Vec vocabulary. Run one
   historical-path probability batch. The three-row scope avoids the
   historical helper's one-row squeeze. The earlier synthetic test covers
   preservation of that dimension in PeptideMT.
4. Dispatch the same three unchanged occurrences through the configured
   assessment path. Reuse the verified ordered dipeptide layout. Assemble an
   independent matrix for the assessment path from the same native vectors
   and check the values against the reference before its one probability
   call. The test adapter receives the full two-column output and class order
   `[0, 1]`. Preserve the second column as the model-assigned score for class
   1, the CPP class declared by the notebook. Save no derived CPP label or
   operational threshold.
5. Read the saved `AssessmentSet` in a fresh engine-free process. Preserve
   the native batch results, complete occurrence-to-view mapping, exact
   runtime and model identity, raw scores, warnings, and started/completed
   counters. A refusal or interrupted batch retains its actual ledger.

The pass condition is a `(3, 7000)` matrix on both paths, with equal ordered
feature values, and two finite `(3, 2)` probability matrices with values
in `[0, 1]` and exact equality by occurrence and class. Original field
values and their order must replay exactly. Investigate disagreements
against the saved evidence without adding a post-hoc tolerance or replacing
the result.

### Proposed resource and call limits

| Operation | Maximum for the proposed run |
| --- | --- |
| Artifact loads | One Word2Vec and one SVC load in a single worker. |
| Feature construction | Two three-row matrices. |
| Probability calls | One three-row reference batch and one three-row assessment batch. Six scored rows total. |
| Replay | One reader process after worker exit. Zero model loads and zero predictions. |
| Execution | CPU 0, one numerical thread, 8 GiB available-host RAM reserve, 512 MiB sampled task RSS stop, 1 GiB worker address ceiling, 60 s wall, 30 s CPU and 8 MiB retained output. Verify resources at execution. |

This proposal adds no budget for a historical-runtime comparison, C1
repetition, input search, biological benchmarking, calibration, training,
GPU or publication. Preparation used the retained source and metadata only.
The pilot, inputs and limits await approval.

## Executed first CPU inference pilot

**2026-11-26. Technical parity passed.** The investigator directed continuation
of the frozen proposal. The two approved paths ran in one isolated Python
3.14.10 CPU worker with the historical `C=1.0` pair. The worker used the
[load-only configuration](#load-only-compatibility-check), a hash-verified
copy of the original embedding helper and a private configured assessment
adapter. PeptideMT, SMonitor and DepDigest used staged copies of the local
source. The shared development profile stayed intact.

The three planned occurrences were scored in their original order. All
seven required dipeptides were present. The historical helper and the
development adapter independently formed `(3, 7000)` matrices whose ordered
values and float32 bytes matched. Each then made one `predict_proba` call.
Both `(3, 2)` outputs were finite and in range. They matched exactly in
binary64 by occurrence and class. The configured assessment preserved both
source columns and exposed column 1 as the model-assigned CPP score. The
saved result contains no derived label or decision cutoff.

| Operation | Receipt |
| --- | --- |
| Deserialization | One completed load of each verified original file. |
| Feature construction | Two matrices of three rows each. |
| Classifier | Two completed probability batches, six scored rows in total. |
| Saved replay | Fresh engine-free reading reproduces the JSON byte-for-byte and preserves row assignments, scores, class order and provenance. Zero additional loads or predictions. |

The first model-free preflight stopped at an import of the isolation helper.
Staging the exact helper resolved the import, and the next preflight passed
using invented vectors and scores while both artifact paths remained
inaccessible. No received source or artifact was patched. The only native
run completed in 2.11 seconds with a sampled aggregate peak RSS of 223.3 MiB.
CPU 0 and one numerical thread were used. The ledger stayed within all
proposed limits. Re-reading the original files confirmed their hashes.

The SVC emitted the `InconsistentVersionWarning` for scikit-learn 1.0.2
to 1.9.1. Both probability paths ran under 1.9.1. This result receives
finite transport and result parity for the historical pair under that
runtime. Historical numerical equivalence, biological accuracy, calibration
and applicability to modified chemistry remain open. The three views
carry no experimental labels. C1's accepted evidence and spent allowances
retain their original scope.

The two-load and six-row ledger is spent. Private receipts retain source
and runtime identities, both model-free attempts, warnings, native scores,
the saved result and replay. Production integration and scientific
admission remain separate decisions.
