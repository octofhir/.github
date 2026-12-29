<p align="center">
  <a href="https://octofhir.com/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/octofhir/.github/main/profile/logo-dark.svg">
      <img src="https://raw.githubusercontent.com/octofhir/.github/main/profile/logo-light.svg" width="252" alt="OctoFHIR">
    </picture>
  </a>
</p>

Validate FHIR resources, query them with FHIRPath, or transform them with FHIR Mapping Language.
Use the libraries independently in Rust or JavaScript, or run the same tools from your terminal.

**[Try FHIRPath in your browser](https://octofhir.com/try/#fhirpath)** · [Explore all projects](https://github.com/octofhir/.github#readme) · [View test reports](https://github.com/octofhir/.github/tree/main/reports)

## Design a profile with [Niten](https://github.com/octofhir/niten)

Niten is a local FHIR profile editor. Change a rule, see the generated FHIR Shorthand and check each example against both the parent and your profile.

[Try the DeviceReading demo](https://github.com/octofhir/niten#try-the-demo) to see why an Observation passes base R4 but fails the profile. Change `legacy` to `power` in example 2 and validate again.

[Run Niten locally](https://github.com/octofhir/niten#quick-start) · [See the editor](https://github.com/octofhir/niten/blob/main/docs/editor.png) · [CLI and MCP](https://github.com/octofhir/niten/blob/main/docs/agents.md)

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
| Install and compare FHIR packages | [Canonical Manager](https://github.com/octofhir/canonical-manager-rs) · [FHIR Diff](https://github.com/octofhir/fhir-diff) |
| Transform data or build SQL views | [FHIR Mapping Language](https://github.com/octofhir/fml-rs) · [SQL on FHIR](https://github.com/octofhir/sof) |
| Use JavaScript | [WebAssembly packages](https://github.com/octofhir/wasm) · [Node.js example](https://github.com/octofhir/.github/tree/main/examples/patient-r4) |
| Run a FHIR server | [PostgreSQL setup and web console](https://github.com/octofhir/server-rs) |

[Website](https://octofhir.com/) · [Support OctoFHIR](https://boosty.to/octoshikari)
