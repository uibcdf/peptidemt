# LightCPPgen: D56 passive artifact receiving and proposed load-only preflight

Status: **D56 artifact received and later D57 loading passed; predictions and
scientific CPP acceptance remain pending**, updated 2026-11-13 local date. Owner context:
[PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[D56 authorization](evidence/lightcpp_artifact_authorization_2026_11_13.json) ·
[receiving record](evidence/lightcpp_artifact_receiving_2026_11_13.json) ·
[D55 model-free compatibility](lightcpp_py314_compatibility_2026_11_13.md).

## Later D57 disposition — 2026-11-13

D57 completes the [one-attempt LightCPPgen load-only preflight](lightcpp_load_preflight_2026_11_13.md) under Python 3.14.10, without warnings or source patches. The original mapping constructs ten CV Boosters plus one refit Booster. The unchanged native CLI selects refit_model and top-level best_iteration=547, despite the refit containing 601 trees; its twenty feature names match the native source. Forty-four metadata/identity assertions pass, with zero feature calculations or predictions. This receives exact-artifact loading, not native/consumer parity or scientific CPP acceptance. Original evidence, environments and concurrent work are preserved; the later six predictions remain unapproved. The original D56 proposal was preserved before this update; passive-only boundaries below retain D56 scope.

## Authority, result and custody

The investigator directs continuing immediately after the recommendation to
receive the exact historical artifact passively, before any deserialization.
D56 commissions that next stage: unchanged-byte acquisition, identity/terms
recording and bounded static inspection. It does not authorize object loading,
predictions, training, anomaly fitting, GA, GPU, source/environment changes,
publication or author contact. It supplies no CPP scientific acceptance.
The proposed preflight below is concrete for review and remains uncommissioned.

One original `models/LightCPP_20.pickle` was received into new ignored private
custody, separate from D55's pristine/candidate source snapshots. Its identity is:

| Identity | Received value |
| --- | --- |
| Source commit | [`4834b0744bb70126e165968bfd110d252eead66a`](https://github.com/gabribg88/LightCPPgen/tree/4834b0744bb70126e165968bfd110d252eead66a) |
| Model introduction | [`3db2bc70b0a8276c8e6d52e6a5f9f91411dfd7cf`](https://github.com/gabribg88/LightCPPgen/commit/3db2bc70b0a8276c8e6d52e6a5f9f91411dfd7cf), 2024-08-09 |
| Bytes | 2,263,608; matches the pinned Git tree |
| Git blob SHA-1 | `ceadadec06f641a3fddcb0e03276e108fcca4705`; matches the pinned tree |
| Locally measured SHA-256 | `496583aca6d0237179cfb58e7f78331785c8aa3538ce0c77c233e785f8fe7799` |

The SHA-256 is the first measured local fingerprint, rather than an independently
published expected digest. The independent comparison here is the pinned Git blob
and size. The original received file is read-only, with original bytes retained;
no scientific object was reconstructed or model text installed into an engine.
No training data or second artifact was acquired. GitHub's text connector rejected
the binary-file surface; the bounded receiver used the raw immutable URL, refused
redirects, limited bytes and verified identity before accepting the file.

The refreshed repository default branch is `master`, still at the pinned commit;
an initial `main` lookup failed and is retained as a diagnosed lookup error.
The [original model-access issue #1](https://github.com/gabribg88/LightCPPgen/issues/1)
remains open, with six historical comments. The author's release/inference replies
support provenance and intended use; they do not settle separate model terms,
the training runtime or scientific qualification. The pinned README's MIT
declaration and optimizer documentation are retained beside the receipt. The
earlier absence of a standalone/model-specific notice, training-data terms and
the `peptides` GPLv3-text/MIT-classifier discrepancy remain unresolved for future
distribution. No external comment/contact or redistribution occurred.

## Static observations, with their limits

A single bounded stdlib `pickletools` pass inspected **1,808 opcodes**, protocol 5,
and a final STOP at the end of the file. No Unpickler, referenced callable,
scientific import, model construction or prediction was invoked. This is metadata
inspection, not proof that unpickling is safe or works in the modern runtime.

The stream contains eleven serialized tree-model text strings. Every inspected
header lists the same twenty feature names, in the same order, as the native
`Featurizer` source, extracted with AST inspection rather than executing it.
All eleven report a binary objective, CPU device and saved `num_threads=16`.
Ten text blocks declare `num_iterations=100000`; one declares 601. These saved
settings do not establish actual tree counts, the selected prediction iteration
or the top-level `best_iteration` value. `version=v4` is a model-format label,
not proof of the exact LightGBM package version used for training.

Lexical references include `lightgbm.engine.CVBooster`, `lightgbm.basic.Booster`,
collection constructors and a historical `numpy.core.multiarray` scalar path;
`refit_model` and `best_iteration` string literals occur. Eleven text blocks are
consistent with CV/refit material, but no actual mapping, object count/type or
selected model is received by these observations. Some global-reference hints
depend on memo reuse; the scan is deliberately not a general pickle interpreter.

Read-only inspection of the installed LightGBM 4.7.0 source confirms that
`Booster.__setstate__` calls native `LGBM_BoosterLoadModelFromString` during
deserialization. Loading the pickle can therefore construct multiple native
models before the refit object is selected. The NumPy 2.5.4 compatibility source
exports the historical scalar path, supporting a compatibility hypothesis rather
than an actual successful load. Exact inspected provider-source hashes stay local.

## Proposed next stage: one load-only preflight

**Later commissioned under D57 and executed successfully.** The [D57 outcome](lightcpp_load_preflight_2026_11_13.md) records the actual single load, native objects and 547-iteration policy. The original proposal below is preserved with its D56 review meaning; D56 itself did not authorize loading.

| Contract | Concrete proposal |
| --- | --- |
| Question | Can this exact historical artifact be reconstructed in the received Python 3.14.10 stack, and does its actual selected object support the native 20-feature/iteration contract? |
| Inputs | The read-only artifact SHA-256 above; exact D55 environment/source identities. No peptide input, feature calculation, training FASTA or new dependency is needed. |
| Opportunity ledger | One initial deserialization attempt in one fresh supervised worker; zero predictions, warm-ups, anomaly fits or training calls. Count every constructed object and any failure. A diagnosed retry must have its own retained declaration under the eventual approved scope and D49; no automatic second loader or fallback. |
| Before imports/loading | CPU0 affinity; `OMP_NUM_THREADS=1`, `OMP_THREAD_LIMIT=1`, BLAS/other numerical thread limits, GPU hidden; network and prediction/training paths blocked. Verify artifact/source/environment identities first. Affinity alone does not limit the saved OpenMP configuration. |
| Deserialization boundary | Constrain class resolution to the reviewed LightGBM/collection/NumPy references, fail on unexpected globals and retain actual resolution attempts. Do not pretend this replaces provenance review or is a complete sandbox. No engine or artifact substitution. |
| Actual structure | Record top-level type and keys, native scalar types, CV/refit objects and unique native handles. Verify rather than infer which object the upstream CLI selects. Preserve additional fields; do not silently discard or reassign them. |
| Feature contract | Require the selected actual Booster's twenty feature names/order to agree with the pinned native source. Retain any discrepancy as a failure; do not reorder fields or alter weights. |
| Iteration contract | Inspect top-level and model iteration fields and actual model/tree metadata. Preserve the upstream `refit_model` and `best_iteration` selection rules; no full-tree or CV-average replacement. Unsupported objects must stop before the helper's unsupported-type zero can be interpreted as a score. |
| Resource inspection | Record actual loaded pools, OS-thread observations, RSS and native warnings. Do not rebuild the model or call `reset_parameter` merely to make the initial load pass. Future prediction thread settings must be explicit and identical for direct-native and consumer routes. |
| Proposed envelope | Serial CPU0/one numerical thread; 512 MiB sampled aggregate supervisor/worker RSS stop, 8 GiB available-host reserve, 8 GiB virtual ceiling, 120 s wall/60 s CPU, 16 MiB retained output. These are proposed stop limits, not measured loading requirements. Stop on breach without enlarging silently. |
| Outputs | A metadata-only technical receipt, exact identities, actual type/feature/iteration findings, class resolutions, warnings/failures and resource measurements. No score, converted model, exported weights or scientific acceptance. |

The first attempt should use the complete original artifact. Extracting only the
refit text, using another serialization or a Python 3.11 worker would be separate
diagnosed routes, not silent retries of an unchanged reference. A successful load
would receive technical compatibility only; it would not qualify prediction
parity, a PeptideMT live adapter, calibration, applicability or useful CPP design.

The later **six predictions remain unapproved**. Same-runtime direct-native versus
consumer parity and cross-runtime numerical comparison answer different questions:
the former's proposed three-plus-three calls do not include a third historical
reference execution. Choose the reference strategy and full call ledger before
commissioning either comparison. No accepted AMP/MDM2 check is repeated for this.

## Measurements, preservation and checkpoint

Reception took 1.59 seconds with 47.3 MiB peak sampled aggregate RSS; static
inspection took 0.31 seconds with 42.1 MiB. Both passed on their first execution
under the declared conservative CPU/RAM/output limits. These measurements apply
to byte reception/static inspection, not inference or object loading. Detailed
host paths, load/memory/disk readings and native logs remain in ignored custody.

All 28 PeptideMT source files, 316 pre-existing evidence JSON files, 502 shared
Conda metadata records, 41 D55 Conda records, nine selected D55 executable/import
files and all 82 D55 receipt files retain their initial identities. The original
T1a saved reference is unchanged and the primary clone remains clean. Historical
custody and current uncommitted work are preserved. No environment migration,
shared-prefix repair or source patch was performed. The canonical guide was read;
its generated local copy was not manually changed.

PeptideMT still owns the peptide question, receiving/orchestration and
interpretation. Native trained feature/model behavior remains with the provider;
this private receiving helper creates no public generic model manager or engine
adapter. Runtime-boundary tools and attribution need their actual review when a
live consumer is commissioned. OpenCASTp remains pending in the global profile
and is unnecessary for this work. MolSysMT preparation and BindingMT providers
remain separate owner-team work. The next concrete review is the zero-prediction
load-only preflight above.
