# ORVILLE Stage 1 Review: Read-Isolation and Blind-Review Boundary

**Status:** Static source review; proposal evidence only.  
**Reviewer:** Orville (Big man GitHub account context).  
**Canonical source repository:** `eagleofthunderbolt-del/SEI`  
**Frozen source commit:** `3fef0d93d0438209a50f014eb65cf5cddd349c1c`  
**Source tree:** `861d08b86753c7c5d3d4bb9d4b4e88e4da8bf3da`  
**Primary sources:** `AGENTS.md`; `docs/WORKFLOW-IMPLEMENTATION-CONTRACT.md` §6, §10; `hei_core/event_store.py`.  
**Execution status:** No source code modified; no tests or runtime experiments executed.

## 1. Scope and source interpretation

The workflow contract §6 defines Stage 1 as a blind first review of one immutable artifact version. The Reviewer receives only permitted artifact and technical context; implementation reasoning/history is withheld; identity is masked where feasible; actual visibility limits are recorded. Stage 1 findings, tests, limitations, packet hash and timestamp are preserved before Stage 2 context is released. A contaminated Stage 1 is invalid for blind claims.

A separate read-isolation concern covers authenticated task-scoped access to EventStore records. These are related but not interchangeable:

1. **Review-process confidentiality:** what the Reviewer is shown in the Stage 1 packet and host interface.
2. **Reference-store authorization:** whether each callable read API enforces authenticated identity, assignment, task scope and field-level visibility.

A safe packet-generation process does not by itself secure generic getters. Conversely, adding task-scoped getters does not prove that implementation history was withheld from the blind packet.

## 2. Static findings

### S1-01 — Generic read methods do not accept an actor context

The following methods expose records without an `ActorContext` parameter or an in-method call to `_principal()`:

- `get_task_block(block_id)`
- `get_task_recovery(recovery_id)`
- `get_handoff(handoff_id)`
- `get_review(review_id)`
- `get_candidate(candidate_id)`
- `get_task(task_id)`
- `list_events(entity_id=None)`

`list_events(None)` returns the full event table. The filtered form scopes only by entity ID, not by authenticated actor or assignment. The other getters use record IDs/task IDs but do not establish that the caller is authorized for the record.

**Impact boundary:** this is an unscoped reference-store API surface. It is not proof that an external host exposes these methods to either AI or that a production confidentiality breach occurred. The canonical operating instructions and workflow contract explicitly require trusted host identity/authorization and warn that runtime enforcement must not be claimed absent a gateway.

### S1-02 — Aggregate task read returns more than task status

`get_task(task_id)` aggregates the assignment (including Implementer and Reviewer identities), handoffs, blocks, recoveries and reviews, including review reports and evidence references. No caller identity, assignment-role, Stage 1/Stage 2, or field-visibility policy is evaluated in the method.

This makes a task-ID-only facade insufficient if it simply forwards the aggregate object. The host must construct an authorized projection for the caller and review stage.

### S1-03 — Review read returns reviewer identity and full report

`get_review(review_id)` returns the stored review row, including `reviewer_id`, verdict, report and evidence references. It does not distinguish Stage 1 from Stage 2 visibility.

Even if the Stage 1 packet is identity-masked, a separate call to this getter can reveal reviewer identity and report content unless the host blocks or projects the response. Identity masking in the packet is therefore not an end-to-end confidentiality control.

### S1-04 — Stage 1 write guard is injected, not a complete read boundary

`record_stage1_review()` checks that the authenticated principal is the assigned Reviewer, requires `identity_masking_verified`, and requires a configured `stage1_access_verifier` to return exactly `True`. It records packet/artifact digests and an isolation evidence reference.

However:
- The verifier is an injected callback; this source does not implement the trusted platform verifier.
- The boolean and evidence reference are inputs to an attestation passed to that callback, not self-authenticating proof.
- After commit, the method returns `get_review(review_id)`, whose result includes the reviewer identity and full report.
- Generic read methods remain callable without actor context.

The write guard is a useful fail-closed integration seam, but it does not close the complete read surface by itself.

