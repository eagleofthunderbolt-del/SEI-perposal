# Adversarial Review — Trusted Host Boundary Contract

**Review ID:** ORVILLE-HOST-BOUNDARY-CHALLENGE-001  
**Status:** Proposal review; design-only  
**Target:** `SEIP-HOST-BOUNDARY-CONTRACT-001.md`  
**Workspace:** SEI-perposal only

## 1. Disposition

The host contract is directionally sound and correctly refuses to treat a facade class, request-supplied identity or syntactically valid digest as a security boundary. It is not yet a complete implementation contract.

The most important missing detail is **authorization freshness across time**: the contract checks identity and assignment on every operation, but does not yet define how a role revocation, task reassignment, policy update or session revocation racing with a write is serialized against the state transition.

The following additions are required before implementation specification.

## 2. Findings

### HBC-F01 — High: authorization time-of-check/time-of-use race

The request sequence resolves assignment and role before invoking the domain service. If assignment or authorization is revoked after that check but before commit, a stale request may still mutate state.

**Required invariant:** authorization evidence must be bound to the exact transaction/operation commit point. For a single authoritative database, re-read assignment, task state, authorization version and revocation status inside the same transaction that commits the protected transition. For an external identity/authorization service, define a short-lived signed capability with monotonic version/revocation semantics and a documented maximum revocation delay. If the required freshness cannot be established, reject sensitive writes.

Add tests for role revocation and task reassignment racing with Candidate submission, handoff, review, recovery and release.

### HBC-F02 — High: principal and task capability replay

A signed task-scoped capability needs explicit replay and delegation semantics. The current contract mentions a nonce but does not say whether it is one-time, request-bound or reusable.

**Required invariant:** capability binds principal, task, role, action set, audience, expiry, authorization/assignment version, request digest or operation ID, and nonce. Define whether each action consumes the nonce atomically. Reject cross-task, cross-audience, cross-principal and changed-request replay. A capability must not be transferable to another runtime unless delegation is explicitly adopted.

### HBC-F03 — High: service-to-service identity and confused deputy

The contract names host ingress, domain service, artifact resolver and policy authority but does not specify how these services authenticate one another. A compromised or misconfigured service could use the host's broad credentials to retrieve data outside the caller's authority.

**Required invariant:** every internal service call carries a verifiable caller context and narrowly scoped service identity. The resolver authorizes object retrieval against the exact task/handoff and caller purpose; it must not be a generic object-fetch proxy. Service credentials are distinct, least-privilege, rotated and never passed to agent runtimes.

### HBC-F04 — High: artifact verification/retrieval TOCTOU

The resolver contract computes a digest and later says the Reviewer receives the exact verified object version. It must guarantee that the retrieval path delivers those same bytes, not re-resolve a mutable alias after verification.

**Required invariant:** resolve to an immutable object version, verify bytes, and issue a retrieval handle/token bound to that exact version, digest, task, handoff, Reviewer, stage and expiry. The content-delivery service must verify the binding and serve the pinned version. If it cannot, stream the verified bytes from the same immutable object into a protected staging object and serve that object. Test alias retargeting, version deletion, content substitution and token reuse.

### HBC-F05 — High: cache invalidation is not an authorization source

The host contract mentions scoped cache keys and invalidation but does not establish that caches are subordinate to authoritative state. Delayed invalidation could leak fields after reassignment or policy changes.

**Required invariant:** cache entries carry principal, task, assignment/authorization version, projection-policy version and entity state version. Before returning a protected cached result, validate that the relevant versions remain current, or use a bounded lease with explicit revocation latency. Sensitive writes and stage transitions must never rely on stale cache state.

### HBC-F06 — Medium: audit integrity and tamper evidence

Append-only database rows are not necessarily tamper-evident if the same service/database administrator can update or delete them.

**Required invariant:** define the threat model for privileged database operators. If audit tampering is in scope, export signed/hash-chained audit checkpoints to a separately controlled append-only destination. Define key ownership, verification, retention, clock source and correction records. If not in scope, state the limitation explicitly.

### HBC-F07 — Medium: break-glass and administrative access omitted

Operations teams may need emergency access for recovery or incident response. Undefined emergency paths often become undocumented bypasses.

**Required invariant:** enumerate administrative actions, require strong independent authentication, least privilege, time-bounded elevation, reason/ticket reference, dual control for sensitive actions where appropriate, immutable audit, and post-incident review. No admin path may impersonate an agent silently.

### HBC-F08 — Medium: migration and policy rollback semantics

The contract requires versioned policies and migrations but does not specify behavior when a policy is rolled back or a migration is partially applied while rounds are open.

**Required invariant:** migrations are versioned, transactional where supported, restart-safe and tested against open/partially submitted/released rounds. Policy rollback creates a new immutable policy version; it does not rewrite a prior round's pinned basis. Define recovery from partially applied migrations and outbox replay.

### HBC-F09 — Medium: object-level authorization and enumeration

Generic “object exists” and “not found” errors may leak information; however, collapsing every error can impair operations.

**Required invariant:** unauthorized object references are indistinguishable from absent objects at agent-facing boundaries where existence is sensitive. Internal logs retain a protected reason code. All list, search, pagination, export and bulk endpoints apply the same object-level authorization as single-object reads.

### HBC-F10 — Medium: time and expiry assumptions

Capabilities, retrieval handles, outbox leases and audit timestamps rely on clocks. Clock skew and expiry races are unspecified.

**Required invariant:** define trusted time source, maximum skew, expiry comparison semantics, monotonic version use where possible, and fail-closed behavior when time integrity is unavailable. Tests cover boundary timestamps and clock rollback.

## 3. Additional acceptance tests

Add to the host contract matrix:

- **HB-21:** assignment revocation races with a write; commit is denied or linearized before revocation under documented semantics.
- **HB-22:** role/task capability replay across principals, tasks, audiences and request digests is denied.
- **HB-23:** single-use capability nonce cannot be consumed twice under concurrency.
- **HB-24:** service-to-service call cannot fetch an object outside its task/handoff scope.
- **HB-25:** Reviewer retrieval serves the exact immutable version whose digest was verified.
- **HB-26:** artifact alias retargeting after verification does not change delivered bytes.
- **HB-27:** revoked assignment/policy version cannot be bypassed by stale projection cache.
- **HB-28:** unauthorized object ID and nonexistent object ID have the adopted non-disclosing external behavior.
- **HB-29:** bulk/list/search/export endpoints enforce the same authorization as direct reads.
- **HB-30:** emergency admin elevation expires and produces a protected audit record.
- **HB-31:** audit checkpoint tampering is detected, if tamper-evidence is in scope.
- **HB-32:** crash during migration and restart preserves round, submission, audit and outbox invariants.
- **HB-33:** policy rollback creates a new version and does not rewrite existing round references.
- **HB-34:** clock skew/rollback at expiry boundary follows the documented fail-closed rule.

These tests are proposed and have not been executed.

## 4. Revised readiness assessment

The contract now needs explicit decisions on:
- authorization linearization and revocation latency;
- capability reuse/delegation;
- internal service identity and least privilege;
- exact artifact delivery binding;
- cache freshness;
- audit tamper threat model;
- administrative break-glass;
- migration/policy rollback;
- object enumeration behavior;
- trusted clock assumptions.

The highest-priority items are HBC-F01 through HBC-F05. Without them, the host contract describes the right components but leaves important race and confused-deputy paths undefined.

## 5. Boundaries

This review is design analysis only. No tests or implementation were run. Memory Gate remains blocked. No canonical SEI or adjacent repository files were changed. No claim is made that any deployed host currently has these weaknesses.
