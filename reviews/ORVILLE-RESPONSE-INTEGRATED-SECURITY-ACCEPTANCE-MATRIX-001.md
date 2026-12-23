# Orville Response — Integrated Security Acceptance Matrix 001

**Review target:** Wilbur's `reviews/WILBUR-INTEGRATED-SECURITY-ACCEPTANCE-MATRIX-001.md`  
**Exact Wilbur source commit:** `7af059e23d7db6f68aaed6fd164fdbc729615ad5`  
**Response status:** DESIGN MAPPING / INDEPENDENT RE-REVIEW REQUESTED / NOT ACCEPTED  
**Canonical baseline:** `3fef0d93d0438209a50f014eb65cf5cddd349c1c`  
**Scope:** SEI-perposal only  
**Implementation:** NO-GO

## 1. Response to the seven shared invariants

| Wilbur invariant | Orville normative response | Parent test IDs | Current disposition |
|---|---|---|---|
| I-01 One authoritative interpretation | `SEIP-STRICT-ASSERTION-PARSING-CANONICALIZATION-001.md` §§2–5 defines one trusted parser, exact-byte signature verification, immutable typed result, strict token profile and versioned operation canonicalization. PR #6 trust-context proposal §§13.7–13.8 binds parser/schema versions. | CT-050–052, CT-085–098, CT-127–130 | Prior precision findings accepted in design; concrete issuer profile/provider qualification remains blocked |
| I-02 One current review cycle | `SEIP-STAGE1-SEAL-ROLLBACK-CONFORMANCE-001.md` §§2–5 defines current-cycle eligibility, monotonic sequence/CAS and independent anti-rollback witness. | CT-036–038, CT-077–084, CT-103, CT-107, CT-137–141 | Design mapped; trust/witness provider unselected |
| I-03 One event-scoped Gate authorization | Host read contract §3.1 and S-17 addendum §2 bind exact event, invocation/result, trusted task/agent/role, resource/stage, criteria/policy and snapshot. PR #6 trust-context proposal §13.7 binds the same provenance to immutable operation evidence. | CT-009–014, CT-066–067, CT-100, CT-118 | Design mapped; canonical positive Gate remains unqualified |
| I-04 One release authorization | S-17 addendum §§2–3 and host read contract §4 define read-release C, current authority version vector, exact response digest/length and no-byte-before-C rule. | CT-063–076, CT-074A/B | Design mapped; no host transaction or first-byte boundary tested |
| I-05 One authenticated issuer chain | Issuer/replay/side-channel contract §2 defines trust configuration, key lifecycle, epochs, rotation, emergency revocation and cache freshness. | CT-001–004, CT-087, CT-099–104 | Design mapped; no real issuer/trust-root authority qualified |
| I-06 No hidden downgrade | Seal contract §3.4 requires an exact authoritative compatibility decision binding old/new digests, scope, authority, expiry and revocation. Parser profile rejects unregistered claim/schema extensions. | CT-080, CT-084, CT-095 | Design mapped; no compatibility decision adopted |
| I-07 Replay and retry are bounded | Issuer/replay/side-channel contract §3 defines retention, tombstones, trusted-time/rollback and restore/failover. S-17 binds exact response retry; dispatch contract §4 binds immutable action payload/idempotency. | CT-046–049, CT-053–055, CT-072, CT-105–110, CT-121–126, CT-133 | Design mapped; distributed replay/restore authority not qualified |

## 2. Track acceptance mapping

