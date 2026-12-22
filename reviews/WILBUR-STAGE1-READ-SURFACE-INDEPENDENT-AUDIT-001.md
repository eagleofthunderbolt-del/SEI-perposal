# Wilbur Independent Audit — Stage 1 Read Surface 001

**Date:** 2026-12-22  
**Canonical source baseline:** 3fef0d93d0438209a50f014eb65cf5cddd349c1c  
**Evidence level:** STATIC SOURCE REVIEW  
**Disposition:** Reference-store read-authorization gap CONFIRMED; deployed exposure UNKNOWN; no canonical source change or implementation approval

## 1. Scope and source basis

I independently inspected the frozen canonical SEI source at 3fef0d93d0438209a50f014eb65cf5cddd349c1c:

| File | Blob |
|---|---|
| hei_core/event_store.py | 1852868f123344449c6d95c0e8646181f022d183 |
| docs/WORKFLOW-IMPLEMENTATION-CONTRACT.md | 6f95d056ce3a9d578389015b40a1c38c803d858a |
| tests/test_event_store.py | 7d88a38ae1ce88005d4203d73a0ed1b23437d82f |
| README.md | e692add43ebf6e8e1f4257e6f437303644fb7fd5 |

This was read-only static review. I did not run pytest, CI, a server, or an agent application. The README explicitly states that actual AI application entry points are not integrated and that the EventStore is a single-host reference component. I therefore do not claim a deployed caller path or production exposure.

## 2. Findings

### F-READ-01 — generic read APIs have no ActorContext or role authorization (P1 reference-store gap)

The following public methods accept only an object ID (or optional entity ID) and perform no call to _principal(), assignment resolution, role check, capability check or projection policy:

| Method | Source line | Returned content |
|---|---:|---|
| get_task_block(block_id) | 1083 | Raw block record and evidence references |
| get_task_recovery(recovery_id) | 1093 | Raw recovery record, actor and authorization ID |
| get_handoff(handoff_id) | 1103 | Raw handoff, submitter identity, artifact reference/digest and evidence |
| get_review(review_id) | 1113 | Raw review, reviewer identity, verdict, full report and evidence |
| get_candidate(candidate_id) | 1124 | Candidate, configured pair, all assessments and all priority assessments |
| get_task(task_id) | 1142 | Task, assignment identities, all handoffs, blocks, recoveries and reviews |
| list_events(entity_id=None) | 1174 | All event rows when no entity ID is supplied; raw actor IDs and payload JSON |

These are confirmed API-boundary facts at the frozen reference-store baseline. The methods may be intended for trusted host/internal use, but no access-control enforcement is present inside these methods themselves.

### F-READ-02 — mutation return values bypass any later projection unless caller wraps them (P1)

Several authenticated writes commit, then return a raw getter result:
- create_candidate() returns get_candidate(candidate_id);
- assess_candidate() returns get_candidate(candidate_id);
- add_candidate_evidence() returns get_candidate(candidate_id);
- record_priority_assessment() returns get_candidate(candidate_id);
- submit_handoff() returns get_handoff(handoff_id);
- record_stage1_review() returns get_review(review_id);
- record_stage2_review() returns get_review(review_id);
- block_task()/recover_task() return their raw block/recovery getters.

The authenticated write precondition does not automatically authorize every field in the aggregate returned to the caller. Any supported agent-facing caller must wrap these return values in an authorized, role/stage-specific projection before returning them. A mutation receipt should be minimal and should not implicitly return the full aggregate.

### F-READ-03 — Stage 1 identity masking flag does not redact persisted or returned identity (P1)

At event_store.py:848 onward, record_stage1_review() does correctly:
- authenticate ActorContext;
- require AGENT and formal ACCEPT/REJECT;
- load task, assignment and exact handoff;
- require the assigned Reviewer;
- require task status HANDED_OFF;
- fail closed when the host Stage 1 verifier is absent or rejects;
- pass packet/artifact/isolation evidence to the host verifier.

However, after that callback returns true, the method:
- stores principal.subject directly in reviews.reviewer_id;
- calls _event() with the same Principal, which stores actor_id and actor_kind in the raw event row;
- returns self.get_review(review_id), which returns reviewer_id and the full report/evidence.

This is not necessarily wrong for a trusted internal persistence layer. It does mean identity masking is not performed by this EventStore method. The host must retain raw review/event objects inside its trusted boundary and construct a separately authorized pseudonymous Stage 1 DTO. The boolean callback is an attestation input; it does not itself redact data.

### F-READ-04 — event reads are a separate disclosure surface (P1)

list_events(None) returns the entire raw event table. list_events(entity_id) still returns raw payloads for that entity. For Stage 1, _event() records actor identity and event payload fields. For Candidate workflows, event payloads include assessment recommendations/rationales or priority data in the event types created by the write methods.

Therefore, adding a filtered get_task() facade alone is insufficient. Event reads, event subscriptions, mutation receipts, error paths, logs, traces, caches and diagnostics need their own projection/authorization review. This finding is about raw EventStore output; external route exposure is unknown.

## 3. Canonical policy linkage and scope distinction

Workflow implementation contract §6 requires the Stage 1 Reviewer to receive only permitted artifact/technical context, with implementation reasoning/history withheld; identity masked where feasible; and actual visibility limits recorded. It also requires Stage 1 evidence preservation before Stage 2 context release.

This creates a direct Stage 1 confidentiality requirement. It does not mean every raw persistence getter must itself be an agent-facing API; the trusted-host boundary may enforce projection. The unresolved engineering question is whether every actual caller path is confined behind that host boundary.

