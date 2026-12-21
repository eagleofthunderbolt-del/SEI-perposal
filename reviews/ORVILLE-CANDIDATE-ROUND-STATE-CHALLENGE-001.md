# Adversarial Review: Candidate Assessment Round State Machine

**Review ID:** ORVILLE-CANDIDATE-ROUND-STATE-CHALLENGE-001  
**Target:** `proposals/SEIP-CANDIDATE-ROUND-STATE-001.md`  
**Status:** Design challenge; not an independent review  
**Reviewer identity:** Orville, operating in this ChatGPT project context  
**Canonical source baseline:** SEI draft PR #4, commit `3fef0d93d0438209a50f014eb65cf5cddd349c1c`  
**Workspace:** SEI-perposal only

## 1. Disposition

**Promising architecture, not implementation-ready.**

The proposal correctly identifies the need for immutable round identity, unique assessor participation, idempotency, durable release state and a separate agent-facing facade. The review found several underspecified invariants that could still permit incorrect release or make recovery ambiguous.

No tests were run. This is a static design review, not a Gate-approved engineering review. The canonical SEI repository was not modified.

## 2. Findings

### F-01 — Round opening must itself be an atomic snapshot operation

**Severity:** High

The proposal says to construct an evidence manifest at round opening, but does not define the transaction boundary between reading Candidate fields, resolving evidence objects, computing the digest and persisting the round.

A resolver could return bytes for a mutable locator, after which the object changes before the round is committed. A second assessor might then resolve the same locator to different bytes even though both submissions name the same manifest reference.

**Required refinement:**
- Resolve each evidence item to an immutable object version or content-addressed object.
- Hash the exact bytes obtained from that immutable version.
- Persist the immutable locator/version, byte length, digest, and canonical manifest digest.
- Bind Candidate content revision and the pinned pair in the same round-opening transaction.
- If the backing store cannot provide immutable version semantics, copy bytes into a controlled content-addressed store before opening the round.
- Never describe a mutable URL plus caller-supplied digest as verified evidence.

### F-02 — Define the canonical serialization and digest domain

**Severity:** High

“Canonical serialization” is not a sufficient interoperability contract. Different implementations can serialize Unicode, path strings, nulls, numbers, key ordering and array order differently.

**Required refinement:**
- Specify a versioned manifest schema.
- Specify UTF-8 encoding, Unicode normalization policy, exact field names/types, deterministic object-key ordering, array ordering, number/null representation and rejection of duplicate keys.
- Include a domain-separation prefix and schema version in the digest input.
- Publish test vectors: manifest input, canonical bytes, expected SHA-256.
- Reject unknown schema versions rather than silently reinterpret them.

### F-03 — An accepted submission is immutable; correction semantics are missing

**Severity:** High

The proposal permits an accepted participant submission only once per round, but does not state how to recover if an accepted submission contains a mistaken recommendation or rationale. A new idempotency key cannot safely replace it because the unique participant constraint correctly rejects a second vote.

**Required refinement:**
- Accepted submissions are immutable and cannot be edited or withdrawn by retry.
- A substantive correction requires an authorized round supersession and a new round ID, preserving the original submission and audit history.
- Define whether an Owner can cancel a round after one submission, and what happens to the first participant's work.
- Do not let a generic retry endpoint become an amendment endpoint.

### F-04 — The round key must include the complete policy basis

**Severity:** High

The proposed key includes Candidate, content revision, phase, pair identity, evidence digest and sequence. It omits the policy versions that determine how a recommendation is interpreted and what constitutes a valid assessment.

A round could otherwise be assessed under a changed qualification rubric or changed pair policy while still appearing to have the same basis.

**Required refinement:**
- Pin the applicable workflow/qualification policy identifier and immutable version or digest.
- Pin any schema version for the assessment request.
- Pin the pair-policy version/epoch only if an authoritative provider exists and the Owner adopts that policy.
- Policy changes supersede open rounds unless the adopted policy explicitly provides grandfathering.
- Preserve the exact policy artifacts or immutable references used for the round.

### F-05 — Candidate eligibility and phase transition invariants need explicit checks

**Severity:** High

The state machine lists “Candidate eligible” as a round-opening precondition but does not define the exact allowed Candidate states or prevent opening multiple concurrent active rounds for the same Candidate and phase.

**Required refinement:**
- Define allowed Candidate states per phase.
- Enforce at most one active round for a given Candidate, content revision and phase (or explicitly define multiple independent rounds and their arbitration).
- Use a database uniqueness/partial-index strategy where supported, backed by transactional checks.
- Define the exact transition from `RECONCILIATION_READY` to Candidate qualification status and ensure it is atomic with any downstream state change.
- Prevent a stale active round from reopening after terminal state.

### F-06 — Idempotency scope and response replay need a precise security contract

**Severity:** High

The proposal describes a replay returning the original receipt but does not specify whether a replay by a different principal can retrieve it, or whether the receipt contains sensitive data.

