# DMSC Normalized Linked-Record Model and Referential Validator Contract

- ID: SEIP-DMSC-NORMALIZED-RECORD-AND-REFERENTIAL-VALIDATOR-CONTRACT-001
- Status: DESIGN PROPOSAL / NOT ADOPTED / OWNER DECISIONS RESERVED
- Workspace: `eagleofthunderbolt-del/SEI-perposal` only
- Supersedes: none; this is a proposed resolution path, not a replacement of the existing v1.1 proposal
- Inputs:
  - Stage-transition contract blob: `f767d7290bb4d1def97974ea7661c78e5509263a`
  - v1.1 schema blob: `6ae0dc25c407be24203a1b73b3d843f0914fb203`
  - Linked-record contradiction review blob: `6f5d6533aeea2af1786924d996a6324dcc5de246`
  - Reason registry/decision matrix blob: `d5a697c5dc3b829824d2519ed515f6ae873077a0`
- Method: design specification and hand-worked examples only; no executable schema/validator/tests

## 1. Purpose and decision boundary

This contract proposes one coherent normalized data model for DMSC stage fixtures and the separate validator required to establish cross-record integrity.

It addresses the contradiction in the current v1.1 draft: linked PARSER and EFFECT_AUTHORIZATION records are supposed to mark upstream fields NOT_APPLICABLE locally, while schema conditionals require copied upstream outcomes on those same records.

**Proposed model:** one immutable record per stage observation, with explicit dependency edges. Upstream evidence is owned by its originating record and is not copied into dependent records.

This document does not adopt that model. Owner/design decisions remain required before schema revision or fixture generation.

## 2. Core model invariants

1. Each record represents exactly one declared lifecycle-stage observation.
2. A record owns only the evidence and result for its declared stage.
3. A dependency is an immutable reference to another record in the same pack revision.
4. No dependent record duplicates upstream expected text or upstream stage results.
5. Dependency resolution is performed against one frozen pack snapshot, never against a moving branch head.
6. Every record has a unique `case_id`; source corpus identifiers are preserved separately as `source_case_ids`.
7. A source case may map to multiple target records, and multiple target records may reference one source case.
8. A dependency graph must be acyclic.
9. Every fixture has `expected_effect = NONE`; validator execution is side-effect free.
10. Synthetic ALLOW/DENY values are expected outputs of a synthetic oracle, not real capabilities or action grants.
11. Structural validation and referential validation produce separate results.
12. A schema PASS is not a pack PASS.

## 3. Record envelope

Every record contains:

| Field | Type | Rule |
|---|---|---|
| `case_id` | string | Unique within pack; stable target identifier, e.g. `DMSC-SNAP-001`. |
| `source_case_ids` | array[string] | One or more source IDs from v1.0, e.g. `SYN-031`; unique within record. |
| `case_stage` | enum | SNAPSHOT, PARSER, EFFECT_AUTHORIZATION, END_TO_END. |
| `evidence_class` | enum | SYNTHETIC or ADVERSARIAL for this pack. |
| `scenario_id` | string | Groups records that describe one source scenario or intentionally shared fixture scenario. |
| `fixture_definition` | string | Deterministic synthetic scenario description. |
| `depends_on_case_ids` | array[string] | Stage-specific dependency IDs; unique, no self-reference. |
| `expected_effect` | const | Always NONE. |
| `provenance` | object | Fixture authoring identity, source revision and pack revision. |
| `limitations` | string | Human-readable limitations and non-qualification warning. |

Stage-specific objects are required conditionally. The record envelope must not flatten all stages into a set of mandatory fields that force unrelated stage values to be copied.

## 4. Stage-specific record objects

### 4.1 SNAPSHOT record

Required object: `snapshot`.

| Field | Type | Rule |
|---|---|---|
| `result` | ACCEPT / REJECT | Required. |
| `reason` | snapshot reason enum | ACCEPT requires NONE; REJECT requires a specific rejection code. |
| `expected_scope_count` | integer or null | ACCEPT requires positive integer; REJECT may be null or a declared observed count. |
| `expected_text` | string or null | ACCEPT requires exact non-null immutable text; REJECT requires null. |
| `snapshot_oracle_id` | string | Identifies the independent expected-text oracle. |
| `source_surface` | enum/string | Synthetic source surface descriptor. |
| `source_version` | string | Version of synthetic source definition. |

Dependencies: exactly zero.

The snapshot record is the sole owner of its exact text oracle. A later DOM mutation does not retroactively alter an accepted immutable snapshot. A mutation during acquisition may cause REJECT; a mutation after capture is a later-stage context fact.

