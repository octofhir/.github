# Conformance checks and benchmarks

These snapshots track separate workloads. Follow a release link to inspect
the source cases and exclusions. Each percentage excludes skipped checks.
There is no combined conformance score.

## FHIRSchema 0.4.1

Agreement means both verdicts accepted or both rejected the input. Diagnostics
can still differ. Reproduce with `just official-fhir-runner` in the linked
repository at the report revision.

| Suite | Agreed | Disagreed | Skipped | Agreement |
|---|---:|---:|---:|---:|
| [R4](https://github.com/octofhir/fhirschema-rs/blob/02819469e78b1d66a6dd159dd50ea01d3815574e/docs/OFFICIAL_VALIDATION.md) | 562 | 46 | 118 | 92.4% |
| [R4B](https://github.com/octofhir/fhirschema-rs/blob/02819469e78b1d66a6dd159dd50ea01d3815574e/docs/OFFICIAL_VALIDATION.md) | 7 | 1 | 1 | 87.5% |
| [R5](https://github.com/octofhir/fhirschema-rs/blob/02819469e78b1d66a6dd159dd50ea01d3815574e/docs/OFFICIAL_VALIDATION.md) | 278 | 33 | 32 | 89.4% |
| [Total](https://github.com/octofhir/fhirschema-rs/blob/02819469e78b1d66a6dd159dd50ea01d3815574e/docs/OFFICIAL_VALIDATION.md) | 847 | 80 | 151 | 91.4% |

## FHIRPath

Failures include evaluation errors. The R6 row tracks the expression test
suite. It makes no claim of full R6 model support. Run `just test-official-r5`
or `just test-official-r6` at the linked revision.

| Suite | Passed | Failed or errored | Skipped | Pass rate |
|---|---:|---:|---:|---:|
| [R5](https://github.com/octofhir/fhirpath-rs/blob/8cd915df74864c985ad587565c75410ea8279702/TEST_COVERAGE_OFFICIAL_R5.md) | 1,828 | 57 | 51 | 97.0% |
| [R6](https://github.com/octofhir/fhirpath-rs/blob/8cd915df74864c985ad587565c75410ea8279702/TEST_COVERAGE_OFFICIAL_R6.md) | 1,824 | 57 | 51 | 97.0% |

## Recorded performance

These are historical measurements of specific revisions. Use the linked
methods and raw samples to reproduce them on your hardware. Neither workload
includes server HTTP latency.

- **Warm R4 validation** at `fa0bbc2` on Apple M1 measured
  **27.69 µs per resource** across 12 timed batches. Each batch
  parsed and validated 12 small JSON fixtures 100 times.
  The figure is the median batch mean. It excludes startup and cannot predict
  latency for large Bundles or remote terminology calls.
  [Method](https://github.com/octofhir/fhirschema-rs/blob/02819469e78b1d66a6dd159dd50ea01d3815574e/benches/warm-validation/README.md) · [Samples](https://github.com/octofhir/fhirschema-rs/blob/02819469e78b1d66a6dd159dd50ea01d3815574e/benches/warm-validation/results.json)
- **Local canonical reads** at `f977471` on Linux
  (INTEL(R) XEON(R) PLATINUM 8573C) took **66.33 ms per complete pass** over 211 US
  Core 7.0.0 URLs using the default manager. This is the median of 14
  recorded rounds after the initial pass. Package installation is separate.
  [Method](https://github.com/octofhir/canonical-manager-rs/blob/67722925f09ad719471046cc5c82744d24bd6d2e/benches/us-core/reads.md) · [Samples](https://github.com/octofhir/canonical-manager-rs/blob/67722925f09ad719471046cc5c82744d24bd6d2e/benches/us-core/reads-linux.json)

## Refresh this page

Use Python 3.10 or later and full local checkouts containing the revisions in
[render.py](render.py). Run from the root of this repository.

```sh
python3 reports/render.py --schema ../fhirschema-rs --path ../fhirpath-rs \
  --canonical ../canonical-manager-rs > dashboard.md
diff -u reports/README.md dashboard.md
```

To update a snapshot, change the revision in `SOURCES`, run the corresponding
suite, review any new skips, and regenerate this page.
