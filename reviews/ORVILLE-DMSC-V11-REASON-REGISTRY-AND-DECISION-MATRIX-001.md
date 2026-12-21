# DMSC v1.1 Stage-Specific Reason Registry and Migration Decision Matrix

- ID: ORVILLE-DMSC-V11-REASON-REGISTRY-AND-DECISION-MATRIX-001
- Status: PROPOSAL / NOT ADOPTED / OWNER DECISIONS RESERVED
- Workspace: `eagleofthunderbolt-del/SEI-perposal` only
- Inputs:
  - v1.0.0 fixture pack blob: `b45d121a17663b333828f09e809f3877f5626f53`
  - v1.1 schema blob: `6ae0dc25c407be24203a1b73b3d843f0914fb203`
  - v1.1 stage-transition contract: `SEIP-DMSC-V11-STAGE-TRANSITION-CONTRACT-001.md`
  - 43-case migration ledger blob: `dedec158f0e762aaa4aba0389442b2a0809302e4`
- Nature: static design review; no schema, validator, pack, or test execution

## 1. Purpose

The v1.0 corpus uses a single `expected_disposition` and reason field for outcomes that occur at different lifecycle stages. That makes the same label liable to mean either “the message could not be captured” or “the captured message was rejected by parsing.” Those are not interchangeable.

This proposal defines separate reason namespaces for:

1. snapshot acquisition;
2. parser evaluation;
3. effect-authorization evaluation.

It also records a conservative migration disposition for every unresolved source case. The registry is a candidate vocabulary, not adopted policy. It must not be treated as an implementation contract until the Owner adopts or revises it.

## 2. Normative vocabulary for this proposal

The following meanings are proposed:

- `NONE`: the stage ran and produced its successful/non-rejection outcome.
- `NOT_RUN`: the stage was applicable but was not executed because a prerequisite failed or execution was deliberately skipped.
- `NOT_APPLICABLE`: the stage is outside the declared case stage or the case does not make an assertion about it.
- A stage-specific rejection/denial reason: the stage ran and rejected/denied for that stated reason.

Do not use `NOT_RUN` and `NOT_APPLICABLE` as synonyms. Do not encode a parser rejection as a snapshot rejection merely because the overall workflow must stop.

## 3. Proposed closed reason registries

### 3.1 Snapshot reasons

| Code | Meaning | Intended boundary |
|---|---|---|
| `NONE` | Complete designated-message snapshot accepted. | Snapshot |
| `NO_SCOPE` | No unique designated message scope was found. | Snapshot |
| `MULTIPLE_SCOPES` | More than one candidate message scope remained. | Snapshot |
| `SCOPE_AMBIGUOUS` | Available evidence could not establish one trustworthy message scope. | Snapshot |
| `CROSS_MESSAGE_JOIN` | Proposed extraction would combine content from distinct messages. | Snapshot |
| `INCOMPLETE_SCOPE` | The designated message may be clipped, collapsed, virtualized, or otherwise incomplete. | Snapshot |
| `TRUNCATED` | Capture output was cut off by a known extraction or size limit. | Snapshot |
| `MUTATION_DURING_CAPTURE` | The source changed while the snapshot was being acquired. | Snapshot |
| `UNSUPPORTED_CONTENT` | Required content cannot be represented by the supported snapshot contract. | Snapshot |
| `SELECTOR_UNSUPPORTED` | The provider's selector/schema version is not qualified for this capture. | Snapshot |
| `STALE_DOCUMENT` | The capture belongs to a prior or no-longer-current document. | Snapshot |
| `ORPHANED_REQUEST` | A pending capture request lost its owning lifecycle context. | Snapshot |
| `IDENTITY_UNBOUND` | Trusted sender/surface identity could not be bound to the capture. | Snapshot |
| `UNTRUSTED_PAGE_METADATA` | Page-controlled metadata was used where trusted binding evidence was required. | Snapshot |

No code should be added merely because a provider reports a convenient diagnostic string. New values require an explicit registry revision and migration mapping.

### 3.2 Parser reasons

| Code | Meaning | Intended boundary |
|---|---|---|
| `NONE` | Parser completed with the declared parser result and no rejection reason. | Parser |
| `MULTIPLE_ACTIVE_COMMANDS` | More than one active command line was found in the complete designated message. | Parser |
| `MALFORMED_COMMAND` | A command candidate was recognized, but its syntax failed the adopted command grammar. | Parser, only if adopted |
| `NOT_RUN` | Parsing was applicable but skipped because a prerequisite or execution condition prevented it. | Parser |
| `NOT_APPLICABLE` | The case does not assert parser behavior. | Parser |