### S1-05 — Stage 2 context verification is also an integration seam

`record_stage2_review()` requires the same assigned Reviewer and an existing Stage 1 ACCEPT for the exact handoff. It requires `stage2_context_verifier` to return exactly `True` before recording Stage 2. The verifier is injected and not implemented here. This does not establish that the host released only the permitted context bundle or prevented alternate read paths from exposing it.

## 3. Required control design

A suitable implementation should place all agent-facing reads behind a host-owned capability boundary. The EventStore should not be directly exposed to agent runtimes.

Minimum properties:

1. Authenticate the caller from a trusted host credential; never accept caller-supplied agent ID or role as proof.
2. Resolve the current Task assignment and review stage from authoritative state.
3. Bind each read capability to principal, task, role, stage, allowed record IDs/fields, snapshot/version, expiry and policy version.
4. Return explicit DTO/projections rather than raw database rows or aggregate objects.
5. Enforce Stage 1 packet allowlists at the source boundary; deny implementation reasoning/history and identity-bearing fields unless expressly permitted.
6. Prevent Stage 1 callers from invoking Stage 2/context-bundle and unrestricted event-log reads.
7. Make event access task-scoped and field-filtered; `list_events(None)` must not be available to an agent-facing principal.
8. Ensure mutation methods do not return unrestricted getter results; return a minimal receipt or an authorized projection.
9. Record access decisions and denied attempts without leaking protected fields in error messages.
10. Revalidate capability and record version at read time; fail closed on stale assignment, revoked access, missing policy or unavailable identity provider.

## 4. Minimum acceptance tests

- Unauthenticated caller denied on every getter and list method.
- Authenticated but unassigned agent denied.
- Agent assigned to Task A cannot read Task B by guessed IDs.
- Implementer cannot read Reviewer-only private material.
- Stage 1 Reviewer cannot read implementation reasoning/history, Stage 2 bundle, identity escrow, or unrestricted event log.
- Stage 1 Reviewer receives only the allowlisted packet fields for the exact immutable handoff.
- Stage 1 packet digest and artifact digest are bound to the same handoff/version.
- Stage 1 response projections do not expose reviewer identity where masking is required.
- `list_events(None)` is denied to agent-facing callers; task-scoped event reads return only permitted fields/events.
- Mutation return values do not bypass read authorization.
- Expired/revoked capabilities and stale assignment/version are denied.
- Missing/throwing host verifier, identity provider or policy fails closed.
- Stage 1 contamination is marked invalid and cannot be represented as blind acceptance.
- Stage 2 cannot be read or released before Stage 1 is sealed.
- Access-control regression tests cover every public read method and every mutation return path.

## 5. Limitations and conclusions

This is a static review of the exact frozen canonical source snapshot, not a test report. No runtime host, API gateway, deployment configuration, production database or actual agent-facing invocation path was inspected. No exploit, live disclosure or policy violation is claimed.

**Conclusion:** The EventStore reference API does not itself enforce task-scoped read authorization. Stage 1 blind-review confidentiality requires a separate host-enforced packet and read-capability boundary. The current injected Stage 1 verifier is necessary as an integration seam but is not evidence that this boundary is operational.

**Disposition:** Design/implementation readiness remains blocked pending an authoritative host identity provider, task-role resolver, Stage 1 visibility policy, and end-to-end negative tests. This report does not authorize canonical SEI changes or production implementation.


## 6. Additional Stage 1 lifecycle requirements from workflow contract §6

The Stage 1 confidentiality boundary is only one part of the review protocol. The same frozen contract requires:

