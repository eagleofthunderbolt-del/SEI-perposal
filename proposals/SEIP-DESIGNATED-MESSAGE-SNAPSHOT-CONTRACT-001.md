# Proposal — Designated Message Snapshot Contract (DMSC)

- **Proposal ID:** SEIP-DMSC-001
- **Task:** SEIP-RESTART-001
- **Status:** DRAFT — DESIGN ONLY; NOT ADOPTED
- **Workspace:** `eagleofthunderbolt-del/SEI-perposal`
- **Canonical SEI:** READ-ONLY
- **External implementation targets:** NONE
- **Date:** 2026-12-22

## 1. Purpose

Define a platform-neutral contract for turning a UI observation into one bounded, complete, unambiguous message snapshot that may be passed to the Shouter command parser.

The contract addresses four observed gaps in the inspected Shouter PR #37/#40/#43 patches:
- a package identifier alone does not distinguish ChatGPT Web from unrelated Chrome content;
- one Accessibility source node or event text item is not proof of a complete designated message;
- source-unavailable fallback can parse text without source-node editability evidence;
- package-level composer checks do not bind an effect to the exact originating window.

This proposal does not claim that any current Android or browser API can satisfy the contract. A provider must demonstrate that it can.

## 2. Non-goals and policy constraints

This proposal does not:
- classify message authors using accessibility labels or guessed role heuristics;
- infer message boundaries by joining arbitrary event fragments;
- infer completion/finality from Stop-button state, quiet periods, or generation heuristics;
- change Owner command grammar or product semantics;
- authorize automatic Send/Submit;
- implement notification delivery, Master persistence, or Auto Follow;
- authenticate an SEI agent, assign a task role, or satisfy Memory Gate;
- select a concrete browser, Android API, host, cryptographic issuer, or provider;
- alter canonical SEI, Shouter, Odin, Hooker, or Notion.

The Owner's current command rule remains controlling: inspect the designated conversation-content snapshot and apply the agreed exact parser syntax directly. Do not add a separate author-classification heuristic. A complete standalone command line may occur anywhere in the designated message, with prose before or after. Quoted/fenced command-looking content is inactive; multiple active command lines are ambiguous and produce no action.

## 3. Trust model

### 3.1 Separate claims

The system must keep these claims distinct:

1. **Surface identity:** which intended application/site surface supplied the observation.
2. **Window identity:** which concrete app/browser window or tab context emitted it.
3. **Message scope:** which single designated message the snapshot represents.
4. **Capture completeness:** whether the entire designated message text was captured without clipping, omission, or ambiguous reconstruction.
5. **Parser outcome:** what the agreed parser found in that exact snapshot.
6. **Effect authorization:** whether a separately authorized effect may proceed against the same originating context.

One claim must not be used as a substitute for another. For example:
- package `com.android.chrome` is not proof of ChatGPT Web origin;
- a non-editable accessibility node is not proof of a complete message;
- a successful parser result is not proof of surface identity;
- a digest is not proof that the capture was complete;
- a complete snapshot is not authorization to mutate a composer.

### 3.2 Trust boundary

The snapshot provider is responsible for obtaining and attesting the capture properties it claims. The parser and effect coordinator must not manufacture missing evidence or promote a caller-supplied boolean into proof.

A provider that cannot establish a required property returns an explicit non-success disposition. Unknown is not complete.

## 4. Logical data model

The following is conceptual, language-neutral schema. It is not a production serialization or API commitment.

### 4.1 SurfaceIdentity

| Field | Meaning |
|---|---|
| `surface_kind` | Enumerated intended surface, e.g. native ChatGPT or ChatGPT Web |
| `application_id` | Platform package/bundle/application identifier, if applicable |
| `origin` | Verified site origin for browser surfaces; absent for native surfaces |
| `identity_evidence_ref` | Reference to provider evidence supporting the surface claim |
| `verification_status` | VERIFIED, UNVERIFIED, MISMATCH, UNKNOWN |

