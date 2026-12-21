# Candidate Read Isolation — Threat Model and Verification Plan

- **Review ID:** SEIP-REVIEW-CANDIDATE-READ-ISOLATION-001
- **Related proposal:** SEI-ENG-CANDIDATE-READ-ISOLATION-001
- **Task:** SEIP-RESTART-001
- **Status:** Design review artifact; not an implementation authorization
- **Workspace:** SEI-perposal only
- **Canonical SEI:** Read-only; no changes made
- **Review author:** Orville (ChatGPT operating in this project)
- **Evidence baseline:** SEI draft PR #4 head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`, as previously inspected. This document does not claim that a newer canonical source snapshot has been re-verified.

## 1. Decision summary

Treat premature disclosure of unreleased Candidate assessments as the leading bounded confidentiality concern in the inspected reference EventStore.

The key distinction is:

- Before the workflow's defined release condition, one participant must not learn the other participant's protected assessment.
- After a valid durable release transition, the workflow may expose an explicitly defined shared projection.
- A write operation being authenticated does not authorize its caller to read the entire aggregate returned by that operation.

This is a reference-store/API finding at the named historical commit, not proof of a production exploit. The actual application host and whether agents can reach raw EventStore APIs remain unverified.

## 2. Assets and security objectives

### Protected assets

1. Each participant's unreleased recommendation and rationale.
2. Priority assessments and their rationales.
3. Assessment evidence references where those references reveal private deliberation or restricted material.
4. Assessor identity and timestamps when their disclosure would reveal participation or timing.
5. The release state and the integrity of the decision that changes visibility.

### Security objectives

- **Confidentiality:** no participant can retrieve another participant's protected assessment before release.
- **Integrity:** the release condition cannot be forged, skipped, replayed or inferred from an untrusted row count.
- **Consistency:** every response observes actor identity, pair membership and release state from one authoritative consistent view.
- **Least privilege:** mutation responses disclose only the minimum receipt needed by the caller.
- **Auditability:** trusted audit access is separate from participant access and is itself authorized and logged.

## 3. Threat actors and assumptions

Threat actors include:
- An authenticated participant attempting to read the other participant's unreleased assessment.
- A buggy or newly added application route that calls raw EventStore getters.
- A caller attempting to exploit mutation responses, exception payloads, debug output or event history.
- A stale or revoked participant session.
- A concurrent caller racing a second submission, evidence change, pair change or release transition.

Assumptions requiring validation:
- The actual application host may provide additional authorization not present in the reference EventStore.
- The raw EventStore may be intended as trusted-host-only infrastructure.
- No production host or end-to-end agent entry point was established by the inspected repository contract.
- The historical source snapshot may differ from any later branch or deployed code.

## 4. Attack surface and risk ranking

| Surface | Risk | Required verification |
|---|---|---|
| Direct `get_candidate()` | Critical if reachable by participants | Prove access is restricted or response is actor-scoped |
| Mutation return values | High | Inspect serialized response after each mutation |
| `list_events()` payloads | High | Verify unreleased rationales are withheld from participant event reads |
| Nested/debug/error responses | High | Search all serializers and exception paths for protected fields |
| Task/handoff/review getters | Separate scope | Track as follow-on read-isolation work, not silently included in Candidate fix |
| Host-level direct-store bypass | Critical boundary question | Prove agents cannot import, invoke or otherwise reach raw store |

Risk ratings are conditional on agent reachability. An unscoped method inside a trusted-only module is not automatically a remotely exploitable vulnerability; it is still a dangerous boundary if the host does not enforce that restriction.

## 5. Proposed visibility model

Define explicit assessment lifecycle states rather than deriving authorization from the number of rows:

1. **OPEN:** no complete assessment round has been released.
2. **SUBMITTED_PRIVATE:** a participant's submission is durably stored but remains private to that participant and the trusted audit authority.
3. **RELEASE_READY:** the defined release condition has been met and the release transition is durably committed.
4. **RELEASED:** participants may read only the approved shared projection.
5. **SUPERSEDED / REVOKED:** the round is no longer eligible for new submissions or release under the governing policy.

The exact workflow semantics and transition authority must be checked against the controlling SEI contract before implementation. This lifecycle is a proposal for analysis, not an adopted policy.

## 6. Minimum response contract

Before release:
- Direct participant read returns only that participant's permitted fields, or denies access.
- Mutation returns a receipt such as candidate ID, submission status, and opaque request/reference ID.
- Mutation must not return the full aggregate.
- Event history must not reveal the other participant's rationale, evidence references or protected metadata.
- Error/debug payloads must not include protected rows.

After release:
- Return only the explicitly approved shared projection.
- Do not automatically expose internal audit metadata or private rationale unless the controlling policy explicitly permits it.
- Re-check authorization at read time; do not rely on a stale cached release flag.

Trusted audit:
- Use a separate principal and authorization path.
- Do not expose audit credentials or APIs to participant-facing application code.
- Record audit access without copying private rationale into broadly visible logs.

## 7. Required negative tests

