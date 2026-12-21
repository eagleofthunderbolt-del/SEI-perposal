# ORVILLE — DMSC v1.1 Stage-Model Conformance Challenge

**Date:** 2026-12-22  
**Task:** SEIP-RESTART-001  
**Status:** Static design review; proposal only  
**Workspace:** SEI-perposal only  
**Canonical SEI:** strictly read-only

## 1. Review target

- Migration proposal: `proposals/SEIP-DMSC-FIXTURE-MIGRATION-001.md`, blob `e5f4a184c069de214bd6c10162249b7d6c0850ff`.
- Proposed v1.1 schema: `fixtures/dmsc/SEIP-DMSC-FIXTURE-PACK-001.v1.1.schema.json`, blob `6ae0dc25c407be24203a1b73b3d843f0914fb203`.
- Historical v1.0 pack: `fixtures/dmsc/SEIP-DMSC-FIXTURE-PACK-001.json`, blob `b45d121a17663b333828f09e809f3877f5626f53`.
- Controlling corpus protocol: `proposals/SEIP-DMSC-CONTROLLED-CORPUS-AND-QUALIFICATION-001.md`, blob `241388c52dfa3c1840826dc5a78cb453b27a6b44`.

Review method: source-level inspection only. No JSON Schema validator, migration script, fixture generation, tests, provider, browser, device or effect operation was run.

## 2. Findings

### DMSC-V11-01 — Stage discriminator is not semantically enforced

**Severity: HIGH**

The schema enumerates SNAPSHOT, PARSER, EFFECT_AUTHORIZATION and END_TO_END, but its conditional constraints are driven mostly by individual result fields, not by case_stage. As written, a case labelled SNAPSHOT can declare parser_result ONE_COMMAND or effect_authorization ALLOW if the other field constraints happen to pass. A PARSER case can declare parser_result NOT_RUN while still satisfying the broad shape. END_TO_END does not require all three stages to be meaningfully evaluated.

**Impact:** the case_stage label can disagree with the actual evaluated lifecycle, defeating the principal purpose of v1.1.

**Recommendation:** add case_stage-specific allOf branches. SNAPSHOT cases must have parser/effect fields NOT_APPLICABLE or explicitly defined downstream semantics. PARSER cases must bind to an accepted snapshot (inline or through a typed dependency) and require a parser result other than NOT_RUN/NOT_APPLICABLE. EFFECT_AUTHORIZATION cases must require accepted snapshot plus ONE_COMMAND and a non-NOT_APPLICABLE authorization result. END_TO_END must require all stage outcomes with explicit allowed combinations.

### DMSC-V11-02 — Parser outcomes are not generally bound to accepted snapshot evidence

**Severity: HIGH**

The current schema requires snapshot_result ACCEPT only for MULTIPLE_COMMANDS and effect ALLOW/DENY. It does not generally require an accepted snapshot for NO_COMMAND, ONE_COMMAND or MALFORMED_COMMAND. It also does not require expected_text or a typed dependency for parser cases.

**Impact:** a parser result can exist without evidence of the exact immutable bytes parsed. This weakens reproducibility and allows contradictory fixture records.

**Recommendation:** require parser_result values representing actual parsing to bind to exactly one accepted snapshot input. Prefer an explicit snapshot_ref or a clearly constrained inline-snapshot mode. Reject zero or multiple source bindings.

### DMSC-V11-03 — NOT_RUN and NOT_APPLICABLE reason/value consistency is incomplete

**Severity: MEDIUM**

The schema constrains parser_reason when parser_result is NOT_APPLICABLE, but does not symmetrically constrain NOT_RUN. It does not define the reason semantics for NO_COMMAND, ONE_COMMAND, MALFORMED_COMMAND, ALLOW and several other result states. Snapshot REJECT only excludes the literal NONE, leaving arbitrary free-form reason strings.

**Impact:** producers can encode inconsistent status/reason pairs and validators cannot reliably compare outcomes across records.

**Recommendation:** define stage-specific reason enums or versioned vocabularies and explicit result/reason cross-field tables. Keep unknown future values rejectable under the declared schema version.

### DMSC-V11-04 — Dependency references lack schema-level integrity

**Severity: MEDIUM**

depends_on_case_ids has unique ID-shaped strings, but JSON Schema alone does not ensure that referenced IDs exist, are unique in the pack, have the required stage, or form an acyclic graph. The migration text mentions these invariants, but the proposed schema cannot enforce them.

**Impact:** a pack may be structurally valid while its parser/effect evidence chain is dangling, ambiguous or cyclic.

**Recommendation:** specify a separate deterministic cross-record validator contract with checks for unique case IDs, reference resolution, dependency stage/type, cardinality, no self-reference and cycle rejection. Do not describe JSON Schema validation as full pack validation.

### DMSC-V11-05 — Migration table contains literal escape artifacts and underspecified ranges

**Severity: MEDIUM**

The retrieved migration table contains literal backslash-n sequences embedded at the ends of several rows (including SYN-025..030, SYN-031..033 and SYN-034), rather than clean Markdown row separators. In addition, broad ranges hide per-case differences and the prose below the table changes the proposed treatment of SYN-020 without a fully reconciled row-level mapping.

**Impact:** reviewers cannot reliably audit the mapping as a single authoritative table; automated extraction is also fragile.

**Recommendation:** rewrite as one row per fixture ID (43 rows), with explicit source stage, target stage, snapshot result/reason/text source, parser result/reason, effect decision/reason and dependency references. Remove literal escape sequences.

### DMSC-V11-06 — END_TO_END and effect authorization terminology can imply real permission

**Severity: MEDIUM**

The schema uses effect_authorization ALLOW/DENY while expected_effect is always NONE. The migration text correctly says ALLOW is only a predicted synthetic decision, but the schema description and field naming do not carry that limitation into each record.

**Impact:** consumers may mistake a fixture's expected authorization outcome for a capability grant or actual action authorization.

**Recommendation:** either rename the field to expected_effect_authorization_decision, or make the schema/protocol unambiguous that it is an oracle expectation only, never a runtime capability. Preserve expected_effect=NONE and prohibit consumers from treating fixture data as authority.

## 3. Additional design decision

The model should distinguish an immutable snapshot's historical validity from current effect-context freshness. A snapshot can remain ACCEPT as a record of bytes that were captured correctly while a later effect decision is DENY because the originating document/window/context changed. This distinction should be explicit in case dependencies and examples; do not retroactively mark a valid historical snapshot REJECT merely because a later effect is stale.

## 4. Recommended correction sequence

1. Freeze the present v1.1 schema and migration proposal as reviewed drafts; do not overwrite v1.0.0.
2. Resolve the stage transition matrix and inline-versus-reference snapshot input model.
3. Define result/reason vocabularies and cross-record validation requirements.
4. Produce a clean 43-row migration map with explicit case-level decisions.
5. Only then generate a v1.1 fixture pack.
6. Independently review the schema and migration before any validator implementation is considered.

## 5. Disposition

**NOT READY FOR V1.1 FIXTURE GENERATION.** The separation concept is sound, but the current schema does not yet enforce its advertised stage semantics. The next safe increment is a revised design/schema proposal and explicit mapping, not implementation.

## 6. Activity and governance boundary

This is a static proposal-side review in SEI-perposal. It does not change the v1.0 pack/schema, adopt DMSC, authorize a validator implementation, or claim test execution. Technical Memory Gate remains BLOCKED for gated engineering. Canonical SEI, Shouter, Odin, Hooker and Notion remain untouched.