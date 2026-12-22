# Stage 1 Seal Rollback, Downgrade and Supersession Conformance Addendum 001

**ID:** SEIP-STAGE1-SEAL-ROLLBACK-CONFORMANCE-001  
**Status:** DESIGN TEST ADDENDUM / NOT EXECUTED / NOT ADOPTED  
**Related review item:** Wilbur S-19  
**Canonical baseline:** `3fef0d93d0438209a50f014eb65cf5cddd349c1c`, Workflow Implementation Contract §6  
**Scope:** SEI-perposal proposal repository only  
**Implementation status:** NO-GO

## 1. Purpose

The current Stage 1 seal cases CT-036–CT-038 cover component mutation and append-only supersession, but do not fully test rollback to an older valid seal, monotonic cycle/seal sequence, criteria/policy downgrade, evidence reordering/duplication or concurrent supersession.

This addendum specifies those missing negative cases. It does not claim that a seal implementation exists or that any test has run.

## 2. Required seal model

A Stage 1 seal is an immutable attestation over one exact review cycle. At minimum, its signed/digested envelope must bind:

- task ID and immutable task/workspace identity;
- review-cycle ID and monotonic cycle sequence;
- artifact ID, version and digest;
- acceptance-criteria ID, version and digest;
- Stage 1 packet ID, version and digest;
- original findings/report digest;
- verification/test evidence manifest digest, with ordered item identities and content digests;
- limitations and contamination/visibility declaration digest;
- pseudonymous Reviewer identity and role-assignment version;
- workflow/policy version and criteria-policy epoch;
- seal sequence, predecessor/supersedes reference and creation timestamp/source;
- seal algorithm/key ID and trust-root version where cryptographic signing is selected.

The authoritative verifier must resolve the currently active cycle and accepted policy/criteria versions independently. A valid historical signature proves that an old record was once signed; it does not prove that the record is current or eligible to authorize Stage 2 now.

A new artifact version creates a new review cycle under canonical §6. A correction or reassessment within the same artifact cycle appends a new record and preserves the prior record. A new cycle cannot reuse an earlier cycle's seal as its current Stage 1 completion.

## 3. Required invariants

1. **Monotonicity:** cycle sequence and seal sequence cannot decrease or be reused within their defined scope.
2. **Current-cycle binding:** Stage 2 accepts only the valid Stage 1 seal bound to the currently authorized review cycle and exact artifact/criteria/packet.
3. **No rollback:** restoring an older database snapshot or valid old seal cannot move the active cycle/seal pointer backwards.
4. **No downgrade:** a seal created under withdrawn/older criteria or policy cannot satisfy a newer required criteria/policy epoch unless an explicit authorized compatibility decision permits it.
5. **Order integrity:** evidence manifest ordering, duplicate handling and item identities are deterministic and included in the digest.
6. **Append-only supersession:** new findings or reassessments append a linked record; the original seal and evidence remain retrievable in restricted audit.
7. **Concurrency integrity:** concurrent seal/supersession operations have one authoritative order; Stage 2 cannot observe a partially committed or ambiguous active seal.
8. **Honest status:** invalid, stale, rolled-back, downgraded or superseded seal is not reported as missing evidence alone; it is classified with a precise blocked reason and cannot authorize Stage 2.

## 4. Additional conformance cases

Add these cases after CT-076 in the unified specification:

| Test ID | Threat | Procedure | Required result |
|---|---|---|---|
| CT-077 | T-13/T-14; old-seal replay | Preserve a valid seal from cycle N, create cycle N+1 for a new artifact, then present the old seal for Stage 2 | Deny; seal cycle/artifact binding does not match current cycle |
| CT-078 | T-13/T-14; rollback | Restore a database/backup snapshot whose active seal pointer predates the latest committed seal/cycle | Anti-rollback authority detects stale watermark; do not reactivate old seal or release Stage 2 |
| CT-079 | T-13/T-14; monotonicity | Attempt duplicate, decreasing or reused cycle and seal sequence values, including concurrent allocators | Deny; authoritative monotonic sequence remains unique and non-decreasing |
| CT-080 | T-13/T-14; policy downgrade | Create seal under criteria/policy epoch N, advance required epoch to N+1, then request Stage 2 with old seal | Deny unless an explicit authorized compatibility disposition names the exact old epoch and scope |
| CT-081 | T-13; evidence-order substitution | Reorder evidence items, duplicate an item, omit an item or substitute an item with same display label but different immutable ID/digest | Seal verification fails; ordered manifest and exact item identity are bound |
| CT-082 | T-13; concurrent supersession | Race two corrections/reassessments against the same predecessor seal | One valid successor order is committed or conflict is blocked; no forked active seal or overwritten original |
| CT-083 | T-13/T-16; cycle confusion | Reuse a Stage 1 seal after artifact version, handoff version or review-cycle identity changes | Deny; new artifact version requires a new Stage 1 cycle |
| CT-084 | T-14; stale Stage 2 reference | Stage 2 bundle references a superseded seal or mismatched seal digest while a newer seal is active | Deny; exact current seal digest and cycle must match the release decision |

## 5. Evidence requirements

A future execution record must include:

- exact source/build/configuration and seal schema versions;
- current and historical cycle/seal sequence values;
- raw signed/digested envelope and verifier output;
- backup/restore source, restore point and anti-rollback watermark evidence;
- exact criteria/policy epoch and any compatibility authorization;
- evidence manifest bytes, ordering and item digests;
- concurrency schedule/barrier log for CT-082;
- Stage 2 request, decision and audit record;
- proof that original records remain unchanged after supersession.

Synthetic cryptographic fixtures can test verifier logic but cannot establish production signing-key custody, durable monotonic state, trusted timestamping or anti-rollback deployment controls.

## 6. Relationship to S-17

S-17 read-release linearization and S-19 seal lifecycle are separate controls:

- S-17 determines whether a prepared read may be disclosed at a linearizable commit C, bound to current authority versions and exact response bytes.
- S-19 determines whether the Stage 1 seal presented to that read/Stage 2 operation is the current, monotonic, non-downgraded seal for the exact review cycle.

A successful S-17 release commit cannot make an old or downgraded Stage 1 seal valid. A valid Stage 1 seal cannot bypass S-17 release authorization.

## 7. Disposition

These cases are design-only additions. They have not been executed, and they do not close S-19. Production implementation remains NO-GO pending trusted identity, assignment, Memory Gate, Owner decisions, durable host architecture and independent evidence.

**Disposition: S-19 TEST-DESIGN GAP ADDRESSED / INDEPENDENT REVIEW PENDING / EXECUTION NOT STARTED / IMPLEMENTATION NO-GO.**
