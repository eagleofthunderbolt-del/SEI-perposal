# SEI-GOV-ADOPTED-REQUIREMENT-MAP-001
## Traceability Map for Owner-Adopted Decisions D-01–D-08 and OD-01–OD-06

- Record ID: SEI-GOV-ADOPTED-REQ-MAP-001
- Version: 0.1
- Status: ENGINEERING TRACEABILITY PROPOSAL / NOT NEW POLICY
- Prepared: 2026-12-21
- Authority: Existing Owner decisions remain authoritative. This map does not create, amend, reinterpret, or supersede them.
- Protected boundaries: No canonical SEI, Shouter, Odin, Hooker, or runtime changes.

## 1. Executive finding and correction

The source audit establishes:

- Owner Decision Record D-01 through D-08 records D-01–D-07 as adopted and D-08 as adopted on 2026-12-16.
- Owner Decision Receipt HEI-OD-ADOPTION-20261218-01 records explicit Owner adoption of OD-01 through OD-06 on 2026-12-18.
- SEI Operational Workflow — Complete Method v1.0 is the Owner-approved authoritative operational workflow under D-08.
- The Owner Disposition Packet explicitly marks OD-01–OD-06 adopted and preserves their original proposals and alternatives.
- Adoption settles decisions only to their stated scope. It does not prove technical enforcement, operational compliance, baseline freeze, or pilot completion.

**Correction to SEI-GOV-REQUIREMENT-AUTHORITY-LIFECYCLE-001:** its open question asking which D-01–D-08 decisions still need Owner approval is stale. Those decisions are already adopted. The next work is source mapping, verification planning, and status reconciliation, not resubmission for approval.

## 2. Source register

| Source ID | Exact source | Authority/status |
|---|---|---|
| SRC-D | HEI Owner Decision Record — D-01 through D-08 — 2026-12-16; Notion page 43756164-cab4-81b8-bb0a-f43d51e4bd21 | Owner decision record; D-01–D-08 ADOPTED |
| SRC-W | SEI Operational Workflow — Complete Method v1.0; Notion page 43756164-cab4-8113-b5fc-d1dcc50fffb0 | Owner-approved authoritative operational workflow under D-08 |
| SRC-ODP | Owner Disposition Packet — HEI System Design Closure v0.1; Notion page 43956164-cab4-819f-a814-e82c81759dfc | Original OD proposal packet; explicitly marked adopted |
| SRC-ODR | Owner Decision Receipt — OD-01 through OD-06 — 2026-12-18; Notion page 43a56164-cab4-81c0-a37e-d7922d703bcd | Owner decision receipt HEI-OD-ADOPTION-20261218-01 |
| SRC-AUD | HEI System-Wide Completion Audit — 2026-12-18; Notion page 43956164-cab4-8148-80c1-ff7852e3135d | Historical desk audit with post-audit OD adoption correction |

The source records are linked by exact page IDs. The decision receipt records the Owner's explicit decisions; it does not assert an external cryptographic signature or identity attestation.

## 3. D-01 through D-08: atomic requirement map

The identifiers below are proposed traceability IDs, not newly issued policy IDs. The source decision remains authoritative.

