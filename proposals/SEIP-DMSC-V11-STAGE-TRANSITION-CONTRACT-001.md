# DMSC v1.1 Stage-Transition and Evidence-Binding Contract

- ID: SEIP-DMSC-V11-STAGE-TRANSITION-CONTRACT-001
- Status: PROPOSAL / NOT ADOPTED
- Scope: SEI-perposal design work only
- Inputs reviewed:
  - v1.1 schema blob: 6ae0dc25c407be24203a1b73b3d843f0914fb203
  - migration proposal blob: e5f4a184c069de214bd6c10162249b7d6c0850ff
  - v1.0 fixture pack blob: b45d121a17663b333828f09e809f3877f5626f53
- No schema validation, fixture migration, tests, implementation, browser/provider access, or effect operation was performed.

## 1. Decision required

The v1.1 model must represent a case as an observation at one declared lifecycle stage, with upstream evidence referenced explicitly. A stage label must constrain which stage's result is evaluated. It must not merely annotate a record that still carries unrelated outcomes.

The model must preserve these distinctions:

1. Snapshot acquisition asks whether one complete designated message was captured from the intended surface and window.
2. Parsing asks what the parser derives from those exact immutable snapshot bytes.
3. Effect authorization asks whether a separately bound effect context permits a proposed action at the time of the decision.
4. End-to-end cases may evaluate all three stages, but must preserve each result independently.

No result at one stage implies a result at a later stage.

## 2. Canonical stage matrix

| case_stage | Snapshot fields | Parser fields | Effect fields | Required upstream evidence |
|---|---|---|---|---|
| SNAPSHOT | Evaluated: ACCEPT or REJECT | NOT_APPLICABLE | NOT_APPLICABLE | None |
| PARSER | NOT_APPLICABLE in this record | Evaluated: NO_COMMAND, ONE_COMMAND, MULTIPLE_COMMANDS or MALFORMED_COMMAND | NOT_APPLICABLE | Exactly one accepted SNAPSHOT case |
| EFFECT_AUTHORIZATION | NOT_APPLICABLE in this record | NOT_APPLICABLE in this record | Evaluated: ALLOW or DENY | Exactly one PARSER case, transitively bound to exactly one accepted SNAPSHOT case |
| END_TO_END | Evaluated | Evaluated only if snapshot accepted | Evaluated only if snapshot accepted and parser returned ONE_COMMAND | Inline evidence or explicit, cardinality-checked references; no implicit inference |

NOT_RUN is a parser execution status, not a parser conclusion. It is valid for END_TO_END only when an earlier stage prevents parsing. It is not a substitute for NOT_APPLICABLE on a stage-specific record.

For rejected snapshots, parser_result is NOT_RUN in END_TO_END and effect_authorization is NOT_APPLICABLE. A parser-only record cannot depend on a rejected snapshot. An effect-authorization record cannot depend on a parser result other than ONE_COMMAND.

## 3. Evidence binding and dependency rules

### 3.1 Snapshot case

A SNAPSHOT case owns its exact expected_text oracle. ACCEPT requires non-null exact text and positive scope count. REJECT requires a non-NONE snapshot reason and null expected_text. The case records the synthetic source definition and provenance.

### 3.2 Parser case

A PARSER case references exactly one SNAPSHOT case through depends_on_case_ids. That dependency must resolve to a unique SNAPSHOT case with snapshot_result ACCEPT. The parser case's own expected_text is null and its snapshot_result is NOT_APPLICABLE: the parser input is the referenced snapshot's exact expected_text, not a second independently editable copy.

The dependency is a fixture-data relationship, not a runtime fetch. A validator must resolve it against the same immutable pack revision. A missing, duplicate, wrong-stage, rejected, or ambiguous dependency is invalid.

### 3.3 Effect-authorization case

An EFFECT_AUTHORIZATION case references exactly one PARSER case. The referenced parser case must be ONE_COMMAND and must itself reference exactly one accepted SNAPSHOT case. The validator must resolve the complete chain in the same immutable pack revision.

The effect case records its own synthetic authorization context and decision. It does not rewrite the snapshot or parser outcomes. A stale or mismatched effect context can therefore produce DENY while the earlier snapshot and parser results remain valid historical observations.

### 3.4 End-to-end case

An END_TO_END case carries all applicable stage outcomes for one scenario. If snapshot_result is REJECT, parser_result must be NOT_RUN and effect_authorization must be NOT_APPLICABLE. If snapshot_result is ACCEPT, parser_result must be an actual parser result. Effect authorization may be ALLOW or DENY only when parser_result is ONE_COMMAND; otherwise it must be NOT_APPLICABLE.

## 4. Decision vocabulary and safety semantics

- ALLOW means only that the synthetic oracle expects the authorization evaluator to return allow for the stated synthetic context. It does not authorize, execute, or prove a real capability.
- DENY means the synthetic oracle expects the evaluator to reject the proposed effect. It does not invalidate already captured snapshot bytes.
- expected_effect remains NONE for every case. Corpus validation and execution must be side-effect free.
- Snapshot, parser, and effect reasons must use separate closed vocabularies. Each vocabulary needs a reviewed registry and a NONE/NOT_APPLICABLE rule appropriate to its result.
- A free-form reason string must not be accepted as a stable machine-readable reason.
- The same reason token must not be reused across stages merely because the English wording is similar.