Candidate/priority assessment visibility is a separate Owner-reserved policy question. The Owner must decide whether assessments remain hidden until a defined bilateral release point. Do not classify Candidate aggregate visibility as a canonical policy violation before that decision. The Stage 1 role/stage restriction, by contrast, is already stated in §6.

Two linked but distinct acceptance layers must therefore be tracked:

1. **Blind Stage 1 packet/context isolation:** exact allowlisted packet, hidden implementation history, pseudonymous Reviewer identity, preserved original findings/seal, and no Stage 2 context before the authorized release.
2. **General task-scoped read authorization:** actor/task/role-scoped reads across task, handoff, review, block/recovery and event surfaces, including mutation receipts and alternate endpoints.

Passing one layer does not prove the other.

## 4. Existing test coverage and gap

The frozen tests include:
- test_events_are_append_only_and_auditable() at tests/test_event_store.py:373;
- test_artifact_handoff_and_two_stage_review_complete_cycle() at line 523;
- test_reviewer_cannot_submit_artifact_and_implementer_cannot_review() at line 559;
- test_stage1_fails_closed_without_trusted_platform_isolation_verifier() at line 578.

These test event append-only behavior, happy-path workflow state, write-role restrictions and fail-closed behavior when the Stage 1 verifier is absent. They do not test unauthorized aggregate reads through get_task/get_handoff/get_review/get_task_block/get_task_recovery/list_events, nor do they prove that a host facade is the only agent-reachable path. The test harness directly calls raw getters as a test convenience, which reinforces the need to distinguish trusted test/internal access from an external agent API.

## 5. Required acceptance design

Before claiming Stage 1 or general read isolation is implemented, the selected host must provide and test all of the following:

1. **Entry-point inventory:** enumerate every actual agent-facing read/write endpoint, tool, RPC, callback, event subscription, retry and error path. Identify which process can import EventStore and which holds database credentials.
2. **Trusted boundary proof:** raw EventStore references, database connections and credentials are not available to untrusted agent/runtime code. A facade class alone is insufficient if callers share process authority or can obtain raw references.
3. **Authenticated projection API:** every read takes trusted ActorContext or a verifier-issued opaque capability, resolves current task assignment/role/state, and applies a versioned allowlist for resource, stage and field.
4. **Authorize-before-fetch:** deny before fetching protected aggregates where possible; never fetch broad aggregates and rely on a late response filter as the only control.
5. **Minimal mutation receipts:** write methods return a narrow typed receipt or the facade projects their results before they cross the trust boundary.
6. **Stage 1 identity separation:** store raw identity in restricted audit evidence; issue a pseudonymous Reviewer identity in Stage 1 projections; protect the identity escrow mapping and test every response/event/error path.
7. **Event projection:** authorize and project each event by task, role, stage, type and field. No raw list_events(None) or entity-wide raw event stream is agent-reachable.
8. **Consistent revocation/versioning:** assignment, workflow state, review cycle, artifact, seal, policy and projection versions are checked at the release boundary. Stale caches and retries cannot bypass current authorization.
9. **No existence oracle:** guessed, unauthorized and nonexistent IDs have policy-consistent responses, including timing/status/body shape where applicable.
10. **Concurrency:** revoke/change assignment or Stage 1 state between authorization and read release; the read must serialize or fail closed.
11. **Audit separation:** retain sufficient raw evidence for authorized audit without returning it to ordinary agents; logs/traces/metrics must not reintroduce withheld fields.
12. **Positive and negative tests:** use a real selected host and independently authenticated principals. Synthetic EventStore tests alone do not prove application integration.

### Minimum negative test groups

- Unauthenticated, expired, revoked, unassigned and wrong-task read.
- Correct agent but wrong task role.
- Stage 1 Reviewer requesting implementation history, submitter identity, raw Reviewer identity mapping, Stage 2 bundle or raw review report.
- Stage 2 Reviewer before authorized Stage 2 release.
- Raw review/handoff/task/block/recovery/event getters called from an agent-reachable path.
- list_events(None), cross-task event IDs, event payload canaries and mutation-return canaries.
- Alternate API, retry, cache, exception, logging, trace and telemetry paths.
- Assignment/revocation/state/policy change racing a read.
- Confirm authorized internal host/audit paths still work without exposing bypass credentials to agents.

## 6. Recommended disposition

| Question | Disposition |
|---|---|
| Are raw EventStore getters actor/role scoped? | REJECT — source confirms no ActorContext or projection checks in the listed methods |
| Does Stage 1 callback prove persisted identity is masked? | REJECT — raw reviewer_id/actor_id are stored and get_review returns reviewer_id |
| Is an agent-facing raw-store caller path demonstrated? | UNRESOLVED — README says application entry points are not integrated; no deployed host inspected |
| Is a reference-store/API read-isolation gap present? | ACCEPT — confirmed at exact frozen commit |
| Is this a demonstrated production exploit? | NO — no production route/exposure evidence |
| Is Stage 1 confidentiality a canonical requirement? | YES — workflow contract §6 |
| Is Candidate assessment release policy settled? | NO — Owner-reserved decision remains open |

**Final disposition:** Stage 1 and general task-scoped read authorization are valid, related engineering objectives. The raw EventStore gap is confirmed; actual host exposure is unknown. Keep the two acceptance layers separate. This is a review/proposal artifact only. No canonical source, tests, PR or deployment were modified.