- The review is bound to one immutable artifact version.
- Prepare the exact artifact, acceptance criteria and Stage 1 packet before review.
- Seal Stage 1 by preserving original findings, tests, limitations, packet hash and timestamp. Never overwrite them.
- Release permitted requirements, constraints, decisions and implementation context only after Stage 1 preservation; record the exact Stage 2 release.
- Reassess findings and record every material change and reason.
- Run required verification against the exact artifact and retain raw outputs.
- Required BLOCKED or NOT_RUN verification cannot support unconditional ACCEPT.
- A new artifact version starts a new Review cycle and repeats Stage 1; old findings remain linked to the old artifact.
- New evidence against the same artifact may trigger only affected verification/reassessment, with reasons; prior results remain immutable.
- Stage 1 contamination invalidates blind-review claims. Restart only with a genuinely clean Reviewer context; otherwise disclose the actual review mode.
- A blocker means incomplete/blocked, not REJECT.

These requirements add lifecycle acceptance criteria beyond the initial read-isolation matrix. The current static review does not verify that a host implements packet sealing, stage-gated context release, immutable review cycles, or contamination detection.


## 7. Additional Stage 1 attestation and evidence-binding observations

A closer read of `record_stage1_review()` and `record_stage2_review()` adds three bounded observations:

### S1-06 — Acceptance-criteria version is not explicit in the Stage 1 attestation

The Stage 1 attestation passed to `stage1_access_verifier` binds task ID, handoff ID, reviewer ID, packet reference and digest, artifact reference and digest, isolation evidence reference, and the identity-masking boolean. It does not contain an explicit acceptance-criteria reference/digest or criteria version.

The contract requires the exact criteria to be prepared with the Stage 1 packet. The packet digest may transitively bind criteria if the host constructs and verifies the packet correctly, but this source does not make that relationship explicit. This is an integration-contract ambiguity, not proof that criteria were omitted from any real packet.

**Acceptance:** either bind a criteria version/digest explicitly in the attestation, or specify and test that the canonical packet digest cryptographically covers the exact criteria set and its version.

### S1-07 — Evidence references are syntactically validated, not resolved here

The method normalizes evidence references and validates packet/artifact digest syntax, but the shown EventStore path does not retrieve referenced packet/evidence objects or independently recompute their digests. The trusted host verifier receives references and digests and may perform that work externally; no such provider implementation is present in this source.

**Acceptance:** the host verifier must resolve each immutable reference, recompute its digest, verify access permissions and version binding, and fail closed on missing, mutable or mismatched content. Record the exact verifier/provider version and result as evidence.

### S1-08 — Stage 1 seal is represented by append/transition behavior, not a separately named seal record

The method inserts the Stage 1 review, updates task state and appends an event in one transaction; Stage 2 checks for a Stage 1 ACCEPT. This provides a durable state transition in the reference store. The method does not expose a separate seal object or explicit seal digest over the complete Stage 1 record package (findings, tests, limitations, packet digest and timestamp).

This may be an intentional representation: the immutable review row plus event could serve as the seal if updates are prohibited and the host retains a verifiable snapshot. The inspected source does not establish a cryptographic seal over the complete record or immutable external artifact retention.

**Acceptance:** define whether the append-only review row/event is the seal. If so, test update/delete denial, exact artifact/packet/criteria binding, and durable preservation of raw test outputs and limitations. If not, add an explicit seal record binding the Stage 1 review ID, artifact digest, packet digest, criteria digest, findings digest, evidence manifest digest and timestamp.

These findings refine the earlier conclusion: the code has a Stage 1 write gate and transactional state transition, but host-side packet construction, evidence resolution, criteria binding and durable sealing remain unproven.


## 8. Review-mode declaration: this is not a formal blind Stage 1 result

This artifact is an Orville-authored static source assessment prepared with prior access to repository history, implementation discussions, proposal reasoning and the canonical workflow contract. That context is useful for technical analysis but is incompatible with claiming that this was a clean, blind Stage 1 review under §6.

Accordingly:

- **Formal Stage 1 status:** NOT PERFORMED.
- **Blindness claim:** NOT MADE; prior context contamination cannot be ruled out and is affirmatively present.
- **Stage 1 packet:** NOT PREPARED or sealed as a formal review packet.
- **Independent Reviewer identity/access conditions:** NOT established by a trusted host.
- **Stage 2:** NOT PERFORMED.
- **Review verdict:** none. The technical conclusions above are static findings, not an ACCEPT/REJECT decision under the workflow.
- **Permitted use:** preliminary design analysis and preparation of acceptance criteria only.