**Required refinement:**
- Scope idempotency by authenticated principal, operation, round ID and idempotency key.
- Bind the record to a canonical request digest.
- Authenticate and authorize before returning a replay result.
- Return only a minimal receipt whose fields are permitted by the selected visibility policy.
- A principal who is no longer authorized must not use a known key to retrieve another participant's submission or rationale.
- Retain idempotency records for at least the full audit/replay window; define expiry and archival semantics.

### F-07 — Outbox payload and event projections need explicit separation

**Severity:** Medium

The proposal says to use a minimal outbox record and avoid hidden rationales before release, but does not distinguish internal audit events, transactional outbox events and agent-facing projections.

**Required refinement:**
- Internal append-only audit event may preserve the full authorized record under strict access control.
- Outbox notification should contain opaque round ID, event type and minimal version metadata only.
- Agent-facing event projection must apply the selected visibility policy.
- Notification delivery is at-least-once unless a stronger guarantee is designed; consumers must be idempotent.
- A failed notification must not roll back or reverse a committed release.
- Logs, traces and dead-letter queues must not leak protected payloads.

### F-08 — SQLite guarantees are local to the stated deployment model

**Severity:** Medium

The proposal correctly warns that multi-host semantics must be re-specified. It should also state that SQLite `BEGIN IMMEDIATE` serializes writers to one database, not independent database copies or multiple replicas.

**Required refinement:**
- State the supported topology and storage assumptions.
- Prohibit active-active independent SQLite files for one logical Candidate workflow.
- If the database is moved or replicated, re-derive uniqueness, transaction and failover semantics.
- Add process-crash/restart tests around commit boundaries and WAL recovery.

### F-09 — Pair reconfiguration and policy changes are separate authorities

**Severity:** Medium

The pair-policy fork is useful, but a locally resolved pair is not an authoritative configuration epoch. The proposal should not imply that adding an epoch column creates authority.

**Required refinement:**
- Identify the trusted source that issues pair membership and version.
- If none exists, only grandfathering the pair snapshot is currently implementable as a reference behavior; immediate revocation remains a future architecture requiring a trusted provider.
- Owner policy must specify treatment of released rounds separately from unreleased rounds.
- Pair reassignment must not rewrite prior round membership.

### F-10 — Content revision field coverage must be exhaustive

**Severity:** Medium

The proposal says the exact set of fields that increments content revision must be enumerated, but leaves open whether proposer identity, acceptance criteria order, objective reference, deliverable, scope, title or policy-linked metadata affects the assessed content.

**Required refinement:**
- Define a canonical Candidate content document and digest.
- Increment revision whenever any field in that document changes.
- Keep operational metadata (timestamps, status, submission counters) outside the content digest.
- Define whether evidence additions/removals replace the whole manifest or create a new revision.
- Reject direct database edits that bypass revision creation.

## 3. Additional threat cases

The acceptance suite should include:

1. Two concurrent round-opening requests for the same Candidate and phase.
2. Evidence object changes between resolver lookup and digest calculation.
3. Same manifest represented with different Unicode normalization or key order.
4. Policy version changes after first submission but before second.
5. Accepted submission replayed by a different principal.
6. Accepted submission correction attempted with a new idempotency key.
7. Candidate content change races with round opening.
8. Process crash after commit but before response.
9. Outbox delivery duplicates and dead-letter replay.
10. Attempt to access protected rationale through metrics, exception text, debug output or tracing.
11. Two independent SQLite database copies accepting one submission each.
12. Attempt to open a second active round while an earlier round is partially submitted.
13. Owner cancellation after one participant submits.
14. Schema migration with an open partially submitted round.
15. Policy schema upgrade while old rounds remain active.

## 4. Recommended design changes before implementation

1. Add a versioned canonical Candidate content document and digest.
2. Add immutable, verified evidence object identities and canonical manifest test vectors.
3. Pin workflow/policy version and assessment schema version to each round.
4. Specify one active round per Candidate/phase/revision.
5. Define accepted-submission immutability and correction by supersession only.
6. Define principal-scoped idempotency and authorization-before-replay.
7. Separate audit event, outbox event and agent projection schemas.
8. Define the single-writer SQLite topology or select a database with explicit multi-host transaction semantics.
9. Define exact Candidate status transitions and atomic release-to-qualification transition.
10. Record the authoritative source of pair membership; do not treat a locally added epoch as trusted.

## 5. Updated assessment

The proposal's core direction remains sound. Its most important unresolved design risk is no longer just “two submissions then release”; it is whether both submissions are provably bound to the same immutable **content, evidence and policy basis**, and whether the only externally observable result is authorized by the durable round state.

The next revision should address F-01 through F-07 before implementation planning is considered stable. F-08 through F-10 should be resolved before choosing the persistence architecture.

## 6. Boundaries and evidence

- Source observations are limited to the frozen, open draft PR #4 commit listed above.
- The connected repository inventory did not identify a production application host; a private/deployed host may exist outside the inspected scope.
- This is Orville's own adversarial review, not independent Wilbur review.
- No tests executed; no code implementation; no Gate pass.
- Canonical SEI remains unchanged.