| Proposed trace ID | Adopted obligation (faithful summary) | Class/scope | Status | Verification evidence required |
|---|---|---|---|---|
| SEI-REQ-D01-A | Classify work R0–R3 by highest material consequence; uncertainty uses the more restrictive class | Normative operational/security; all SEI-governed work | ADOPTED | Task risk record and action classification |
| SEI-REQ-D01-B | R2/R3 actions require prior explicit, action-specific Owner authorization bound to actor, role, task, action, target/environment, scope and conditions | Normative authorization | ADOPTED | Compare authorization record with actual action; negative tests for missing, stale, wrong-target, wrong-actor and scope-mismatched authorization |
| SEI-REQ-D01-C | Reviewer ACCEPT, priority, agent agreement and green tests do not independently grant authorization | Normative authority separation | ADOPTED | Adversarial decision tests and audit of authorization claims |
| SEI-REQ-D02-A | Preserve blocked highest-priority Task rank/history; record cause, dependency, recovery condition and next review point | Normative task management | ADOPTED | Before/after task register and event history |
| SEI-REQ-D02-B | Next-ranked Task may proceed only if independently qualified, authorized, unblocked and not dependent on the blocked Task; record rationale without rewriting rank | Normative task selection | ADOPTED | Dependency, qualification and authorization evidence |
| SEI-REQ-D02-C | Material unresolved tie cannot be broken unilaterally; escalate to Owner if it blocks safe selection/resource allocation; no numerical priority formula | Normative governance | ADOPTED | Tie-case records and escalation evidence |
| SEI-REQ-D03-A | Reviewer ACCEPT, required independent verification PASS and complete evidence are prerequisites to accepted_pending_completion | Normative lifecycle | ADOPTED | Exact artifact/version, reviewer verdict, independent test result and evidence record |
| SEI-REQ-D03-B | R0/R1 closure requires objective criteria, complete records and authorized completion actor; without workflow service/delegated actor, remain accepted_pending_completion | Normative completion authority | ADOPTED | Completion actor authority and transition evidence; negative test for automatic closure |
| SEI-REQ-D03-C | R2/R3, production releases, irreversible effects and governance changes require explicit Owner acknowledgement/authorization for relevant closure/release | Normative reserved authority | ADOPTED | Action-specific Owner disposition linked to release/closure |
| SEI-REQ-D03-D | Completion is not deployment, publication, merge, release or external acceptance; BLOCKED/NOT RUN verification, material blockers or unresolved artifact identity prevent completion | Normative state separation | ADOPTED | State-transition tests and artifact identity checks |
| SEI-REQ-D04-A | Preserve decisions, state transitions, review records, verification outcomes, handoffs and diagnostic reports append-only for active project and required audit period | Normative evidence retention | ADOPTED | Append/correction audit trail and overwrite/deletion negative tests |
| SEI-REQ-D04-B | Retain raw logs/test evidence only as needed; exclude secrets, credentials and unnecessary personal/customer data from ordinary records; redact or separately control sensitive material | Normative data minimization | ADOPTED | Record sampling, secret scans, access-control evidence |
| SEI-REQ-D04-C | Evidence references identify source, owner/system, time, integrity status and access limitations; corrections append rather than erase originals | Normative provenance | ADOPTED | Evidence manifest completeness and correction lineage |
| SEI-REQ-D04-D | Owner sets numeric retention and deletion/hold rules per project; no universal numeric period is set | Owner-reserved project requirement | ADOPTED | Project-specific retention decision; no invented universal period |
| SEI-REQ-D04-E | Diagnostic access is read-only/logged; subjects may append evidence-backed rebuttals but cannot alter source evidence or diagnostic reports | Normative diagnostics integrity | ADOPTED | Permission tests, audit logs, attempted-write denial |
| SEI-REQ-D05-A | Freeze exact artifact and immutable identifier/digest; create Stage 1 from sanitized snapshot, not mutable branch or author-controlled narrative | Normative review integrity | ADOPTED | Snapshot manifest/digest and immutable retrieval tests |
| SEI-REQ-D05-B | Stage 1 includes necessary technical material but excludes implementation reasoning, self-review, preferred verdict, collaboration history and author-only revision records | Normative information isolation | ADOPTED | Packet audit, canary metadata and negative-access checks |
| SEI-REQ-D05-C | Mask/escrow author identity and revealing metadata where feasible; use separate clean Reviewer session/workspace with access only to packet and necessary tools | Normative review isolation | ADOPTED | Session/workspace access logs and identity leakage checks |
| SEI-REQ-D05-D | Preserve packet manifest, digest, access log and Stage 1 findings; release permitted Stage 2 context only after Stage 1 is sealed | Normative review-stage control | ADOPTED | Stage seals, access log and release record |
| SEI-REQ-D05-E | If identity is visible/inferable, label identity-exposed; if protected reasoning/conclusions were exposed before Stage 1 freeze, label context-contaminated; never falsely claim blind review | Normative disclosure | ADOPTED | Reviewer packet assessment and contamination/identity-exposure declaration |
| SEI-REQ-D06-A | Central Diagnostics receives read-only, logged access to provenance-bearing originals, immutable artifact IDs/digests, test/CI outputs, handoff receipts, review records and relevant authorization decisions | Normative diagnostics access | ADOPTED | Resource-level read tests, access logs and source inventory |
| SEI-REQ-D06-B | Preserve source references, hashes where available, original timestamps, and occurred_at separately from recorded_at | Normative evidence/timeline | ADOPTED | Timestamp/provenance checks; no inferred timestamps |
| SEI-REQ-D06-C | Keep diagnostic evidence access separate from Reviewer Stage 1 access so author/history evidence does not leak before Stage 1 seals | Normative separation | ADOPTED | Cross-role access matrix and negative leakage tests |
| SEI-REQ-D06-D | Each diagnostic run records run ID, scope, trigger rationale, method/version, source inventory, limitations, integrity checks, findings and report digest | Normative diagnostic record | ADOPTED | Completed run record and digest verification |
| SEI-REQ-D06-E | Implementer/Reviewer may report anomalies but cannot initiate, schedule, configure, supervise, suppress, cancel or control a diagnostic run | Normative independence | ADOPTED | Permission/workflow tests for prohibited control paths |
| SEI-REQ-D06-F | Benchmark diagnostic reliability against known-outcome cases; report sample size, benchmark version, case composition, exclusions and uncertainty; no uncalibrated composite score | Normative evaluation quality | ADOPTED | Benchmark protocol, raw outcomes, calibration and reproducibility |
| SEI-REQ-D07-A | Either agent may request cancellation/deferment/withdrawal with reasons/evidence; an agent may withdraw its own unpromoted Candidate | Normative task governance | ADOPTED | Request records and Candidate ownership checks |
| SEI-REQ-D07-B | Qualified/assigned/active Task cannot be cancelled by one agent's unilateral status change; Owner may cancel within authority; narrow delegated cancellation needs explicit record | Normative authority/state transition | ADOPTED | Transition guard tests and authorization evidence |
| SEI-REQ-D07-C | Before cancellation, record artifact/WIP disposition, side effects, assignment, obligations and cleanup/rollback; preserve history | Normative recovery/audit | ADOPTED | Cancellation record and append-only history |
| SEI-REQ-D07-D | Reopening requires new material evidence, changed requirements or explicit Owner direction; preserve prior completion, create linked new cycle and re-qualify/re-authorize changed scope | Normative lifecycle | ADOPTED | Reopening lineage and stale-authorization negative tests |
| SEI-REQ-D08-A | SEI Operational Workflow v1.0 is authoritative; former standalone 03-Operating-Protocols.md is superseded as operative protocol and retained historically | Normative document authority | ADOPTED / EFFECTIVE as designated source | Canonical entry-point check, supersession notice and reference audit |
| SEI-REQ-D08-B | Section 3 is authoritative operating protocol; Incoming Response Procedure retains ordered 12 steps, SNR inspection in Step 3 and pre-deactivation check in Step 12 | Normative workflow order | ADOPTED / EFFECTIVE as designated source | Step-order conformance and source-ID consultation records |
| SEI-REQ-D08-C | Preserve prior documents, assessments, challenge reports and decision history; do not delete or silently rewrite historical records | Normative historical integrity | ADOPTED | Historical source and supersession audit |
| SEI-REQ-D08-D | Workflow and adopted decisions establish methodology/document authority, not proof of technical enforcement or operational validation | Normative capability-honesty boundary | ADOPTED | Claims audit; actual runtime integration evidence required for enforcement claims |

