# Recorded costs of three archived studies

**D78 · 2026-12-27.** All eight recorded operations agree with the
times and sampled memory peaks in the four original reports at their
published precision. The [portable summary](evidence/benchmark_cost_audit_2026_12_27.json)
contains the counts and rounded values for each operation. The private
records remain in their original custody. This audit made zero provider
calls and changed no historical allowance.

| Historical source | Operations | Loads started | CPP rows | Conditional rows | Wall sum | Max sampled RSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Chu U2OS](cpp_chu_u2os_pilot_2026_11_28.md#execution-and-replay) | 3 | 5 | 15 | 0 | 6.88 s | 231.1 MiB |
| [BaggingCPP, original](cpp_baggingcpp_pilot_2026_11_27.md#execution-and-receiving) | 2 | 3 | 16 | 0 | 4.18 s | 226.1 MiB |
| [BaggingCPP, later CPP2Vec run](cpp2vec_experimental_acceptance_2026_11_27.md#execution-and-replay) | 1 | 2 | 8 | 0 | 2.80 s | 231.8 MiB |
| [Sanders](cpp_sanders_pilot_2026_11_26.md#execution-and-receiving) | 2 | 3 | 12 | 2 | 7.61 s | 226.2 MiB |
| **All eight operations** | **8** | **13** | **51** | **2** | **21.46 s** | **231.8 MiB** |

## Reading the totals

**Round at the end.** The first two BaggingCPP times display as 1.83 s
and 2.34 s. These sum to 4.17 s. Adding the original recorded seconds
and then rounding gives 4.18 s. The four displayed subtotals also add to
21.47 s. The overall sum uses the eight original times and rounds once
to 21.46 s. The JSON records both calculation orders as decimal strings
to preserve the displayed precision.

**Keep the original units of work.** Each operation was one supervised
native run. The BaggingCPP follow-up examined the same eight cases and
has its own receipt. The 51 CPP rows count repeated use of observations
across methods. The two auxiliary rows in Sanders belong to one existing
operation. Their individual time is unknown. All 13 load starts are
documented. Ten have an explicit completion record. The three LightCPPgen
runs completed successfully and have no separate load-completion field.

**Interpret costs within each study.** All eight samples include the
supervisor and its descendants. The table uses the largest sampled RSS
in each group, with 1 MiB equal to 1,048,576 bytes. Sampling can miss a
peak. The time sum excludes preparation, separate preflights and later
replay. These were single runs with different batch sizes and workloads.
The records establish neither typical latency nor a speed ranking.
This audit leaves the original scientific comparisons unchanged.

## Reproduce the audit

The [reader](../devtools/benchmark_cost_audit.py) uses the exact November
28 checkpoint in [shared development data](README.md#shared-development-data).
It checks the checkpoint hash, four receipt hashes, eight summaries and
eight observation files. In the BaggingCPP follow-up receipt, the saved
copy of the earlier note matches the original receipt. The revised note
matches the later receipt. Both notes contain the same operational rows.

For each operation the reader checks the three copies of the supervisor
record, the completed output counts, the closed ledger and the documented
figures. It rejects duplicate operation summaries. The [D77 accounting
code](../devtools/benchmark_costs.py) computes the totals directly from
supervisor records. The reader opens no saved assessments, model files or
per-row prediction tables. Each study retains its original identity.

From an authorized checkout, run the following command to reproduce the
complete JSON and check it against the retained summary.

```bash
python -m devtools.benchmark_cost_audit \
  --local-data /fast_data_2/MolI/peptidemt/local_data \
  --verify-report devguide/evidence/benchmark_cost_audit_2026_12_27.json
```

The command requires the pinned files and prints the checked summary on
success. A discrepancy stops it before output. Without the archive, the
[offline tests](../devtools/tests/test_benchmark_cost_audit.py) check the
tracked notes, the displayed values and invented records. Only the
archive can reproduce sums from the original precision.

## Local verification

On 2026-12-27 the editable Linux checkout based on
`f2a0d160b8c7d7b42e03df7ce2535a23f46eab28` plus local changes passed
95 focused tests in `MolI_dev@3.14` with Python 3.14.10.

```bash
python -m pytest --receptor=llm devtools/tests/test_benchmark_cost_audit.py devtools/tests/test_benchmark_costs.py devtools/tests/test_benchmark_all_pairs.py devtools/tests/test_benchmark_comparison.py devtools/tests/test_assessment_coverage.py tests/test_reporting_protocol.py
```

The archive check reproduced the 4,396-byte summary. The
[D77 synthetic report](benchmarking_2026_12_27.md#d77-local-verification)
retained its 29,964 bytes and SHA-256 after the addition of
`supervision_totals`. The table records the D78 file identities.

| File | SHA-256 |
| --- | --- |
| `devtools/benchmark_cost_audit.py` | `00749caad224dfcae395afc88a6056e25a65f4948c5d0cf591fc75ad0fc65f27` |
| `devtools/benchmark_costs.py` | `8e634047babeefd1e6969b1ec32b5b1bb8622e160a5cae4c8dcf3b95093b1837` |
| `devtools/tests/test_benchmark_cost_audit.py` | `ad92b49c73b7247d4dc76dc2a2491f5e963e826c43470e34df51e0687ca32e6c` |
| `devguide/evidence/benchmark_cost_audit_2026_12_27.json` | `24a3de8921070deb1cf00eabd0d10caccf97eeff7385adb1d2687d9179bd86bb` |

Serial D49 verification used CPUs 0 and 1, one numerical thread, a
40-second wall limit, a 20-second per-process CPU limit, 8 GiB of
available RAM in reserve, an 8 GiB address-space limit and a sampled
512 MiB aggregate RSS stop. The focused tests reached 230,690,816 bytes
including the supervisor. Ruff passed. Scratch files were removed. Full
Linux validation, scientific admission and controlled timing studies
remain separate.
