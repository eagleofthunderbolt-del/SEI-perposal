# Proposal: Host-Issued Capability Context for Odin-Governed Actions 001

**Status:** DESIGN PROPOSAL ONLY — NOT ADOPTED, NOT IMPLEMENTED  
**Workspace:** SEI-perposal  
**Related review:** `reviews/ORVILLE-ODIN-ACTION-TRUST-BOUNDARY-STATIC-REVIEW-001.md`  
**Related baseline:** `governance/tasks/SEIP-RESTART-001.md`

## 1. Purpose

Define the minimum trust contract required before Odin may dispatch an action that claims to operate under SEI authority.

The current Odin marker parser is a request parser, not an identity or authorization system. This proposal keeps the parser and local execution safeguards separate from a future host-owned authorization decision.

Nothing here authorizes changes to canonical SEI, Odin, or any adjacent repository. It does not bypass the formal Memory Gate or D-01.

## 2. Core rule

**Conversation text may request an action; it may never grant authority for that action.**

A marker, message role label, account display name, request ID, GitHub login, package name, or locally stored string is not sufficient proof of:
- agent identity;
- active task assignment;
- task-specific role;
- successful Memory Gate validation;
- Owner approval;
- action-specific permission.

Odin must treat all UI-captured action markers as untrusted input until a trusted host independently authorizes the requested operation.

## 3. Trust boundaries

### 3.1 Odin client

Responsibilities:
- capture bounded UI input;
- parse a strict action schema;
- label provenance as UNKNOWN unless independently proven;
- submit an action request to the host;
- verify the host's response cryptographically;
- enforce expiry, audience, action, resource, and replay constraints;
- preserve local execution-safety controls.

Odin must not mint its own SEI identity, role, Gate result, or capability.

### 3.2 Trusted authorization host

Responsibilities:
- authenticate the requesting agent through a trusted runtime identity mechanism;
- resolve the formal active Task ID from authoritative task state;
- resolve the task-specific assigned role;
- retrieve the required authoritative governance snapshot;
- validate Memory Gate status through the canonical trusted validation path;
- evaluate action-specific policy and Owner authorization requirements;
- issue a narrowly scoped, short-lived capability only when every prerequisite passes;
- record the decision and provide revocation/replay protection.

The host must not accept caller-supplied claims as authoritative merely because they are correctly signed by the caller.

### 3.3 SEI authority

SEI remains the authority for task, role, Gate, policy, and protected-action semantics. Odin is a client of a host decision, not a second policy engine.

Direct database or EventStore access from Odin is out of scope. Use a narrow host gateway if an eventual integration is approved.

## 4. Proposed capability envelope

A future host-issued envelope should bind at least:

| Claim | Requirement |
|---|---|
| `issuer` | Stable trusted host identifier |
| `subject` | Authenticated agent principal |
| `audience` | Exact Odin installation/client identity |
| `task_id` | Formal active Task ID |
| `role_id` | Task-specific assigned role |
| `gate_event_id` | Exact validated Gate event or immutable validation reference |
| `governance_snapshot` | Immutable snapshot identifiers/digests for decisions, state, and failed ledgers |
| `action` | Exact allowlisted action identifier |
| `resource_scope` | Narrow resource or object identifiers; no wildcard by default |
| `capability_id` | Unique identifier for replay tracking and audit |
| `nonce` | Unpredictable single-use request binding |
| `issued_at`, `expires_at` | Short validity interval with bounded clock-skew policy |
| `policy_version` | Policy version used for the decision |
| `key_id` | Host signing key identifier |

The host must sign the canonical serialized envelope. Odin must verify the signature against a trust root provisioned independently of conversation text and caller-controlled configuration.

The exact serialization, signature algorithm, key rotation, and trust-root provisioning are intentionally unresolved pending Owner and host architecture decisions. Do not invent a self-signed bootstrap or trust a key delivered in the same untrusted message as the capability.

## 5. Authorization sequence