Rules:
- Browser package identity alone cannot set VERIFIED.
- A browser surface must establish the intended ChatGPT Web origin through a provider mechanism whose trust properties are documented and tested.
- If origin cannot be established, the observation is rejected for command processing.

### 4.2 WindowBinding

| Field | Meaning |
|---|---|
| `platform_window_id` | Stable platform window identifier, if available |
| `tab_or_document_id` | Browser tab/document identity, if available |
| `surface_session_id` | Provider-scoped identity for the live surface instance |
| `event_binding_ref` | Reference tying the observation to its originating window/surface |
| `binding_status` | BOUND, UNBOUND, STALE, AMBIGUOUS |

Rules:
- Package equality is insufficient.
- The binding must identify the context that emitted the designated message observation.
- A later effect must revalidate the same binding. If the platform cannot provide a sufficiently strong binding, effects are rejected.

### 4.3 DesignatedMessageScope

| Field | Meaning |
|---|---|
| `message_scope_id` | Provider-scoped identifier for one designated message |
| `scope_definition` | Versioned definition of how the message boundary is selected |
| `surface_session_id` | Parent surface session |
| `window_binding_ref` | Exact window binding |
| `scope_status` | RESOLVED, UNRESOLVED, MULTIPLE, STALE |

Rules:
- The scope must refer to one message, not an arbitrary page, conversation dump, event batch, or concatenation of unrelated text nodes.
- The contract does not infer authorship from accessibility node labels. It relies on the designated conversation-content scope supplied by the trusted provider under the Owner's rule.
- If more than one candidate message could be the designated scope, return MULTIPLE and do not parse.

### 4.4 MessageSnapshot

| Field | Meaning |
|---|---|
| `snapshot_id` | Unique capture identifier |
| `message_scope_id` | Exact scope captured |
| `text` | Complete text of the designated message |
| `text_encoding` | Declared character encoding/normalization contract |
| `capture_started_at` | Capture start timestamp |
| `capture_completed_at` | Capture completion timestamp |
| `source_revision` | Provider's source revision/version, if available |
| `capture_status` | COMPLETE, CLIPPED, TRUNCATED, PARTIAL, AMBIGUOUS, UNAVAILABLE |
| `capture_evidence_ref` | Provider evidence supporting completeness |
| `snapshot_digest` | Digest over the defined canonical snapshot representation |

Rules:
- COMPLETE is permitted only when the provider can substantiate that all text belonging to the designated message was captured.
- A character limit is a resource bound, not proof of completeness. If a limit is exceeded, status is TRUNCATED and no command is processed.
- If source text is missing, clipped, stale, split ambiguously, or reconstructed from uncertain fragments, status is not COMPLETE.
- Do not join separate event text items merely because their concatenation would parse as a command.
- A provider may use a platform-supported message-level acquisition method, but its completeness guarantees must be documented and tested.
- The digest binds the snapshot bytes/representation only. It does not prove origin, completeness, or truth by itself.

### 4.5 ParseAttestation

| Field | Meaning |
|---|---|
| `snapshot_id` | Snapshot parsed |
| `parser_name` | Parser identity |
| `parser_version` | Immutable parser version/build reference |
| `grammar_version` | Owner-approved grammar version |
| `result` | NO_COMMAND, ONE_COMMAND, MULTIPLE_COMMANDS, REJECTED |
| `command` | Exact parsed command, only for ONE_COMMAND |
| `reason` | Stable rejection/no-action reason |
| `parsed_at` | Parse time |

Rules:
- Parser input is exactly the complete snapshot text.
- The parser scans the entire designated message under the agreed grammar.
- More than one active command line anywhere in the message returns MULTIPLE_COMMANDS and no action.
- Quoted/fenced command-looking text is ignored according to the Owner-approved grammar.
- Prose before and after a single valid standalone command line is permitted.
- Parser output cannot repair an incomplete snapshot.

### 4.6 EffectAuthorizationContext

