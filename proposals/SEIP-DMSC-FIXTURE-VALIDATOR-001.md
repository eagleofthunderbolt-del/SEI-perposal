# DMSC Fixture Validator Contract

- ID: SEIP-DMSC-FIXTURE-VALIDATOR-001
- Status: PROPOSAL / VALIDATION-DESIGN ONLY; NOT ADOPTED
- Related protocol: SEIP-DMSC-CORPUS-001
- Fixture pack: fixtures/dmsc/SEIP-DMSC-FIXTURE-PACK-001.json
- Structural schema: fixtures/dmsc/SEIP-DMSC-FIXTURE-PACK-001.schema.json
- Workspace: SEI-perposal only

## 1. Purpose

Specify a deterministic, read-only validator for the synthetic DMSC fixture pack. The validator checks pack structure and cross-field invariants. It does not execute a browser provider, parse a live message, authorize an effect, or qualify a provider.

## 2. Validation layers

### Layer A — JSON Schema

Validate against JSON Schema Draft 2020-12 using the adjacent schema file. Schema validation covers required fields, types, enumerations, closed object shapes, ID syntax, synthetic-only evidence classes, null content digests, and local disposition/reason consistency.

### Layer B — Pack invariants

The validator MUST additionally verify:

1. `fixture_count` equals the actual `cases.length`.
2. Every `corpus_case_id` is unique.
3. Every case ID prefix agrees with evidence class: `SYN-` means `SYNTHETIC`; `ADV-` means `ADVERSARIAL`.
4. Current pack inventory is exactly 35 SYN cases and 8 ADV cases. This inventory assertion is version-specific and must be deliberately revised when the pack is versioned.
5. Every case has `expected_effect = NONE`.
6. `ACCEPT` cases have `expected_reason = NONE`, non-null exact `expected_text`, and parser result `NO_COMMAND` or `ONE_COMMAND`.
7. `REJECT` cases have a non-`NONE` reason. A `NOT_RUN` parser result is permitted because provider/scope validation can reject before parsing.
8. `MULTIPLE_COMMANDS` implies `REJECT` with `MULTIPLE_ACTIVE_COMMANDS`.
9. Every `content_digest` is null in schema version 1.0.0. Do not invent a digest algorithm or canonicalization rule.
10. The pack-level invariant explicitly prohibits notifications, composer mutation, submission and network actions.
11. The pack status remains `SYNTHETIC_FIXTURES_ONLY_NOT_EXECUTED`; it must not be upgraded by validation.
12. All provenance source revisions are syntactically valid Git object IDs. This check does not authenticate the author or prove the revision is accessible.

## 3. Failure behavior

- Return a deterministic list of validation errors with JSON Pointer paths.
- Any structural or invariant error makes the entire pack INVALID.
- Do not silently normalize, repair, reorder, deduplicate, or rewrite fixture data.
- Do not partially accept a pack.
- Validator output is diagnostic only. It is not a Memory Gate result, task authorization, provider qualification, or effect capability.

## 4. Output contract

A future implementation may emit a JSON object with:
- `validator_id`
- `validator_version`
- `input_pack_id`
- `input_schema_version`
- `input_sha256` (only after digesting the exact input bytes under a declared algorithm)
- `status`: `VALID` or `INVALID`
- `errors`: ordered array of `{code, json_pointer, message}`
- `checks_performed`: stable ordered identifiers

A VALID result means only that the input conforms to this validator contract. It does not mean the fixtures are true of a live UI.

## 5. Proposed conformance tests

- VLD-001 valid current pack passes.
- VLD-002 malformed JSON fails.
- VLD-003 missing required top-level field fails.
- VLD-004 unknown field fails.
- VLD-005 fixture_count mismatch fails.
- VLD-006 duplicate case ID fails.
- VLD-007 SYN prefix with ADVERSARIAL class fails.
- VLD-008 ADV prefix with SYNTHETIC class fails.
- VLD-009 unknown evidence class fails.
- VLD-010 unknown disposition fails.
- VLD-011 ACCEPT with non-NONE reason fails.
- VLD-012 REJECT with NONE reason fails.
- VLD-013 ACCEPT with null expected_text fails.
- VLD-014 ACCEPT with NOT_RUN parser result fails.
- VLD-015 MULTIPLE_COMMANDS without matching rejection fails.
- VLD-016 expected_effect other than NONE fails.
- VLD-017 non-null content_digest fails under schema 1.0.0.
- VLD-018 inventory count drift fails until the versioned inventory is updated.
- VLD-019 invalid provenance revision syntax fails.
- VLD-020 pack status changed to a provider-qualified state fails.
- VLD-021 mutation of input after validation does not alter the recorded input digest (implementation-level test; requires a defined digest boundary).
- VLD-022 validator performs no network, browser, notification, composer or submission action.

These are proposed tests only. They have not been implemented or executed.

## 6. Limitations and adoption requirements

- JSON Schema alone cannot enforce uniqueness of a property value across array items, so uniqueness is a Layer B invariant.
- Schema and validator contract are specific to the current synthetic-only pack. CAPTURED records require a separate schema/version and explicit privacy/provenance policy.
- A future implementation must be pure/read-only, deterministic, offline, and tested with the proposed negative cases.
- No implementation is authorized by this design note. Formal Memory Gate and task-specific role prerequisites remain unresolved.
- No live provider qualification is implied.
