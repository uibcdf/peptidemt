# LightCPPgen: D64 child cache and diagnostic receiving

Status: **source correction and model-free controls delivered**, 2026-11-14.
Owner: [PeptideMT #33](https://github.com/uibcdf/peptidemt/issues/33).
[Authorization](evidence/lightcpp_worker_hygiene_authorization_2026_11_14.json) ·
[Implementation/check record](evidence/lightcpp_worker_hygiene_2026_11_14.json) ·
[D63 numerical case and original findings](lightcpp_installed_adapter_qualification_2026_11_14.md).

## Later portfolio continuation — 2026-11-14

The [PerseuCPP readiness audit](perseucpp_readiness_2026_11_14.md) completes the next documentary review without changing D64 code or receiving another runtime. It proposes a model-free owner/control-flow pilot; no additional model or integration is admitted.

## Commission and delivered behavior

The investigator directs continuing after D63's concrete model-free process-hygiene
next step. D64 corrects the LightCPPgen child launch, receives bounded native
streams/failure traces and verifies the existing supervisor's compatibility.
There are **zero model deserializations, predictions, scientific feature vectors,
GPU operations or new scientific input/acceptance decisions**. D59/D63 remain
exhausted; original D63 outputs and generated-cache evidence are preserved.

The revised launch uses `python -I -B -m peptidemt._lightcpp_worker`. The explicit
`-B` prevents import bytecode writes even though isolated mode ignores inherited
Python environment settings. This follows the official Python 3.14
[command-line contract](https://docs.python.org/3.14/using/cmdline.html#cmdoption-B)
and [isolated-mode behavior](https://docs.python.org/3.14/using/cmdline.html#cmdoption-I).
It prevents the observed source-adjacent `.pyc` writes while preserving the
original native source.

The existing private process supervisor accepts optional caller-owned stdout/stderr
file handles. Its default remains discarded output, preserving other consumers.
The LightCPPgen controller alone opts into two task-local files, inside the
already supervised output directory. Native failure handling also prints the
caught traceback to stderr while retaining its existing structured failure/state
and native CSV behavior. Startup/uncaught child errors can now be received through
stderr even when no response file exists.

No feature function, model selection, iteration, scientific input/view mapping,
threshold, profile/envelope version or native scoring policy changes. Original
refit/547/twenty-feature/no-anomaly contracts and the separate legacy AMP routes
remain intact. The change extends PeptideMT's existing private execution helper;
it introduces no new public suite tool, engine or dependency.

## Diagnostic data and limits

For an invoked worker, run details receive a detached `diagnostics` mapping:

- Process start, return code and supervisor termination facts.
- Separate stdout/stderr byte counts and retained-prefix lengths.
- Exact retained bytes encoded as base64, with an explicitly derived UTF-8 text
  view using replacement for invalid sequences.
- A per-stream `truncated` flag and the actual retention ceiling.

Each stream retains at most `min(64 KiB, max_output_bytes)`. Total bytes are
observed before temporary files are removed. The raw base64 payload preserves
invalid UTF-8/NUL bytes; the readable text is not presented as a lossless source.
A killed or truncated transcript is not evidence of warning-free native execution.
Absent diagnostics in older/saved runs are not invented or retroactively filled.

Stream files count toward the existing sampled aggregate output guard. Sampling
can permit an overshoot before stopping a noisy child; bounded prefix reading
prevents that overshoot from becoming an unbounded result/memory allocation.
This is neither unlimited log retention nor a hard real-time disk-write quota.
Diagnostics may contain local paths/native input details and stay with the private
result; this work publishes no transcript or raw attachment.

## Executed verification and diagnosed attempts

Four new model-free regression cases fail against the original implementation for
the expected cache/stream reasons. After the correction, all **159 distinct selected
cases have current passing evidence**. This is the union of retained successes and
a focused diagnosed retry, not a claim that the first broad invocation passed.

| Question | Actual check |
| --- | --- |
| Source custody | A real isolated Python child imports an invented native module using the actual launch flags; its source inventory stays byte-identical and no `__pycache__` appears. The child is an explicit stand-in, not a model/provider qualification. |
| Native diagnostics | Real child stdout/stderr include invalid UTF-8 and a Python warning; exact bytes and the warning survive the common saved-result roundtrip. |
| Bound and failure | A controlled failed-worker response retains only a 64 KiB stdout prefix, complete short stderr and the original zero-model/spent-state facts; truncation is explicit. |
| Resource stop | A real child writes to both requested streams and crosses the file-output ceiling; the existing guard stops it and retains the written stream data. |
| Actual installed layout | The existing temporary installed-worker preflight now receives a real traceback before any model/context load; its copied current source matches the controller. |
| Compatibility | Common/profile/native CSV/legacy input/saved-reader controls pass, as do RSS accounting, timeout/output/host guards and parent-death process cleanup. |

The first broad run retains **158 passes and one failure**. That unchanged
parent-death fixture requests CPU0/1, while the D64 broad run inherits CPU0 only;
`configure_child` correctly refuses the requested affinity expansion. A recorded
fresh two-test run on CPU0/1, still one numerical thread with the same memory/
time controls, passes. It reruns only the unresolved fixture and the stream test
after removing a sampling race by writing short stderr before large stdout.
No successful scientific case or model is repeated. Initial/fixed import-order
lint findings are also retained. Final full-repository Ruff lint/format pass.

## Measured resources and scope

The bounded source checks use CPU0, one numerical thread, a 512 MiB sampled
aggregate supervisor/worker RSS stop, 8 GiB available-host reserve and virtual
ceiling, 180 s wall/120 s CPU. The diagnosed affinity test uses CPU0/1. The
192 MiB test-file allowance covers the already understood Python 3.14 venv
fixture's interpreter copies; it supplies no model-output budget.

| Operation | Wall time | Peak sampled aggregate RSS |
| --- | --- | --- |
| Four original-implementation regression failures | 0.99 s | 90.0 MiB |
| Broad model-free suite, including diagnosed fixture failure | 6.71 s | 175.8 MiB |
| Focused two-test affinity/stream retry | 1.03 s | 113.4 MiB |

No resource limit is breached. These measurements are technical test costs, not
prediction latency or a scientific throughput comparison. Detailed host inventory
and native/synthetic logs remain local. OpenCASTp stays pending globally and is
irrelevant to this route.

## Receiving status and preservation

D64 changes three PeptideMT source files and two test files, with guarded original
copies/hashes. All other source/tests, prior evidence, original native/model files,
historical T1a reference, shared/runtime metadata and D55-D63 receipts are preserved.
The D63 two-cache archive remains intact. Existing environments are unchanged;
the installed-layout test creates its own temporary prefix. No source commit/push,
package/release, public issue/comment or third-party contact is produced.
The existing #33 route retains the local finding and implementation evidence;
there is no new counterfeit queued issue or disclosure of private data.

The **frozen D62 worker remains unchanged**. D63's numerical qualification identifies
its original D61/D62 code, not this revised source by inheritance. D64 provides
source/stand-in controls and a temporary matching installed-layout preflight;
it does not receive a new complete scientific worker or execute a real model.
The identity guard deliberately rejects an updated host paired with older worker
source. Receive a matching candidate worker model-free before any future use;
do not overwrite the qualified D62 prefix or rerun accepted scores automatically.

## Next step

The source-cache and diagnostic correction is now implemented and has finite
model-free evidence. Continue the already requested [heterogeneous CPP portfolio
review](cpp_ml_portfolio_review_2026_11_13.md) with **PerseuCPP source, terms,
artifacts, preprocessing and output-contract readiness**. That documentary audit
is already within the portfolio request. Its findings precede any additional
admission, provider patch/fork, engine installation, adapter or inference decision.
Preserve other peptide functions, current chemistry unknowns, owner boundaries
and independent MolSysMT/BindingMT receiving conditions.
