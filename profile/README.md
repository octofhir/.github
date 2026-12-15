<p align="center">
  <img src="https://raw.githubusercontent.com/octofhir/.github/main/profile/banner.png" alt="OctoFHIR" width="100%">
</p>

<p align="center">
  <a href="https://octofhir.com/try/"><b>Browser playground</b></a> ·
  <a href="https://github.com/octofhir/fhir-toolbox/tree/main/cli">CLI</a> ·
  <a href="https://github.com/octofhir/niten#quick-start">Niten profile editor</a> ·
  <a href="https://octofhir.github.io/server-rs/getting-started/">Run the server</a> ·
  <a href="https://fhir.octofhir.com/ui/">Server demo</a> ·
  <a href="#project-directory">Project directory</a>
</p>

**OctoFHIR builds open-source tools for working with FHIR data.** Design profiles,
validate resources, query a PostgreSQL-backed FHIR server or embed individual
engines in Rust and JavaScript applications.

## Check your first Patient

Install the [OctoFHIR CLI](https://github.com/octofhir/fhir-toolbox/tree/main/cli)
with Homebrew on macOS or Linux, or download a [native archive for Windows, macOS or Linux](https://github.com/octofhir/fhir-toolbox/releases/tag/cli-v0.1.0).
After installation, the following check runs locally against the built-in R4 definitions.

```sh
brew install octofhir/tap/octofhir
printf '%s\n' '{"resourceType":"Patient","name":[{"given":["Ada"]}]}' | octofhir --offline validate -
```

[Try the full Patient walkthrough](https://github.com/octofhir/.github/tree/main/examples/patient-r4).
See why a resource can pass base R4 and fail a local profile, extract a name with
FHIRPath, or run the same check in [GitHub Actions](https://github.com/octofhir/.github/blob/main/.github/workflows/patient-r4.yml).

## Start with a task

Edit a synthetic example in the browser, then copy the JavaScript into your application.

[Query a Patient with FHIRPath](https://octofhir.com/try/#fhirpath) ·
[Validate R4 JSON](https://octofhir.com/try/#validate) ·
[Build a SQL on FHIR view](https://octofhir.com/try/#view) ·
[Convert UCUM units](https://octofhir.com/try/#units)

| I want to | Start here |
| --- | --- |
| Embed a single Rust engine | [FHIRPath](https://github.com/octofhir/fhirpath-rs#library) · [SQL on FHIR](https://github.com/octofhir/sof#library) · [UCUM](https://github.com/octofhir/ucum-rs#readme) |
| Use FHIR from Node.js | [Validate an R4 Patient, query it with FHIRPath and produce a SQL on FHIR row](https://github.com/octofhir/.github/tree/main/examples/patient-r4) |
| Derive a profile from an implementation guide | [Browse installed packages in Niten](https://github.com/octofhir/niten/blob/main/docs/authoring.md#installed-packages) |
| Install an IG and resolve a canonical URL | [Use the Canonical Manager CLI](https://github.com/octofhir/canonical-manager-rs#cli-usage) |
| Validate a resource offline in Rust | [Check a Patient](https://github.com/octofhir/fhirschema-rs/blob/main/octofhir-fhirschema/README.md#check-a-resource) or [apply a local profile](https://github.com/octofhir/fhirschema-rs/blob/main/octofhir-fhirschema/README.md#apply-a-local-profile) |
| Map codes and translate displays | [Edit a ConceptMap in Niten](https://github.com/octofhir/niten/blob/main/docs/authoring.md#map-codes-and-localize-displays) with the [R5 example](https://github.com/octofhir/niten/blob/main/examples/visit-mapping.json) |
| Give a coding agent access to an implementation guide | [Connect a local guide over MCP](https://github.com/octofhir/.github/tree/main/examples/patient-r4#connect-an-mcp-client) |
| Review a package upgrade | [Compare two US Core releases](https://github.com/octofhir/fhir-diff/blob/main/reports/us-core-6.1.0-to-9.0.0.md) or [add a CI check](https://github.com/octofhir/fhir-diff#github-actions) |
| Test the capabilities a FHIR server advertises | [Run capcheck](https://github.com/octofhir/capcheck#readme) |
| Add PostgreSQL linting or completion to an editor | [Explore the Banshee crates](https://github.com/octofhir/banshee#readme) |
| Convert measurements in a sensor or data pipeline | [Use the UCUM Rust API or CLI](https://github.com/octofhir/ucum-rs#readme) |

### Fix a failing Observation in Niten

1. [Start Niten locally](https://github.com/octofhir/niten#quick-start) and select R4. Export your workspace first if it contains work you want to keep. Importing a workspace replaces the current project.
2. [Load the DeviceReading example](https://github.com/octofhir/niten#try-the-demo) and select **Validate**. Example 2 passes the base Observation check but fails the profile's required binding on `Observation.code`.
3. In **Examples → Edit JSON examples**, change `legacy` to `power` in example 2 and validate again. The binding error clears. Compare the FHIRPath error in example 3 with the warning in example 4.

The [sample workspace](https://github.com/octofhir/niten/blob/main/examples/device-reading.json) includes its terminology.
To run the same checks offline in CI, use [`check-project`](https://github.com/octofhir/niten/blob/main/docs/agents.md#check-a-complete-workspace).

## Project directory

[Profiles and packages](#profiles-and-packages) · [Query and mapping engines](#query-and-mapping-engines) ·
[Server and integration](#server-and-integration) · [Developer tools](#developer-tools) ·
[Test reports](#test-reports)

### Profiles and packages

| Project | What it does | Package |
| --- | --- | --- |
| [Niten](https://github.com/octofhir/niten) | Edit profiles locally, compare examples with the parent profile and export FHIR Shorthand or StructureDefinition JSON. [Build an IG package](https://github.com/octofhir/niten/blob/main/docs/authoring.md#build-ig-package) · [CLI and MCP guide](https://github.com/octofhir/niten/blob/main/docs/agents.md) | — |
| [fhirschema-rs](https://github.com/octofhir/fhirschema-rs) | Compile StructureDefinitions and validate FHIR R4–R6 resources against profiles. | [![crates.io](https://img.shields.io/crates/v/octofhir-fhirschema.svg)](https://crates.io/crates/octofhir-fhirschema) |
| [canonical-manager-rs](https://github.com/octofhir/canonical-manager-rs) | Install implementation guide packages and resolve canonical resources from Rust or the CLI. | [![crates.io](https://img.shields.io/crates/v/octofhir-canonical-manager.svg)](https://crates.io/crates/octofhir-canonical-manager) |
| [fhir-toolbox](https://github.com/octofhir/fhir-toolbox) | Run the [OctoFHIR CLI](https://github.com/octofhir/fhir-toolbox/tree/main/cli), connect an MCP client or embed FHIR tools in Rust. | [crates.io](https://crates.io/crates/fhir-toolbox) |
| [fhir-diff](https://github.com/octofhir/fhir-diff) | Classify breaking profile changes and export CI findings as SARIF. | [crates.io](https://crates.io/crates/fhir-diff) |
| [maki](https://github.com/octofhir/maki) | Build, lint and format FHIR Shorthand projects. | — |
| [inkgen](https://github.com/octofhir/inkgen) | Generate TypeScript or Rust code from FHIR packages. | — |

### Query and mapping engines

| Project | What it does | Package |
| --- | --- | --- |
| [fhirpath-rs](https://github.com/octofhir/fhirpath-rs) | Evaluate expressions, analyze their types or explore resources in the REPL. | [![crates.io](https://img.shields.io/crates/v/octofhir-fhirpath.svg)](https://crates.io/crates/octofhir-fhirpath) |
| [sof](https://github.com/octofhir/sof) | Run ViewDefinitions in memory or compile them to PostgreSQL or DuckDB SQL. | [![crates.io](https://img.shields.io/crates/v/octofhir-sof.svg)](https://crates.io/crates/octofhir-sof) |
| [cql-rs](https://github.com/octofhir/cql-rs) | Parse CQL, translate it to ELM and evaluate expressions with the library or CLI. | [![crates.io](https://img.shields.io/crates/v/octofhir-cql.svg)](https://crates.io/crates/octofhir-cql) |
| [fml-rs](https://github.com/octofhir/fml-rs) | Parse, format, check and execute FHIR mappings with the `fml` command. | — |
| [ucum-rs](https://github.com/octofhir/ucum-rs) | Check dimensions and convert measurements. Supports `no_std` with `alloc` and WebAssembly. FHIR Quantity integration is optional. | [![crates.io](https://img.shields.io/crates/v/octofhir-ucum.svg)](https://crates.io/crates/octofhir-ucum) |

### Server and integration

| Project | What it does | Package |
| --- | --- | --- |
| [server-rs](https://github.com/octofhir/server-rs) | FHIR R4–R6 server on PostgreSQL. Explore REST, SQL, GraphQL, FHIRPath and CQL in the web console. | — |
| [term-squid](https://github.com/octofhir/term-squid) | Prototype terminology server for `$lookup`, `$expand`, `$validate-code` and `$translate`. | — |
| [fhir-model-rs](https://github.com/octofhir/fhir-model-rs) | Implement model, terminology and server providers shared by OctoFHIR crates. | [![crates.io](https://img.shields.io/crates/v/octofhir-fhir-model.svg)](https://crates.io/crates/octofhir-fhir-model) |
| [wasm](https://github.com/octofhir/wasm) | Run FHIRPath, validation, SQL on FHIR, FML and UCUM from JavaScript. | [npm](https://www.npmjs.com/package/@octofhir/wasm) |
| [ccda-fhir](https://github.com/octofhir/ccda-fhir) | Map between C-CDA documents and FHIR R4 using FML. | — |
| [hl7v2](https://github.com/octofhir/hl7v2) | Parse and edit ER7 messages, receive MLLP streams and generate acknowledgements. Early development. | — |

### Developer tools

| Project | What it does | Package |
| --- | --- | --- |
| [capcheck](https://github.com/octofhir/capcheck) | Verify advertised server capabilities. | [crates.io](https://crates.io/crates/capcheck) |
| [banshee](https://github.com/octofhir/banshee) | PostgreSQL parsing, migration checks, formatting and language services. Powers the SQL console. | [![crates.io](https://img.shields.io/crates/v/banshee.svg)](https://crates.io/crates/banshee) |
| [Parenox](https://github.com/octofhir/parenox) | Check Clojure code and navigate namespaces with the CLI and language server. | [Preview for macOS ARM64 and Linux x86-64](https://github.com/octofhir/parenox/releases/tag/main-preview) |
| [otter](https://github.com/octofhir/otter) | Embeddable TypeScript/JavaScript runtime on its own bytecode VM. | [![crates.io](https://img.shields.io/crates/v/otter-runtime.svg)](https://crates.io/crates/otter-runtime) |

## Test reports

[Conformance and benchmarks](https://github.com/octofhir/.github/blob/main/reports/README.md)

- [FHIRPath R5](https://github.com/octofhir/fhirpath-rs/blob/main/TEST_COVERAGE_OFFICIAL_R5.md) and
  [R6](https://github.com/octofhir/fhirpath-rs/blob/main/TEST_COVERAGE_OFFICIAL_R6.md) include the
  full case counts. See the [HL7 inputs](https://github.com/octofhir/fhirpath-rs/tree/main/test-cases/official)
  and [isolated stress runs](https://github.com/octofhir/fhirpath-rs/blob/main/test-cases/official/STRESS.md).
- [FHIR validation](https://github.com/octofhir/fhirschema-rs/blob/main/docs/OFFICIAL_VALIDATION.md)
  compares accept/reject decisions with recorded Java validator outcomes. The report documents skipped inputs and limitations.
- [Server tests](https://github.com/octofhir/server-rs#conformance),
  [SQL on FHIR](https://github.com/octofhir/sof#readme),
  [CQL](https://github.com/octofhir/cql-rs#readme) and
  [UCUM](https://github.com/octofhir/ucum-rs#readme) document their respective suites.

## Documentation and community

- [OctoFHIR website](https://octofhir.com/) · [Documentation index for agents](https://octofhir.com/llms.txt)
- [Server documentation](https://octofhir.github.io/server-rs/) · [SQL on FHIR](https://octofhir.github.io/sof/) · [Banshee](https://octofhir.github.io/banshee/)
- [HL7 FHIR specification](https://hl7.org/fhir/) · [Project support](https://boosty.to/octoshikari)

For questions, bug reports or contributions, open an issue or pull request in the relevant repository. Include the FHIR release and a small synthetic example when reporting a validation problem.
