# Hooker Destination Evidence Feasibility Assessment 001

**Status:** Proposal-only static assessment  
**Workspace:** SEI-perposal  
**Source under review:** Hooker PR #18, exact head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`  
**Related proposal:** `proposals/HOOKER-REPOSITORY-COORDINATOR-API-TRANSACTION-CONTRACT-001.md`  
**Decision:** No currently inspected Hooker PR #18 evidence source qualifies to authorize `DELIVERY_CONFIRMED` or `DELIVERY_REJECTED`.

## 1. Executive finding

The inspected PR #18 flow can establish that Hooker recognized a candidate Send control, persisted a pre-dispatch phase, and invoked Android Accessibility `ACTION_CLICK`. It cannot establish that the destination application accepted the exact operation.

The recovery path is deliberately conservative: `reconcileSubmission()` looks for matching visible text and composer state, but explicitly returns `UNKNOWN` when user-message identity is not verified. The separate `verifySubmission()` method also refuses to infer success from an empty composer plus matching text; it requires a taught destination user-message identity anchor. In the inspected source, event dispatch routes submission phases to `reconcileSubmission()`, not `verifySubmission()`. No call site for `verifySubmission()` was found in the inspected service file.

The response store exposes `updateTransferStatus(id, status)` as a general write with no evidence parameter or transition guard. A unit test directly changes a newly saved record from `PENDING` to `SENT`. That demonstrates a permissive storage API, not a successful destination receipt.

Therefore, neither a UI echo, cleared composer, click return value, nor local status write is an acceptable destination receipt. Preserve `UNKNOWN` unless a separately defined evidence contract is met.

## 2. Exact source observations

At Hooker PR #18 head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`:

1. `HookerAccessibilityService.onAccessibilityEvent()` routes both `SUBMITTING_DESTINATION` and `VERIFYING_SUBMISSION` to `reconcileSubmission(state, nodes)`.
2. `submitVerifiedEntry()` validates one exact composer read-back and a recognized Send control, saves `SUBMITTING_DESTINATION`, invokes `performAction(ACTION_CLICK)`, and then saves `VERIFYING_SUBMISSION` if the call returns true.
3. A false click return is treated as uncertainty/failure with automatic retry disabled. A true return only reports that the accessibility action call returned true; it is not a destination application acknowledgement.
4. `verifySubmission()` treats empty composer plus visible exact text as insufficient because the user-message identity anchor is absent. It marks the workflow `UNKNOWN`.
5. `reconcileSubmission()` likewise treats exact visible text as a candidate only and marks `UNKNOWN` without a taught user-message role. It does not retry.
6. `ResponseMemoryStore.updateTransferStatus()` copies any supplied `TransferStatus` into the record. The method itself does not bind a status change to a receipt, evidence digest, operation ID, or approved transition.
7. `ResponseMemoryStoreTest` contains a direct `PENDING → SENT` update test with no destination evidence.

These observations are source-level findings only. No runtime, emulator, physical-device, or destination-app experiment was performed.

## 3. Evidence-source classification

| Candidate source | What it can support | What it cannot establish by itself | Disposition |
|---|---|---|---|
| Accessibility `ACTION_CLICK` returns true | The Android accessibility action invocation returned success | Destination app accepted, persisted, or transmitted the message | Dispatch evidence only |
| Send control disappears or changes state | A UI state transition occurred | Exact operation identity or server acceptance | Corroborative UI signal only |
| Composer becomes empty | Composer contents changed | Message identity, author, conversation, acceptance, or persistence | Insufficient |
| Exact text appears in conversation tree | Matching text is visible in the inspected UI | That it is the submitted operation, authored by the user, unique, complete, or accepted by the server | Candidate observation only |
| Accessibility event/package/window metadata | Which package/window emitted the observed event, subject to Android/platform trust assumptions | Semantic provenance or authoritative server state for the message | Context binding only |
| Screenshot/template match | Pixels matching a UI pattern at capture time | Message authorship, exact operation identity, server acceptance, or durable persistence | Visual corroboration only |
| Clipboard contents | Text currently available through clipboard | Destination acceptance or source/author identity | Not a receipt |
| Android notification | A notification was posted by an app under platform notification rules | That a particular outgoing operation was accepted; notifications can be absent, delayed, grouped, or unrelated | Not a receipt |
| Local Hooker journal/status | Hooker recorded its own intent, dispatch, observation, and local state | Independent destination acknowledgement | Audit of local actions only |
| Destination-owned authenticated receipt | A destination-controlled system acknowledged a specific message/operation | Delivery to recipient or read status unless those are separate receipt semantics | Potential qualifying evidence, subject to trust contract |

