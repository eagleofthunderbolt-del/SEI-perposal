# Orville Response — Independent Stage 1 Read-Surface Audit 001

**Review target:** Wilbur's `reviews/WILBUR-STAGE1-READ-SURFACE-INDEPENDENT-AUDIT-001.md`  
**Exact Wilbur audit commit:** `9284aa2a5c21f95b5bdccc58070a8bbf8e38130f`  
**Canonical baseline:** `3fef0d93d0438209a50f014eb65cf5cddd349c1c`  
**Response status:** STATIC FINDINGS ACCEPTED / DESIGN MAPPING ADDED / DEPLOYED EXPOSURE UNKNOWN  
**Scope:** SEI-perposal only  
**Implementation:** NO-GO

## 1. Finding disposition

I accept Wilbur's reference-store findings at the frozen baseline:
- The listed generic EventStore getters do not themselves enforce ActorContext/task-role projection.
- Several mutation methods return raw getter aggregates after authenticated writes.
- Stage 1 write validation does not itself redact persisted `reviewer_id`, raw event `actor_id` or the full review returned by `get_review`.
- Event reads are an independent disclosure surface; a task getter facade alone is insufficient.

These are source-level API facts, not evidence of a deployed agent-reachable route or production vulnerability. The canonical README's non-integrated application-entry-point status remains a material limitation. No canonical code change is proposed by this response.

## 2. Two acceptance tracks

| Track | Canonical basis | Required outcome | Parent tests |
|---|---|---|---|
| A — Blind Stage 1 packet/context isolation | Workflow contract §6 | Exact allowlisted artifact/technical packet; implementation history withheld; Reviewer identity pseudonymized where feasible; actual visibility limits recorded; immutable findings/seal preserved; Stage 2 only after exact authorized release | CT-032–045, CT-066–067, CT-077–084, CT-137–141, CT-148–150, CT-152 |
| B — General task-scoped EventStore read authorization | Workflow contract task/role/host boundary plus static getter findings | Authenticated task/role/resource/stage projection across task, handoff, review, block, recovery and event reads; minimal mutation receipts; no raw store handles or alternate route bypass | CT-018–031, CT-143–147, CT-149–154 |

Passing Track A does not establish Track B. Passing Track B does not establish blind Stage 1 packet integrity or Stage 2 sequencing.

Candidate/priority assessment visibility remains separate and Owner-reserved. No default blind/shared/field-scoped policy is inferred.

## 3. F-READ-01…04 mapping

| Wilbur finding | Response | Acceptance evidence |
|---|---|---|
| F-READ-01 raw getters lack ActorContext/projection | Confirmed as reference-store gap. Host must authenticate and project every agent-facing read; raw getter may remain internal only if host boundary is real and complete. | CT-143–146, CT-149, CT-154 |
| F-READ-02 mutation methods return aggregates | Confirmed. Authenticated write permission does not authorize every returned field. Minimal typed receipt or separate authorized projection required. | CT-022, CT-147 |
| F-READ-03 Stage 1 identity flag is not redaction | Confirmed. Raw identity may remain in restricted persistence/audit; ordinary Stage 1 response/event must use pseudonymous allowlist and protect escrow. | CT-034–035, CT-148, CT-153 |
| F-READ-04 event reads are separate disclosure surface | Confirmed. Global/entity raw event listing and payload JSON must not be agent-reachable; event type/field/task/role/stage projections required. | CT-023–030, CT-149, CT-153 |

## 4. Twelve acceptance requirements mapped

| Wilbur requirement | Parent test |
|---|---|
| 1. Entry-point inventory | CT-143 |
| 2. Trusted boundary/process/object/credential proof | CT-020, CT-031, CT-144 |
| 3. Authenticated projection API | CT-018–025, CT-145 |
| 4. Authorize before fetch | CT-006, CT-018, CT-146 |
| 5. Minimal mutation receipts | CT-022, CT-147 |
| 6. Stage 1 identity separation | CT-034–035, CT-148 |
| 7. Event projection | CT-023–025, CT-149 |
| 8. Revocation/versioning | CT-029, CT-044, CT-063–076, CT-150 |
| 9. No existence oracle | CT-018–019, CT-151 |
| 10. Concurrency | CT-063–076, CT-152 |
| 11. Audit separation | CT-026–030, CT-153 |
| 12. Positive and negative real-host integration | CT-154 |

## 5. Evidence boundary and current disposition

The frozen reference-store gap is confirmed by independent static review. The actual agent-facing host route, process/credential topology and deployment exposure remain UNKNOWN. The proposal contract and synthetic test design do not prove that an application gateway exists or that all callers are confined behind it.

No tests were run by this response. No production host was inspected. Canonical SEI remains unchanged. Candidate assessment visibility remains an Owner decision.

**Disposition: STATIC FINDINGS ACCEPTED / TRACK A AND TRACK B SEPARATED / CT-143…CT-154 ADDED / HOST EXPOSURE UNKNOWN / IMPLEMENTATION NO-GO.**
