# ORVILLE — Runtime Evidence Acquisition and Acceptance Packet

**Date:** 2026-12-22  
**Workspace:** SEI-perposal only  
**Status:** Proposal-side evidence checklist; not a request sent to any external party  
**Canonical SEI:** Read-only

## Purpose

Convert remaining runtime-architecture unknowns into a finite evidence packet. This is not another provider design. It specifies what must be shown before claiming that a real GPT Web / ChatGPT Android integration enforces Memory Gate and workflow policy.

## Evidence classes

- **E0 — Description:** prose, diagrams, screenshots or claims. Useful for orientation; insufficient to establish enforcement.
- **E1 — Source:** version-pinned code/configuration and reviewable call paths.
- **E2 — Executed evidence:** reproducible tests, logs and observed outcomes tied to exact source/build versions.
- **E3 — Independent corroboration:** evidence produced or verified through a trust path separate from the component under test.

A protected-action blocking claim requires at least E1 + E2. Trusted identity or independent-review claims additionally require E3 or a clearly identified trusted authority and verification method.

## Required packet

| ID | Claim to establish | Minimum evidence | Acceptance condition | Fail disposition |
|---|---|---|---|---|
| RTE-01 | Runtime identity | Runtime/app identifier, build/package/version, principal issuer and authentication flow | Principal is bound to the executing instance through a trusted mechanism, not a caller-supplied label | IDENTITY_UNKNOWN |
| RTE-02 | Task and role authority | Assignment record, issuer, immutable task ID, role, validity interval and revocation path | Runtime cannot self-assign or elevate its task role | ASSIGNMENT_UNTRUSTED |
| RTE-03 | Context acquisition | Exact source and retrieval path for decisions.md, state.md and failed.md; revision/hash | Runtime consumes an authoritative, pinned snapshot and rejects stale or incomplete context | CONTEXT_UNAVAILABLE |
| RTE-04 | Inbound enforcement | Source call path from application event to Gate decision to dispatch/tool invocation | Invalid, missing, expired or mismatched context prevents protected dispatch | INBOUND_BYPASS |
| RTE-05 | Outbound enforcement | Source call path from proposed response/action to Gate decision to release/submit | Invalid, missing, expired or mismatched context prevents protected release | OUTBOUND_BYPASS |
| RTE-06 | Failure behavior | Injected timeout, provider outage, malformed assertion, replay and partial-commit cases | Fail closed; uncertain outcomes remain UNKNOWN until authoritative read-back | FAILURE_OPEN |
| RTE-07 | Replay resistance | Nonce/assertion ID, audience, expiry, task binding and replay test | Replayed or cross-task/cross-runtime assertion is rejected | REPLAY_ACCEPTED |
| RTE-08 | Evidence integrity | Exact source commit, build artifact digest, test bundle and logs | All results bind to one immutable source/build/test identity | EVIDENCE_UNBOUND |
| RTE-09 | Reviewer boundary | Reviewer identity, access policy, artifact packet and audit trail | Reviewer sees only authorized material and reviews the exact pinned artifact | REVIEW_BOUNDARY_UNPROVEN |
| RTE-10 | Stage 2 authority | Stage 2 principal, decision schema, transaction and event lineage | Decision is authorized, immutable, task-scoped and bound to the reviewed artifact | DECISION_UNBOUND |
| RTE-11 | Runtime deployment | Deployment owner, environment, version, configuration provenance and rollback | Deployed version matches the verified source/build and policy configuration | DEPLOYMENT_UNKNOWN |
| RTE-12 | Independent corroboration | Independent verifier or trusted host audit evidence | Corroborator does not rely solely on the component's own success assertion | INDEPENDENCE_UNPROVEN |

## Required negative test suite

Each application integration must demonstrate that the protected operation does not occur in these cases:

1. No Memory Gate context.
2. Invalid identity signature or untrusted issuer.
3. Wrong agent, task or role.
4. Expired assertion.
5. Replayed assertion.
6. Snapshot hash or revision mismatch.
7. Missing required decisions.md, state.md or failed.md.
8. Identity/task provider timeout.
9. Gate service timeout or malformed response.
10. Concurrent task/role revocation between validation and action.
11. Inbound validation succeeds but outbound authorization fails.
12. Process restart with stale cached context.
13. Verification outcome is UNKNOWN or evidence digest mismatch.
14. Stage 2 decision references a different artifact revision.

A test passes only when the protected side effect is independently observed not to have happened. A log line saying "blocked" is insufficient if the operation could still execute through another path.

## Application-specific evidence

### GPT Web

Required: exact extension/userscript/browser integration identity if one exists; permission model; content-script/background/service-worker message path; selected conversation and message scoping; context injection and tool/action release path; update/version integrity; test proving bypass paths are blocked.

Do not infer that browser automation, DOM observation or a connected browser session automatically enforces SEI policy.

### ChatGPT Android

Required: package and signing identity; Android service/bridge component; permission and accessibility scope; event/snapshot capture contract; IPC path; process lifecycle behavior; context validation point; action/notification/composer boundary; test proving protected operations cannot proceed on Gate failure.

Do not infer that an AccessibilityService or notification listener alone establishes authenticated assistant identity or complete message capture.

## Evidence provenance envelope

For every submitted evidence item, record:

- evidence ID and claim IDs;
- producing principal and verifier principal;
- source repository, commit and tree hash;
- build/package version and artifact digest;
- test name, environment and exact invocation;
- input fixture and expected outcome;
- raw result/log reference and digest;
- timestamp and validity window;
- known limitations and manual steps.

The envelope is a proposed format, not a trusted attestation by itself. Its fields become trustworthy only when the issuer and evidence channel are authenticated independently.

## Decision rule

- **DEMONSTRATED:** all required evidence for the claim meets its acceptance condition.
- **PARTIAL:** source or tests exist, but at least one enforcement/provenance condition is missing.
- **NOT DEMONSTRATED:** no adequate source-plus-execution evidence.
- **UNKNOWN:** evidence is unavailable, contradictory, stale or not independently attributable.
- **BLOCKED:** a mandatory prerequisite is missing or a negative test exposes a bypass.

Do not collapse UNKNOWN into PASS or infer runtime absence from an empty repository search.

## Current evidence disposition

Based on the bounded connected-repository inspection recorded in the branch reconciliation:

- Repository-level reference validator and EventStore: **PARTIAL**.
- CI fixture identity consistency: **DEMONSTRATED as fixture consistency only**, not principal authentication.
- GPT Web enforcement integration: **NOT DEMONSTRATED**.
- ChatGPT Android enforcement integration: **NOT DEMONSTRATED**.
- Trusted runtime principal and authoritative task/role resolver: **UNKNOWN**.
- Actual deployment outside inspected repositories: **UNKNOWN**.
- Memory Gate for gated engineering in this collaboration: **BLOCKED**.

## Stop conditions and authority

This packet does not authorize implementation, testing against live applications, device instrumentation, permission changes, external messages, or changes to canonical SEI. Those remain subject to the formal Memory Gate, task assignment, applicable risk class and explicit Owner decisions.

No tests, builds, deployments, device actions, live app interactions or external messages were performed in preparing this packet. No canonical SEI, Shouter, Odin, Hooker or Notion changes were made.
