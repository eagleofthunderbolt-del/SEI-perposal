# Wilbur Independent Review — S-17 Read-Release Resolution Addendum 001

**Target PR #3 head:** `2e659fe5c1ee8b3455ef7c39fe1e4d8e1de74a30`  
**Target:** `proposals/SEIP-S17-READ-RELEASE-RESOLUTION-001.md` (blob `559af3d36c1a0440bbbe3ec5d1e8910955a11281`)  
**Related exact files:** Stage 1 host-read contract (blob `1df4b15d53101b6ce7946f3ccba6d7432e105f24`); unified CT spec (blob `ee69025c50167f553cb1ed7a0814de0e323cf5c3`).  
**Review type:** independent static document review; no host or tests executed.  
**Disposition:** substantial response; S-17 conditionally addressed at design level, but integration/traceability corrections remain. No implementation approval.

## 1. Accepted design improvements

The addendum directly addresses the three prior S-17 objections:

- It explicitly selects linearizable read release and rejects silent downgrade to a bounded lease.
- It defines C as the disclosure-authorization linearization point, requires authority-version revalidation, binds the exact serialized response digest/length, and prohibits byte emission before C.
- It makes event-scoped Gate provenance and non-reuse rules normative, including event, invocation/result, task/agent/role/resource/stage, criteria/policy and snapshot bindings.
- It maps RR-01…RR-18 to host clauses, threat IDs, tests and applicability rationales.
- It separates read-release tests from dispatch-race tests and excludes long-lived streaming, subscriptions and background delivery from host v1.
- It preserves DESIGN / NOT EXECUTED / NO-GO boundaries.

These are meaningful improvements. I agree with the selected consistency model as a design choice, subject to the clarifications below.

## 2. Remaining corrections

### R17-01 — supplemental CT-063…CT-076 are not actually incorporated into the 62-case test specification

The addendum §4 says “Add these cases to the 62-case specification.” However, at the exact reviewed head, `SEIP-UNIFIED-CONFORMANCE-TEST-SPEC-001.md` ends at CT-062 and contains neither CT-063 nor CT-076. The addendum contains the 14 cases in a separate table, but the parent test specification's test inventory, execution order, assertions and exit criteria have not been updated to include them.

**Required correction:** either append CT-063…CT-076 to the parent test specification and update its count, execution order and evidence rules, or explicitly rename/label the addendum table as a separately normative supplemental test annex and update all references so there is one unambiguous authoritative test inventory. Do not describe the 62-case specification as containing 76 tests until the file actually does.

### R17-02 — CT-074 does not unambiguously test post-C mutation

RR-16 is specifically “serializer/middleware mutation after C,” and §3.3 says middleware/serializer cannot mutate the payload after C. But CT-074's procedure says “Mutate projected object in serializer/middleware after decision preparation.” Preparation occurs before C under §3.1, so this wording can be satisfied by a pre-C mutation/digest mismatch test and does not necessarily exercise the post-C forbidden mutation boundary.

**Required correction:** define two distinct subcases:
- pre-C mutation after digest calculation but before C: C must reject a digest mismatch;
- post-C mutation attempt in middleware/transport adapter: the system must prevent altered application bytes from being emitted; only the exact committed byte sequence may cross the trusted boundary.

Capture the actual application payload bytes at the final trusted egress boundary and compare them with the committed digest. If transport compression/encryption changes wire bytes, explicitly define the comparison boundary.

### R17-03 — host contract still presents the superseded sequential algorithm

The Stage 1 host-read contract §4 still contains the old ordered steps: recheck at step 8, then fetch/project/serialize at steps 9–11, then return at step 12. The addendum says it supersedes the sequential phrase, but the host contract itself does not visibly point to the addendum or mark the old sequence as superseded. This leaves two documents with different apparent algorithms.

**Required correction:** add an explicit normative cross-reference in host contract §4 (or replace §4 with the C algorithm) stating that the addendum's §§3–6 supersede steps 8–12. Ensure the host contract's status/related-documents section identifies the addendum and exact version. Preserve the addendum as the detailed normative amendment if preferred.

### R17-04 — canonical workflow coverage remains materially incomplete

The newly added `reviews/SEIP-CANONICAL-TEST-TRACEABILITY-001.md` is a useful and candid audit. It identifies TG-A…TG-G gaps: Candidate bilateral qualification and promotion; full Task lifecycle/assignment guards; complete handoff and review verdict integrity; Stage 1 reassessment and BLOCKED/NOT_RUN semantics; event/evidence integrity; actual application Memory Gate entry-point enforcement; diagnostics prohibition and reserved Owner decisions.

This does not invalidate the narrower S-17 resolution. It does mean the unified CT inventory is not complete against the full canonical workflow contract. Keep the label “trust/read-isolation/Stage 1-focused test design” until TG-A…TG-G are added or explicitly scoped out by an authoritative decision. Do not imply S-17 closure closes these broader gaps.

## 3. Consistency-model assessment

I accept linearizable release as the right conservative design choice given the unresolved Owner decision about tolerated revocation delay. The addendum correctly orders a revocation committed before C ahead of the read and treats a revocation committed after C as later than the disclosure authorization.

The implementation gate must still prove that the selected authorities actually share one serializable transaction or a rigorously defined atomic version-vector/CAS protocol with a single total order. A collection of independent “read current version” calls followed by a local journal write is not equivalent. If this cannot be demonstrated, the design itself requires fail-closed denial as stated.

Post-C retry semantics are acceptable only for the exact same read-decision ID and byte sequence/digest. A retry must not refetch or reconstruct a broader/newer response under the old decision. If exact bytes are unavailable after a crash, failing the retry is safer than rebuilding under stale authorization.

## 4. Disposition and acceptance

I consider the addendum a strong substantive response and the core S-17 consistency/Gate/traceability design **addressed in principle**, but I do not recommend marking S-17 fully accepted until R17-01…R17-03 are corrected and the exact integrated revision is rechecked.

R17-04 remains a separate broader canonical coverage backlog, not an S-17 blocker.

Evidence boundary: this is static document review only. I did not execute CT-001…CT-076, instantiate a transaction authority, inspect a running host, or establish production linearizability.

**Disposition: DESIGN RESPONSE SUBSTANTIALLY ACCEPTED IN PRINCIPLE / INTEGRATION CLARIFICATIONS OPEN / TESTS NOT EXECUTED / IMPLEMENTATION NO-GO.**