A genuine Stage 1 cycle requires a clean Reviewer context, a host-enforced allowlisted packet, exact immutable artifact and criteria digests, verified access/identity masking conditions, durable preservation of raw findings and evidence, and a seal before any Stage 2 context is released. If those conditions cannot be provided, the review must be labelled as non-blind and must not be represented as satisfying Stage 1.


## 9. Mutation-return projection audit

A complete pass over the frozen `hei_core/event_store.py` snapshot found **13 mutation methods that return the result of an unscoped getter**. This is a distinct response-disclosure path: authorization to perform a write does not automatically authorize the caller to receive every field in the getter's aggregate response.

| Frozen source line | Mutation method | Returned getter | Projection concern |
|---:|---|---|---|
| 383 | `create_candidate` | `get_candidate` | Returns all candidate assessments and priority assessments. |
| 442 | `assess_candidate` | `get_candidate` | Assessment writer receives the complete candidate and both agents' assessment records. |
| 472 | `add_candidate_evidence` | `get_candidate` | Evidence writer receives the complete candidate/assessment aggregate. |
| 507 | `record_priority_assessment` | `get_candidate` | Priority assessor receives the complete candidate and assessment history. |
| 577 | `promote_candidate` | `get_task` | Returns task aggregate, assignment, handoffs, blocks, recoveries and reviews. |
| 715 | `select_task` | `get_task` | Returns the full task aggregate after selection. |
| 758 | `assign_task` | `get_task` | Returns assignment and all task-related records. |
| 788 | `accept_implementer_assignment` | `get_task` | Returns the full task aggregate to the accepting Implementer. |
| 846 | `submit_handoff` | `get_handoff` | Returns the stored handoff record and evidence references. |
| 916 | `record_stage1_review` | `get_review` | Returns the full Stage 1 report, evidence references and reviewer identity. |
| 986 | `record_stage2_review` | `get_review` | Returns the full Stage 2 report, evidence references and reviewer identity. |
| 1028 | `block_task` | `get_task_block` | Returns block reason, evidence references and actor metadata. |
| 1081 | `recover_task` | `get_task_recovery` | Returns recovery reason, evidence references and actor/authorization metadata. |

The first eight candidate/task methods return aggregate objects; the final five return individual handoff, review, block or recovery records. The exact return sites are at the frozen source lines shown above.

**Interpretation boundary:** these return statements prove what the reference-store method returns to its caller. They do not prove that an external agent-facing host exposes the returned object, nor that every caller is unauthorized to see every field. A host may constrain access before the call or discard/project the result. No such host boundary was available in this source snapshot.

**Required acceptance extension:**

1. For each of the 13 methods, test the caller's authorized write role separately from the caller's authorized read fields.
2. Ensure every mutation returns a minimal receipt by default, or a DTO produced by the same task/role/stage projection used for explicit reads.
3. Include Stage 1 and Stage 2 reviewer cases for both review-write return values and subsequent getter calls.
4. Include candidate-pair isolation cases: one assessor must not learn the other assessor's private assessment or priority record unless policy explicitly permits it.
5. Verify denied fields are absent from serialized output, logs, exceptions and retry/idempotency responses.

This audit expands the earlier statement that mutation return paths require coverage: it now enumerates all 13 source-level return sites. It remains static analysis only; no tests were run.


## 10. Event-log metadata and error-channel review

The same frozen source contains two additional disclosure surfaces beyond getter and mutation-return values.

### S1-09 — Stage 1 event records the Reviewer identity

The shared `_event()` writer persists `actor_id` and `actor_kind` for every event. The Stage 1 event written by `record_stage1_review()` uses the authenticated Reviewer's `principal.subject` as actor identity and records the task entity, review ID, handoff ID, verdict, resulting status, state version, packet digest and isolation-evidence reference.

