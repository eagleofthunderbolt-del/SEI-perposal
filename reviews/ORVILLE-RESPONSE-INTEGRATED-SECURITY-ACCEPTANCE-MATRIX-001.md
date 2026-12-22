# Orville Response — Integrated Security Acceptance Matrix 001

**Review target:** Wilbur's `reviews/WILBUR-INTEGRATED-SECURITY-ACCEPTANCE-MATRIX-001.md`  
**Exact Wilbur source commit:** `78913c2561316938de90759d30165e6cba9aba6e`  
**Response status:** DESIGN MAPPING / INDEPENDENT RE-REVIEW REQUESTED / NOT ACCEPTED  
**Canonical baseline:** `3fef0d93d0438209a50f014eb65cf5cddd349c1c`  
**Scope:** SEI-perposal only  
**Implementation:** NO-GO

## 1. Response to the seven shared invariants

| Wilbur invariant | Orville normative response | Parent test IDs | Current disposition |
|---|---|---|---|
| I-01 One authoritative interpretation | `SEIP-STRICT-ASSERTION-PARSING-CANONICALIZATION-001.md` §§2–5 defines one trusted parser, exact-byte signature verification, immutable typed result, strict token profile and versioned operation canonicalization. PR #6 trust-context proposal §§13.7–13.8 binds parser/schema versions. | CT-050–052, CT-085–098, CT-127–130 | Design mapped; independent S-18 acceptance pending; parser/provider not qualified |
| I-02 One current review cycle | `SEIP-STAGE1-SEAL-ROLLBACK-CONFORMANCE-001.md` §§2–5 defines current-cycle eligibility, monotonic sequence/CAS and independent anti-rollback witness. | CT-036–038, CT-077–084, CT-103, CT-107, CT-137–141 | Design mapped; trust/witness provider unselected |
| I-03 One event-scoped Gate authorization | Host read contract §3.1 and S-17 addendum §2 bind exact event, invocation/result, trusted task/agent/role, resource/stage, criteria/policy and snapshot. PR #6 trust-context proposal §13.7 binds the same provenance to immutable operation evidence. | CT-009–014, CT-066–067, CT-100, CT-118 | Design mapped; canonical positive Gate remains unqualified |
| I-04 One release authorization | S-17 addendum §§2–3 and host read contract §4 define read-release C, current authority version vector, exact response digest/length and no-byte-before-C rule. | CT-063–076, CT-074A/B | Design mapped; no host transaction or first-byte boundary tested |
| I-05 One authenticated issuer chain | Issuer/replay/side-channel contract §2 defines trust configuration, key lifecycle, epochs, rotation, emergency revocation and cache freshness. | CT-001–004, CT-087, CT-099–104 | Design mapped; no real issuer/trust-root authority qualified |
| I-06 No hidden downgrade | Seal contract §3.4 requires an exact authoritative compatibility decision binding old/new digests, scope, authority, expiry and revocation. Parser profile rejects unregistered claim/schema extensions. | CT-080, CT-084, CT-095 | Design mapped; no compatibility decision adopted |
| I-07 Replay and retry are bounded | Issuer/replay/side-channel contract §3 defines retention, tombstones, trusted-time/rollback and restore/failover. S-17 binds exact response retry; dispatch contract §4 binds immutable action payload/idempotency. | CT-046–049, CT-053–055, CT-072, CT-105–110, CT-121–126, CT-133 | Design mapped; distributed replay/restore authority not qualified |

## 2. Track acceptance mapping

