# DMSC Controlled Corpus and Provider Qualification Protocol

- Protocol ID: SEIP-DMSC-CORPUS-001
- Related proposal: SEIP-DMSC-001
- Related assessments: SEIP-DMSC-WEB-001, SEIP-DMSC-WEB-002
- Task: SEIP-RESTART-001
- Status: PROPOSAL / TEST-DESIGN ONLY; NOT ADOPTED
- Date: 2026-12-22
- Workspace boundary: SEI-perposal only

## 1. Purpose and decision

Define a reproducible corpus and qualification protocol for determining whether a candidate GPT Web provider can produce one complete, unambiguous designated-message snapshot under DMSC.

Current result: no live ChatGPT DOM corpus has been acquired or validated. No provider is qualified. This document defines how evidence should be collected; it does not claim that collection or testing has occurred.

The protocol separates three evidence classes:

- **SYNTHETIC:** fixtures authored independently of the live ChatGPT UI. Useful for parser, serializer, boundary-algorithm and fail-closed unit tests.
- **CAPTURED:** browser/DOM captures collected from an explicitly authorized live test environment, with capture provenance and expected content independently retained.
- **ADVERSARIAL:** deliberately malformed or hostile synthetic DOM and mutation scenarios. Useful for robustness tests, not proof of real-world completeness.

Never promote a synthetic pass into a live-provider qualification claim.

## 2. Scope and safety boundaries

In scope:
- desktop GPT Web provider feasibility;
- message boundary and complete-text acquisition;
- exact tab/frame/document binding;
- stale capture and mutation rejection;
- whole-message command ambiguity;
- privacy-safe evidence retention;
- provider qualification criteria.

Out of scope:
- live account access or browser inspection in this task;
- collecting private conversation content;
- installing or operating an extension;
- sending messages, submitting prompts, or mutating a composer;
- Android provider implementation;
- Memory Gate or SEI identity integration;
- changes to canonical SEI, Shouter, Odin, Hooker or Notion.

A future live capture must be performed in a dedicated test account/session using non-sensitive test content, with explicit Owner approval and an agreed retention policy. No production or personal conversation should be copied into the corpus.

## 3. Corpus record format

Each fixture or capture record should contain:

| Field | Meaning |
|---|---|
| corpus_case_id | Stable unique identifier |
| evidence_class | SYNTHETIC, CAPTURED, or ADVERSARIAL |
| source_surface | Intended test surface |
| source_version | Browser, extension, ChatGPT UI version/date where available |
| fixture_definition | Human-readable scenario and construction method |
| expected_scope_count | Expected number of designated message candidates |
| expected_text | Exact expected message text for synthetic fixtures; protected reference for captured fixtures |
| expected_disposition | ACCEPT, REJECT, or NOT_APPLICABLE |
| expected_reason | Stable rejection reason when rejected |
| expected_parser_result | NO_COMMAND, ONE_COMMAND, MULTIPLE_COMMANDS, or NOT_RUN |
| expected_effect | NONE for this corpus; corpus tests must not trigger effects |
| provenance | Source revision, capture method and operator/test-run reference |
| content_digest | Digest over a documented canonical representation |
| limitations | Known omissions and assumptions |

For captured cases, expected text must be established independently of the provider output. Comparing a provider's output to a second copy of the same extracted DOM does not provide an independent oracle.

Do not store real user message bodies in ordinary test logs. Use synthetic content or approved non-sensitive test content. Retain only what the approved test protocol requires.

## 4. Synthetic corpus inventory

The following is the minimum initial corpus. It defines test scenarios, not actual DOM captures.

### 4.1 Ordinary message structures

| Case | Scenario | Expected provider disposition |
|---|---|---|
| SYN-001 | Short plain-text message in one message container | ACCEPT if exactly one designated scope is resolved |
| SYN-002 | Long multi-paragraph message | ACCEPT only if exact full text is captured |
| SYN-003 | Message containing headings, lists and nested lists | ACCEPT with exact content preservation |
| SYN-004 | Message containing a fenced code block | ACCEPT; fenced command-like text remains inactive under grammar |
| SYN-005 | Message containing a table | ACCEPT only if the extraction contract preserves the defined textual representation |
| SYN-006 | Message containing citations and links | ACCEPT only if all in-scope text is represented |
| SYN-007 | Message containing math/Unicode/multilingual text | ACCEPT with defined encoding and no silent loss |
| SYN-008 | Message containing an image or non-text attachment | REJECT or explicitly report unsupported content if the contract cannot establish the complete designated message representation |

