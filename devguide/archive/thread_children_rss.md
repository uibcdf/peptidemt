---
summary: Include thread-created subprocesses in aggregate RSS supervision.
issue: uibcdf/peptidemt#38
status: resolved
opened: 2026-11-06
closed: 2026-12-05
severity: medium
verification: reproduced
area: [execution, resources]
guard: devtools/tests/test_process_supervision.py::test_rss_includes_child_created_by_secondary_thread
normative:
blocked_by: []
supersedes: []
---

# Thread-created children are missing from process-tree RSS

## Forgejo verification and H4 disposition — 2026-12-05

The durable guard passed on main `84e14a4a1e002688fa4295cb7885cdb149b2923b`.
A separate control started a single artificial child from a secondary
thread and compared both current supervisors. The direct parent-plus-child
readings and `src/peptidemt/_hydramp_process.py` both reported
55,975,936 bytes. The historical H4 runner in
`devtools/hydramp_h4_qualification.py` omitted the child and reported
26,251,264 bytes. The current package path has the correction and the durable
regression guard.

The H4 driver belongs to the completed [finite qualification](../hydramp_h4_qualification.md).
Its remaining references are historical records and dedicated tests. Preserve
the driver, original executions, sampled receipts and spent budgets. Any newly
authorized work requiring process-tree RSS limits should use the maintained
supervisor. The open [Forgejo #10](https://git.uibcdf.org/MolI/peptidemt/issues/10)
record preserves migration continuity.

## What

The private Linux supervisor reads only the main task's `/proc` children file.
A subprocess created from a secondary thread is recorded under that creating
task, so its memory is omitted from the declared aggregate RSS scope. This is
confirmed during [D51 T0 receiving](../mdm2_t0_qualification.md).

## Evidence and correction

A real secondary thread starts one Python child retaining a 32 MiB bytearray.
Before correction, parent/child direct RSS is 93,974,528 bytes but `tree_rss`
returns 49,606,656. The guard fails with native pytest exit 1 and published
Pytest Receptor 1.2.2. All work is artificial process/resource checking, with no
molecular or learned provider.

The local correction reads every task's children list, tolerates a task vanishing
during traversal, and retains process deduplication and a single RSS contribution
per process. No dependency or public API changes are introduced. The real guard now passes after the correction. A separate selected run passes
15 tests: that guard, the existing timeout/output/host-memory/parent-death
process guards and the T0 artificial checks. The
[execution evidence](../evidence/mdm2_t0_execution.json) retains both outcomes.
At the time of that correction, delivery of the reviewed source and guard was
still pending.

Earlier receipts retain their exact sampled facts. Their native-build traversal
may have missed thread-created compiler children; a complete aggregate peak
must not be claimed retrospectively. The independently measured host-available
RAM guard still ran. This finding changes no scientific numerical result and
does not authorize rerunning an accepted scientific campaign.