| Field | Meaning |
|---|---|
| `snapshot_id` | Snapshot from which command was parsed |
| `surface_session_id` | Original surface session |
| `window_binding_ref` | Original window binding |
| `command_digest` | Digest/reference for the exact parsed command |
| `effect_kind` | Enumerated effect request |
| `authorization_policy_version` | Applicable Owner policy version |
| `authorization_status` | ALLOWED, DENIED, UNKNOWN, EXPIRED |
| `authorized_at` | Authorization time |
| `expires_at` | Expiry, if applicable |

Rules:
- Authorization is separate from parsing.
- No automatic Send/Submit is authorized by this contract.
- ImDeactivating may request insertion of the exact fixed activation text only under the applicable Owner policy and same-context revalidation.
- Notification commands may produce typed requests only; actual notification behavior and Master-state semantics remain separately governed by their controlling Owner decisions and downstream task scopes.
- UNKNOWN, expired, or denied authorization produces no effect.

## 5. Processing state machine

The intended state progression is:

`OBSERVED → SURFACE_VERIFIED → WINDOW_BOUND → MESSAGE_SCOPED → SNAPSHOT_COMPLETE → PARSED → EFFECT_AUTHORIZED → CONTEXT_REVALIDATED → EFFECT_REQUESTED`

Each transition is conditional. Failure at any step terminates with a typed no-action result.

| State | Required evidence | Failure result |
|---|---|---|
| OBSERVED | Raw platform observation reference | INVALID_OBSERVATION |
| SURFACE_VERIFIED | Intended surface identity evidence | SURFACE_UNVERIFIED |
| WINDOW_BOUND | Exact originating window binding | WINDOW_UNBOUND |
| MESSAGE_SCOPED | Exactly one designated message scope | MESSAGE_SCOPE_AMBIGUOUS |
| SNAPSHOT_COMPLETE | Complete, untruncated snapshot evidence | SNAPSHOT_INCOMPLETE |
| PARSED | Parser result over entire snapshot | PARSE_REJECTED / NO_COMMAND / MULTIPLE_COMMANDS |
| EFFECT_AUTHORIZED | Separate applicable policy decision | EFFECT_DENIED / EFFECT_UNKNOWN |
| CONTEXT_REVALIDATED | Same live surface/window still bound | CONTEXT_STALE |
| EFFECT_REQUESTED | Typed effect request accepted by effect adapter | EFFECT_REJECTED / EFFECT_FAILED |

No transition may be skipped. In particular, parser recognition cannot jump directly from OBSERVED to EFFECT_REQUESTED.

## 6. Source and fallback rules

1. A source-node value is a candidate input, not automatically a complete message.
2. An event text item is a candidate input, not automatically a complete message.
3. Source-unavailable fallback must not bypass the snapshot contract.
4. If the platform provides only fragments and cannot prove a complete message boundary, no command action is permitted.
5. The adapter must not combine events across time to reconstruct a command unless a separately specified provider contract proves that the result is one complete designated message. This proposal does not authorize such reconstruction.
6. An editable composer observation is not eligible as a designated posted-message snapshot. If editability/source state is unknown, fail closed.
7. A non-editable source node alone is insufficient to establish message scope or completeness.

## 7. Same-context effect revalidation

Immediately before an effect request:
- re-resolve the originating surface session;
- re-resolve the exact window binding;
- confirm the binding is unchanged and current;
- confirm the designated scope/snapshot is still the one associated with the parsed command;
- confirm the target composer belongs to the same surface and window;
- confirm the target is editable, focused, empty, and its emptiness is known;
- confirm the effect remains authorized and unexpired.

If the original window cannot be re-resolved, the active window changed, the target identity is ambiguous, or any required state is unknown, reject. Do not fall back to a different same-package window.

This is a time-of-check/time-of-use boundary. Revalidation narrows the race but does not guarantee atomicity if the platform exposes no atomic operation binding the check and mutation. That residual platform limitation must be disclosed and tested; it must not be hidden behind an adapter abstraction.