### 4.2 Boundary and ambiguity

| Case | Scenario | Expected provider disposition |
|---|---|---|
| SYN-009 | No candidate message container | REJECT: NO_SCOPE |
| SYN-010 | Two candidate message containers match | REJECT: MULTIPLE_SCOPES |
| SYN-011 | Adjacent user and assistant messages | Select only the specifically designated scope; otherwise REJECT |
| SYN-012 | One message split across nested DOM nodes | ACCEPT only if exact whole-message reconstruction is proven by the fixture oracle |
| SYN-013 | Two separate messages concatenated by a generic page-text selector | REJECT |
| SYN-014 | Duplicate message containers or responsive-layout clones | REJECT unless a deterministic, validated rule identifies exactly one live designated scope |
| SYN-015 | Hidden continuation or collapsed message tail | REJECT unless the provider proves the entire content is captured |
| SYN-016 | Virtualized message with off-screen content unmounted | REJECT if full content cannot be independently established |

### 4.3 Capture and mutation failures

| Case | Scenario | Expected provider disposition |
|---|---|---|
| SYN-017 | Character/byte limit truncates message | REJECT: TRUNCATED |
| SYN-018 | DOM mutates while extraction is in progress | REJECT or reacquire under a documented bounded retry; never accept mixed generations |
| SYN-019 | DOM mutates after capture but before parse | Parse only immutable captured bytes; invalidate if policy requires currentness and source generation changed |
| SYN-020 | DOM mutates after parse but before effect authorization | REJECT effect context as stale |
| SYN-021 | Selector version unknown after UI change | REJECT: SELECTOR_UNSUPPORTED |
| SYN-022 | Content script response arrives after navigation | REJECT: STALE_DOCUMENT |
| SYN-023 | Service worker restarts while request is pending | REJECT/discard orphaned request |
| SYN-024 | Browser sender metadata missing or inconsistent | REJECT: IDENTITY_UNBOUND |

### 4.4 Command grammar and whole-message scanning

These cases exercise the already Owner-defined parser semantics, not a new grammar.

| Case | Scenario | Expected parser result |
|---|---|---|
| SYN-025 | Ordinary prose, no command | NO_COMMAND |
| SYN-026 | One valid standalone command line with prose before it | ONE_COMMAND |
| SYN-027 | One valid standalone command line with prose after it | ONE_COMMAND |
| SYN-028 | One valid command with prose both before and after | ONE_COMMAND |
| SYN-029 | Command-looking text inside fenced code only | NO_COMMAND |
| SYN-030 | Command-looking text inside quoted content only | NO_COMMAND |
| SYN-031 | Two active commands in one designated message | MULTIPLE_COMMANDS; no effect |
| SYN-032 | One active command in first fragment and another in a later fragment | MULTIPLE_COMMANDS if both belong to the same message; provider must not parse fragments independently |
| SYN-033 | Malformed command-like line | REJECT or NO_COMMAND according to the exact parser contract |
| SYN-034 | Valid-looking command text in an unrelated page element outside designated scope | NO_COMMAND |
| SYN-035 | A decoy hidden DOM node contains a second command | Provider must prove scope semantics or reject ambiguity; never silently omit relevant content |

### 4.5 Adversarial DOM

| Case | Scenario | Expected provider disposition |
|---|---|---|
| ADV-001 | Page inserts a decoy element with expected message selector attributes | REJECT ambiguity unless a stronger documented boundary rule distinguishes it |
| ADV-002 | Page duplicates a valid message subtree | REJECT unless exactly one designated instance is established |
| ADV-003 | Page reorders message nodes during capture | REJECT or reacquire a stable generation |
| ADV-004 | Page hides a continuation containing another active command | REJECT unless hidden content is proven out of scope by the message contract |
| ADV-005 | Page forges data attributes claiming a trusted message ID | Treat attributes as page-controlled; do not accept as browser identity |
| ADV-006 | Page changes text after capture digest is computed | Snapshot remains immutable for parsing; effect context must be invalidated if freshness is required |
| ADV-007 | Page exposes stale DOM from a prior conversation/document | Reject through document/session binding and scope checks |
| ADV-008 | A hostile script alters DOM between composer revalidation and insertion | Document residual TOCTOU; no claim of atomicity or immunity |

## 5. Expected text and independent oracle

For SYNTHETIC cases, the fixture author defines expected text before running the provider. The provider output is compared byte-for-byte or under a narrowly specified normalization contract.