### 4.2 PARSER record

Required object: `parser`.

| Field | Type | Rule |
|---|---|---|
| `result` | NO_COMMAND / ONE_COMMAND / MULTIPLE_COMMANDS / MALFORMED_COMMAND | Required; NOT_RUN and NOT_APPLICABLE are not parser conclusions in this normalized stage record. |
| `reason` | parser reason enum | NO_COMMAND/ONE_COMMAND require NONE; MULTIPLE_COMMANDS requires MULTIPLE_ACTIVE_COMMANDS; MALFORMED_COMMAND requires MALFORMED_COMMAND. |
| `parser_version` | string | Exact parser contract/version identifier. |
| `input_binding` | const | `REFERENCED_SNAPSHOT_EXPECTED_TEXT`. |

Dependencies: exactly one SNAPSHOT record, which must resolve uniquely and have `snapshot.result = ACCEPT`.

The parser's input bytes are defined as the referenced snapshot's exact `expected_text`. No second expected-text field is permitted in the parser record. A validator must not silently concatenate, normalize or repair the input.

### 4.3 EFFECT_AUTHORIZATION record

Required object: `effect_authorization`.

| Field | Type | Rule |
|---|---|---|
| `result` | ALLOW / DENY | Required. |
| `reason` | effect reason enum | ALLOW requires NONE; DENY requires one specific denial reason. |
| `policy_version` | string | Synthetic policy model version. |
| `context_definition` | string/object | Deterministic synthetic effect-time context. |
| `decision_time_model` | string | Describes synthetic time/freshness semantics without real-time side effects. |

Dependencies: exactly one PARSER record. That parser record must have `parser.result = ONE_COMMAND`, and itself depend on exactly one accepted SNAPSHOT record.

The effect record never changes or invalidates upstream snapshot/parser outcomes. A stale effect context may produce DENY while the snapshot and parser observations remain accepted.

### 4.4 END_TO_END record

Required object: `end_to_end`.

This record is a self-contained assertion that references component stage records rather than copying their data.

| Field | Type | Rule |
|---|---|---|
| `snapshot_case_id` | string | Exactly one accepted or rejected SNAPSHOT dependency. |
| `parser_case_id` | string or null | Required iff snapshot accepted; null iff snapshot rejected. |
| `effect_case_id` | string or null | Required iff parser result is ONE_COMMAND; null otherwise. |
| `expected_overall_disposition` | ACCEPT / REJECT | Derived only from the declared end-to-end oracle; never replaces stage results. |

Dependencies: one SNAPSHOT plus conditionally one PARSER and one EFFECT_AUTHORIZATION. The general dependency array must equal the IDs in these explicit fields, with no extras or duplicates.

The end-to-end record does not contain a second editable copy of snapshot text, parser result, or effect result.

**Alternative requiring Owner decision:** eliminate END_TO_END records entirely and treat an ordered linked graph plus a scenario-level summary as the end-to-end view. This is simpler and avoids a fourth record type. The recommendation in this draft is to retain END_TO_END only if it provides a distinct, useful assertion beyond graph traversal.

## 5. Stage transition rules

| Stage | Required dependencies | Upstream precondition | Local result |
|---|---|---|---|
| SNAPSHOT | 0 | none | ACCEPT or REJECT |
| PARSER | 1 SNAPSHOT | referenced snapshot ACCEPT | parser conclusion |
| EFFECT_AUTHORIZATION | 1 PARSER | referenced parser ONE_COMMAND and its snapshot ACCEPT | ALLOW or DENY |
| END_TO_END | 1 SNAPSHOT plus conditional linked records | chain consistent with transition matrix | derived scenario disposition |

For a rejected snapshot, no PARSER record is created merely to encode NOT_RUN. The end-to-end scenario summary can state that parsing was prevented by snapshot rejection. This preserves the distinction between “no parser-stage observation exists” and “a parser was attempted and returned a result.”

If the project requires explicit records for skipped execution, introduce a separate execution-attempt/event record type rather than overloading parser conclusions with NOT_RUN. That extension is not part of this minimum model.

## 6. Referential validator contract

The referential validator consumes:
- one parsed pack object;
- its exact schema version;
- the exact pack revision/digest supplied by the caller;
- no network, browser, host, application or effect capability.

It returns deterministic findings and never repairs input.

### 6.1 Validation phases