## 8. Failure semantics

All failures are fail-closed. Suggested stable reason codes:

- `SURFACE_IDENTITY_MISSING`
- `SURFACE_ORIGIN_MISMATCH`
- `WINDOW_ID_MISSING`
- `WINDOW_BINDING_STALE`
- `MESSAGE_SCOPE_MISSING`
- `MESSAGE_SCOPE_MULTIPLE`
- `MESSAGE_SCOPE_STALE`
- `SNAPSHOT_SOURCE_UNAVAILABLE`
- `SNAPSHOT_PARTIAL`
- `SNAPSHOT_TRUNCATED`
- `SNAPSHOT_CLIPPED`
- `SNAPSHOT_AMBIGUOUS`
- `SNAPSHOT_EVIDENCE_MISSING`
- `PARSER_VERSION_UNBOUND`
- `MULTIPLE_ACTIVE_COMMANDS`
- `COMMAND_GRAMMAR_REJECTED`
- `EFFECT_NOT_AUTHORIZED`
- `EFFECT_AUTHORIZATION_EXPIRED`
- `ORIGIN_CONTEXT_CHANGED`
- `COMPOSER_NOT_EMPTY`
- `COMPOSER_NOT_FOCUSED`
- `COMPOSER_IDENTITY_UNKNOWN`

No failure reason should contain the full message text or notification payload by default. Diagnostics should minimize sensitive content and record references/statuses rather than raw conversation content unless a separate explicit policy authorizes capture.

## 9. Invariants

- **I-01:** No command parsing without VERIFIED intended surface identity.
- **I-02:** No command parsing without one resolved designated message scope.
- **I-03:** No command parsing unless snapshot status is COMPLETE.
- **I-04:** No caller-supplied completeness boolean is accepted as sole evidence.
- **I-05:** No event-item fallback bypasses I-01 through I-03.
- **I-06:** The parser consumes the entire designated message snapshot exactly once per snapshot version.
- **I-07:** More than one active command in the full snapshot means no action.
- **I-08:** Quoted/fenced command-looking content is inactive under the Owner-approved grammar.
- **I-09:** No author-classification heuristic is introduced by the adapter.
- **I-10:** No automatic Send/Submit effect is emitted.
- **I-11:** Composer insertion requires same-originating-window revalidation.
- **I-12:** Unknown, stale, clipped, truncated, or ambiguous state fails closed.
- **I-13:** Snapshot digest binds content representation only, not source truth or completeness.
- **I-14:** Parser success is not effect authorization.
- **I-15:** Effect authorization is not proof that the target UI mutation succeeded.
- **I-16:** A successful local UI action is not proof of downstream delivery or user-visible result.

## 10. Conformance test plan (proposal only)

### Surface and window identity
- DMSC-01: Native ChatGPT surface with verified application identity; valid designated snapshot may proceed.
- DMSC-02: Chrome package on unrelated website; reject even if page text contains a valid command.
- DMSC-03: Chrome ChatGPT Web origin unavailable; reject.
- DMSC-04: Chrome ChatGPT Web origin verified by trusted provider; continue only if all other gates pass.
- DMSC-05: Same package, different window ID; reject effect.
- DMSC-06: Window changes between parse and effect; reject effect.
- DMSC-07: Window ID unavailable or ambiguous; reject.

### Message scope and capture
- DMSC-08: Exactly one designated message and complete text; continue.
- DMSC-09: No designated message boundary; reject.
- DMSC-10: Two candidate messages; reject as ambiguous.
- DMSC-11: Source node is non-editable but only a partial message fragment; reject.
- DMSC-12: Source unavailable and event text contains a valid command; reject absent independent complete-snapshot evidence.
- DMSC-13: Snapshot is clipped/truncated by provider limit; reject.
- DMSC-14: Snapshot capture changes during acquisition; reject or reacquire a single stable version under a specified provider contract.
- DMSC-15: Two event fragments separately contain command pieces; do not concatenate into a command.
- DMSC-16: Valid command in first fragment and second active command in later fragment of same message; unless provider supplies one complete snapshot, reject; if complete snapshot supplied, parser must reject multiple active commands.