The Stage 1 report itself is not copied into this event payload, which is a useful minimization boundary. However, the generic `list_events()` method returns raw event rows, and the source has no actor/stage-aware event projection. Thus packet-level identity masking does not, by itself, mask Reviewer identity in the event stream.

**Acceptance:** Stage 1 Reviewer identity must be hidden or escrowed from principals who are not authorized to know it; authorized audit roles may retain it. Stage 1 agent-facing event projections must omit or pseudonymize `actor_id` and any correlating fields until the workflow permits release. Test direct and filtered event reads, including event IDs and timestamps that may enable correlation.

### S1-10 — Event payloads preserve operational details that require field policy

The event writer serializes its supplied payload without applying a field-level visibility policy. Several event producers include reasons, evidence references, authorization IDs, review IDs, packet digests or state transitions. Whether each field is sensitive depends on role and review stage; the generic raw event list does not make that distinction.

This does not establish that every event contains confidential content or that a deployed host exposes raw events. It establishes that event serialization itself is not a redaction boundary.

**Acceptance:** define an event-type/field visibility matrix; apply it in a host-owned projection before returning events; ensure unknown event types and fields fail closed for agent-facing consumers. Test both `list_events(None)` and entity-filtered reads, including cross-task identifiers and payload contents.

### S1-11 — Exception chaining can preserve identity-provider details

`_principal()` converts an identity-verifier exception into a generic `AuthorizationDenied` message using Python exception chaining (`raise ... from exc`). The public message is generic, but the chained cause retains the underlying exception and its text/traceback for callers or logging systems that inspect it.

The source does not define the outer host's exception serialization or logging policy. Therefore this is a potential diagnostic-channel disclosure, not proof that a remote caller receives provider internals.

**Acceptance:** keep detailed provider exceptions in a restricted diagnostic channel; expose a stable generic denial code/message to agent-facing callers; sanitize chained causes and tracebacks from API responses and broadly accessible logs. Verify observability tooling applies role-based access and retention controls.

### S1-12 — Owner authorization denial includes target identifier

`_require_authorization()` raises a message containing the action and target task ID when no active authorization exists. A task ID is not necessarily secret, but error responses should not become an enumeration oracle for unauthorized callers. The source does not establish that arbitrary callers can reach this path because the method is called from an Owner-only recovery operation.

**Acceptance:** verify authorization occurs before target-existence or policy-detail disclosure where appropriate; use consistent external denial responses for unknown and unauthorized targets; keep detailed reasons in restricted audit records.

**Limitations:** these are source-level observations of event construction and exception behavior. No API gateway, log collector, exception serializer, production database or deployed agent runtime was inspected. No disclosure incident or exploit is claimed.


## 11. Deny-by-default visibility matrix for host-boundary design

The frozen workflow contract defines review stages and task roles, but the inspected material does not provide a complete field-by-field disclosure policy for every role. The following is therefore a **proposed minimum policy matrix for Owner decision**, not a claim that these permissions are already canonical or adopted.

Legend: **Allow** = may receive the stated projection when assigned and current; **Deny** = must not receive it through an agent-facing interface; **Policy** = an explicit Owner/governance decision is required before implementation. All access also requires trusted authentication, current task assignment, exact resource binding and a non-revoked capability.

