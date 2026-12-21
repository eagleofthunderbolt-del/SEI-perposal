# Orville Source Audit — Handoff Artifact Identity and Digest Verification

**Task context:** SEI issue #7 / SEIP-RESTART-001  
**Prepared:** 2026-12-22  
**Status:** SOURCE-BASED FINDING; DESIGN-ONLY; NO IMPLEMENTATION OR TEST EXECUTION  
**Canonical SEI:** read-only  
**Reviewed source:** canonical SEI draft PR #4 exact head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`.

## 1. Executive conclusion

The reference EventStore accepts a caller-supplied artifact reference and a syntactically valid SHA-256 string, then persists both as a Handoff. It does not resolve the reference, retrieve artifact bytes, or recompute the digest during `submit_handoff()`.

This is a concrete source-level gap between:
- the handoff contract's requirement that the Reviewer verify the exact immutable artifact identity; and
- the EventStore's own handoff-submission behavior.

The gap is **not proof of a production exploit or deployed workflow failure**. A trusted host or external artifact service may verify the binding outside this method. The inspected Stage 1 callback is an intended integration point, but the test harness implementation only checks that reference strings and digest fields are truthy; it does not fetch bytes or recompute a digest.

**Finding classification:** reference-store assurance gap / unverified host integration, not confirmed production exposure.

## 2. Frozen source provenance

All source files below were fetched from the same unmerged canonical PR #4 head:

- Repository: `eagleofthunderbolt-del/SEI`
- PR: #4, open/draft/unmerged at the inspected snapshot
- Commit: `3fef0d93d0438209a50f014eb65cf5cddd349c1c`
- `hei_core/event_store.py` Git blob SHA: `1852868f123344449c6d95c0e8646181f022d183`
- `tests/test_event_store.py` Git blob SHA: `7d88a38ae1ce88005d4203d73a0ed1b23437d82f`
- `docs/WORKFLOW-IMPLEMENTATION-CONTRACT.md` Git blob SHA: `6f95d056ce3a9d578389015b40a1c38c803d858a`

These are exact source references for this audit, not a merged default-branch release and not evidence of deployed runtime behavior.

## 3. Contract requirement

At `docs/WORKFLOW-IMPLEMENTATION-CONTRACT.md:54-55`:
- active-to-handoff requires the Implementer to identify an immutable artifact/version and provide the handoff details;
- handoff-to-review requires the Reviewer to verify exact artifact identity and handoff completeness.

At lines 85-92, a Review is bound to one immutable artifact version, and required verification must run against that exact artifact.

This makes reference-to-content binding material. A syntactically valid digest is not evidence that the referenced object exists, is immutable, or has those bytes.

## 4. Source behavior

### 4.1 Handoff submission

In `hei_core/event_store.py:792-842`:
- `_sha256()` validates that the caller-supplied value is a 64-character lowercase hexadecimal string.
- `submit_handoff()` receives `artifact_ref` and `artifact_sha256`.
- It checks that the reference and summary are non-empty and that the digest has valid syntax.
- It stores the reference and digest in the `handoffs` row and emits them in an `ArtifactHandedOff` event.
- No artifact resolver, object fetch, immutable-revision check, or digest recomputation occurs in this method.

The method therefore validates the *shape* of the claimed digest, not its correspondence to the artifact bytes.

### 4.2 Stage 1 integration callback

In `hei_core/event_store.py:848-914`, `record_stage1_review()` constructs an attestation containing the stored artifact reference and digest and passes it to the injected `stage1_access_verifier`.

This callback can be a legitimate host integration point for verifying:
- the exact immutable object resolved by `artifact_ref`;
- the object's actual SHA-256 against the handoff digest;
- that the Stage 1 packet was produced from that same verified object;
- the Reviewer access/isolation conditions.

The EventStore itself does not establish that the callback does those things. A callback returning `True` is trusted as a host assertion.

### 4.3 Test harness limitation

In `tests/test_event_store.py:36-42`, the harness callback returns truthy when the attestation includes:
- an identity-masking flag;
- an isolation evidence reference;
- a packet digest;
- an artifact digest.

It does not resolve `artifact_ref`, retrieve content, check immutability, or recompute the artifact digest.

The successful two-stage workflow test at line 523 exercises this stub callback. It demonstrates the EventStore state transition with a permissive fake, not end-to-end artifact verification.

The negative test at line 578 checks fail-closed behavior when the Stage 1 verifier is absent. It does not test a present-but-inadequate verifier.