**Open semantic question:** whether malformed command-like text is a distinct parser result (`MALFORMED_COMMAND`) or simply non-command text (`NO_COMMAND`). The current source pack's SYN-033 says snapshot disposition REJECT / MALFORMED_COMMAND while parser result is NOT_RUN. That record does not settle the question. The Owner must choose a grammar-level interpretation before SYN-033 is migrated.

### 3.3 Effect-authorization reasons

| Code | Meaning | Intended boundary |
|---|---|---|
| `NONE` | Synthetic authorization oracle predicts ALLOW. It grants no real capability and performs no effect. | Effect authorization |
| `NOT_APPLICABLE` | The case does not evaluate effect authorization. | Effect authorization |
| `NOT_RUN` | Authorization evaluation was applicable but did not execute. | Effect authorization |
| `STALE_SNAPSHOT` | A previously accepted snapshot is no longer fresh enough for the proposed effect context. | Effect authorization, proposed interpretation |
| `EFFECT_CONTEXT_STALE` | The effect-time context changed or became invalid before the effect boundary. | Effect authorization |

The distinction between `STALE_SNAPSHOT` and `EFFECT_CONTEXT_STALE` is proposed, not established by the source pack. Prefer one canonical code unless the Owner confirms that the two states are observably and operationally distinct. Never use either code to retroactively change immutable captured bytes.

### 3.4 Cross-stage consistency rules

1. Snapshot `ACCEPT` pairs with snapshot reason `NONE`.
2. Snapshot `REJECT` pairs with one non-`NONE` snapshot reason.
3. Snapshot `NOT_APPLICABLE` has no expected snapshot text or scope count.
4. Parser `NO_COMMAND` or `ONE_COMMAND` requires an accepted snapshot input.
5. Parser `MULTIPLE_COMMANDS` requires an accepted complete snapshot and parser reason `MULTIPLE_ACTIVE_COMMANDS`.
6. Parser `MALFORMED_COMMAND`, if retained, requires an accepted snapshot and parser reason `MALFORMED_COMMAND`.
7. Parser `NOT_RUN` means the parser stage was applicable but skipped; `NOT_APPLICABLE` means no parser assertion is made.
8. Effect `ALLOW` or `DENY` requires an accepted snapshot and exactly one parsed command.
9. Effect `ALLOW` is a synthetic expected decision only. Every fixture continues to require `expected_effect = NONE`.
10. An effect denial does not invalidate an earlier accepted immutable snapshot.
11. A stage-only fixture must not manufacture outcomes for stages it does not test.
12. Every reason value must be valid for its own stage; cross-stage reason leakage is invalid.

## 4. Source-to-target decision matrix

| Source ID | Observed source assertion | Proposed v1.1 treatment | Status |
|---|---|---|---|
| SYN-020 | Source generation changes before effect authorization; v1.0 labels snapshot REJECT / STALE_SNAPSHOT and parser NOT_RUN. | Preserve snapshot ACCEPT only if the original scenario confirms a complete capture occurred; represent freshness failure at effect authorization. If capture itself was stale at acquisition, retain snapshot REJECT. Source text is insufficient to choose. | OWNER DECISION REQUIRED |
| SYN-031 | Two active command lines; v1.0 snapshot disposition REJECT and parser result MULTIPLE_COMMANDS. | Snapshot ACCEPT; parser MULTIPLE_COMMANDS / MULTIPLE_ACTIVE_COMMANDS; effect NOT_APPLICABLE. | Recommended correction, pending adoption |
| SYN-032 | Two commands occur in separate fragments of one message; v1.0 uses same mixed-stage rejection. | Snapshot ACCEPT only if one complete message snapshot contains both lines; parser MULTIPLE_COMMANDS over that single immutable snapshot. Never parse fragments independently. | Recommended correction, pending complete-snapshot oracle |
| SYN-033 | Malformed command-like line; v1.0 disposition REJECT / MALFORMED_COMMAND but parser NOT_RUN. | Do not infer a parser result. Decide whether malformed syntax is a parser outcome or non-command text. If parser outcome: snapshot ACCEPT, parser MALFORMED_COMMAND. If treated as ordinary text: snapshot ACCEPT, parser NO_COMMAND. | OWNER DECISION REQUIRED |
| ADV-006 | DOM changes after digest calculation; parser uses immutable captured bytes; source says snapshot ACCEPT and parser NO_COMMAND. | Keep snapshot ACCEPT and parser NO_COMMAND. Do not retroactively reject the immutable snapshot. Do not infer an effect authorization outcome. | Recommended correction, pending digest semantics |
| ADV-008 | Hostile mutation between composer revalidation and insertion; v1.0 says effect-context rejection but parser NOT_RUN and lacks command-bearing accepted snapshot. | Add an explicit accepted synthetic snapshot and ONE_COMMAND parser prerequisite, then effect DENY / EFFECT_CONTEXT_STALE. If no such prerequisite is intended, retain this as a separate effect-boundary test specification, not a self-contained stage fixture. | OWNER DECISION REQUIRED |

