# Orville Static Review: Odin Action Protocol Trust Boundary 001

**Status:** STATIC SOURCE REVIEW — NOT AN EXPLOIT VALIDATION  
**Reviewed repository:** `eagleofthunderbolt-del/oden-bridge-diagnostic`  
**Reviewed branch:** `main`  
**Reviewed source files:**  
- `app/src/main/java/org/hermes/bridge/OdinToolRegistry.kt` — blob `8a23b4de3e838d540b2b46c53d99b8eb93362725`
- `app/src/main/java/org/hermes/bridge/ActionMarkerCapture.kt` — blob `c5fba2ed4ba6b72163a556848d97a5f867e356ea`
- `app/src/main/java/org/hermes/bridge/ChatGptAccessibilityService.kt` — blob `90a9221df7db8bd49e29d7a8f4199e61af1895c5`
- `app/src/main/java/org/hermes/bridge/MainActivity.kt` — blob `3df04c8cc8ab03d0763a3e97a394d0a9b249153a`
- `app/src/main/AndroidManifest.xml` — blob `b2bc51b870c89fac8682c3d015853873b7bb4aa8`
- `README.md` — blob `ddbdc033e23b6a7641b57ca2dbdfb8e896b5874f`

The source was fetched from the repository's default branch during this review. These blob identifiers are the reviewed file versions; this report does not assert that the default branch remains unchanged afterward.

## 1. Executive finding

Odin has a deterministic action allowlist and meaningful local safety controls, but its action-marker protocol is **not an authenticated authorization protocol**.

The service collects candidate markers from visible, non-editable accessibility fragments under the ChatGPT Android package, reconstructs bounded split markers, parses an allowlisted tool name and request ID, and dispatches the resulting action. The inspected path does not establish the semantic author/role of the text fragment, bind the marker to a trusted SEI principal, validate an SEI task assignment, or consult a task-specific capability grant.

The registry itself explicitly documents that it is not an authorization layer. This is a confirmed source-level trust-boundary limitation, not evidence of a production exploit or an SEI policy violation.

## 2. What is positively established

### 2.1 Deterministic tool allowlist

`OdinToolRegistry` defines six tools:
- `DEVICE_TIME`, `DEVICE_STATUS`, `DEVICE_NETWORK`, and `DIAGNOSTICS` as `READ_ONLY`;
- `UPDATE_SELF` as `UPDATE`;
- `CONFIRM_NOT_SENT` as `RECOVERY`.

The parser requires a recognized tool name and a 1–64 character request ID, with an optional target ID. Unsupported names and malformed markers do not parse.

The registry's source comment states: “This registry is not an authorization layer”; the execution paths retain lifecycle, pending-action, permission, and user-draft safeguards.

### 2.2 Marker acquisition and provenance

The accessibility service:
- filters callbacks to the ChatGPT package;
- verifies the active accessibility root belongs to that package;
- traverses a bounded number of nodes;
- collects visible, non-editable text and content descriptions as candidate action fragments;
- reconstructs bounded adjacent fragments for split markers;
- passes the resulting captured text to `processHermesAction()`.

The inspected acquisition path does not preserve or validate message-role provenance for each fragment. It does not establish whether a marker came from an assistant-authored message, a user-authored message, quoted content, or another visible source within the ChatGPT UI. Package identity is not message-author identity.

This creates a trust-boundary concern: a matching visible marker is treated as an action candidate based on syntax and local state, not authenticated semantic origin. Whether a practical untrusted-content route can cause a harmful action requires separate controlled validation; this review did not attempt it.

### 2.3 Dispatch safeguards

The dispatcher has meaningful controls:
- duplicate/processed request-ID checks;
- one-pending-action-at-a-time behavior;
- deferral while the assistant is generating;
- empty-composer checks before inserting a result;
- durable pending result state before composer mutation;
- guarded send scheduling and exact-result delivery verification;
- no blind resend after uncertain delivery;
- explicit target/pending-state checks for `CONFIRM_NOT_SENT`;
- Android's installer confirmation for an update installation.

These controls reduce accidental corruption and duplicate sends. They do not authenticate the source or authority of the action marker.

### 2.4 Tool-specific impact boundary

| Tool | Source behavior observed | Trust implication |
|---|---|---|
| `DEVICE_TIME` | Returns device time | Read-only local information |
| `DEVICE_STATUS` | Builds device status | Read-only local information |
| `DEVICE_NETWORK` | Builds network status | Read-only local information |
| `DIAGNOSTICS` | Builds operational diagnostics | Read-only, but may disclose device/app operational state into the conversation |
| `UPDATE_SELF` | Checks for and stages an Odin update; installation follows the result-delivery path and Android installer flow | Changes update state and may initiate an OS installation prompt |
| `CONFIRM_NOT_SENT` | Restores a saved result only after target ID and pending-state checks, then schedules sending | Recovery action with message-delivery consequences |

