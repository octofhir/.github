<p align="center">
  <img src="https://raw.githubusercontent.com/octofhir/.github/main/profile/banner.png" alt="OctoFHIR: FHIR infrastructure, open source and in Rust" width="100%">
</p>

<p align="center">
  <a href="https://octofhir.com/try/"><b>Browser playground</b></a> ·
  <a href="https://octofhir.com/">All projects</a> ·
  <a href="https://octofhir.github.io/server-rs/getting-started/">Run the server</a> ·
  <a href="https://fhir.octofhir.com/ui/">Demo console</a>
</p>

**OctoFHIR builds open-source FHIR tools in Rust.** Run the PostgreSQL-backed server,
embed one engine in your application or use the WebAssembly modules in a browser.

## Try it now

Edit a synthetic example and run it locally in the browser. Each example includes
JavaScript you can copy into your project.

[Query a patient with FHIRPath](https://octofhir.com/try/#fhirpath) ·
[Validate FHIR R4 JSON](https://octofhir.com/try/#validate) ·
[Build a SQL on FHIR view](https://octofhir.com/try/#view) ·
[Convert UCUM units](https://octofhir.com/try/#units)

| I want to | Start here |
| --- | --- |
| Give a coding agent an implementation guide | [Configure FHIR Toolbox over MCP](https://github.com/octofhir/fhir-toolbox#readme) |
| Check a package upgrade before merging | [Review a US Core diff](https://github.com/octofhir/fhir-diff/blob/main/reports/us-core-6.1.0-to-9.0.0.md) or [add a CI check](https://github.com/octofhir/fhir-diff#github-actions) |
| Test what a FHIR server declares in its CapabilityStatement | [Run capcheck](https://github.com/octofhir/capcheck#readme) |
| Add PostgreSQL linting or completion to an editor | [Explore the Banshee crates](https://github.com/octofhir/banshee#readme) |
| Use units in a sensor or data pipeline | [Start with the UCUM Rust API or CLI](https://github.com/octofhir/ucum-rs#readme) |

## Projects

### Server

| Project | What it does | Crate |
|---|---|---|
| [server-rs](https://github.com/octofhir/server-rs) | FHIR R4–R6 server on PostgreSQL. Explore REST, SQL, GraphQL, FHIRPath and CQL in the web console. | — |

### Languages & engines

| Project | What it does | Crate |
|---|---|---|
| [fhirpath-rs](https://github.com/octofhir/fhirpath-rs) | Evaluate expressions, analyze their types or explore resources in the REPL. | [![crates.io](https://img.shields.io/crates/v/octofhir-fhirpath.svg)](https://crates.io/crates/octofhir-fhirpath) |
| [sof](https://github.com/octofhir/sof) | Run ViewDefinitions in memory or compile them to PostgreSQL or DuckDB SQL. | [![crates.io](https://img.shields.io/crates/v/octofhir-sof.svg)](https://crates.io/crates/octofhir-sof) |
| [cql-rs](https://github.com/octofhir/cql-rs) | Parse CQL, translate it to ELM and evaluate expressions with the library or CLI. | [![crates.io](https://img.shields.io/crates/v/octofhir-cql.svg)](https://crates.io/crates/octofhir-cql) |
| [fml-rs](https://github.com/octofhir/fml-rs) | Parse, format, check and execute FHIR mappings with the `fml` command. | — |
| [ucum-rs](https://github.com/octofhir/ucum-rs) | Check dimensions and convert measurements. Supports `no_std` with `alloc` and WebAssembly. FHIR Quantity integration is optional. | [![crates.io](https://img.shields.io/crates/v/octofhir-ucum.svg)](https://crates.io/crates/octofhir-ucum) |

### Integration

| Project | What it does |
| --- | --- |
| [wasm](https://github.com/octofhir/wasm) | Run FHIRPath, validation, SQL on FHIR, FML and UCUM from JavaScript. [npm packages](https://www.npmjs.com/package/@octofhir/wasm) |
| [ccda-fhir](https://github.com/octofhir/ccda-fhir) | Map between C-CDA documents and FHIR R4 using FML. |
| [hl7v2](https://github.com/octofhir/hl7v2) | Parse and edit ER7 messages, receive MLLP streams and generate acknowledgements. Early development. |

### Data & terminology

| Project | What it does | Crate |
|---|---|---|
| [fhirschema-rs](https://github.com/octofhir/fhirschema-rs) | Compile StructureDefinitions and validate FHIR R4–R6 resources against profiles. | [![crates.io](https://img.shields.io/crates/v/octofhir-fhirschema.svg)](https://crates.io/crates/octofhir-fhirschema) |
| [canonical-manager-rs](https://github.com/octofhir/canonical-manager-rs) | FHIR package manager: installs IG packages, then resolves and searches canonical resources. Library and CLI. | [![crates.io](https://img.shields.io/crates/v/octofhir-canonical-manager.svg)](https://crates.io/crates/octofhir-canonical-manager) |
| [fhir-model-rs](https://github.com/octofhir/fhir-model-rs) | Shared FHIR model, terminology and server traits (`ModelProvider`) used across the OctoFHIR crates. | [![crates.io](https://img.shields.io/crates/v/octofhir-fhir-model.svg)](https://crates.io/crates/octofhir-fhir-model) |
| [term-squid](https://github.com/octofhir/term-squid) | Prototype terminology server for `$lookup`, `$expand`, `$validate-code` and `$translate`. | — |

### Tooling

| Project | What it does | Crate |
|---|---|---|
| [fhir-toolbox](https://github.com/octofhir/fhir-toolbox) | Load FHIR packages, inspect profiles and validate resources over MCP or in Rust. | [crates.io](https://crates.io/crates/fhir-toolbox) |
| [fhir-diff](https://github.com/octofhir/fhir-diff) | Classify breaking profile changes and export CI findings as SARIF. | [crates.io](https://crates.io/crates/fhir-diff) |
| [capcheck](https://github.com/octofhir/capcheck) | Verify advertised server capabilities. | [crates.io](https://crates.io/crates/capcheck) |
| [maki](https://github.com/octofhir/maki) | Build, lint and format FHIR Shorthand projects. | — |
| [inkgen](https://github.com/octofhir/inkgen) | Generates TypeScript (with Zod schemas and profile classes) or Rust code from FHIR packages. | — |
| [banshee](https://github.com/octofhir/banshee) | PostgreSQL parsing, migration checks, formatting and language services. Powers the SQL console. | [![crates.io](https://img.shields.io/crates/v/banshee.svg)](https://crates.io/crates/banshee) |
| [otter](https://github.com/octofhir/otter) | Embeddable TypeScript/JavaScript runtime on its own bytecode VM. | [![crates.io](https://img.shields.io/crates/v/otter-runtime.svg)](https://crates.io/crates/otter-runtime) |

## Check the results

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

## Links

- [Server documentation](https://octofhir.github.io/server-rs/) ·
  [Getting started](https://octofhir.github.io/server-rs/getting-started/)
- [SQL on FHIR docs](https://octofhir.github.io/sof) · [banshee docs](https://octofhir.github.io/banshee/)
- [Documentation index for agents](https://octofhir.com/llms.txt)
- [HL7 FHIR](https://hl7.org/fhir/)
- [Support our work](https://boosty.to/octoshikari)

Issues and pull requests are welcome in any of the repositories above.