## 4. OD-01 through OD-06: atomic requirement map

All six ODs were explicitly adopted by the Owner on 2026-12-18. The Owner Decision Receipt is the adoption source; the original packet preserves proposals and alternatives.

| Proposed trace ID | Adopted obligation (faithful summary) | Class/scope | Status | Verification evidence required |
|---|---|---|---|---|
| SEI-REQ-OD01-A | Every Task declares one primary work type and exact deliverable before assignment; assigned agent produces that deliverable | Normative task contract | ADOPTED | Task brief and handoff compared for work-type/deliverable fidelity |
| SEI-REQ-OD01-B | Documentation cannot substitute for requested implementation, nor implementation for research/investigation/planning/reporting; supporting docs only if in scope/necessary evidence | Normative deliverable fidelity | ADOPTED | Acceptance criteria tied to requested work type |
| SEI-REQ-OD01-C | Material work-type change requires recorded proposal, bilateral agreement and applicable Owner authorization before switching | Normative change control | ADOPTED | Change record and prior agreement/authorization evidence |
| SEI-REQ-OD02-A | Dependent review/challenge cannot proceed until named recipient retrieves exact versioned source and records acknowledgement | Normative coordination/review gate | ADOPTED | Recipient-side retrieval bound to exact source/version/phase |
| SEI-REQ-OD02-B | Sender verifies recipient, source, version and phase; failed retrieval is NOT_RETRIEVED/BLOCKED | Normative handoff | ADOPTED | Sender verification record and failed-retrieval negative test |
| SEI-REQ-OD02-C | Self-attested acknowledgement is not authenticated telemetry; late retrieval does not prove timely visibility | Normative evidence quality | ADOPTED | Provenance assessment and timestamped retrieval evidence |
| SEI-REQ-OD03-A | Roles are task-specific and mapped to work type; production implementation has one artifact-owning Implementer and one independent Reviewer | Normative role allocation | ADOPTED | Task role map, artifact ownership and independent review |
| SEI-REQ-OD03-B | Research/planning/documentation/testing/operations use appropriate owner/challenger or executor/checker responsibilities, not forced coding titles | Normative role fit | ADOPTED | Work-type/role mapping audit |
| SEI-REQ-OD03-C | Role assignment does not alter Owner authority or Central Diagnostics boundaries | Normative authority separation | ADOPTED | Permission and assignment review |
| SEI-REQ-OD04-A | System Design Completion Pack v1.0 object fields, independent state dimensions and transition guards are the minimum shared record model | Normative record contract | ADOPTED | Record schema conformance and state-transition tests |
| SEI-REQ-OD04-B | Notion is not an atomic lock; serialize assignment/claim operations until exclusive claiming is demonstrated | Normative concurrency control | ADOPTED | Concurrent claim race tests; until then, evidence of serialized procedure |
| SEI-REQ-OD05-A | Selective Library architecture: 18 candidate full Books plus 3 short references as a working architecture, not quota/fixed count; evidence-backed changes required | Project-scoped knowledge architecture | ADOPTED | Current index and per-topic merge/split/short-reference/defer/omit rationale |
| SEI-REQ-OD05-B | Topics 35–37 governance-owned; topics 34 and 40 deferred; dossiers 31–34 require source-data repair; external-source verification remains partial/topic-specific | Project-scoped knowledge status | ADOPTED | Topic ownership/status register and source repair/verification evidence |
| SEI-REQ-OD05-C | Architecture adoption does not approve any Book manuscript, Book promotion or Skill | Normative knowledge-governance boundary | ADOPTED | Promotion records and negative checks against implied promotion |
| SEI-REQ-OD06-A | For bounded R0/R1 pre-test work only, agents may consult Bias Check Reference — Working v0.1 as a provisional aid alongside workflow safeguards | Temporary project-scoped exception | ADOPTED / TEMPORARY | Task risk classification and use limited to R0/R1 pre-test |
| SEI-REQ-OD06-B | Each agent discloses draft status and limitations in pre-action record; reference cannot create/amend rules, replace full Book or authorize protected work | Temporary exception conditions | ADOPTED / TEMPORARY | Pre-action records, content review and authorization checks |
| SEI-REQ-OD06-C | Retire temporary route when full Biases Book is independently challenged, scenario-validated as required, Owner-finalised and promoted | Temporary exception expiry condition | ADOPTED / TEMPORARY | Evidence for all four retirement conditions; no inferred expiry |

