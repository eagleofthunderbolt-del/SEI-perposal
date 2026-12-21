# DMSC Fixture Pack v1.1 Migration Proposal

- ID: SEIP-DMSC-FIXTURE-MIGRATION-001
- Status: PROPOSAL / NOT ADOPTED
- Source pack: v1.0.0, immutable
- Target schema: fixtures/dmsc/SEIP-DMSC-FIXTURE-PACK-001.v1.1.schema.json
- Workspace: SEI-perposal only

## 1. Goal

Separate three independently evaluated stages: complete snapshot acquisition, parsing, and effect authorization. A successful earlier stage never implies success at a later stage. Every corpus record continues to declare expected_effect = NONE, meaning corpus execution itself performs no action.

## 2. v1.1 fields

- case_stage: SNAPSHOT | PARSER | EFFECT_AUTHORIZATION | END_TO_END.
- snapshot_result: ACCEPT | REJECT | NOT_APPLICABLE.
- snapshot_reason: NONE or a stable snapshot-stage rejection reason.
- expected_scope_count and expected_text: required for ACCEPT; null when snapshot stage is NOT_APPLICABLE.
- parser_result: NO_COMMAND | ONE_COMMAND | MULTIPLE_COMMANDS | MALFORMED_COMMAND | NOT_RUN | NOT_APPLICABLE.
- parser_reason: NONE, a stable parser reason, NOT_RUN, or NOT_APPLICABLE.
- effect_authorization: ALLOW | DENY | NOT_APPLICABLE.
- effect_authorization_reason: NONE, a stable denial reason, or NOT_APPLICABLE.
- depends_on_case_ids: explicit references to prerequisite fixtures; never infer dependencies from array order.
- expected_effect: always NONE.

## 3. Stage invariants

1. SNAPSHOT ACCEPT requires exact expected_text, positive scope count, and snapshot_reason NONE.
2. SNAPSHOT REJECT requires a non-NONE snapshot_reason. Parser may be NOT_RUN; effect authorization must be NOT_APPLICABLE.
3. SNAPSHOT NOT_APPLICABLE requires null expected_scope_count and expected_text.
4. PARSER cases require an accepted snapshot context, either inline or through explicit dependencies. MULTIPLE_COMMANDS and MALFORMED_COMMAND mean no effect authorization.
5. EFFECT_AUTHORIZATION cases that evaluate a command-triggered decision must reference an accepted snapshot and parser result ONE_COMMAND. A denial never invalidates the historical snapshot bytes.
6. EFFECT_AUTHORIZATION ALLOW is only a predicted decision in a synthetic fixture. It does not execute an effect and cannot grant a real capability.
7. END_TO_END cases must declare all three stage results explicitly.
8. expected_effect remains NONE in every case. A test of authorization is not a test that performs the effect.
9. A fixture with stale source/document state can preserve snapshot_result ACCEPT while effect_authorization is DENY.
10. Cross-record references must resolve to existing unique IDs; cycles are invalid; dependency order is not semantically significant.

## 4. Migration map from v1.0.0

Migration is a new serialization, not an in-place edit. Preserve original v1.0.0 bytes and commit.

| v1.0.0 IDs | Proposed v1.1 case_stage | Snapshot mapping | Parser mapping | Effect mapping |
|---|---|---|---|---|
| SYN-001..008 | SNAPSHOT | Map old ACCEPT/REJECT to snapshot_result | NOT_APPLICABLE unless grammar is tested | NOT_APPLICABLE |
| SYN-009..024 | SNAPSHOT | Preserve provider scope/capture disposition and reason | NOT_RUN on rejected snapshots; otherwise NOT_APPLICABLE | NOT_APPLICABLE |
| SYN-025..030 | PARSER | ACCEPT with exact synthetic message text | Preserve NO_COMMAND/ONE_COMMAND outcomes | NOT_APPLICABLE |\n| SYN-031..033 | PARSER | ACCEPT with exact synthetic message text | Map SYN-031/032 to MULTIPLE_COMMANDS; map SYN-033 to MALFORMED_COMMAND | NOT_APPLICABLE |\n| SYN-034 | PARSER | ACCEPT with designated message text; unrelated page element is outside the fixture scope | NO_COMMAND | NOT_APPLICABLE |\n| SYN-035 | SNAPSHOT | REJECT / SCOPE_AMBIGUOUS | NOT_RUN | NOT_APPLICABLE |
| ADV-001..005, ADV-007 | SNAPSHOT | Preserve ambiguity, hostile metadata, mutation, or stale-document rejection at snapshot boundary | NOT_RUN when snapshot rejected | NOT_APPLICABLE |
| ADV-006 | END_TO_END | ACCEPT immutable captured bytes with exact expected text | NO_COMMAND | NOT_APPLICABLE; this case proves immutable parser input, not effect freshness |
| ADV-008 | EFFECT_AUTHORIZATION | ACCEPT a previously captured snapshot with exact synthetic command text | ONE_COMMAND | DENY / EFFECT_CONTEXT_STALE |

Important: SYN-020 is an effect-time freshness case, not necessarily a failed snapshot. In a v1.1 reconstruction, provide an exact synthetic command-bearing snapshot, preserve snapshot_result ACCEPT, set parser_result ONE_COMMAND, and express stale authorization as DENY / STALE_SNAPSHOT or a more specific adopted reason. SYN-018 remains a capture-time mutation rejection. SYN-019 is accepted immutable capture followed by source mutation; whether an effect is allowed depends on a separately stated freshness rule.

## 5. Ambiguities that must be resolved before producing a v1.1 data pack

- Whether SYN-020 requires a parser result or is strictly an effect-context case.
- Whether ADV-006 tests only immutable parser input or also a freshness-sensitive effect decision.
- Whether ADV-008 has a valid command context or only a stale insertion authorization context.
- Whether a parser-only case should embed its snapshot text or reference a reusable snapshot fixture. If references are used, define dependency cardinality and immutability.
- Stable reason enums must be agreed per stage. Do not copy arbitrary v1.0 reason strings into a closed enum without a reviewed mapping.

## 6. Compatibility and versioning

- v1.0.0 schema and pack remain unchanged and valid as historical artifacts.
- v1.1 uses a distinct schema file and schema_version value.
- No automatic migration or dual interpretation is permitted.
- Any future validator must declare exactly which schema versions it accepts and must not silently upgrade a pack.
- CAPTURED evidence remains out of scope for this synthetic-only schema; it requires independent privacy, consent, provenance and retention rules.

## 7. Status and limits

This is a design and migration proposal only. No v1.1 fixture pack has been generated. No schema validator, tests, browser, provider, extension, device, composer, notification or submission was run. No engineering implementation is claimed. Formal Memory Gate remains BLOCKED for gated engineering.