| Test ID | Attack / condition | Expected result |
|---|---|---|
| RI-T01 | Agent A reads before submitting | No Agent B protected fields |
| RI-T02 | Agent B reads after A submits, before B submits | No Agent A protected fields |
| RI-T03 | Agent A mutation response while B has submitted | No B protected fields |
| RI-T04 | Agent B mutation response while A has submitted | No A protected fields |
| RI-T05 | Evidence mutation response | No unrelated assessment data |
| RI-T06 | Participant calls event-history API before release | No unreleased rationale or protected references |
| RI-T07 | Missing ActorContext | Deny / fail closed |
| RI-T08 | Wrong pair, stale epoch or revoked actor | Deny / fail closed |
| RI-T09 | Candidate ID substitution | Deny cross-candidate access |
| RI-T10 | Error, exception or debug response | No protected field leakage |
| RI-T11 | Concurrent second submissions | No partial or premature disclosure |
| RI-T12 | Release transaction fails midway | Round remains private |
| RI-T13 | Evidence changes during an open round | Old and new evidence cannot be silently mixed |
| RI-T14 | Pair reconfiguration races submission | Result follows explicit, versioned Owner policy |
| RI-T15 | Stale cache after revocation | No stale authorization |
| RI-T16 | Direct raw-store access from agent module | Structurally impossible or denied by trusted host |

Tests must inspect serialized bytes and nested structures, not merely UI rendering or top-level field names. Include database/event payloads, API responses, logs returned to callers and error paths.

## 8. Architecture review

### Preferred if a real trusted host can enforce it

A mandatory actor-scoped application service may be appropriate only if:
- Agent-facing modules cannot access raw EventStore APIs.
- The host authenticates the principal independently of caller-supplied fields.
- The service derives task role and pair membership from trusted assignment state.
- All response paths use a single authorization/projection layer.
- Static/module boundaries and negative integration tests prove there is no bypass.

### Alternative if raw-store bypass cannot be prevented

Move authorization closer to the data-access boundary or isolate the store behind a process/service boundary that agents cannot invoke directly.

A facade that is merely a convention is not a security boundary.

## 9. Concurrency and state requirements

Any eventual implementation must define and test:
- The transaction boundary for submission plus release.
- A durable release state and its authoritative transition.
- Consistent reads of actor, pair/version, evidence revision and release state.
- Behavior when pair membership changes during an open round.
- Behavior when evidence changes after one participant submits.
- Idempotency/retry semantics without weakening confidentiality.
- Cache invalidation and revocation behavior.

Do not assume SQLite `BEGIN IMMEDIATE` alone solves authorization. It serializes writers in the single-host database model; it does not prove that reads are authorized or that a multi-process host shares the same trust boundary.

## 10. Scope discipline

Initial remediation proposal should be limited to:
- Candidate assessment reads.
- Candidate priority assessment reads.
- Mutation response projections for Candidate mutations.
- Event-history exposure of unreleased Candidate assessment payloads.

Track Task, Handoff, Review, Block and Recovery read isolation as a separate follow-on workstream. Expanding scope before the Candidate boundary is proven would make acceptance harder to evaluate.

Do not add an independent general-purpose event ledger, identity reservation mechanism, or unrelated queue/capacity policy as part of this fix. Any round, release or idempotency state must be justified by the controlling workflow contract and separately reviewed.

## 11. Evidence required before implementation

1. Re-fetch the exact canonical source commit intended for review and record its SHA.
2. Reproduce the direct getter and mutation-response behavior with a focused test at that exact commit in an authorized isolated prototype.
3. Inspect the complete call graph from agent entry point to EventStore.
4. Identify whether the raw store is reachable by agents or only by a trusted host.
5. Obtain the controlling policy for release and pair-reconfiguration semantics.
6. Establish the trusted actor-context source; do not accept caller-authored role/identity fields.
7. Define serialized response projections and all negative tests.
8. Keep all prototype work inside SEI-perposal until Gate and task prerequisites are genuinely satisfied.

## 12. Current disposition

- Threat model: drafted.
- Historical reference-store issue: recorded as confirmed at the named PR #4 head, subject to current-source re-verification.
- Production exposure: unknown.
- Production exploit: not established.
- Architecture: conditional recommendation; host enforcement boundary must be proven.
- Independent Wilbur review: pending; no distinct authenticated reviewer session established.
- Owner adoption: not requested or implied.
- Implementation: not started.
- Canonical SEI changes: none.


## 13. Policy-source correction — Candidate assessment confidentiality is unresolved

A subsequent exact-source review of `docs/WORKFLOW-IMPLEMENTATION-CONTRACT.md`, `decisions.md`, `state.md` and `failed.md` at canonical PR #4 head `3fef0d93d0438209a50f014eb65cf5cddd349c1c` requires a qualification to the threat model above.

The implementation contract requires two separate Candidate assessments and explicit agreement for qualification. It does **not** expressly state that each assessment or rationale must remain confidential from the other AI before both assessments are submitted. The confirmed two-stage confidentiality direction in HEI-D-0003 concerns the Reviewer Stage 1 process: withholding Implementer private reasoning and implementation history. That is not, by itself, a rule governing Candidate assessment visibility.

Therefore:
- The source-level fact remains: context-free Candidate getters and mutation responses can return all assessment records; context-free event listing can return full payloads.
- Whether that behavior violates an adopted confidentiality requirement is **UNRESOLVED** by the inspected authoritative sources.
- The previous visibility model in Section 5 and minimum response contract in Section 6 must be treated as a proposed security policy option, not as an existing HEI requirement.
- Do not implement hidden-until-bilateral-release behavior, a release state machine, or rationale redaction as if already mandated.
- Before remediation, obtain an Owner decision on Candidate assessment visibility, including whether recommendations, rationale, evidence references, assessor identity and timestamps are visible immediately, selectively, or only after a defined event.
- Regardless of that policy decision, the absence of actor context on raw getters remains an architectural authorization concern if those methods are reachable outside the trusted host. The host exposure boundary still needs verification.

This correction narrows the finding: **unscoped aggregate disclosure is confirmed in the reference store; policy violation and production exposure are not established.**