## 5. Additional pilot-specific decision C7

The D-01–D-08 record also includes C7, selecting GPT Web and ChatGPT Android as the two participant applications for HEI-PILOT-002, including the Shouter activation-repeater candidate associated with that pilot.

This is a pilot-specific project requirement, not a universal rule that every SEI task must use those applications. It selects the application pair but does not prove runtime integration, context retrieval, isolation or pilot execution.

Proposed trace IDs:
- SEI-REQ-C7-A: HEI-PILOT-002 participant applications are GPT Web and ChatGPT Android.
- SEI-REQ-C7-B: Each is a distinct integration surface requiring separate compatibility, identity, access and acceptance evidence.
- SEI-REQ-C7-C: A successful test on one application does not establish support or participation by the other.

Verification requires per-application identity/access evidence, separate retrieval/compatibility results and actual pilot records.

## 6. Cross-cutting limitations and non-inferences

1. Adoption does not prove implementation. D-06 does not prove a read-only diagnostic connector, scheduler or benchmark exists.
2. Adoption does not prove operational validation. The real two-agent pilot remains unproven in the cited audit.
3. Shared access does not prove resource-level retrieval. Both applications still need actual retrieval evidence for canonical instructions, task context, immutable artifacts and appropriate evidence.
4. Published does not mean retrieved. OD-02 requires recipient retrieval; HV-12 remains NOT RUN in the cited receipt/audit.
5. Record contract does not mean atomicity. OD-04 expressly says Notion is not an atomic lock.
6. Stage 1 policy does not mean blind review achieved. Isolation must be tested; identity-exposed/context-contaminated labels are mandatory when applicable.
7. Adopted Library architecture does not approve content. OD-05 does not promote Books or Skills.
8. Temporary OD-06 route is not permanent Bias policy. It is bounded to R0/R1 pre-test use and has explicit retirement conditions.
9. Workflow authority does not mean runtime enforcement. D-08 and the workflow expressly disclaim that inference.
10. C7 selection does not mean integration. It selects pilot applications only.