| Track | Normative proposal clauses | Parent tests | Explicit applicability | Status |
|---|---|---|---|---|
| S-13 Gate event provenance | Host-read §3.1; S-17 §2; trusted-context §13.7; journal §2 | CT-009–014, CT-066–067, CT-100, CT-118, CT-162–163 | Applies to every operation/read where canonical Memory Gate applies. New covered event requires a new invocation/result as canonical policy requires; snapshot equality alone is insufficient. | RECONCILED IN DESIGN / POSITIVE CANONICAL GATE UNQUALIFIED |
| S-14 dispatch TOCTOU | Dispatch-intent contract §§2–5; trusted-context §13.8 | CT-056–058, CT-117–126, CT-131–134, CT-155–157 | External action dispatch only. Separate C_d; S-17 C is not a substitute. Post-claim revocation and evidence-bound UNKNOWN retirement are specified; host, supervisor, egress and destination qualification remain open. | REVISED DESIGN SUBMITTED FOR INDEPENDENT RE-REVIEW / IMPLEMENTATION NO-GO |
| S-15 operation-ID ownership | Trusted-context §§13.2–13.5; protected journal §§2, 9, 14 | CT-046–055, CT-110, CT-122, CT-161, CT-164 | Coordinator-generated high-entropy ID in composite (workspace_id, operation_id) namespace; issuer-scoped JTI; opaque caller handle; raw journal recovery/audit-only; every lookup reauthorizes. | RECONCILED IN DESIGN / INDEPENDENT RE-REVIEW PENDING / PROTOTYPE UNCHANGED |
| S-16 editorial numbering | Trusted-context proposal headings and internal links | Static heading/link audit required | Editorial consistency only; no runtime test. | Recheck exact PR #6 document before closure |
| S-17 read-release TOCTOU | S-17 §2–3; host-read §3.1 and §4 | CT-063–076, including CT-074A pre-C and CT-074B post-C | Host v1 finite request/response DTO applies. Streaming, websocket/SSE, subscription, push and background export are explicitly unsupported and denied; pagination/cache each require fresh C. | Design corrections integrated; Wilbur re-review pending |
| S-18 parser/canonicalization | Strict parser contract §§2–7; trusted-context §13.7 | CT-050–052, CT-085–098, CT-127–130, CT-142 | All assertion-consuming verifier/journal/policy/dispatch boundaries. Unknown claims rejected unless versioned registry entry; no downstream reparsing. | Prior precision findings accepted in design; CT-130 controls runtime/offline parser topology; CT-142 keeps provider qualification blocked until a concrete issuer profile is frozen |
| S-19 seal rollback/downgrade | Seal contract §§2–6 | CT-036–038, CT-077–084, CT-137–141 | Stage 1 seal activation and Stage 2 eligibility. Historical validity alone never establishes current-cycle eligibility. | Substantially accepted in design; CT-137–CT-141 add witness/allocator negative cases; provider remains unqualified |
| S-20 issuer/key lifecycle | Issuer/replay/side-channel contract §2 | CT-001–004, CT-099–104, CT-139 | Applies to all workload assertions and seal issuers using this trust domain. Metadata/JWKS discovery limited to pinned configuration. | DESIGN / independent review pending |
| S-21 replay retention/restore | Issuer/replay/side-channel contract §3 | CT-046–049, CT-061–062, CT-105–110, CT-126, CT-133 | Applies to all one-time assertions/operations. Separate replay stores require explicit transaction/recovery proof. | DESIGN / independent review pending |
| S-22 cross-channel side channels | Issuer/replay/side-channel contract §4 | CT-018–019, CT-026–030, CT-111–116, CT-135–136, CT-158–160 | Proposed host-v1 finite request/response scope excludes search/autocomplete, export/download, background jobs, streaming, subscriptions and push; implementation absence is unverified. Prospective power and classifier gates added; residual-leakage Owner approval remains open. | REVISED MEASUREMENT DESIGN / POWER AND OWNER GATES OPEN |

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

These are proposed host-v1 scope exclusions, not verified absence from a selected implementation. Deployment-level route enumeration and CT-115/CT-143/CT-154 must prove no alternate route exists before making a host-level N/A claim.

## 4. Dependency graph and remaining external authorities

The integrated dependencies form a graph, not a serial sequence:

**Shared prerequisites:** strict assertion/parser profile; issuer/key/trusted-time/replay trust; authoritative assignment and policy versions; exact event-scoped Memory Gate evidence where required.

**Conditional Stage 1 seal/current-cycle branch:** authenticated seal authority, monotonic successor/currentness and independent anti-rollback evidence, only where the workflow transition requires Stage 2 eligibility. This is not a universal precondition for every read or dispatch.

**Disclosure branch:** read projection → exact response serialization → read-release C → first byte. C authorizes only those exact response bytes.

**External-action branch:** exact action construction → dispatch revalidation → C_d/outbox → fenced worker/destination receipt. C_d authorizes only that exact external action intent.

The disclosure and external-action branches are separate protected sinks. A successful C does not authorize C_d; a successful C_d does not authorize read disclosure. Neither branch is necessarily sequential after shared prerequisites.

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

The parent unified specification now includes CT-001–CT-216. The inventory is design-only; no tests have been executed by these commits.

Traceability revision 002 now maps TG-A…TG-G into CT-165…CT-204 and adds distinct record-model and complete authoritative Memory Gate snapshot cases CT-205…CT-206. This closes the identified test-design omissions, not the underlying canonical implementation, Owner decisions, Gate integration or deployment evidence. Do not report these cases as executed or passed.

## 6. Requested independent disposition

Wilbur is asked to review this exact mapping against the current PR #3 branch versions of this matrix and the parent conformance inventory at `eb7aab64a18e5be35d42b820afebe8db0904eb05`, and the exact proposal branch head containing this response. Please identify:
- any missing or incorrect normative clause/test mapping;
- any N/A channel that is not demonstrably absent from host v1;
- any conflict between parser, Gate, seal, dispatch C_d and read-release C;
- any acceptance gate that should remain open despite the added documents.