The code's safeguards and Android confirmation materially constrain impact. This report does not characterize the bridge as arbitrary code execution; the README explicitly says it does not run shell commands or access arbitrary files.

## 3. Findings

### F-01 — Action markers lack authenticated semantic origin

**Confidence:** HIGH for the source-level absence in the inspected dispatch path.  
**Severity:** Design-level trust-boundary weakness; practical exploitability and impact are NOT ESTABLISHED.

The parser receives captured text. The acquisition path combines visible, non-editable text fragments without a verified assistant/user role binding. The dispatcher then acts on a syntactically valid allowlisted marker.

A package check proves which application exposed the accessibility tree. It does not prove who authored a particular message or whether the marker is a trusted instruction.

**Recommendation:** Treat all UI-derived markers as untrusted requests. Require a trusted approval/authorization step for any action with meaningful side effects. If assistant-role attribution is technically available, preserve it as evidence but do not treat role labels alone as cryptographic identity or task authorization.

### F-02 — No SEI principal, task, or role authorization in Odin dispatch

**Confidence:** HIGH within the reviewed registry and dispatcher path.  
**Severity:** Integration blocker, not a demonstrated SEI breach.

No inspected call resolves:
- a trusted SEI agent principal;
- a formal active SEI Task ID;
- a task-specific assigned role;
- a validated Memory Gate context;
- an action-specific capability grant.

The action registry categorizes tools but does not authorize actors. The README's statement that AI output is untrusted and deterministic validation controls execution is a useful design principle, but the current deterministic validation is an allowlist/parser plus local lifecycle guards, not an SEI identity-and-task authorization check.

**Recommendation:** Keep SEI-governed operations outside this bridge until a trusted host supplies signed/host-issued principal, task, role, and capability context. Do not infer authorization from a marker, account login, conversation, package name, or request ID.

### F-03 — Local safety controls are not a substitute for authorization

**Confidence:** HIGH.

Pending-action state, empty-composer checks, duplicate IDs, user-draft preservation, exact-result verification, and Android installer confirmation are valuable execution safeguards. They answer questions such as “is it safe to stage/send this result?” They do not answer “is this actor allowed to request this action?”

**Recommendation:** Preserve the existing safeguards as a separate execution-safety layer. Add authorization as a preceding, independent decision. Fail closed if trusted context is missing, stale, mismatched, or unverifiable.

## 4. Proposed layered boundary

A future design should keep these concerns separate:

1. **Capture:** bounded accessibility capture; retain package/window and fragment metadata; do not claim semantic authorship unless independently evidenced.
2. **Parse:** strict allowlist and canonical action schema.
3. **Origin assessment:** classify marker provenance as UNKNOWN unless a trustworthy mechanism proves more.
4. **Authentication:** resolve a trusted principal from the host, not from marker text.
5. **Task authorization:** validate active task, assigned role, Gate state, and action-specific capability.
6. **User approval:** require explicit user confirmation for consequential local actions where appropriate.
7. **Execution safety:** retain pending-state, draft-preservation, lifecycle, retry, and delivery safeguards.
8. **Audit:** record the authenticated principal, task, authorization decision, action digest, and outcome without treating ordinary UI text as authority.

The SEI EventStore should not be exposed directly to the Android bridge. Any future integration should use a narrow host-owned gateway with explicit capability grants and independently validated context.

## 5. Scope and limitations

- Static inspection only; no code changes in the reviewed Odin repository.
- No tests, builds, device interaction, exploit attempts, or runtime instrumentation performed.
- No claim that an attacker can reliably inject a marker into the relevant UI path.
- No claim that the reviewed source is the exact installed APK source on a physical device.
- No claim that Odin currently connects to SEI EventStore.
- No claim of independent Wilbur review.
- No canonical SEI changes or policy adoption.
- This is a proposal-workspace review artifact, not an SEI Reviewer verdict.

## 6. Disposition

**Do not integrate SEI-governed actions into the current Odin marker dispatcher.**

The existing bridge can continue to be evaluated for its bounded local diagnostic/update/recovery functions under its own safeguards. Any expansion into SEI task execution requires a separate trusted host authorization boundary and a formally valid SEI preflight. This report does not authorize implementation in Odin or canonical SEI.