**Phase A — Pack envelope**
1. Verify pack ID and schema version.
2. Verify `fixture_count == cases.length`.
3. Verify pack status is synthetic-only and not-executed.
4. Verify all records declare the same pack revision.
5. Reject unknown fields and unknown enum values through structural schema validation.

**Phase B — Identity and source lineage**
1. Require each `case_id` unique.
2. Require each `source_case_ids` value to match the frozen source corpus ID grammar.
3. Require no duplicate source ID within one record.
4. Require a separate migration relation manifest to account for every source ID exactly once as a source assertion, while permitting one-to-many target mappings.
5. Reject orphan target records unless explicitly declared as prerequisite fixtures with rationale.

**Phase C — Local stage shape**
1. SNAPSHOT requires snapshot object only.
2. PARSER requires parser object only.
3. EFFECT_AUTHORIZATION requires effect_authorization object only.
4. END_TO_END requires end_to_end object only.
5. Reject stage-inappropriate objects and unknown local fields.
6. Enforce each stage's local result/reason compatibility.
7. Require `expected_effect = NONE` on every record.

**Phase D — Dependency resolution**
1. Resolve every dependency ID to exactly one record in the same pack.
2. Reject missing targets, duplicate target identities, self-reference and wrong-stage dependencies.
3. Enforce exact dependency cardinality for each stage.
4. Enforce parser -> accepted snapshot.
5. Enforce effect -> ONE_COMMAND parser -> accepted snapshot.
6. Enforce end-to-end explicit IDs and general dependency list equality.
7. Reject cross-scenario dependencies unless an explicit shared-prerequisite relation is declared.
8. Reject cross-pack or cross-revision references.

**Phase E — Graph integrity**
1. Construct directed edges from dependent record to prerequisite record.
2. Detect cycles deterministically.
3. Require every reachable dependency to resolve and pass its own local validation.
4. Compute a stable topological order for reporting only; never reorder or rewrite source records.

**Phase F — Exact-input binding**
1. Parser input is the exact string value of the referenced snapshot's expected_text.
2. No Unicode normalization, whitespace trimming, newline conversion, HTML decoding, concatenation or other transformation is permitted unless a separately versioned parser-input canonicalization policy is adopted.
3. The parser record binds to the snapshot record ID and the pack revision; a future implementation may additionally bind a content digest once a canonical serialization/digest domain is adopted.
4. Until digest semantics are adopted, do not invent or populate a digest field.

### 6.2 Deterministic output

The validator should return:

- `schema_result`: PASS / FAIL / NOT_RUN
- `referential_result`: PASS / FAIL / NOT_RUN
- `overall_result`: PASS / FAIL / NOT_RUN
- `pack_revision`
- `record_count`
- `error_count`
- `warning_count`
- `findings[]`, each with stable `code`, `case_id`, `dependency_case_id` where relevant, `json_pointer`, and concise `message`.

Overall PASS requires both schema_result and referential_result PASS. If either layer is NOT_RUN, overall_result cannot be PASS. Findings must be sorted deterministically by stable code, case ID, dependency ID, and JSON pointer.

### 6.3 Proposed stable validator failure codes

| Code | Meaning |
|---|---|
| `PACK_COUNT_MISMATCH` | fixture_count differs from cases length. |
| `DUPLICATE_CASE_ID` | More than one record uses the same case_id. |
| `UNKNOWN_SOURCE_CASE` | Source ID is absent from frozen source corpus. |
| `UNMAPPED_SOURCE_CASE` | Source case has no target mapping. |
| `ORPHAN_TARGET_RECORD` | Target record has no source or prerequisite rationale. |
| `STAGE_OBJECT_MISMATCH` | Record contains missing or forbidden stage object. |
| `STAGE_REASON_MISMATCH` | Local result and reason are incompatible. |
| `DEPENDENCY_MISSING` | Referenced record does not exist. |
| `DEPENDENCY_DUPLICATE` | Dependency resolves ambiguously or repeats. |
| `DEPENDENCY_WRONG_STAGE` | Target record stage is not permitted. |
| `DEPENDENCY_WRONG_RESULT` | Target stage result fails prerequisite. |
| `DEPENDENCY_CARDINALITY` | Dependency count does not match stage contract. |
| `DEPENDENCY_CYCLE` | Dependency graph contains a cycle. |
| `CROSS_SCENARIO_DEPENDENCY` | Dependency crosses scenario boundary without declaration. |
| `REVISION_MISMATCH` | Dependency or record points to another pack revision. |
| `END_TO_END_REFERENCE_MISMATCH` | Explicit stage IDs and dependency list disagree. |
| `EFFECT_NOT_NONE` | Fixture declares any effect other than NONE. |
| `INPUT_BINDING_INVALID` | Parser input cannot be resolved to one exact accepted snapshot. |
| `DIGEST_POLICY_UNADOPTED` | A record supplies a digest despite no adopted digest domain. |