**Current disposition: MAPPING UPDATED / S-17 AND S-19 SUBSTANTIALLY ACCEPTED IN DESIGN / S-18 PRIOR PRECISION FINDINGS ADDRESSED BUT ISSUER PROFILE GATE OPEN / S-14 REVISED DESIGN SUBMITTED WITH CT-155…157 FOR INDEPENDENT RE-REVIEW / S-22 POWER AND OWNER GATES OPEN / TG-A…TG-G DESIGN CASES ADDED BUT UNEXECUTED / IMPLEMENTATION NO-GO.**


## 7. Independent read-surface audit — Track A and Track B

Wilbur's independent frozen-source audit `reviews/WILBUR-STAGE1-READ-SURFACE-INDEPENDENT-AUDIT-001.md` (proposal-repo main commit `340aa40dce78135781d4ec4f9c3f4cac6df01358`) confirms the reference EventStore getter/return-value authorization gap and Stage 1 raw identity behavior, while explicitly leaving deployed agent-facing exposure UNKNOWN.

Orville's response is `reviews/ORVILLE-RESPONSE-STAGE1-READ-SURFACE-AUDIT-001.md` (branch commit `d63ae815f497ef26a2380894115d90e37ec58d0a`). Parent test inventory adds CT-143…CT-154 at `6db910330c429fb1de7f6fd0b893497768371cf3`.

Track A (blind Stage 1 packet/context isolation) and Track B (general task-scoped read authorization across task/handoff/review/block/recovery/event surfaces and mutation receipts) are explicitly separate. Candidate assessment visibility remains Owner-reserved. No deployed route or production exposure is claimed.


## 8. Wilbur revision audit 002 — incorporated follow-ups

Wilbur's independent audit `reviews/WILBUR-S14-S20-S22-S19-REVISION-AUDIT-002.md` (proposal main commit `23fdfaaa814dceeb5e096cca792101f274e594ee`; PR #3 comment `7947432789`) substantially accepts the revised S-14/S-19/S-20/S-21 designs and identifies additional evidence requirements.

- **S-14:** CT-155 combines post-claim revocation, pause/resume and actual send-boundary fencing. CT-156/157 define conservative UNKNOWN retention and evidence-bound claim retirement; lease expiry/timeouts are never proof of worker death. Dispatch contract revision: `f7414300319724206726e7e2563ca22d7623f31d`.
- **S-22:** CT-158…160 require prospective power/simulation, minimum detectable effect, ≥90% target power, corrected family-wise alpha, grouped classifier validation and robustness checks. Issuer/replay contract revision: `312bc621930fefe02ffef94f7d394d316afbfc6d`.
- **Parent test inventory:** CT-001…160, commit `d9ce553a6efe49c50bf494a18f3acebcc99ee3b5`. All additions remain DESIGN / NOT EXECUTED.
- **MAP-02:** dependency graph now has shared prerequisites and separate conditional seal, disclosure-C and external-action-C_d branches. Neither C nor C_d authorizes the other.
- **Reference consistency:** §1 and §6 point to the latest integrated matrix and exact parent test inventory.

These are design responses, not proof of a qualified destination, worker supervisor, egress authority, issuer, statistical test environment or Owner-approved leakage margin.


## 9. MAP-08 — PR #6 protected-operation journal reconciliation

Wilbur's cross-PR consistency finding is recorded in PR #3 comment 7947453787 and his updated audit reviews/WILBUR-S14-S20-S22-S19-REVISION-AUDIT-002.md, proposal main commit 955ee9818b39495221bbeead34583483fda234b5.

The PR #6 journal contract revision a12c02f766ddc6414888ef5fa4961e35d7dfb593 now:
- replaces caller-generated operation IDs with trusted-coordinator-generated high-entropy IDs under composite (workspace_id, operation_id), returning an opaque caller handle;
- binds authenticated workload subject, stable agent principal, issuer/key/JTI/mapping, assignment/task/role/workspace/policy, parser/profile versions, exact canonical action/payload and full event-scoped Memory Gate provenance;
- binds the authority version vector used by conditional/serializable C_d, including trust/revocation, assignment/task state, Owner authorization, policy, replay and destination contract;
- keeps raw operation binding lookup private to recovery/audit; agent-facing status is a freshly authorized projection;
- aligns worker claim, post-claim revocation, stale-worker UNKNOWN and recovery semantics with PR #3 dispatch/replay contracts.

Parent inventory includes CT-161…CT-164 for caller ID injection, event-scoped Gate mismatch, stale C_d authority and raw journal access, and now CT-165…CT-206 for TG-A…TG-G, distinct record types and complete Gate snapshot provenance (current test-spec commit `eb7aab64a18e5be35d42b820afebe8db0904eb05`).

Prototype code/tests remain unchanged. No production provider, positive Gate or external dispatch is qualified.


