"""Generate the dashboard from immutable reports in three local checkouts."""

import argparse
import json
import re
import statistics
import subprocess
from pathlib import Path

SOURCES = {
    "schema": ("fhirschema-rs", "02819469e78b1d66a6dd159dd50ea01d3815574e"),
    "path": ("fhirpath-rs", "8cd915df74864c985ad587565c75410ea8279702"),
    "canonical": ("canonical-manager-rs", "67722925f09ad719471046cc5c82744d24bd6d2e"),
}


def source(project, file):
    _, revision = SOURCES[project]
    return subprocess.check_output(
        ["git", "-C", getattr(args, project), "show", f"{revision}:{file}"],
        text=True,
    )


def link(project, file, label):
    repo, revision = SOURCES[project]
    return f"[{label}](https://github.com/octofhir/{repo}/blob/{revision}/{file})"


def row(label, passed, failed, skipped):
    run = passed + failed
    return f"| {label} | {passed:,} | {failed:,} | {skipped:,} | {passed / run:.1%} |"


def validation():
    file = "docs/OFFICIAL_VALIDATION.md"
    text = source("schema", file)
    rows = []
    for version in ("R4", "R4B", "R5", "Total"):
        line = re.search(
            rf"^\| {version} \| (?:\d+ \| ){{4}}\d+ \|$", text, re.MULTILINE
        )
        run, agreed, left, right, skipped = map(
            int, re.findall(r"\d+", line[0].split("|", 2)[2])
        )
        if run != agreed + left + right:
            raise ValueError("Inconsistent validation counts")
        rows.append(row(link("schema", file, version), agreed, left + right, skipped))
    return "\n".join(rows)


def expressions():
    rows = []
    for version in ("R5", "R6"):
        file = f"TEST_COVERAGE_OFFICIAL_{version}.md"
        text = source("path", file)
        counts = dict(re.findall(r"^\| \*\*(.+?)\*\* \| (\d+) \|", text, re.MULTILINE))
        total, passed, failed, errors, skipped = (
            int(counts[k])
            for k in (
                "Total Individual Tests",
                "Passing Tests",
                "Failing Tests",
                "Error Tests",
                "Skipped Tests",
            )
        )
        if total != passed + failed + errors + skipped:
            raise ValueError("Inconsistent expression counts")
        rows.append(row(link("path", file, version), passed, failed + errors, skipped))
    return "\n".join(rows)


def render():
    warm = "benches/warm-validation/"
    reads = "benches/us-core/"
    data = json.loads(source("schema", warm + "results.json"))
    full = data["full"]
    size = len(full["paths"])
    batches = [
        x["rust"] / (size * data["passes_per_batch"] * 1000) for x in full["timed_ns"]
    ]
    median = statistics.median(batches)
    lookup = json.loads(source("canonical", reads + "reads-linux.json"))
    times = [x["rust"]["allMs"] for x in lookup["samples"]]
    ms = statistics.median(times)
    if (
        abs(median - full["summary"]["rust"]["median_us_per_resource"]) > 0.001
        or abs(ms - lookup["medians"]["rust"]["allMs"]) > 0.001
    ):
        raise ValueError("Stored summaries differ from the raw samples")
    return f"""# Conformance checks and benchmarks

These snapshots track separate workloads. Follow a release link to inspect
the source cases and exclusions. Each percentage excludes skipped checks.
There is no combined conformance score.

## FHIRSchema 0.4.1

Agreement means both verdicts accepted or both rejected the input. Diagnostics
can still differ. Reproduce with `just official-fhir-runner` in the linked
repository at the report revision.

| Suite | Agreed | Disagreed | Skipped | Agreement |
|---|---:|---:|---:|---:|
{validation()}

## FHIRPath

Failures include evaluation errors. The R6 row tracks the expression test
suite. It makes no claim of full R6 model support. Run `just test-official-r5`
or `just test-official-r6` at the linked revision.

| Suite | Passed | Failed or errored | Skipped | Pass rate |
|---|---:|---:|---:|---:|
{expressions()}

## Recorded performance

These are historical measurements of specific revisions. Use the linked
methods and raw samples to reproduce them on your hardware. Neither workload
includes server HTTP latency.

- **Warm R4 validation** at `{data["rust_source"][:7]}` on {data["cpu"]} measured
  **{median:.2f} µs per resource** across {len(batches)} timed batches. Each batch
  parsed and validated {size} small JSON fixtures {data["passes_per_batch"]} times.
  The figure is the median batch mean. It excludes startup and cannot predict
  latency for large Bundles or remote terminology calls.
  {link("schema", warm + "README.md", "Method")} · {link("schema", warm + "results.json", "Samples")}
- **Local canonical reads** at `{lookup["env"]["sha"][:7]}` on Linux
  ({lookup["env"]["cpu"]}) took **{ms:.2f} ms per complete pass** over 211 US
  Core 7.0.0 URLs using the default manager. This is the median of {len(times)}
  recorded rounds after the initial pass. Package installation is separate.
  {link("canonical", reads + "reads.md", "Method")} · {link("canonical", reads + "reads-linux.json", "Samples")}

## Refresh this page

Use Python 3.10 or later and full local checkouts containing the revisions in
[render.py](render.py). Run from the root of this repository.

```sh
python3 reports/render.py --schema ../fhirschema-rs --path ../fhirpath-rs \\
  --canonical ../canonical-manager-rs > dashboard.md
diff -u reports/README.md dashboard.md
```

To update a snapshot, change the revision in `SOURCES`, run the corresponding
suite, review any new skips, and regenerate this page.
"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for project in SOURCES:
        parser.add_argument(f"--{project}", type=Path, required=True)
    args = parser.parse_args()
    print(render(), end="")
