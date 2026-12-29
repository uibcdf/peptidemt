# One benchmark report from plan to results

**D79 · 2026-12-27.** The [development command](../devtools/benchmark_report.py)
presents the study, review of independence, coverage, descriptive contrasts,
computational costs and limitations together. The Markdown is for reading.
Keep the JSON and the original files to verify the complete report.

[Follow the tutorial](../docs/content/showcase/benchmark_report.md) ·
[Read the worked example](evidence/benchmark_report_example_2026_12_27.md) ·
[Benchmark guide](benchmarking_2026_12_27.md) ·
[Decisions](decisions.md)

## Try the example

```bash
python -m devtools.benchmark_report --example
python -m devtools.benchmark_report --example costs --archive-costs
```

The example uses invented inputs, labels, outputs and times. The second
command also appends the separately identified historical costs from
[D78](benchmark_cost_audit_2026_12_27.md). Read the example in this order.

1. **Independence.** The review finds a tuning use for C and seven gaps
   in the documentation. Reproducing the report preserves those findings.
2. **Coverage.** All nine occurrences pass for at least one method. Only
   one passes for all three. It has no measured label.
3. **Comparisons.** A/B has five shared occurrences and four included
   observations. A/C and B/C have two included observations each. The
   prior-use column describes the included observations. A/C includes
   the tuning record. B/C includes a record of unknown prior use. Read
   the [pair-specific denominators](benchmark_statistics_2026_12_27.md#compare-several-methods)
   before interpreting any difference.
4. **Cost.** Two recorded times sum to 3.75 s. One current time and two
   memory measurements are missing. Eight links reuse earlier records.
   The appendix's 21.46 s belongs to eight historical operations and
   contributes nothing to the example totals.

Try `--example xy` for an unavailable contrast or `--example abc` for
three methods without cost measurements. The example shortcut prepares
a matching plan in memory unless you supply one explicitly. It offers
no evidence of when a plan was fixed.

## Check a plan and replay a report

Use fresh output paths. These three commands exercise the complete workflow
on the example and produce the [worked report](evidence/benchmark_report_example_2026_12_27.md).

```bash
python -m devtools.benchmark_report --example costs --plan --json > plan.json
python -m devtools.benchmark_report --example costs --plan-report plan.json \
  --archive-costs --json > report.json
python -m devtools.benchmark_report --example costs --plan-report plan.json \
  --archive-costs --verify-report report.json
```

For an existing study, supply its [register](benchmarking_2026_12_27.md#what-the-study-records),
the empty planned assessment and the saved results separately. Run from
the development checkout. For example, the all-pairs form uses

```bash
python -m devtools.benchmark_report --study study.json --planned planned.json \
  --all-pairs --plan --json > plan.json
python -m devtools.benchmark_report --study study.json --planned planned.json \
  --all-pairs --plan-report plan.json --assessment completed.json --json > report.json
python -m devtools.benchmark_report --study study.json --planned planned.json \
  --all-pairs --plan-report plan.json --assessment completed.json --verify-report report.json
```

- Omit `--all-pairs` throughout for the D75 two-field mode. Use the same
  ordered runs and fields in both stages.
- Supply `--evidence` for the [documentary review](benchmark_reference_panel_2026_12_27.md#check-the-documentation-for-an-independent-benchmark).
  To check citations, also supply `--snapshot` and `--expected-snapshot-id`
  together. Repeat those options on replay. A review can reach
  `ready_for_review` while its cited records have yet to be checked.
- Use `--plan-report` with the complete D79 plan in JSON. The D75 or
  D76 plan digest alone leaves the independence evidence unbound.
  The reader checks the recomputed plan before opening the completed
  assessment path. A missing, changed or unrelated review stops replay.
- Use `--verify-report` on a plan or on results. The [shared verifier](../devtools/benchmark_replay.py)
  checks types, values, fields and list order. Formatting and object key
  order may change in report JSON. The study and assessment file hashes
  still identify exact bytes. A mismatch exits with status 2 before
  printing a report.
- Add `--archive-costs` only for results. This option verifies and appends
  the pinned [D78 summary](evidence/benchmark_cost_audit_2026_12_27.json).
  It never opens the private archive. [D78 replay](benchmark_cost_audit_2026_12_27.md#reproduce-the-audit)
  checks that separate chain of evidence.

## What the report preserves

The Python entry point `benchmark_report` takes the study and empty
assessment as bytes. For results, pass the saved JSON plan as
`expected_plan_bytes` and a path or bytes as `assessment`. Pass
`expected_report_bytes` to check an earlier report. Use `render_markdown`
on the returned dictionary for the readable version.

| JSON field in `peptidemt.dev.benchmark_report@1` | Interpretation |
| --- | --- |
| `stage`, `design` | Plan or results, study question, unit, endpoint, context and missing-data policy. |
| `independence` | The complete review of the planned panel, including unmeasured records, conflicts, gaps and any citation checks. |
| `comparison` | Original D75 or D76 report, with identities and declared reference use. Results include full coverage, exclusions, status, statistic and available backend identity. |
| `comparison.coverage.costs` | D77 operations and reuse from this assessment only. These appear once regardless of pair count. |
| `limitations` | Interpretation limits that apply to this report. A descriptive contrast can coexist with an unresolved or conflicting review. |
| `historical_costs` | Optional retrospective appendix with its own digest and scope. |

Both formats include study text, identifiers and source information.
Keep them under the same access controls as the original inputs. The
Markdown summarizes a subset of the JSON. It omits row-level reference
links and full operation digests. The reader runs no predictors and
makes no scientific admission or selection decision.

## Local verification

On 2026-12-27 the editable checkout at
`f2a0d160b8c7d7b42e03df7ce2535a23f46eab28` plus local changes passed
199 focused tests in `MolI_dev@3.14` on Linux with Python 3.14.10 and
scikit-learn 1.9.1. Ruff passed across the checkout.

```bash
python -m pytest --receptor=llm devtools/tests/test_benchmark_report.py tests/test_benchmark_sources.py devtools/tests/test_benchmark_independence.py devtools/tests/test_benchmark_study.py devtools/tests/test_benchmark_all_pairs.py devtools/tests/test_benchmark_comparison.py devtools/tests/test_benchmark_costs.py devtools/tests/test_benchmark_cost_audit.py devtools/tests/test_assessment_coverage.py devtools/tests/test_benchmark_statistics.py tests/test_reporting_protocol.py
```

The [first controls](../devtools/tests/test_benchmark_report.py) had one
incorrect expectation. A file from another study lacked the requested
run and failed before the declaration comparison. Separate checks now
cover missing runs and a changed bundle with the original run ID.
The [snapshot controls](../tests/test_benchmark_sources.py) reject
a different snapshot even when all 13 invented citations still resolve.
Another check reproduces the retained Markdown exactly.

Three fresh processes with different Python hash seeds generated the plan,
replayed the local example files and verified the resulting JSON using
the example shortcut. Including the final newline, the 7,826-byte plan
had SHA-256 `e7ba720bb489a14c039ce8a07554ed18e743c7e41994c6087fa6d42ec13f768c`.
The 40,571-byte results with the appendix had SHA-256
`35dc71fd6f2a27bb1fdb1feea6fc9456ebf8d679b745f2b58922ad34b06375ab`.

| File | SHA-256 |
| --- | --- |
| `devtools/benchmark_report.py` | `37ea4d4605fa5ae0a0dccefbb515e74487e96a2ca77843ba46abb24bd0ae3025` |
| `devtools/tests/test_benchmark_report.py` | `7d88432aa47fe8df8dcbb69494a18a0b55f229ea5bae2f26ede1651aede8df54` |
| `tests/test_benchmark_sources.py` | `f0f8087fa0aac5a86476f3798b14a94008e5c3a307894bd39c2e9cb8b20d9a1c` |
| `devguide/evidence/benchmark_report_example_2026_12_27.md` | `e58206c7acb4c2652eb24c6b30be55e5129e3d4683ccad8269edad7caee8ed3a` |

D49 checks ran serially on CPUs 0 and 1 with one numerical thread, a
40-second wall limit, a 20-second CPU limit per process, an 8 GiB address
space limit, an 8 GiB available-memory reserve and a 512 MiB sampled
aggregate RSS stop. The final regression run reached 231,342,080 bytes
including the supervisor. Scratch files were removed. Full Linux
validation and any new scientific benchmark remain separate.