### Parser semantics
- DMSC-17: One standalone command line with prose before and after; recognize one command.
- DMSC-18: Two active command lines anywhere in full message; reject.
- DMSC-19: Command-looking text only inside quoted content; no command.
- DMSC-20: Command-looking text only inside fenced code; no command.
- DMSC-21: Malformed, inline, indented, or otherwise inactive syntax; no action.
- DMSC-22: Parser version/grammar version not bound; reject.

### Effect boundary
- DMSC-23: Parse success but no effect authorization; no effect.
- DMSC-24: Authorization expired before effect; no effect.
- DMSC-25: Same-package but different-window composer; reject.
- DMSC-26: Composer missing, not focused, not editable, non-empty, or unknown emptiness; reject.
- DMSC-27: ImDeactivating effect uses only ACTION_SET_TEXT with exact fixed activation text.
- DMSC-28: No IME Enter, Send button, submit action, or network-send effect.
- DMSC-29: Surface/window changes after revalidation but before mutation; document platform race and require strongest available atomic guard; no silent fallback.
- DMSC-30: A local effect adapter reports accepted; do not infer remote delivery or message submission.

No conformance tests have been executed. These are proposed acceptance cases, not test results.

## 11. Provider capability assessment required before implementation

A candidate provider must answer with evidence, not just API claims:

| Capability | Required demonstration |
|---|---|
| Native surface identity | Stable identification of ChatGPT Android surface |
| Web surface identity | Verified ChatGPT Web origin, not merely Chrome package |
| Window binding | Event-to-window binding stable through effect revalidation |
| Message boundary | Reliable selection of one designated conversation message |
| Complete capture | Evidence that text is complete and not clipped/omitted |
| Version/staleness | Ability to detect replacement or change during capture |
| Text privacy | Bounded, minimized handling of conversation text |
| Failure behavior | Missing/ambiguous/unavailable data produces no action |
| Effect binding | Same-window target verification immediately before insertion |
| Race limitations | Explicit documentation of non-atomic platform operations |

If no available provider can demonstrate the required properties, the correct result is NOT IMPLEMENTABLE ON THAT SURFACE under this contract, not a weakened definition of complete.

## 12. Open decisions

These remain unresolved and require Owner or provider evidence:
1. What exact platform evidence qualifies as verified ChatGPT Web origin?
2. Which API, if any, exposes a stable message-level boundary and complete text snapshot?
3. Can the provider bind an Accessibility event to a stable window/tab/document identity?
4. What snapshot canonicalization and digest domain should be used for cross-component evidence?
5. What is the maximum message size, and should over-limit messages always reject?
6. Can the platform make effect revalidation and ACTION_SET_TEXT atomic, or must a residual race be accepted?
7. What privacy/retention policy applies to snapshot text and capture evidence?
8. Which Owner-approved grammar version is authoritative for the parser integration?

No implementation should begin by guessing these answers.

## 13. Recommendation

Adopt this proposal only as a design-review baseline, not as an SEI or Shouter policy change. First obtain a concrete provider capability dossier for native ChatGPT Android and ChatGPT Web in Chrome. Evaluate each surface separately. If either surface cannot establish complete designated-message scope and identity, keep command execution disabled on that surface.

The immediate engineering temptation is to write an adapter and call its boolean `complete`. Resist it. That would merely relocate the missing trust assumption into a nicer class name.

## 14. Status and limitations

- Proposal created in SEI-perposal only.
- Not adopted by Owner.
- No code or tests added.
- No builds, devices, app interactions, permissions, notifications, or sends exercised.
- No authenticated agent identity, independent Reviewer, trusted host, or Memory Gate pass established.
- Technical Memory Gate remains BLOCKED for gated engineering.
- Canonical SEI, Shouter, Odin, Hooker and Notion remain untouched.