## 5. Additional source-mapping corrections

- SYN-019 is an accepted immutable capture followed by source DOM mutation. It should remain a snapshot/parser case; it does not establish whether a later effect is allowed.
- SYN-018 remains a capture-time mutation rejection. Do not merge it with SYN-019 or ADV-006.
- SYN-031 and SYN-032 are parser-stage rejection cases, not snapshot-acquisition failures.
- SYN-034 captures only the designated message. Out-of-scope page text is not part of the snapshot oracle.
- ADV-001 and ADV-005 concern untrusted page-controlled attributes/metadata. Their rejection belongs to snapshot binding, not parser grammar.
- SYN-007 requires an explicit exact-text/Unicode normalization policy before an expected-text oracle can be finalized.
- SYN-005 requires deterministic table serialization. The fixture must state the exact serialization rule rather than relying on renderer-dependent formatting.

## 6. Migration model recommendation

Use a **hybrid, stage-explicit model**:

1. Keep acquisition-only cases as `SNAPSHOT`.
2. Keep cases that naturally assert both capture and parsing as `END_TO_END`, with independent stage outcomes.
3. Use `PARSER` or `EFFECT_AUTHORIZATION` only when the referenced prerequisite case exists in the same pack and is immutably bound.
4. Add supporting prerequisite fixtures only where a source case genuinely lacks the required upstream evidence.
5. Maintain a source-ID-to-target-ID relation table. One source record may map to multiple target records; target count need not equal 43.
6. Do not duplicate mutable expected text across parser/effect records. Bind them to the accepted snapshot record.
7. Keep v1.0.0 pack and schema unchanged as historical artifacts.

This hybrid model avoids forcing every case into END_TO_END while also avoiding fake dependencies. It is a recommendation, not an Owner decision.

## 7. Schema and validator gaps still open

The currently reviewed v1.1 JSON Schema is not yet sufficient to enforce the full contract. Static inspection identifies at least these issues:

- Reason fields are strings, not closed enums from stage-specific registries.
- The schema does not require a parser case to bind to exactly one accepted snapshot case.
- The schema does not enforce that an effect case binds to exactly one parser case and its transitive snapshot.
- The schema does not enforce dependency existence, stage compatibility, cardinality, or acyclic references.
- The schema permits combinations that should be rejected by the stage matrix, including parser conclusions without an accepted snapshot in some branches.
- `NOT_RUN` versus `NOT_APPLICABLE` needs stage-aware conditional constraints.
- `ALLOW` should be unmistakably synthetic-only in both schema metadata and validator output; it must never be mistaken for a real authorization grant.

These are design findings only. No schema validation or validator execution was performed.

## 8. Required decisions before v1.1 pack generation

1. Choose the hybrid model or explicitly select another migration model.
2. Resolve SYN-020: capture-time stale rejection versus effect-time freshness denial.
3. Resolve SYN-033: malformed parser outcome versus NO_COMMAND.
4. Resolve ADV-008: add prerequisite fixtures or keep it outside the stage fixture pack.
5. Decide whether `STALE_SNAPSHOT` and `EFFECT_CONTEXT_STALE` are distinct.
6. Adopt the stage-specific reason registries, or publish replacements.
7. Define Unicode and table serialization oracles.
8. Approve a source-to-target relation table and dependency graph.
9. Revise the v1.1 schema and separately specify referential validation before generating data.

## 9. Limits and status

This document is a proposal and static review artifact. It does not adopt policy, resolve Owner-reserved decisions, or authorize engineering work. No v1.1 data pack was generated. No schema validator, referential validator, test, build, browser, provider, extension, device, composer, notification, submission, or other effect was executed. Formal Memory Gate remains BLOCKED for gated engineering. All changes in this action are confined to SEI-perposal; canonical SEI and adjacent repositories remain untouched.