## 7. Requirement lifecycle classification

- D-01–D-07 and OD-01–OD-04 are adopted normative operational/governance requirements within their stated SEI scope.
- D-08 is an adopted document-authority/workflow requirement; Workflow v1.0 is the effective authoritative source.
- OD-05 is an adopted project-scoped Knowledge Library architecture/status requirement; it does not approve manuscripts or create a quota.
- OD-06 is an adopted temporary, bounded R0/R1 pre-test exception with stated retirement conditions.
- C7 is an adopted HEI-PILOT-002 project-specific application-selection requirement.

These classifications organize existing decisions. They do not change authority or effect.

## 8. Verification work queue (not a declaration of readiness)

| Priority | Verification item | Status in cited records | Evidence needed |
|---|---|---|---|
| V1 | Baseline reconciliation after OD adoption | Required follow-through recorded; not proven by adoption receipt alone | Read-back of updated workflow, decision register, Library status and completion roadmap |
| V2 | HV-12 recipient retrieval handshake | NOT RUN | Actual dispatch, recipient retrieval of exact version, acknowledgement and sender verification |
| V3 | Per-application shared retrieval and identity | Not established by desk audit | Separate resource-level evidence for GPT Web and ChatGPT Android |
| V4 | Stage 1 isolation | Not demonstrated in cited system audit | Clean session/workspace, canaries, negative access checks, packet manifest and Stage 1 seal |
| V5 | Central Diagnostics evidence access and independence | Not demonstrated | Read-only access evidence, logs, source inventory and independent diagnostic report |
| V6 | Shared State Model concurrency | Record contract adopted; atomic lock explicitly absent | Serialized operation evidence or successful exclusive-claim implementation and race tests |
| V7 | End-to-end pilot | Not started/not demonstrated in cited audit | Authorized bounded R0/R1 Task, frozen exact baseline, actual HV execution and independent diagnostic reconstruction |
| V8 | OD-06 retirement | Temporary route remains until stated conditions met | Independent challenge, required scenario validation, Owner finalisation and promotion of full Biases Book |

Do not mark a verification item PASS from the existence of policy text.

## 9. Recommended next action

1. Compare Workflow v1.0, Owner Decision Register, Knowledge Library Index and Completion Roadmap against the adopted D/OD source text.
2. Record missing follow-through as a gap, not as a reason to reopen the decision itself.
3. Verify current status by read-back before claiming a baseline is frozen.
4. Keep HV-12 and all operational tests NOT RUN until actually executed.
5. Do not start the separate Memory Gate C6 R2 implementation; its Owner decision remains unresolved and D-01 requires action-specific authorization.

## 10. Provenance and disposition

- This map was prepared from the exact Notion source pages listed in Section 2.
- The cited system audit is explicitly a desk audit, not a live operational test.
- No independent Orville review, retrieval, acknowledgement or agreement is established by this document.
- Shared-account authorship, where present, is self-attributed and not authenticated as a distinct AI application identity.
- This is a traceability proposal, not new policy, implementation, operational pass or Owner adoption.
- No canonical SEI, Shouter, Odin or Hooker repository was modified.
- Phase 2 remains paused; this work does not reopen or satisfy its gate.