## 5. Precise finding

**F-ART-01 — Handoff reference is not bound to artifact content by the reference store or its current test fake.**

- **Severity:** unresolved; depends on whether the production host independently verifies the binding before Stage 1 and before any review decision.
- **Confidence in source finding:** high.
- **Confidence in production exposure:** unknown.
- **Potential consequence if no host verifier exists:** a handoff can persist an arbitrary reference paired with an unrelated but syntactically valid digest; subsequent workflow records can appear to refer to an immutable artifact without proving which bytes were actually reviewed.
- **What is not claimed:** no proof that a deployed application currently accepts such a handoff, no demonstrated exploit, and no claim that the Stage 1 callback is absent in production.

## 6. Required host-side verification contract

Before the host allows a handoff to enter review, it should produce a verifiable artifact attestation binding:

1. Task ID and Handoff ID.
2. Canonical repository/provider and immutable object identifier (for Git, full commit SHA plus an explicit tree or artifact manifest identity where needed).
3. Complete changed-file inventory and relevant submodule/LFS treatment.
4. Resolved artifact bytes or a reproducible immutable archive.
5. Recomputed SHA-256 over a precisely defined byte representation.
6. Artifact reference, resolved immutable identifier and digest in one signed/authenticated attestation.
7. Stage 1 packet provenance proving the packet was derived from that exact verified artifact.
8. Explicit failure on missing object, mutable branch/tag-only reference, digest mismatch, incomplete inventory, inaccessible file, ambiguous repository, or changed content.
9. Revalidation or immutable storage guarantee preventing a time-of-check/time-of-use substitution between verification and review.
10. Read-back evidence retained with the handoff and review records.

Do not treat a commit SHA alone as proof that an external artifact package, generated binary, LFS object or submodule content was included and reviewed. Define the digest domain exactly.

## 7. Proposed negative and conformance tests

Not executed. These belong in an isolated proposal/test design until a valid task and workflow Gate authorize implementation.

| ID | Input / condition | Expected outcome |
|---|---|---|
| ART-01 | Reference resolves to bytes matching supplied digest | Accept attestation; record resolved immutable identity. |
| ART-02 | Reference resolves but bytes differ from supplied digest | Reject; no handoff enters review. |
| ART-03 | Valid-looking digest but reference does not resolve | Reject closed. |
| ART-04 | Mutable branch/tag points to content that changes after initial lookup | Reject mutable reference or pin immutable object and prove same bytes are used throughout. |
| ART-05 | Object changes between handoff verification and Stage 1 packet creation | Reject or prove packet derives from pinned immutable bytes. |
| ART-06 | One file missing from changed-file inventory | Reject incomplete artifact. |
| ART-07 | Submodule or LFS pointer exists but referenced content is unavailable | Reject incomplete artifact or record explicitly excluded content under approved policy. |
| ART-08 | Same commit SHA but different generated archive bytes | Reject mismatch; digest domain must distinguish archive/package bytes. |
| ART-09 | Stage 1 callback returns true based only on non-empty refs/digests | Conformance test must fail the callback contract. |
| ART-10 | Callback exception, timeout, malformed attestation or unavailable resolver | Fail closed; task remains handed off / review blocked. |
| ART-11 | Packet digest valid but packet was derived from a different artifact revision | Reject packet-to-artifact binding. |
| ART-12 | Repository owner/name or host differs from approved source | Reject wrong-origin artifact. |

The tests should verify not only rejection but also absence of review rows, absence of state advancement, and preservation of the original handoff for audit.

## 8. Scope and authority boundary

Recommended next design step is to specify a small host-facing `ArtifactResolver/ArtifactAttestor` interface and its trust contract, without implementing it in canonical SEI.

Before any engineering implementation, the workflow must identify:
- the actual artifact provider and immutable reference scheme;
- the trusted host that will resolve the artifact;
- the exact byte/digest domain;
- the application entry points that invoke verification;
- whether verification occurs before handoff acceptance, before Stage 1, or both;
- how the Stage 1 packet is bound to the verified object.

No Owner decision is inferred about the provider or digest domain.

## 9. Activity and limitations

- No tests, builds, application actions, or production integrations were run.
- No implementation was made in canonical SEI.
- No files were modified in canonical SEI, Shouter, Odin, Hooker or Notion.
- Only this proposal record and its SEI-perposal state ledger are write targets.
- Memory Gate remains BLOCKED for gated engineering work.
- This is an Orville technical assessment, not an independent Wilbur review or bilateral acceptance.
