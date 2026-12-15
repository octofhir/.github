# Check an R4 Patient locally

The [synthetic Patient](patient.json) has one given name, Ada. The
[example profile](ig/StructureDefinition-PatientWithBirthDate.json) requires
`Patient.birthDate`, a field that base R4 allows you to omit. Use the same
files in a terminal, Node.js or an MCP client.

From a checkout of [octofhir/.github](https://github.com/octofhir/.github),
run `cd examples/patient-r4`. Each section below starts in that directory.

## Validate and query with the CLI

On macOS or Linux, install with `brew install octofhir/tap/octofhir`.
For a specific version, download the [CLI 0.1.0 archive](https://github.com/octofhir/fhir-toolbox/releases/tag/cli-v0.1.0)
for your platform and [verify the checksum](https://github.com/octofhir/fhir-toolbox/tree/cli-v0.1.0/cli#install).
The following commands run locally after installation.

```sh
octofhir --offline validate patient.json --fhir r4
octofhir --offline validate patient.json --package ./ig \
  --ig-profile https://example.org/StructureDefinition/PatientWithBirthDate
octofhir --offline path 'name.given.first()' patient.json
```

Both checks print `patient.json: valid`. The query prints `patient.json: ["Ada"]`.

To see what the profile adds, try the same checks without a date of birth.
These commands use [jq](https://jqlang.org/) to keep the original file intact.

```sh
jq 'del(.birthDate)' patient.json | octofhir --offline validate -
jq 'del(.birthDate)' patient.json | octofhir --offline validate - --package ./ig \
  --ig-profile https://example.org/StructureDefinition/PatientWithBirthDate
```

The base check passes. The profile check reports `FS1011` for the missing
`birthDate` and exits with status 1. Status 2 indicates an input or execution
error. For example, a missing package prevents the profile check from running.

## Run in GitHub Actions

The [workflow](../../.github/workflows/patient-r4.yml) runs on changes to this
example. Its `cli` job pins the setup action by commit, the CLI at 0.1.0 and the
archive checksum for Linux x86-64. It checks the FHIRPath result and requires
the expected validation failure for the modified Patient. When adapting
the job, update both the working directory and the workflow path filters.
Use synthetic data in public CI because diagnostics can include input values.

## Use WebAssembly from Node.js

With Node.js 22 or 24 and npm, run

```sh
npm ci --ignore-scripts
npm test
```

Installation downloads [@octofhir/wasm-r4 0.1.5](https://www.npmjs.com/package/@octofhir/wasm-r4/v/0.1.5).
The [script](patient.mjs) runs offline after installation. It removes
`birthDate` from a copy, checks both validation outcomes, and queries the
original Patient. It also asserts that a SQL on FHIR ViewDefinition produces
`{"id":"demo","dob":"2000-01-01"}`. Try changing the minimum cardinality to
zero in the profile. The rejection assertion will fail.

## Connect an MCP client

Configure a local stdio server in your client. Use the absolute path to
the `ig` directory if the client starts in another directory.

```sh
octofhir --offline mcp --package ./ig
```

Call `find_profiles` with `{"query":"PatientWithBirthDate"}`. Take the
returned versioned canonical and use it in a `validate_resource` call.

```json
{
  "profile": "https://example.org/StructureDefinition/PatientWithBirthDate|1.0.0",
  "resource": {
    "resourceType": "Patient",
    "id": "demo",
    "name": [{"given": ["Ada"]}],
    "birthDate": "2000-01-01"
  }
}
```

The call returns `valid: true`. The server runs locally. Your MCP client's
data handling settings still apply to tool inputs and responses.

## Embed a Rust library

For a Rust application, pick the crate for the operation you need.

| Operation | Library and example |
| --- | --- |
| Validate JSON or apply a local profile | [octofhir-fhirschema](https://github.com/octofhir/fhirschema-rs/blob/main/octofhir-fhirschema/README.md#apply-a-local-profile) |
| Evaluate a FHIRPath expression | [octofhir-fhirpath](https://github.com/octofhir/fhirpath-rs#library) |
| Project FHIR resources into rows | [octofhir-sof](https://github.com/octofhir/sof#library) |

This walkthrough covers structural validation. For code bindings, review
[terminology configuration in the Rust validator](https://github.com/octofhir/fhirschema-rs/blob/main/docs/OFFICIAL_VALIDATION.md#offline-valueset-filters-and-required-bindings).