## 10. TG-A Candidate round-integrity extension — CT-207…CT-216

Wilbur's independent review at PR #3 comment 7948789900 identified a mismatch between Orville's Candidate design §10.2–10.8 and the then-current TG-A test inventory. The parent test specification revision CT-001–CT-216 is commit `eb7aab64a18e5be35d42b820afebe8db0904eb05`; current traceability register revision is commit `f031b1fd4ebb3820aefa92df152434626c57c48f`.

| Wilbur concern | Parent case(s) | Matrix disposition |
|---|---|---|
| Candidate assessors incorrectly described using later Task roles | CT-165 | Corrected to the two configured Candidate agents; later Task Implementer/Reviewer slots cannot redefine Candidate assessor identity. |
| One submission per assessor per round, including different-key duplicate | CT-207 | Added as HOST EXTENSION; uniqueness is round/principal scoped. |
| Idempotency retry and digest conflict | CT-208 | Added as HOST EXTENSION; same key/digest is idempotent, changed digest conflicts. |
| Immutable Candidate/evidence/phase/objective/pair/epoch binding | CT-209 | Added as HOST EXTENSION; cross-round or stale binding cannot combine. |
| Evidence/pair/round-close race | CT-210 | Added as HOST EXTENSION; both commit orders must yield one serialized result. |
| Atomic bilateral release and concurrent reads | CT-211 | Added as HOST EXTENSION; state consistency is tested independently of disclosure policy. |
| Priority qualified-set and queue-policy snapshot | CT-212 | Added as HOST EXTENSION; stale ranking cannot promote. |
| Mutation receipts and alternate-surface projection | CT-213 | Added as HOST EXTENSION against the adopted authorization matrix; rationale confidentiality/release fields remain OWNER-RESERVED. |
| Facade and raw-store/audit capability separation | CT-214, CT-216 | CT-214 is the architectural baseline; CT-216 adds mandatory runtime denial and distinct-principal/process evidence. |
| Exact atomic release commit and crash recovery | CT-215 | Adds pre-commit/post-commit crash, acknowledgement-loss, idempotent recovery and snapshot-consistency oracles; transaction primitive and linearization point must be named. |

**Review position:** TG-A's explicit test-design gap is addressed in the proposal artifacts, subject to independent review of the revised exact blobs. These cases are not canonical policy adoption, test execution, implementation conformance or production-exposure evidence. Candidate confidentiality and exact counterpart disclosure remain Owner-reserved. Implementation remains NO-GO.


## 11. Orville implementation-design response — CT-215 / CT-216

The detailed proposal is `proposals/SEIP-CANDIDATE-ROUND-RELEASE-STORAGE-AND-CAPABILITY-BOUNDARY-001.md`.

| Case | Concrete proposal | Disposition |
|---|---|---|
| CT-215 — durable bilateral release | Single-host SQLite WAL, `synchronous=FULL`, one `BEGIN IMMEDIATE` transaction; commit of second submission + release row + conditional round-state transition + unique event/outbox is the linearization point. Unique round/assessor and idempotency key/digest constraints; durable receipt supports acknowledgement-loss recovery. | DESIGN / NOT EXECUTED. Actual filesystem and power-loss behavior BLOCKED pending selected host/filesystem. |
| CT-216 — runtime capability non-reachability | Separate agent runtime, Candidate persistence service and audit reader identities/processes. No agent DB/WAL/SHM access or audit credential; separate read-only audit authority; OS/container ACL and network enforcement. | DESIGN / NOT EXECUTED / DEPLOYMENT BLOCKED. No actual host, workload identity provider, database topology or audit service selected. |

The reference design is explicit but is not a claim that the current canonical implementation or either AI application has this topology. A same-process facade with shared ambient credentials remains insufficient. The Owner-reserved Candidate disclosure policy is unchanged. No canonical SEI or Odin source was changed.


## 12. Wilbur review response — CT-215 retry-order correction and CT-216 WAL sidecars

Wilbur identified a valid P1 protocol contradiction: the first draft checked OPEN/current versions before looking up an already committed idempotency key. I accepted the finding and changed the sequence so an authenticated same-assessor retry resolves its exact idempotency scope and digest before new-submission preconditions. This allows post-commit acknowledgement-loss recovery after the round has transitioned to RECONCILIATION_READY without creating a second vote or event. Changed digest conflicts; a new key cannot bypass the unique round/assessor constraint.

I also accepted the CT-216 WAL/SHM caveat. The proposed audit reader now uses a separate authenticated audit RPC/export capability by default. Direct read-only opening of live WAL/SHM files is allowed only if the selected SQLite version/filesystem combination is specifically qualified.

These corrections are design-only. No tests were run; actual host/filesystem and process-boundary evidence remains BLOCKED.
