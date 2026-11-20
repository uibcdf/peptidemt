# PerseuCPP F1: passive model-artifact receiving

Status: **D67 passive byte identity and bounded static metadata receiving
passed**, 2026-11-14 local date. Scientific capability home:
[PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[Authorization](evidence/perseucpp_F1_authorization_2026_11_14.json) ·
[Receiving record](evidence/perseucpp_F1_2026_11_14.json) ·
[Previous F0](perseucpp_F0_2026_11_14.md) ·
[Original source audit](perseucpp_readiness_2026_11_14.md).

## Scope and actual result

The investigator directs continuing after the concrete proposal to receive the
two pinned files, verify their identities and inspect metadata without loading
models. D67 commissions F1 only. Both public files now reside in new ignored,
read-only custody, separate from original source, the F0 candidate, saved results,
accepted resources and historical migration custody. No public provider/API or
scientific resource is admitted.

**Zero model/object deserializations, numeric-array reconstructions, native
feature vectors, predictions, training/fitting or GPU operations occur.** No
scientific engine is imported, environment installed/modified, artifact rewritten
or exported, source patched, campaign repeated, or publication/contact performed.
D59 and D63 remain exhausted. There is no scientific attribution from byte
receiving or static inspection.

## Exact artifact identities

Provider source:
[goalmeida05/PERSEU at `e838b63`](https://github.com/goalmeida05/PERSEU/tree/e838b63fdb8125ac155048e75ef7df00b03e059b).
The commit identifies tree `b4b76b90cec1a33a9deff3400d3b14d0c6c833b5`.
The bounded receiving uses the exact root paths, not a floating branch or an
alternative model copied under another name.

| Root file | Bytes | Expected and received Git blob SHA-1 | Independently computed SHA-256 |
| --- | --- | --- | --- |
| `PERSEU-MODEL.pkl` | 5,636,198 | `5a2c6e40648dee9697068a430f340c8371097b48` | `66a5b3623c23bcb7fe09f023994b33853d29959e4f7aab27c1a9d35871c3e1f6` |
| `PERSEU-Efficiency.pkl` | 542,820 | `c0d38ba40272950f4d6913fc147ebb6049160ebd` | `3aa99f8cb7ca7ad377882268559475f309e91b2fe0937b18307d65629a716135` |

Exactly **6,179,018 bytes** are received. Exact-length guards, Git blob hashes
and independent SHA-256 pass; both files have mode `0444`. The same efficiency
blob also appears under `PERFORMANCE/Efficiency/` in the pinned tree; it is not a
third model and is not downloaded again. Git identity establishes the selected
bytes, not scientific acceptance, provenance completeness or redistribution terms.

The GitHub connector supplies commit/tree metadata but documents no binary
fetch support. Two direct HTTPS raw downloads fixed to the same commit therefore
receive the bytes, sequentially and without credentials. HTTP status, public
URLs, byte counts, digests and failure/limit facts remain in the private receipt.

## Static observations and interpretation limits

The standard-library `pickletools.genops` iterator scans the opcode streams;
no pickle virtual machine, `load`, `loads`, object constructor, model importer
or NumPy array loader is invoked. Deserialization entry points are disabled;
scientific imports, network and subprocesses are blocked in the static worker.
Only bounded literal/string-memo metadata is retained; numeric byte payloads
remain opaque. Python documents this distinction between disassembly and
execution. [Python pickletools](https://docs.python.org/3.14/library/pickletools.html).

| Static evidence | Classification file | Efficiency file |
| --- | --- | --- |
| First class reference | `sklearn.ensemble._forest.ExtraTreesClassifier` | Same |
| Recorded `_sklearn_version` string | `1.4.2` | `1.4.2` |
| Declared `n_estimators` literal | 100 | 100 |
| Declared `n_features_in_` literal | 546 | 5 |
| Feature-name string tokens | Exactly the 546 source `top_features` entries in order after excluding `seq` and `label` | `normnC`, `normnH`, `normnN`, `normnO`, `normnS` in that order |
| Pickle protocol | 4 | 4 |
| Scanned opcodes | 17,783 | 16,646 |
| Trailing bytes after `STOP` | 0 | 0 |

Both streams contain seven statically resolved global-reference sites: the
forest class, its ExtraTree/Tree classes, and NumPy reconstruction, scalar,
ndarray and dtype references. This is a bounded inventory of these two streams,
not a general pickle safety proof. Recorded literals are not live object
attributes; in particular, the scan does not independently count reconstructed
trees, decode `classes_`, establish the positive probability column, or validate
numeric node/value arrays. A complete stream and expected class names do not
establish compatibility or trust.

The feature-name comparison uses only literal source lists and saved static
string positions. **Names and order now agree with the pinned source; descriptor
values and scientific meanings remain unqualified.** The earlier offset,
grouping, normalization, file-reader and chemistry limitations are not repaired
or waived. No real descriptor is calculated to obtain this agreement.

There is a consequential constraint on efficiency: the five visible inputs are
C/H/N/O/S atom-count fractions. In the pinned source's formulas at lines 620–637,
the counts receive a length-dependent water correction and normalization by
total counted atoms. **At fixed canonical composition, residue permutation alone
leaves this view unchanged.** If two such sequences both pass CPP gating, this
second-stage view supplies no sequence-order distinction. This is an inference
from the source/formulas and selected feature names, not a model evaluation or
experimental claim. It neither characterizes cytosolic delivery nor represents
explicit caps, stereochemistry, other modifications or full chemical identity.
The first CPP stage has a different, richer representation.
[Exact native source](https://github.com/goalmeida05/PERSEU/blob/e838b63fdb8125ac155048e75ef7df00b03e059b/PERSEUcpp.py#L620).

## Runtime implications

The inspected legacy shared Python 3.14 profile records scikit-learn **1.9.1**
in installed distribution metadata; F1 does not import it. The models record
**1.4.2**. A solver-successful newer environment or a successful future load
would not establish equivalence: scikit-learn explicitly does not support
cross-version persistence. Its official version history lists the 1.4 series
with Python **3.9–3.12**, rather than 3.14.
[Persistence policy](https://scikit-learn.org/stable/model_persistence.html#security-maintainability-limitations),
[support history](https://scikit-learn.org/stable/install.html).

The recorded sklearn string does not recover the original Python, NumPy,
SciPy, pandas, BioPython, joblib or threadpoolctl versions. Published minimum
requirements are not the training environment's actual lock. The original
requirements/README ambiguity and unresolved code/model/data permission
questions remain open. The canonical guide's ongoing development-prefix
migration is also independent: F1 uses the already authorized interpreter for
stdlib-only receiving and changes neither shared prefix nor owner environment.
No new environment or public Python compatibility claim is made.

## Resources, checks and preservation

The declared envelope is serial CPU0/one thread, 512 MiB sampled aggregate
controller/worker RSS, at least 8 GiB available host RAM, 8 GiB virtual address
space, 120 s wall/60 s CPU per job and 16 MiB total retained task artifacts.
Downloads have exact per-file byte guards; opcode/string scans have separate
finite count and text bounds. Detailed destination inventory stays local.

| Measured local operation | Wall time | Peak sampled aggregate RSS |
| --- | --- | --- |
| Two-file passive receiving | 1.29 s | 45.5 MiB |
| Two-stream static inspection | 0.36 s | 43.3 MiB |

These are byte/metadata costs, not estimator loading, native feature or prediction
resource estimates. No resource breach or scientific operation occurs. Follow-up
interpretation reads only the saved metadata/source literals, without reopening
models. No package test or scientific campaign is repeated for this documentary
phase. JSON/link/whitespace/index checks and passive preservation checks cover
the actual changes; they do not imply CI or installed-engine qualification.

All production/test source, both F0 development files, original native source,
F0 candidate/results, accepted resources, runtimes and original receipts remain
unchanged. New paths and observed environment metadata belong in the new local
relocation/receiving record. Historical receipt paths and contents are preserved;
active work stays uncommitted and the primary clone stays clean at the published
checkpoint. OpenCASTp remains pending globally and unrelated to this static work.

## Later D68 route disposition — 2026-11-14

D68 [creates and tests the modern PerseuCPP local Git fork](perseucpp_py314_fork_2026_11_14.md) following the investigator preference for Python 3.14 now; a historical environment is not a prerequisite. Exact original models load on Python 3.14.10/sklearn 1.9.1. Original descriptors and inference complete one four-row CPP batch and the two-positive-row efficiency batch without retraining, model conversion, scientific patches, GPU or environment changes. All twelve original function definitions remain byte-identical; only the interactive tail is guarded. A first native attempt fails on the controller temporary-path guard; a diagnosed short-path retry passes, preserving both spent attempts and all version/resource warnings. This is finite modern technical feasibility, not historical equivalence, independent accuracy, calibrated uptake or scientific resource admission. Original source/models/F0/F1/accepted resources/environments and exhausted ledgers stay intact. Next review modern native receiving/adapter obligations; historical comparison is optional for a concrete later question. The original phase below retains its dated scope/receipt. The investigator explicitly supersedes historical-reference-first as immediate work; no historical environment is installed and no earlier zero-call authorization is relabelled as model authority.

## Recommended next discussion, not commissioned execution

The next question is **which isolated reference/runtime route to receive before
any model load**, while maintaining PeptideMT's Python 3.14 development direction:

| Route for review | What it could establish | Remaining limits |
| --- | --- | --- |
| Separate historical reference worker, e.g. Python 3.12 with sklearn 1.4.2 | Avoid the known sklearn-version mismatch and provide a candidate native reference boundary | Full original dependency lock remains unknown. Resolve a justified recipe and receive imports/closure/origins model-free first. An older-interpreter worker needs the documented bounded compatibility exception; it is not a downgrade of PeptideMT or a received original environment. |
| Separate modern Python 3.14 compatibility candidate | Eventually test whether a modern consumer can faithfully receive/use the exact artifacts | Cross-version loading is unsupported. A technical load result alone supplies no prediction equivalence; original reference and later independently bounded feature/numerical comparisons would still be required. |

Recommend first a documentary recipe/terms/trust and exception review for the
historical reference, keeping the modern route separately identified. Do not
change the shared profile, retrain to bypass old artifacts, silently migrate or
convert the pickle, or treat either route as accepted because it is feasible in
principle. A future load-only proposal must freeze source, exact bytes, runtime,
class/feature/positive-column obligations, warning/failure handling and bounded
resource/attempt accounting before execution. **F1 authorizes zero loads or
predictions.** No older runtime is installed or exception accepted here.

After that review, receive an approved isolated worker model-free. Real loading,
native feature qualification, prediction receiving, scientific admission and any
selection utility retain their own distinct questions and scope. The already
requested GraphCPP documentary track can continue independently. MolSysMT owns
general molecular/sequence transport, BindingMT owns complex providers, and
PeptideMT retains its scientific question, orchestration and interpretation.
