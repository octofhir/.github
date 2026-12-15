# From an R4 Patient to a table in Node.js

Use a synthetic Patient to see how a local profile changes validation. Then
extract a name with FHIRPath and project the resource into a SQL on FHIR row.
[Read the complete example](./patient.mjs).

## Run it

Use Node.js 22 or 24 and npm. From the repository root, run

```sh
cd examples/patient-r4
npm ci --ignore-scripts
npm test
```

The install downloads the pinned [R4 WebAssembly package](https://www.npmjs.com/package/@octofhir/wasm-r4).
After installation the example runs offline. It loads the module and the R4
definitions locally. It uses neither a database nor a terminology server.

## What to look for

1. Base R4 accepts the Patient without a date of birth. The local
   StructureDefinition sets the minimum cardinality of `Patient.birthDate`
   to one. Passing its canonical URL to `validate` makes the same input fail.
2. Adding `birthDate` satisfies the profile. The expression
   `name.given.first()` returns a collection with one item, `Ada`.
3. The ViewDefinition maps `birthDate` to a column named `dob`.
   The resulting row is `{"id":"demo","dob":"2000-01-01"}`.

The script asserts each result and exits with an error if any assertion fails.
Try changing the profile minimum to zero. The first profile rejection assertion
will fail because the date is now optional.

This example covers structural validation. For required code bindings, see
[terminology configuration in the Rust validator](https://github.com/octofhir/fhirschema-rs/blob/main/docs/OFFICIAL_VALIDATION.md#offline-valueset-filters-and-required-bindings).