Proposed minimum reason families, subject to Owner/design review:

- Snapshot: NONE, NO_SCOPE, MULTIPLE_SCOPES, INCOMPLETE_SCOPE, TRUNCATED, UNSUPPORTED_CONTENT, MUTATION_DURING_CAPTURE, STALE_DOCUMENT, WRONG_SURFACE, WRONG_WINDOW, SCOPE_AMBIGUOUS.
- Parser: NONE, NOT_RUN, NOT_APPLICABLE, MULTIPLE_ACTIVE_COMMANDS, MALFORMED_COMMAND, INPUT_NOT_BOUND.
- Effect authorization: NONE, NOT_APPLICABLE, STALE_DOCUMENT, WRONG_WINDOW, CONTEXT_MISMATCH, POLICY_DENIED, EXPIRED_CONTEXT, REPLAYED_CONTEXT.

These are candidate tokens, not adopted policy. Final vocabulary must be reconciled against the 43 original cases and DMSC command contract before schema revision.

## 5. Structural schema versus cross-record validation

JSON Schema can constrain local fields and many stage/result combinations. It cannot, by itself, reliably establish uniqueness of case IDs across arbitrary records, resolve dependency targets by ID, enforce dependency target stage, or detect dependency cycles.

The v1.1 package therefore requires two explicit validation layers:

1. Structural validation: Draft 2020-12 schema, closed objects, exact enums, conditional stage rules, required/nullability constraints.
2. Referential validation: unique case IDs; all dependency IDs resolve; dependency cardinality and stage are correct; no self-reference or cycles; parser/effect chains resolve to the required accepted upstream evidence; fixture_count equals cases length.

A structural schema PASS must never be reported as a complete pack-validation PASS. Report the two results separately and derive overall validity only when both pass.

## 6. Findings against the current v1.1 draft

F-01 — Stage label is not operationally binding. The current schema allows SNAPSHOT, PARSER, EFFECT_AUTHORIZATION and END_TO_END but does not require each stage to use only its own evaluated fields. A SNAPSHOT case can carry ONE_COMMAND or ALLOW unless another unrelated conditional catches it.

F-02 — Parser input is not immutably bound. The schema has expected_text and depends_on_case_ids, but does not require a parser case to reference exactly one accepted snapshot, nor does it prevent a duplicate local text oracle from diverging from the referenced source.

F-03 — Effect chain is not transitively bound. ALLOW/DENY conditions require snapshot ACCEPT and parser ONE_COMMAND on the same record, but do not bind those outcomes to a specific parser case and snapshot case.

F-04 — Reason fields remain open strings. Current conditionals constrain a few literal values but do not establish stage-specific closed vocabularies or comprehensive result/reason compatibility.

F-05 — NOT_RUN and NOT_APPLICABLE semantics are incomplete. The schema does not fully constrain when parsing was skipped versus when parsing is outside the case's stage.

F-06 — Referential integrity is outside the schema. depends_on_case_ids is only an array of strings; no uniqueness-of-target, target-stage, existence, cardinality, or cycle rule is enforced by the JSON Schema.

F-07 — ALLOW remains semantically hazardous. The migration text explains its synthetic-only meaning, but the schema's field name alone can be misread as a real authorization result. Pack status and documentation must preserve the synthetic-oracle limitation.

F-08 — Migration table formatting contains literal escaped newline artifacts in several rows. Repair presentation and then verify every one of the 43 mappings individually. Range mappings are not sufficient evidence for a case-level migration.

## 7. Migration procedure

1. Freeze v1.0.0 pack and schema as historical inputs; do not edit them.
2. Create a 43-row migration ledger with one row per source case, recording source disposition, source reason, source parser result, target stage, target fields, dependency IDs, unresolved interpretation, and reviewer disposition.
3. Resolve SYN-020, SYN-019, ADV-006, ADV-008 and all other cases against the original corpus protocol, not assumptions introduced by this proposal.
4. Adopt the stage matrix and reason registries before authoring a target pack.
5. Revise the v1.1 schema to enforce local stage/result rules.
6. Specify a separate referential validator contract and its failure codes.
7. Generate a v1.1 pack only after all 43 ledger rows are resolved and independently reviewed.
8. Preserve exact source-to-target traceability and report any intentionally non-isomorphic migration.
9. Validate schema and referential integrity separately; do not claim execution or provider qualification from fixture validity.

## 8. Open decisions

- Whether parser cases should reference one immutable snapshot fixture (recommended) or duplicate exact text with a content-binding mechanism.
- Whether END_TO_END fixtures should inline all stage data or use explicit dependencies plus an end-to-end assertion record.
- Whether EFFECT_AUTHORIZATION cases should be allowed to depend on a parser case that is itself END_TO_END (not recommended; keep dependency stage exact).
- Final stage-specific reason vocabularies and mapping for every v1.0 reason.
- Whether a synthetic ALLOW outcome is needed at all in the initial v1.1 pack, or whether authorization fixtures should begin with DENY-only cases.

## 9. Status and limits

This document is a design proposal, not adopted policy. It does not amend canonical SEI, DMSC, or the Owner's command contract. No code, schema, pack, validator, tests, build, browser, provider, extension, device, notification, composer, submission, or network effect was executed. Formal Memory Gate remains BLOCKED for gated engineering. All work remains confined to SEI-perposal.