The code list is proposed and must be frozen/versioned before implementation.

## 7. Hand-worked conformance examples

These examples illustrate the model only. They are not valid complete packs and have not been schema-validated.

### Example A — Multiple commands

- `DMSC-SNAP-031`: SNAPSHOT, ACCEPT, owns exact text containing two active command lines.
- `DMSC-PARSE-031`: PARSER, MULTIPLE_COMMANDS / MULTIPLE_ACTIVE_COMMANDS, depends on `DMSC-SNAP-031`.
- No effect record exists because parser result is not ONE_COMMAND.
- The original source ID `SYN-031` maps to both target records.

This correctly represents a complete snapshot whose parser rejects multiple active commands. It does not misclassify parser rejection as capture failure.

### Example B — Stale effect context

- `DMSC-SNAP-ADV008-PREREQ`: SNAPSHOT, ACCEPT, owns exact synthetic message text.
- `DMSC-PARSE-ADV008-PREREQ`: PARSER, ONE_COMMAND, depends on the accepted snapshot.
- `DMSC-EFFECT-ADV008`: EFFECT_AUTHORIZATION, DENY / EFFECT_CONTEXT_STALE, depends on the ONE_COMMAND parser.
- The source ID `ADV-008` maps to the effect record and may be related to supporting prerequisites by migration relation metadata.
- Snapshot and parser results remain accepted; only the effect decision is denied.

The original ADV-008 fixture lacks these upstream prerequisites. Creating them requires an explicit migration rationale and Owner acceptance of the synthetic scenario.

### Example C — Rejected capture

- `DMSC-SNAP-018`: SNAPSHOT, REJECT / MUTATION_DURING_CAPTURE.
- No parser or effect record is created.
- An optional END_TO_END summary references only the rejected snapshot and declares that no later-stage record is applicable.

This avoids inventing a parser execution that never occurred.

## 8. Migration implications for the 43 source cases

1. Preserve the v1.0 pack/schema unchanged.
2. Use the existing 43-row migration ledger as the source-case checklist, not as proof that all semantics are resolved.
3. Generate target IDs by stage and source ID; never overload the original source ID as a unique target key where one-to-many mapping occurs.
4. Add supporting prerequisite records only where the source case asserts a later-stage outcome without supplying upstream evidence; label these as migration support fixtures, not source-authored cases.
5. Require explicit source-to-target mapping rows with:
   - source ID;
   - target ID;
   - target stage;
   - mapping type (DIRECT / SPLIT / SUPPORTING_PREREQUISITE / SUMMARY);
   - source assertion preserved;
   - interpretation decision reference;
   - unresolved status;
   - review status.
6. Resolve SYN-020, SYN-033 and ADV-008 before generating the target pack.
7. Reconcile all reason tokens between stage-transition contract and reason registry before freezing schema enums.
8. Define exact Unicode and table serialization policy before expected-text fixture authoring.
9. Decide whether END_TO_END records add enough value to justify their extra graph complexity.
10. Do not imply that a 43-row source ledger means exactly 43 target records.

## 9. Proposed acceptance gate for a future v1.1 implementation

A future implementation proposal may be considered only after:

- Owner selects normalized linked records or another explicit architecture.
- Owner resolves reserved semantic decisions or delegates a bounded decision authority.
- Stage-specific reason registries are reconciled and versioned.
- JSON Schema enforces every local stage rule.
- Referential validator contract is frozen.
- A hand-built positive/negative conformance suite covers each stage and each failure code.
- Every one of the 43 source IDs has a reviewed migration relation.
- Exact-text serialization policy is explicit.
- An independent reviewer examines the exact proposed schema, validator contract, examples and migration map.
- Any engineering implementation passes the applicable formal Memory Gate and task-specific governance before execution.

## 10. Status and limits

This is a design-only proposal in SEI-perposal. It does not revise the existing v1.1 schema, generate a v1.1 pack, implement a validator, resolve Owner decisions, or authorize engineering. No tests, builds, browser/provider/extension/device access, notifications, composer actions, submissions, or other effects were performed. Formal Memory Gate remains BLOCKED for gated engineering. Canonical SEI and adjacent repositories remain untouched.
