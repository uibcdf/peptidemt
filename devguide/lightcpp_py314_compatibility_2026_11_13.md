# LightCPPgen: D55 source-only Python 3.14 feasibility outcome

Status: **bounded native-source compatibility passed; pretrained qualification
pending**, 2026-11-13 local date. Owner context:
[PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[Authorization](evidence/lightcpp_py314_feasibility_authorization_2026_11_13.json) ·
[execution/preservation record](evidence/lightcpp_py314_feasibility_2026_11_13.json) ·
[earlier staged proposal](lightcpp_cpu_qualification_plan_2026_11_12.md).

The later [D56 passive artifact reception](lightcpp_artifact_receiving_2026_11_13.md) now receives exact original bytes and static metadata in separate custody. The D55 result below remains model-free and unchanged in scope; actual loading and predictions are still unqualified. The old acquisition-pending statements retain their dated D55 meaning.

The later [D57 actual load-only preflight](lightcpp_load_preflight_2026_11_13.md) now succeeds in the exact modern environment without source patches; its one deserialization and eleven native objects are separate evidence from D55. Prediction/parity/scientific acceptance remain pending.

## Outcome and authority

The investigator explicitly directs proceeding after the source-only Python 3.14
feasibility recommendation. D55 commissions this first compatibility stage:
receive a new isolated modern runtime, import the native code, inspect CLI help,
exercise synthetic native features and make only diagnosed compatibility fixes
if necessary. It does not commission model acquisition/loading, predictions,
anomaly fitting, training, optimization, GPU use or publication.

The selected native route runs **without source patches**. A persistent source
fork is therefore unnecessary for this result; it may become useful for later
diagnosed fixes. No remote fork, commit or push was made. This is a positive
technical result, not acceptance of LightCPPgen as an experimental CPP resource,
full upstream-package qualification or evidence that historical model objects
work with this stack.

## Source and received environment

Seven source/text-table files were received from immutable upstream commit
[`4834b0744bb70126e165968bfd110d252eead66a`](https://github.com/gabribg88/LightCPPgen/tree/4834b0744bb70126e165968bfd110d252eead66a),
verified against their Git blob identities and SHA-256 hashes, and retained in
separate pristine/candidate snapshots. They comprise the README, original
requirements, optimizer documentation/script, native `optimization.py`, `PAAC.txt`
and `Grantham.txt`. No bulk clone or model/training-data transfer occurred.
The native module SHA-256 is
`cb3e9cfeaccf29cf89ab41d755309714c0c96cdafe9f22c1486ffb987d4b0d50`;
the optimizer script SHA-256 is
`dc3d1672b524742b54844c1e5b8939a6f989a5a2a2d9e56eba2cccc66d9e2081`.

| Component | Locally received version |
| --- | --- |
| Python | 3.14.10, conda-forge |
| NumPy / pandas | 2.5.4 / 3.1.1 |
| SciPy / scikit-learn | 1.18.1 / 1.9.1 |
| Biopython | 1.88 |
| LightGBM | 4.7.0, inspected PyPI Linux wheel |
| peptides | 0.5.0, inspected PyPI wheel |
| narwhals | 2.28.0, conda-forge transitive dependency |

Native Mamba 2.10.0 created a task-owned prefix/cache using `--no-rc`, explicit
conda-forge and strict priority. The optional suite dependency-route generator
does not cover this unselected specialized scientific environment; no invented
member inventory/admission or SDK change was introduced. Forty-one exact Conda
package records, an explicit artifact list, fourteen Python distribution records,
selected executable/import hashes and original manager logs are retained locally.

The two installed PyPI wheels were verified against the exact official release
file hashes and inspected before an offline `--no-deps` installation. A third
reviewed `narwhals` wheel was downloaded unnecessarily: inspection of the solved
prefix showed Conda already provided the same version, and pip skipped it.
No solved dependency was replaced. `pip check` reports no broken requirements.
All eight examined scientific/support import origins are inside the new prefix.
The named shared development profile remains the routine PeptideMT environment.

## Executed controls and measured limits

The native probe passed **38 named assertions**, not 38 independent scientific
tests. Eight invented canonical sequence views of lengths 6, 8, 20, 40 and 128
produced eight one-row feature tables, plus two repeat controls: **ten vectors
total**, each with twenty finite fields in the native declared order. Native
column dtypes and scalar values were preserved separately from the test-only
floating numerical view. Two simple analytical checks cover K/R fraction and a
single gap-2 I/R pair; they do not independently validate all feature formulas.
Cached/fresh-instance repeats preserve values, dtypes and order exactly.

CLI `--help` exits successfully. Eight pure validation controls preserve the
native uppercase/whitespace behavior and initial methionine, and refuse short or
unsupported inputs. The scoring command itself was not invoked: its context
loads the model before validating input. No GA, legacy featurizer or notebook was
executed. No model score or peptide-function label was produced.

The probe blocked network access, model-like file opens, pickle deserialization,
NumPy asset loading and model construction/training paths; no blocked operation
was attempted. CPU affinity was CPU0. Inspected OpenMP/OpenBLAS pools reported
one thread, and the probe process had one OS thread. This finite observation
does not receive an actual model's saved thread configuration.

All six supervised operations passed on their first attempt. The environment
creation took 25.22 seconds and peaked at 389.3 MiB sampled aggregate RSS; the
native probe took **4.13 seconds and 193.0 MiB**. These are local measurements of
these operations, not model inference requirements or performance guarantees.
Every operation used CPU0, one numerical thread, a 2 GiB aggregate RSS stop,
8 GiB available-host reserve, 8 GiB virtual limit, 600 s wall/300 s CPU limits,
64 MiB output limit and 10 GiB task-disk cap. Detailed host/prefix data and native
logs stay in the ignored local receipt.

## Terms and scientific limitations

The exact [LightGBM 4.7.0](https://pypi.org/project/lightgbm/4.7.0/) wheel includes
an MIT notice. The exact [peptides 0.5.0](https://pypi.org/project/peptides/0.5.0/)
wheel retains a discrepancy: its License field contains GPLv3 while its license
classifier says MIT. Its metadata and all encountered notices are retained;
the discrepancy has not been cured by modernization. LightCPPgen's pinned README
declares MIT, with no standalone license or weight-specific notice in the earlier
inspected tree. Private receiving does not settle future distribution, weight or
training-data terms, and process isolation does not establish license compatibility.
No code, weights, dependency binaries or private receipts were published.

The current evidence says nothing about the distributed historical pickle's
actual type, deserialization compatibility, saved feature names, iteration policy,
prediction values or scientific applicability. No Python 3.11 reference comparison
was run. Numerical repeatability in one modern runtime is not cross-runtime
equivalence. The length controls do not establish a model applicability domain.
Cellular uptake, endosomal escape, cytosolic delivery, affinity and other peptide
functions remain distinct questions. A classification score is not a calibrated
probability or biological efficacy measurement.

## Preservation and next review

The active Git base is unchanged at the published checkpoint; the primary clone
remains clean. All 28 existing PeptideMT source files, 314 pre-existing evidence
JSON files, 502 shared-prefix Conda metadata records and the critical saved T1a
reference retain their initial hashes. Both seven-file provider snapshots remain
identical. Historical custody, original scientific receipts, accepted AMP/MDM2
resources and concurrent work are preserved. D54's 122 successful source controls
were not repeated; this stage changes no PeptideMT implementation.

Recommend reviewing **passive acquisition of the exact historical model artifact
next**, with original-byte custody, Git blob/file hash and terms recording and no
deserialization. Then propose a separate bounded preflight for actual object,
features, iteration and CPU configuration. Only after that review should the
native/consumer prediction comparison be commissioned with its own explicit call
ledger and reference strategy. The earlier six predictions remain unapproved.
Python 3.11 remains an optional reference/fallback, not a received requirement.
OpenCASTp is still pending in the global profile and is not needed here. BindingMT
providers and MolSysMT molecular preparation remain owner-team work. PeptideMT
continues to support family-extensible receiving rather than becoming CPP-specific.