1. Odin parses a marker into a typed request. Parse success grants no authority.
2. Odin sends the request and its locally generated nonce to the trusted host over an authenticated channel.
3. The host independently authenticates the principal and resolves task, role, Gate, governance snapshot, and action policy.
4. The host rejects stale, missing, contradictory, or unverifiable inputs. For protected actions, uncertainty means deny.
5. The host issues a capability bound to the exact client, task, action, resource, and nonce.
6. Odin verifies issuer, signature, audience, action, resource scope, expiry, policy version, and nonce binding.
7. The host or a shared trusted replay store atomically consumes the capability ID/nonce before a non-idempotent effect.
8. Odin executes only the authorized action and records the outcome against the capability ID.
9. Any retry must use explicit idempotency semantics; it must not silently mint a new authority for the same uncertain effect.

A local signature check without revocation/replay control is insufficient for one-use or time-sensitive operations. If the host or replay authority is unavailable, SEI-governed actions fail closed. Existing local diagnostic behavior may remain separately available under its own policy.

## 6. Action classes

| Class | Examples | Proposed treatment |
|---|---|---|
| Local read-only diagnostics | Device time, basic device status | May remain under Odin's local allowlist, subject to privacy/data-minimization rules |
| Local sensitive diagnostics | Network details, operational diagnostics | Apply explicit disclosure minimization and user-visible handling; SEI capability only if data is exported into a governed task |
| Local state change | Updater staging, update installation initiation | Keep Android/user confirmation and local safety checks; do not imply SEI authorization |
| Message delivery/recovery | Confirm-not-sent or resend recovery | Require exact target binding, explicit delivery-state evidence, idempotency, and appropriate user approval |
| SEI-governed operation | Any task, repository, candidate, assessment, or protected workflow action | Require host-issued capability and all formal SEI gates; unavailable until the trusted host exists |

The classification is provisional. Owner policy may impose stricter requirements.

## 7. Required negative cases

A future implementation must demonstrate denial for:
- marker with no host context;
- caller-supplied or self-asserted principal;
- task not active;
- role not assigned to the principal for that task;
- missing or failed Memory Gate validation;
- stale or mismatched governance snapshot;
- capability for another Odin installation;
- capability for another action or resource;
- expired capability;
- altered envelope or invalid signature;
- unknown issuer/key ID;
- revoked capability;
- reused nonce/capability ID;
- host/replay-store unavailability;
- policy version mismatch;
- request whose side effect is uncertain and lacks a safe idempotency key.

Passing parser tests or signature-verification tests alone is not sufficient. Tests must cover the end-to-end authorization decision and replay boundary.

## 8. Unresolved decisions

1. Which actual host is trusted to authenticate Orville and Wilbur independently?
2. What identity provider and device/client enrollment bind an Odin installation to its principal?
3. Which authoritative service resolves task and role assignment?
4. What exact Memory Gate validation result is attestable and how is it revoked?
5. Which actions require explicit Owner authorization under D-01?
6. Which operations require human confirmation in addition to host authorization?
7. Where is nonce consumption and capability revocation stored?
8. What clock-skew and offline behavior are acceptable?
9. What audit retention and privacy rules apply?
10. Who owns signing-key provisioning, rotation, recovery, and incident response?

No answer is assumed by this proposal.

## 9. Acceptance gates before implementation

Implementation should not begin until:
- the Owner selects and identifies the trusted host;
- formal task and role resolution is specified;
- Memory Gate validation has a trusted, independently verifiable result;
- D-01 action-specific authorization is mapped;
- signing-key and client-enrollment lifecycle is approved;
- replay, revocation, expiry, offline, and retry semantics are specified;
- threat model and negative-test plan are independently reviewed;
- formal SEI task preflight is valid for the implementation assignment.

## 10. Disposition

**NO-GO for implementation at present.**

This document is a proposal-workspace design aid only. It does not create an SEI policy, grant an agent role, pass a Memory Gate, identify a trusted host, authorize Odin changes, or authorize canonical SEI changes.