## 4. Minimum qualifying receipt contract

A future receipt source could qualify only if it binds all of the following to one immutable operation:

- **Issuer:** destination-controlled issuer identity and a defined trust anchor/key lifecycle.
- **Destination identity:** exact app/service and account/tenant context.
- **Conversation identity:** stable destination conversation/thread identifier.
- **Message identity:** stable server-issued message identifier, not merely matching text.
- **Operation binding:** Hooker operation ID or an unambiguous nonce echoed by the destination, with replay protection.
- **Content binding:** exact content digest and encoding/canonicalization rules, or an equally strong destination-side binding to the submitted payload.
- **Actor binding:** proof that the message is the intended user/account's outgoing message, not an assistant reply, quoted text, or unrelated duplicate.
- **Outcome semantics:** explicit distinction between request received, message accepted/persisted, delivered to recipient, and read by recipient.
- **Freshness and replay controls:** issuer timestamp/sequence, expiry or monotonic version, unique receipt ID, and duplicate/replay handling.
- **Integrity and authenticity:** authenticated transport plus a documented issuer-authentication model; a locally generated hash is not authentication.
- **Verification result:** verifier version, verification time, and evidence reference/digest stored with the state transition.

A receipt that lacks operation binding or destination identity cannot safely resolve an uncertain dispatch. A receipt that proves only API request receipt must not be described as message acceptance. A message-accepted receipt must not be described as delivered or read.

## 5. State-transition implications

Until an Owner-approved receipt contract and issuer are available:

- `DISPATCH_INTENT_RECORDED` means local durable intent exists.
- `DISPATCH_RETURNED` means the local adapter call returned; it does not mean destination acceptance.
- `UNKNOWN` means the side effect may or may not have occurred and must not be retried automatically.
- `DELIVERY_CONFIRMED` is unavailable without a qualifying destination receipt.
- `DELIVERY_REJECTED` is unavailable unless authoritative evidence proves this exact operation was not accepted.
- Absence of a message, notification, UI echo, or receipt is not proof of rejection.
- A timeout, process death, accessibility-service interruption, or app switch must preserve uncertainty.

The current coordinator contract's evidence-gated terminal transitions are directionally sound, but its receipt verifier remains an external dependency, not an implemented Hooker capability.

## 6. Recommended staged approach

### Stage A — Local dispatch audit only

Record operation ID, destination context snapshot, payload digest, pre-dispatch durable intent, adapter invocation result, and subsequent observations. Label all records as local evidence. Do not map them to delivery success.

### Stage B — Destination integration discovery

For each supported destination, document whether an official API or app-owned receipt exists, what its acknowledgement means, whether it exposes stable message/conversation IDs, and whether it supports operation correlation. Do not reverse-engineer private endpoints or treat undocumented UI internals as an authority.

### Stage C — Receipt verifier qualification

Build a separate verifier contract and adversarial test corpus for invalid issuer, wrong account, wrong conversation, wrong message ID, wrong payload digest, stale receipt, replay, duplicate receipt, conflicting receipts, and ambiguous outcome. No verifier should be trusted merely because it returns a Boolean.

### Stage D — Owner decision and separately gated implementation

Resolve the applicable Owner decisions in `HOOKER-COORDINATOR-OWNER-DECISION-REGISTER-001.md`, name the issuer/trust root and semantics, obtain a task-specific authorization, and satisfy relevant SEI gates before implementation.

## 7. Open decisions and dependencies

This assessment does not resolve the Owner's decisions about confirmation scope, destination evidence, concurrency, reconciliation authority, content storage, retention/privacy, migration quiescence, Android device matrix, or tamper evidence.

The most consequential dependency is external: no destination-controlled receipt issuer or trusted identity/key lifecycle has been identified in the inspected source set. Without that dependency, the correct product behavior is honest uncertainty, not a synthetic success state.

## 8. Scope and limitations

- Read-only inspection of Hooker PR #18 at the exact head listed above.
- No changes to Hooker, canonical SEI, Odin, or Shouter.
- No tests, builds, emulator sessions, physical-device experiments, network/API probing, or live-message sends.
- No independent Wilbur review is represented.
- This document is a proposal/review artifact in SEI-perposal and is not adopted Hooker or SEI policy.

**Readiness: NO-GO for receipt-verifier or delivery-state implementation.**