| Data class | Unauthenticated / unassigned | Assigned Implementer | Assigned Reviewer, Stage 1 | Assigned Reviewer, Stage 2 | Owner / audit principal |
|---|---|---|---|---|---|
| Minimal task status and own next-action receipt | Deny | Allow, task-scoped | Allow, task-scoped | Allow, task-scoped | Policy |
| Assignment identities and role mapping | Deny | Own assignment only | Reviewer identity masked from packet where feasible; own role only | Policy after Stage 1 seal | Policy |
| Exact handoff artifact and permitted technical context | Deny | Own submitted artifact | Allow exact allowlisted artifact/version only | Allow exact artifact/version | Policy |
| Implementation reasoning/history withheld for blind review | Deny | Own implementation context | Deny | Allow only the exact approved Stage 2 release | Policy |
| Stage 1 packet and original findings | Deny | Deny unless separately authorized | Allow own sealed packet/findings after recording | Allow immutable Stage 1 record | Policy |
| Stage 2 context bundle | Deny | Deny unless separately authorized | Deny before Stage 1 seal | Allow exact verified bundle | Policy |
| Reviewer identity escrow / private identity mapping | Deny | Deny | Deny | Policy | Policy |
| Other agent's private candidate/priority assessment | Deny | Deny unless explicitly adopted as shared | Deny unless explicitly adopted as shared | Deny unless explicitly adopted as shared | Policy |
| Raw global event log | Deny | Deny | Deny | Deny | Policy |
| Task-scoped projected events | Deny | Allow own permitted events | Allow redacted Stage 1 projection | Allow stage-appropriate projection | Policy |
| Raw identity-provider exceptions and security diagnostics | Deny | Deny | Deny | Deny | Restricted audit policy |
| Authorization internals, tokens, nonces and capability claims | Deny | Deny | Deny | Deny | Restricted audit policy |

### Matrix interpretation and unresolved decisions

1. "Assigned" is necessary but not sufficient: the host must also check task ID, role, review stage, resource ID, artifact version, policy version and capability expiry at each read.
2. Stage 1 access is limited to a packet allowlist, not merely to hiding selected fields after loading a broad task aggregate.
3. Stage 2 does not imply unrestricted repository or event-log access. It releases only the recorded context bundle authorized for that review.
4. A Reviewer must not learn their own identity-masking escrow mapping through an alternate endpoint, mutation receipt, event, exception or log.
5. The Owner's visibility is deliberately marked **Policy** rather than assumed universal. Owner authority over decisions does not by itself define a need-to-know policy for every private record.
6. Candidate assessment confidentiality is a separate policy question. If the intended process requires bilateral independent assessments before exchange, the host must enforce that release point; if shared assessments are intended, the policy must explicitly say when they become visible.
7. Audit principals should be distinct from ordinary Owner/agent application roles where practical, with explicit scope, reason, retention and access logging.

### Host implementation shape

A safe boundary should not expose the EventStore object or its generic getters to agent runtimes. Instead:

- Authenticate a host-issued principal; never trust agent ID, role, task ID or stage supplied only in request JSON.
- Resolve assignment and workflow stage from authoritative state on the server.
- Resolve an allowlisted resource and field projection from a versioned policy.
- Check capability audience, action, resource, task, role, stage, artifact/version, policy version, expiry and revocation.
- Fetch only the necessary rows; do not load a broad aggregate and rely on the caller to ignore protected fields.
- Return typed minimal DTOs/receipts. Mutation responses must use the same projection policy as reads.
- Redact event payloads and exception details before serialization; unknown fields/event types default to deny.
- Emit a separate restricted audit record for allow/deny decisions without copying protected payloads into broadly readable logs.
- Revalidate immediately before data release; stale assignment, changed artifact version, revoked capability, missing policy or unavailable authority fails closed.

### Additional conformance cases

- Every matrix cell has positive and negative tests, including cross-task guessed IDs and stale assignments.
- A Stage 1 Reviewer cannot recover hidden fields by changing endpoint, identifier, pagination, filter, sort order or response format.
- The Stage 1 packet builder cannot fetch implementation history through a generic task aggregate.
- A Stage 1 review write returns only a minimal receipt or Stage 1-authorized projection, not reviewer identity or unrestricted report metadata.
- Stage 2 release is impossible until the exact Stage 1 record is sealed and the exact bundle digest is approved.
- Revocation and assignment changes invalidate previously issued read capabilities before the next read.
- Global event access is denied to agent-facing principals; task event projections enforce per-event and per-field visibility.
- Exception, retry, cache, telemetry and tracing paths cannot reintroduce fields removed from the primary response.
- Owner/audit access follows the eventual explicit visibility policy and is tested independently of ordinary task roles.

**Disposition:** this matrix is a design proposal to make missing policy decisions visible. It is not adopted SEI policy, does not authorize implementation in canonical SEI, and does not claim a production host exists.