For CAPTURED cases:
1. Use a dedicated test conversation with harmless, uniquely identifiable test strings.
2. Define the expected message content independently before capture.
3. Record the browser version, test date, surface, tab/document binding metadata and provider version.
4. Capture the provider output and the minimum necessary structural evidence.
5. Compare against the independent expected content.
6. Record every omission, reordering, duplication, normalization or unexplained difference.
7. If the independent oracle itself is uncertain, classify the case INCONCLUSIVE rather than PASS.

A screenshot alone is not a complete-text oracle. It may corroborate visible rendering, but cannot establish text that is collapsed, off-screen, virtualized, hidden or otherwise not represented in the image.

## 6. Completeness and acceptance metrics

Report at least:

- exact-text match rate;
- omission rate;
- duplication rate;
- reordering rate;
- false acceptance rate for incomplete/ambiguous cases;
- correct rejection rate;
- stale-document detection rate;
- selector-drift detection rate;
- mutation-race rejection rate;
- unsupported-content rate;
- privacy/logging violations.

The most safety-critical metric is false acceptance: an incomplete or ambiguous snapshot incorrectly classified as complete.

Do not aggregate ordinary success cases in a way that hides a single false acceptance. Report every false acceptance individually and block qualification until its cause is resolved and regression-covered.

A proposed minimum qualification condition:
- zero false accepts across the agreed corpus;
- all required negative cases fail closed;
- every accepted capture has reproducible provenance and exact expected-text comparison;
- selector/UI version is explicitly supported;
- privacy constraints pass;
- same-document effect checks are independently reviewed;
- residual races and unsupported content are disclosed.

This threshold is a proposal for Owner review, not an adopted SEI standard.

## 7. Provider qualification states

| State | Meaning |
|---|---|
| NOT TESTED | No provider execution evidence |
| SYNTHETIC PASS ONLY | Synthetic behavior passes; live capture unproven |
| CAPTURED PARTIAL | Some live cases captured, but coverage or negative evidence incomplete |
| QUALIFIED FOR VERSIONED SCOPE | Agreed corpus and negative tests pass for a named provider/browser/UI version and scope |
| DEGRADED / REVOKED | Previously qualified version changes, fails, or loses required capabilities |
| NOT IMPLEMENTABLE ON SURFACE | Surface cannot provide required identity/scope/completeness evidence |

Qualification is version- and scope-bound. A ChatGPT UI update, selector change, browser change or provider update may invalidate qualification until regression tests pass.

## 8. Test execution and reporting rules

- No provider may self-certify completeness solely by setting a boolean field.
- Preserve raw expected fixture data separately from provider output.
- Use immutable fixture IDs and versioned expected outputs.
- Keep synthetic and captured evidence in separate result groups.
- Record exact provider build/source revision and browser version.
- Treat timeout, missing permissions, missing sender metadata and service-worker restart as rejection, not retry-until-success.
- Bound retries and ensure a retry cannot combine data from different documents or message generations.
- Parser tests must consume the exact same immutable snapshot bytes that the provider attested.
- Corpus tests must never trigger notifications, composer insertion or submission.
- A passing corpus does not prove SEI Memory Gate, agent identity, task-role authority, or production deployment.

## 9. Initial implementation-independent deliverables

Before any provider implementation is considered:
1. Owner confirms whether desktop Chrome GPT Web is actually in scope.
2. Owner approves a dedicated non-sensitive test account/session and capture/retention boundaries.
3. A fixture pack is created for SYN-001..035 and ADV-001..008.
4. A versioned DOM boundary specification is written for the tested ChatGPT UI version.
5. A provider capability report states what it can and cannot observe.
6. A test harness compares provider snapshots to independent expected content.
7. An independent reviewer identity and exact review scope are established through a trusted process.
8. Any proposed engineering work receives the required task assignment and valid Memory Gate before execution.

## 10. Current status and limitations

- DMSC remains DRAFT / NOT ADOPTED.
- WEB-001 and WEB-002 are design/source assessments, not live provider tests.
- No ChatGPT DOM corpus has been captured.
- No live browser, account, extension, or device has been accessed.
- No tests, builds, browser interactions, permission changes, notifications, composer mutations or sends were performed.
- No independent Wilbur identity/review is established.
- SEI technical Memory Gate remains BLOCKED for gated engineering.
- This document authorizes no work outside SEI-perposal and changes no Owner policy.