| Track | Normative proposal clauses | Parent tests | Explicit applicability | Status |
|---|---|---|---|---|
| S-13 Gate event provenance | Host-read §3.1; S-17 §2; trusted-context §13.7; dispatch contract §2–3 | CT-066–067, CT-100, CT-118 | Applies to every operation/read where canonical Memory Gate applies. New covered event requires a new invocation/result as canonical policy requires. | DESIGN / independent review pending |
| S-14 dispatch TOCTOU | Dispatch-intent contract §§2–4; trusted-context §13.8 | CT-056–058, CT-117–126, CT-131–134 | External action dispatch only. Separate C_d; S-17 C is not a substitute. Destination receipt/idempotency is provider-specific. | DESIGN / independent review pending |
| S-15 operation-ID ownership | Trusted-context §§13.2–13.4 | CT-046–055, CT-110, CT-122 | Operation key is composite workspace + coordinator-generated ID; JTI namespace is issuer/profile-scoped. Every lookup still checks caller authorization. | DESIGN / independent review pending |
| S-16 editorial numbering | Trusted-context proposal headings and internal links | Static heading/link audit required | Editorial consistency only; no runtime test. | Recheck exact PR #6 document before closure |
| S-17 read-release TOCTOU | S-17 §2–3; host-read §3.1 and §4 | CT-063–076, including CT-074A pre-C and CT-074B post-C | Host v1 finite request/response DTO applies. Streaming, websocket/SSE, subscription, push and background export are explicitly unsupported and denied; pagination/cache each require fresh C. | Design corrections integrated; Wilbur re-review pending |
| S-18 parser/canonicalization | Strict parser contract §§2–7; trusted-context §13.7 | CT-050–052, CT-085–098, CT-127–130, CT-142 | All assertion-consuming verifier/journal/policy/dispatch boundaries. Unknown claims rejected unless versioned registry entry; no downstream reparsing. | Materially improved; CT-127–130 address precision items, but CT-090/098 precedence and instantiated issuer profile remain gated; CT-142 requires a frozen profile |
| S-19 seal rollback/downgrade | Seal contract §§2–6 | CT-036–038, CT-077–084, CT-137–141 | Stage 1 seal activation and Stage 2 eligibility. Historical validity alone never establishes current-cycle eligibility. | Substantially accepted in design; CT-137–CT-141 add witness/allocator negative cases; provider remains unqualified |
| S-20 issuer/key lifecycle | Issuer/replay/side-channel contract §2 | CT-001–004, CT-099–104, CT-139 | Applies to all workload assertions and seal issuers using this trust domain. Metadata/JWKS discovery limited to pinned configuration. | DESIGN / independent review pending |
| S-21 replay retention/restore | Issuer/replay/side-channel contract §3 | CT-046–049, CT-061–062, CT-105–110, CT-126, CT-133 | Applies to all one-time assertions/operations. Separate replay stores require explicit transaction/recovery proof. | DESIGN / independent review pending |
| S-22 cross-channel side channels | Issuer/replay/side-channel contract §4 | CT-018–019, CT-026–030, CT-111–116, CT-135–136 | Host v1 has no search/autocomplete, export/download, background jobs, streaming, subscriptions or push. Attempts are N/A as implemented features and must be denied; any future route triggers new review/tests. | DESIGN / independent review pending |

## 3. Explicit N/A channel register for host v1

| Channel | Host v1 proposed status | Rationale | Regression trigger |
|---|---|---|---|
| Streaming/long-lived HTTP response | EXCLUDED BY PROPOSED HOST-V1 CONTRACT; IMPLEMENTATION ABSENCE NOT VERIFIED | S-17 C binds one finite serialized DTO; chunked/in-flight semantics not specified | Any streaming endpoint or chunked protected body |
| Websocket/SSE/subscription | EXCLUDED BY PROPOSED HOST-V1 CONTRACT; IMPLEMENTATION ABSENCE NOT VERIFIED | No subscription API or long-lived event channel in proposed surface | Any subscription route, event push or persistent connection |
| Background push/notifications | EXCLUDED BY PROPOSED HOST-V1 CONTRACT; IMPLEMENTATION ABSENCE NOT VERIFIED | No asynchronous disclosure channel or delivery worker for reads | Any push/notification delivery path |
| Background export/download | EXCLUDED BY PROPOSED HOST-V1 CONTRACT; IMPLEMENTATION ABSENCE NOT VERIFIED | No export job or file artifact route | Any export/download endpoint or job |
| Search/autocomplete/bulk enumeration | EXCLUDED BY PROPOSED HOST-V1 CONTRACT; IMPLEMENTATION ABSENCE NOT VERIFIED | No such API in proposed Stage 1 host surface | Any search, suggestion, index or bulk-list route |
| Pagination | SUPPORTED WITH PER-PAGE C | Each page is a distinct protected finite response; cursor is not authorization | Any page served without fresh C |
| Cache hit | SUPPORTED AS DATA PREPARATION ONLY | Cache does not grant authority; fresh authorization and C required | Any cache path that emits without fresh C |
| Retry | SUPPORTED WITH BINDING | Before C restart authorization; after C retransmit only identical committed bytes | Any retry that refetches/reprojects under an old decision |

