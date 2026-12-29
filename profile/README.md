# OctoFHIR

Validate FHIR resources, query them with FHIRPath, or transform them with FHIR Mapping Language.
Use the libraries independently in Rust or JavaScript, or run the same tools from your terminal.

**[Try FHIRPath in your browser](https://octofhir.com/try/#fhirpath)** · [Explore all projects](https://github.com/octofhir/.github#readme) · [View test reports](https://github.com/octofhir/.github/tree/main/reports)

## Query a Patient locally

Install the [OctoFHIR CLI](https://github.com/octofhir/fhir-toolbox/tree/main/cli) with Homebrew, then extract the first given name from a synthetic Patient.

```sh
brew install octofhir/tap/octofhir
echo '{"resourceType":"Patient","name":[{"given":["Ada","May"]}]}' |
  octofhir --offline path 'name.given.first()' -
```

The result is `["Ada"]`. Remove `.first()` to get `["Ada","May"]`.

## Choose a tool

| Task | Start here |
| --- | --- |
| Query and validate in Rust | [FHIRPath](https://github.com/octofhir/fhirpath-rs#library) · [FHIRSchema](https://github.com/octofhir/fhirschema-rs/blob/main/octofhir-fhirschema/README.md#check-a-resource) |
| Work with profiles and packages | [Niten editor](https://github.com/octofhir/niten#quick-start) · [Canonical Manager](https://github.com/octofhir/canonical-manager-rs) |
| Transform data or build SQL views | [FHIR Mapping Language](https://github.com/octofhir/fml-rs) · [SQL on FHIR](https://github.com/octofhir/sof) |
| Use JavaScript | [WebAssembly packages](https://github.com/octofhir/wasm) · [Node.js example](https://github.com/octofhir/.github/tree/main/examples/patient-r4) |
| Run a FHIR server | [PostgreSQL setup and web console](https://github.com/octofhir/server-rs) |

[Website](https://octofhir.com/) · [Support OctoFHIR](https://boosty.to/octoshikari)
