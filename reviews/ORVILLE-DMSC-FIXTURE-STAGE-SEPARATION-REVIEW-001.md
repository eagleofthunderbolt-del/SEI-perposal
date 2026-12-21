# DMSC Fixture Semantics Review — Stage Separation

- ID: ORVILLE-DMSC-FIXTURE-STAGE-SEPARATION-REVIEW-001
- Date: 2026-12-22
- Status: DESIGN REVIEW / PROPOSAL; NOT ADOPTED
- Scope: SEI-perposal only
- Reviewed artifacts:
  - `proposals/SEIP-DMSC-CONTROLLED-CORPUS-AND-QUALIFICATION-001.md`
  - `fixtures/dmsc/SEIP-DMSC-FIXTURE-PACK-001.json`
  - `fixtures/dmsc/SEIP-DMSC-FIXTURE-PACK-001.schema.json`
  - `proposals/SEIP-DMSC-FIXTURE-VALIDATOR-001.md`
- No canonical SEI or adjacent repository files were changed.

## 1. Executive finding

The current fixture record has one `expected_disposition` and one `expected_reason`, while the DMSC protocol describes multiple independently meaningful stages: complete message snapshot acquisition, parsing, and effect authorization/revalidation.

This permits stage conflation. In particular, a snapshot can remain a valid immutable record even after its source document changes; the later effect context may nevertheless be stale and must be denied. A single disposition cannot express both facts without ambiguity.

## 2. Findings

### F-01 — Snapshot disposition and effect authorization are conflated

**Evidence:** The controlled corpus describes SYN-020 as DOM mutation after parse but before effect authorization, with the expected outcome “REJECT effect context as stale.” ADV-008 describes a hostile mutation between composer revalidation and insertion. The current fixture schema has only `expected_disposition`, `expected_reason`, and `expected_effect = NONE`.

**Risk:** A validator or future test harness may incorrectly classify a valid captured snapshot as invalid, or may treat snapshot acceptance as sufficient to authorize an effect. The current schema cannot express “snapshot accepted; effect authorization denied.”

**Recommendation:** Add explicit stage semantics in a new schema/pack version. At minimum distinguish:
- `snapshot_disposition`: ACCEPT / REJECT / NOT_APPLICABLE;
- `parser_result`: NO_COMMAND / ONE_COMMAND / MULTIPLE_COMMANDS / NOT_RUN;
- `effect_authorization`: NOT_APPLICABLE / ALLOW / DENY;
- `effect_authorization_reason`: NONE or a stable denial reason.

Keep `expected_effect = NONE` as the invariant that corpus execution itself never performs a side effect. An authorization expectation is not an executed effect.

### F-02 — ADV-006 and ADV-008 test different lifecycle stages

**Evidence:** ADV-006 says page text changes after digest calculation while parser consumes immutable captured bytes. ADV-008 says hostile script mutates the DOM between composer revalidation and insertion.

**Risk:** Both are currently represented as simple REJECT/ACCEPT fixture dispositions even though ADV-006 tests snapshot immutability and ADV-008 tests effect-time freshness/TOCTOU.

**Recommendation:** Mark ADV-006 as snapshot accepted with immutable expected text, and effect authorization NOT_APPLICABLE unless a separate currentness requirement is explicitly under test. Mark ADV-008 as snapshot NOT_APPLICABLE or ACCEPT (depending on whether the fixture includes a previously accepted snapshot), and effect authorization DENY with `EFFECT_CONTEXT_STALE`. Never model insertion as an effect performed by the corpus.

### F-03 — Rejection reason taxonomy is not closed

**Evidence:** The JSON Schema permits any non-empty string for `expected_reason`. The validator contract lists stable reason checks but does not define one canonical enum covering all stages.

**Risk:** Near-duplicate reason strings, spelling drift, and incompatible stage meanings may silently pass schema validation.

**Recommendation:** In the next version, define separate enumerations for snapshot rejection, parser ambiguity, and effect authorization denial. Preserve source-native distinctions; do not merge reasons solely because their names look similar.

### F-04 — Current schema cannot express NOT_APPLICABLE

**Evidence:** The controlled corpus record format permits `NOT_APPLICABLE`, but the synthetic-only JSON Schema restricts `expected_disposition` to ACCEPT or REJECT.

**Risk:** The schema is narrower than the protocol record model. Cases that test only parsing or only effect authorization have no honest way to declare the snapshot stage out of scope.

**Recommendation:** Introduce explicit stage applicability in the next version. Do not overload REJECT to mean “this stage is not being tested.”

### F-05 — Current validator's ACCEPT rule is too broad for a multi-stage corpus

**Evidence:** The validator contract requires every ACCEPT case to have non-null exact text and parser result NO_COMMAND or ONE_COMMAND.

**Risk:** A future effect-only test may legitimately have no snapshot oracle in its own record, while the current rule forces unrelated fields into it. Conversely, it could encourage false snapshot rejection just to satisfy the validator.

**Recommendation:** Scope required fields and invariants by the stage under test. For snapshot-stage cases, require exact text for ACCEPT. For parser-stage cases, require a valid snapshot fixture reference and parser result. For effect-stage cases, require a prior snapshot/parser context reference and an explicit effect authorization result.

## 3. Proposed next-version record model

A future version should make the stage under test explicit and bind cross-stage fixtures by stable references:

- `case_stage`: SNAPSHOT | PARSER | EFFECT_AUTHORIZATION | END_TO_END;
- `snapshot_result`: ACCEPT | REJECT | NOT_APPLICABLE;
- `snapshot_reason`: stable stage-specific reason or NONE;
- `expected_text`: exact oracle where snapshot content is in scope;
- `parser_result`: NO_COMMAND | ONE_COMMAND | MULTIPLE_COMMANDS | NOT_RUN;
- `parser_reason`: stable parser reason or NONE;
- `effect_authorization`: ALLOW | DENY | NOT_APPLICABLE;
- `effect_authorization_reason`: stable effect-stage reason or NONE;
- `expected_effect`: always NONE for this corpus;
- `depends_on_case_ids`: explicit prior-stage fixture references where needed.

This is a design recommendation, not an approved migration. Existing v1.0.0 fixtures should remain immutable until a new version is deliberately authored and reviewed.

## 4. Other validator consistency notes

- JSON Schema cannot enforce uniqueness of `corpus_case_id` across array items; the contract correctly places that in cross-record validation.
- The schema's 40-hex provenance pattern checks syntax only, not commit existence, author identity, or provenance authenticity.
- The current pack's `content_digest` null rule is appropriate until canonical serialization and digest scope are specified.
- The fixed 35/8 inventory is intentionally version-specific but requires a new schema/contract version when inventory changes.
- The current synthetic-only schema correctly excludes CAPTURED evidence; live captures need separate privacy and provenance controls.
- The corpus invariant `expected_effect = NONE` is essential and must remain independent from an expected authorization decision.

## 5. Decision and next step

Recommend a versioned v1.1 design amendment before implementing a validator against v1.0.0. Do not mutate v1.0.0 fixtures in place to retrofit stage semantics. Preserve v1.0.0 as a historical synthetic pack and mark it as having a documented stage-model limitation.

No validator implementation, schema validation run, tests, browser interaction, provider qualification, composer mutation, notification, or message submission was performed in this review.

Formal Memory Gate remains BLOCKED for gated engineering. Proposal-only work may continue within SEI-perposal under the Owner's explicit workspace boundary.