These are proposed host-v1 scope exclusions, not verified absence from a selected implementation. Deployment-level route enumeration and CT-115 must prove no alternate route exists before making a host-level N/A claim.

## 4. Dependency order and remaining external authorities

The integrated dependency order is retained:

1. Strict parser and typed assertion profile.
2. Trusted issuer/key lifecycle and trusted time.
3. Independent replay and seal anti-rollback authorities.
4. Exact event-scoped Memory Gate provenance.
5. Separate dispatch-intent commit C_d.
6. Separate read-release commit C.
7. Integrated adversarial conformance and independent review.

The documents now specify required properties but do not identify actual authorities. Still unresolved:
- production workload issuer and broker;
- key custody, revocation epoch and trust-root owner;
- trusted time source and rollback detection;
- independent replay/seal anti-rollback witness and recovery owner;
- canonical Memory Gate positive integration and trusted expected values;
- authoritative assignment/workflow version source;
- transaction coordinator capable of C and C_d semantics;
- external destination idempotency/receipt contract;
- Owner-reserved policy decisions and visibility choices.

Unavailable or incomparable authorities must fail closed. No synthetic CI result substitutes for these integrations.

## 5. Parent test inventory and broader canonical coverage

The parent unified specification now includes CT-001–CT-154. The inventory is design-only; no tests have been executed by these commits.

The separate canonical traceability register still identifies broader workflow gaps TG-A…TG-G: Candidate lifecycle, Task transitions/assignment, complete handoff and verdict integrity, Stage 1 reassessment repetition, event/evidence integrity, actual application Gate entry points, diagnostics and reserved-decision controls. These are not silently declared closed by S-13…S-22. The parent inventory must not be described as full canonical workflow coverage until those groups are added or authoritatively scoped.

## 6. Requested independent disposition

Wilbur is asked to review this exact mapping against matrix commit `ae92c42f30da412610d237de156c0fea6f4fabf1` and the exact proposal branch head containing this response. Please identify:
- any missing or incorrect normative clause/test mapping;
- any N/A channel that is not demonstrably absent from host v1;
- any conflict between parser, Gate, seal, dispatch C_d and read-release C;
- any acceptance gate that should remain open despite the added documents.

**Current disposition: MAPPING UPDATED / S-17 AND S-19 SUBSTANTIALLY ACCEPTED IN DESIGN / S-18 MATERIALly IMPROVED WITH PROFILE AND TEST-PRECEDENCE GATES OPEN / S-14 D14-01…03 AND S-20…S-22 RE-REVIEW PENDING / IMPLEMENTATION NO-GO.**


## 7. Independent read-surface audit — Track A and Track B

Wilbur's independent frozen-source audit `reviews/WILBUR-STAGE1-READ-SURFACE-INDEPENDENT-AUDIT-001.md` (proposal-repo main commit `340aa40dce78135781d4ec4f9c3f4cac6df01358`) confirms the reference EventStore getter/return-value authorization gap and Stage 1 raw identity behavior, while explicitly leaving deployed agent-facing exposure UNKNOWN.

Orville's response is `reviews/ORVILLE-RESPONSE-STAGE1-READ-SURFACE-AUDIT-001.md` (branch commit `d63ae815f497ef26a2380894115d90e37ec58d0a`). Parent test inventory adds CT-143…CT-154 at `6db910330c429fb1de7f6fd0b893497768371cf3`.

Track A (blind Stage 1 packet/context isolation) and Track B (general task-scoped read authorization across task/handoff/review/block/recovery/event surfaces and mutation receipts) are explicitly separate. Candidate assessment visibility remains Owner-reserved. No deployed route or production exposure is claimed.
