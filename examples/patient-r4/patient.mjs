import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import init, { Fhir, runView } from "@octofhir/wasm-r4";

// Node loads the module from disk. No FHIR server or network call is needed.
const wasm = new URL("./octofhir_wasm_bg.wasm", import.meta.resolve("@octofhir/wasm-r4"));
await init({ module_or_path: await readFile(wasm) });

const profile = {
  resourceType: "StructureDefinition",
  url: "https://example.org/StructureDefinition/PatientWithBirthDate",
  name: "PatientWithBirthDate",
  status: "draft",
  fhirVersion: "4.0.1",
  kind: "resource",
  abstract: false,
  type: "Patient",
  baseDefinition: "http://hl7.org/fhir/StructureDefinition/Patient",
  derivation: "constraint",
  differential: {
    element: [
      { id: "Patient", path: "Patient" },
      { id: "Patient.birthDate", path: "Patient.birthDate", min: 1 },
    ],
  },
};

const patient = { resourceType: "Patient", id: "demo", name: [{ given: ["Ada"] }] };
const fhir = await Fhir.create("R4", [profile]);
try {
  const base = await fhir.validate(patient);
  const missing = await fhir.validate(patient, profile.url);
  assert.equal(base.valid, true);
  assert.equal(missing.valid, false);
  assert.match(JSON.stringify(missing.errors), /birthDate/);
  console.log("R4 Patient accepted. Profile requires birthDate.");

  const complete = { ...patient, birthDate: "2000-01-01" };
  assert.equal((await fhir.validate(complete, profile.url)).valid, true);
  const names = await fhir.evaluate("name.given.first()", complete);
  assert.deepEqual(names, ["Ada"]);
  console.log("Profile accepted. First given name:", names[0]);

  const view = {
    resourceType: "ViewDefinition",
    status: "active",
    resource: "Patient",
    select: [{ column: [{ name: "id", path: "id" }, { name: "dob", path: "birthDate" }] }],
  };
  const { rows } = await runView(view, [complete]);
  assert.deepEqual(rows, [{ id: "demo", dob: "2000-01-01" }]);
  console.table(rows);
} finally {
  fhir.free();
}
