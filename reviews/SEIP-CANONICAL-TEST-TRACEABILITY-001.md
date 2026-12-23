# Canonical-to-Test Traceability and Coverage Gap Register 001

**ID:** SEIP-CANONICAL-TEST-TRACEABILITY-001  
**Status:** DESIGN AUDIT / NOT ADOPTED / TESTS NOT EXECUTED  
**Scope:** SEI-perposal only  
**Canonical baseline:** `eagleofthunderbolt-del/SEI@3fef0d93d0438209a50f014eb65cf5cddd349c1c`  
**Inputs:** `AGENTS.md`, `docs/WORKFLOW-IMPLEMENTATION-CONTRACT.md`, `proposals/SEIP-UNIFIED-THREAT-MODEL-CONFORMANCE-001.md`, `proposals/SEIP-UNIFIED-CONFORMANCE-TEST-SPEC-001.md`  
**Disposition:** Revision 003 maps TG-A–TG-G, record/Gate snapshot requirements and Candidate-specific round-integrity extensions into CT-001–CT-216 design cases; independent review, implementation and execution remain outstanding.

## 1. Purpose and classification

This register was first authored against CT-001–CT-062. Revision 003 maps the expanded parent CT-001–CT-216 design to the same frozen canonical baseline; all cases remain DESIGN / NOT EXECUTED. It distinguishes:

- **DIRECT:** the canonical source explicitly requires the behavior.
- **HOST EXTENSION:** a proposed security/control implementation that supports the canonical requirement but is not itself stated as a canonical requirement.
- **OWNER-RESERVED:** requires a decision expressly reserved to the Owner.
- **GAP:** no adequate test exists in the original CT-001–CT-062 baseline; revision 002 may add design coverage without proving execution.
- **PARTIAL:** related cases exist but do not establish the complete requirement.

A test may support more than one requirement. Mapping a requirement to a test does not mean the test ran, passed, or proves deployed enforcement.

## 2. Traceability matrix

| Canonical source | Requirement | Current parent tests | Classification | Coverage assessment |
|---|---|---|---|---|
| AGENTS.md, Memory Gate steps 1–4 | Obtain active task and task-specific role, authenticated identity, and authoritative decisions/state/failed snapshot; preserve commit, inventory, hashes and retrieval time | CT-001–008, CT-005, CT-206 | DIRECT / DESIGN ADDED | CT-206 now validates same-commit retrieval, exact inventory, per-file hashes, retrieval timestamp and consistency across all three authoritative sources; no execution evidence. |
| AGENTS.md, Memory Gate steps 5–8 | Preserve exact quotations, create event-specific manifest, invoke canonical validator with independently trusted expected values, include validated MEMORY header | CT-009–014, CT-197, CT-199–200, CT-206 | DIRECT / DESIGN ADDED | Exact quotation/manifest/header and actual canonical validator invocation are now specified; real host integration remains unqualified and unexecuted. |
| AGENTS.md, fail-closed rules | Missing/invalid header blocks dependent work; unavailable is not NONE; conflict blocks; no fabricated evidence; unverified Gate disclosed; rerun after stale source | CT-009–012, CT-198–199, CT-206 | DIRECT / DESIGN ADDED | UNAVAILABLE-vs-NONE, source conflict/staleness, validator outage, fabricated quotation/hash and freshness tests are now specified; not executed. |
| AGENTS.md, role and handoff rules | Task-specific roles; one Implementer; Reviewer does not edit production source/permanent tests; exact immutable handoff and receiver verification | CT-006–008, CT-021, CT-045, CT-173–174, CT-179–181 | DIRECT / DESIGN ADDED | Role-slot/acceptance, complete handoff, exact artifact verification and Reviewer write-denial cases are now specified; not executed. |
| AGENTS.md, formal review and verification | ACCEPT/REJECT tied to exact commit; verification PASS/FAIL/BLOCKED/NOT_RUN separate; ACCEPT requires all required verification PASS; ACCEPT does not authorize merge/release | CT-036–045, CT-059–060, CT-182–184, CT-189 | DIRECT / DESIGN ADDED | Exact artifact verdict, required verification aggregation, BLOCKED/NOT_RUN denial and merge/release separation cases are now specified; not executed. |
| Workflow contract §2 | Candidate, Task, Assignment, Authorization, Artifact, Handoff, Review, Verification and Diagnostic Evaluation are distinct records/state dimensions | CT-205 | DIRECT / DESIGN ADDED | CT-205 adds explicit record-type/state-dimension substitution tests; not executed. |
| Workflow contract §3 | Candidate qualification requires two separate current assessments, explicit agreement, active objective, evidence/uncertainty and duplicate/overlap checks; disagreement does not qualify | CT-165–167 | DIRECT / DESIGN ADDED | Bilateral assessment names the two configured Candidate agents, not later Task role slots; disagreement, freshness, duplicate/overlap and active-objective cases added; not executed. |
| Workflow contract §3 | Promotion requires separate priority/eligibility process; rejection, deferral and withdrawal preserve reasons/history | CT-168–170, CT-212 | DIRECT + HOST EXTENSION / DESIGN ADDED | Canonical priority/eligibility and disposition cases remain distinct; CT-212 adds proposed exact qualified-set and queue-policy snapshot binding; not executed. |
| Candidate round integrity, retries and release / Orville static assessment §10.2–10.8 | One vote per assessor/round; idempotency digest binding; same Candidate/evidence/phase/pair epoch; stale-round race; atomic release; priority snapshot; output projection; facade/raw-store separation | CT-207–216 | HOST EXTENSION / DESIGN ADDED; disclosure fields OWNER-RESERVED | Eight explicit adversarial cases now trace the proposed round and capability invariants. CT-213 checks the adopted field matrix only; rationale confidentiality/release semantics remain Owner-reserved. No execution evidence. |
| Workflow contract §4 | Task creation, selection, assignment, activation and each lifecycle transition require specified guards; transitions are atomic and cannot be caller-set directly | CT-006–008, CT-015–017, CT-044–045, CT-056–058, CT-171–178 | DIRECT / DESIGN ADDED | Full table-driven transition graph, atomic races, exact guards and lifecycle history cases are now specified; not executed. |
| Workflow contract §4 | Exactly one Implementer and one Reviewer; authenticated identities and task roles; Implementer accepts before activation | CT-006–008, CT-045, CT-173–174 | DIRECT / DESIGN ADDED | Missing/duplicate slots, incompatible principals, wrong-agent acceptance and activation-before-acceptance are now specified; not executed. |
| Workflow contract §4 | Handoff identifies immutable artifact/version, changed files, actual work, commands, outputs, environment, limitations and next action | CT-179–180 | DIRECT / DESIGN ADDED | Complete manifest and exact artifact verification cases added; not executed. |
| Workflow contract §4 | Review-to-rework requires reasoned REJECT; new artifact version starts new review cycle; preserve old records | CT-182, CT-188 | DIRECT / DESIGN ADDED | Verdict binding and new-artifact/full-cycle vs same-artifact/affected-reassessment cases added; not executed. |
| Workflow contract §4 | Review acceptance requires Stage 1 and Stage 2, reasoned ACCEPT for exact artifact, every required verification PASS and no unresolved blocker | CT-039–045, CT-059–060, CT-182–184, CT-189 | DIRECT / DESIGN ADDED | Integrated verdict, artifact, verification and blocker conditions are now specified; not executed. |
| Workflow contract §4 | Block/recover, defer, cancel, complete and reopen preserve safe state, authority and history | CT-176–178 | DIRECT / DESIGN ADDED | Task lifecycle block/recover, defer/cancel/reopen and unresolved completion-authority cases added; not executed. |
| Workflow contract §5 | Identity authenticates independently; task role comes from assignment; action-specific authorization is separate and checked immediately before protected action | CT-001–008, CT-015–017, CT-056–058, CT-175, CT-178, CT-203–204 | DIRECT / DESIGN ADDED | Task-version-bound Owner authorization, unresolved decision denial and authoritative adoption/version cases are now specified; host enforcement remains unqualified. |
| Workflow contract §5 | Implementer/Reviewer role boundaries and diagnostic-control prohibition | CT-181, CT-201 | DIRECT / DESIGN ADDED | Reviewer source-write denial and diagnostic-control prohibition inventory added; actual host routes remain uninspected and tests unexecuted. |
| Workflow contract §6 | Review bound to one immutable artifact; prepare exact artifact, criteria and Stage 1 packet | CT-032, CT-036–037, CT-044, CT-185 | DIRECT / DESIGN ADDED | Acceptance criteria, policy, artifact and review-cycle digest binding is now specified; not executed. |
| Workflow contract §6 | Stage 1 limited to permitted artifact/technical context; implementation reasoning/history withheld; identity masked where feasible; actual visibility limits recorded | CT-032–035, CT-042–043, CT-186 | DIRECT / DESIGN ADDED | Full packet source/channel visibility inventory, canary and contamination evidence are now specified; not executed. |
| Workflow contract §6 | Preserve original findings, tests, limitations, packet hash and timestamp; never overwrite | CT-036–038, CT-187 | DIRECT / DESIGN ADDED | Original raw results, limitations, timestamp source, visibility limits and exact packet hash preservation are now specified; not executed. |
| Workflow contract §6 | Stage 2 only after Stage 1 preservation; exact permitted release recorded | CT-039–041, CT-190 | DIRECT / DESIGN ADDED | Release actor/time/authority/policy and exact released-context digest are now specified; not executed. |
| Workflow contract §6 | Reassess findings and record each material change/reason; new artifact repeats full cycle; same artifact/new evidence repeats only affected assessment | CT-188 | DIRECT / DESIGN ADDED | Explicitly distinguishes new artifact full cycle from same-artifact affected reassessment; not executed. |
| Workflow contract §6 | Contamination invalidates blind claims; BLOCKED is incomplete, not REJECT; BLOCKED/NOT_RUN cannot support unconditional ACCEPT | CT-186, CT-189 | DIRECT / DESIGN ADDED | Visibility-channel contamination and BLOCKED-vs-REJECT/ACCEPT denial cases added; not executed. |
| Workflow contract §7 | Events contain required actor/role, timestamps, versions, transition, authorization, evidence hashes, correlation/causation, idempotency and runtime metadata | CT-191, CT-195 | DIRECT / DESIGN ADDED | Event schema, timestamp provenance, correlation/causation and idempotency validation cases added; not executed. |
| Workflow contract §7 | Atomically check expected version, permissions/guards, append event and update state; concurrent conflicting transitions cannot both commit | CT-172, CT-194 | DIRECT / DESIGN ADDED | Lifecycle transition race and event/state crash atomicity cases added; not executed. |
| Workflow contract §7 | Evidence reference is not proof that evidence exists or is authentic | CT-192–193 | DIRECT / DESIGN ADDED | Evidence resolution, source authenticity and content-hash recomputation cases added; not executed. |
| Workflow contract §8 | Gate is a precondition at each covered application response/action boundary; Gate PASS is never sufficient authorization | CT-196–200, CT-206 | DIRECT / DESIGN ADDED | Actual route inventory, positive/negative canonical validator integration, source freshness, exact quotation/header and per-response invocation cases added; deployment integration remains unqualified and unexecuted. |
| Workflow contract §9 | SQLite is single-host; Notion is not an atomic lock; inspect both runtimes, shared access, identity credentials and retry behavior before deployment choice | CT-020, CT-031, CT-046, CT-061–062, CT-143–144, CT-196 | DIRECT + HOST EXTENSION / DESIGN ADDED | Runtime/process/credential/entry-point inventory is now specified; no actual deployment inventory or runtime evidence exists. |
| Workflow contract §10 | Owner-reserved decisions remain unresolved and must not be filled by invented defaults | CT-178, CT-202–204 | OWNER-RESERVED / DESIGN ADDED | Decision inventory, unresolved-decision denial and authoritative adoption/version tests added; no Owner decision is adopted by this proposal. |
| Workflow contract §11 | Reject invalid Candidate/Task/review transitions, preserve blocked/recovery/rework/deferred/cancelled/reopened history, prevent conflicting concurrent updates | CT-165–178, CT-182–189, CT-194–195 | DIRECT / DESIGN ADDED | Broad lifecycle state, history and concurrency cases now exist in design; no execution evidence. |

## 3. Previously missing test groups now represented in the parent design

The following additions were identified by the initial audit and are now represented in the parent test design at CT-165–CT-204; CT-205–CT-206 add record-model and full Memory Gate snapshot coverage; CT-207–CT-216 add Candidate-specific HOST EXTENSION coverage. This is design coverage, not execution or acceptance.

### TG-A — Candidate lifecycle
- Bilateral assessment and explicit agreement by the two configured Candidate agents.
- Round uniqueness, idempotency binding, immutable Candidate/evidence/pair epoch binding, stale-round races and atomic release (CT-207–211).
- Priority qualified-set/queue-policy snapshot binding, projection boundary and raw-store capability separation (CT-212–214); confidentiality policy remains Owner-reserved.
- Disagreement, missing evidence and stale assessment do not qualify.
- Duplicate/overlap and active-objective checks.
- Separate priority agreement and eligibility evidence before promotion.
- Rejection, deferral, withdrawal and append-only history.

### TG-B — Task lifecycle and assignment
- Every allowed and forbidden transition in §4.
- Exactly one Implementer and Reviewer; authenticated identity and role-slot checks.
- Implementer acceptance before activation.
- Owner authorization bound to exact task version and consumed atomically.
- Block/recovery from recorded safe point; defer/cancel/reopen and history preservation.
- Completion authority remains blocked until Owner decision #3 is resolved.

### TG-C — Handoff and review verdict integrity
- Complete handoff manifest and exact artifact commit verification.
- Reviewer does not modify production source/permanent test suite.
- ACCEPT/REJECT bound to exact artifact and reasons.
- Required verification aggregation; BLOCKED/NOT_RUN denies unconditional ACCEPT.
- ACCEPT does not imply merge/release or completion.

### TG-D — Stage 1 repetition and evidence lifecycle
- Acceptance criteria and review-cycle digest binding.
- Exact visibility-limit record and clean-context proof.
- Original findings/tests/limitations/timestamp preservation.
- New artifact => new full cycle; same artifact/new evidence => only affected reassessment.
- BLOCKED remains incomplete, never silently converted to REJECT.
- Exact Stage 2 release record and audit evidence.

### TG-E — Event and evidence integrity
- Required event schema/provenance fields and clock source.
- Evidence reference resolution/authenticity and content hash verification.
- Atomic event + state transition across lifecycle operations.
- Event projection and restricted audit store remain separate.

### TG-F — Application Gate integration
- Inventory both actual AI application response/action entry points.
- Positive and negative canonical validator integration tests using independently trusted expected values.
- Missing/stale/conflicting authoritative files and validator-unavailable cases.
- MEMORY header exact content and source provenance.
- Demonstrate Gate is called at every covered boundary; CI-only validation is insufficient.

### TG-G — Diagnostics and reserved-decision control
- Prove agents cannot initiate, schedule, configure, suppress or control Central Diagnostics.
- Enumerate Owner-reserved decisions and deny dependent behavior while unresolved.
- Record the authority and version for every adopted decision.

## 4. Relationship to proposed host hardening

The following remain valuable HOST EXTENSION tests, not claims that the canonical contract explicitly specifies their implementation shape:

- signed capability format and cryptographic key rotation;
- independently resolved workload `sub` and stable agent mapping;
- workspace-scoped operation IDs and issuer-scoped JTI uniqueness;
- raw operation journal isolation;
- cache-key partitioning and side-channel parity;
- process/object-reference isolation and database credential separation;
- distributed replay, anti-rollback and failover semantics;
- complete Stage 1 seal signing authority and identity escrow architecture.

These extensions may be necessary to demonstrate the canonical outcomes in a selected deployment. The provider and host architecture must supply the concrete design and evidence.

## 5. Release and reporting rule

Until TG-A through TG-G are independently reviewed, implemented where adopted, and executed against a selected host:

- call CT-001–CT-216 a **216-case integrated trust, read-isolation, Stage 1 and canonical workflow test design**; do not imply the tests ran;
- do not call it complete coverage of the full canonical implementation contract;
- do not report any CT case as executed or passed without exact raw evidence;
- keep canonical SEI and adjacent repositories unchanged;
- keep implementation NO-GO while identity provider, trusted assignment, positive Gate integration, Owner decisions and host topology remain unqualified.

**Disposition: TRACEABILITY REVISION 002 / TG-A–TG-G AND RECORD/GATE SNAPSHOT CASES ADDED TO TEST DESIGN / EXECUTION AND INDEPENDENT ACCEPTANCE PENDING / NO IMPLEMENTATION AUTHORIZATION IMPLIED.**


## 6. Revision 002 — TG-A through TG-G coverage added

The parent unified conformance specification revision 002 included CT-001–CT-206 at proposal branch commit `141275443eabdc2046efdc3609ac8fd9ae564928`. The lifecycle expansion added:
- TG-A Candidate qualification, bilateral assessments, priority and disposition: CT-165–170; proposed round/retry/release/capability extensions: CT-207–216.
- TG-B Task lifecycle, assignment, role slots, Owner authorization, block/recovery and reopen: CT-171–178.
- TG-C complete handoff, Reviewer write boundary, verdict binding, verification aggregation and merge/release separation: CT-179–184.
- TG-D criteria/cycle binding, visibility inventory, immutable Stage 1 evidence, repetition rules, BLOCKED semantics and exact Stage 2 release: CT-185–190.
- TG-E event schema/provenance, evidence resolution/authenticity, atomicity and clock/idempotency: CT-191–195.
- TG-F actual application entry-point inventory and canonical Gate integration: CT-196–200, plus full authoritative snapshot retrieval CT-206.
- TG-G diagnostic-control prohibition and Owner-reserved decision inventory/enforcement: CT-201–204.
- Distinct canonical record-model/state dimensions: CT-205.

All additions are test design only. No canonical implementation, production host, Owner decision or positive Memory Gate integration is changed or qualified. The original CT-001–CT-062 audit findings remain preserved as the historical baseline; this revision updates the coverage map without claiming a pass.


## 7. Revision 003 — Candidate-specific round and capability traceability

Wilbur's independent re-review found TG-A partial at PR #3 comment 7948789900. The parent test specification's current CT-001–CT-216 revision is commit `eb7aab64a18e5be35d42b820afebe8db0904eb05`:
- CT-165 now identifies the two configured Candidate agents and explicitly prevents later Task Implementer/Reviewer slots from redefining Candidate assessors.
- CT-207 tests one submission per assessor per round, including different-key duplicate attempts.
- CT-208 tests idempotency key and canonical request-digest binding.
- CT-209 tests Candidate/evidence/phase/objective/pair/epoch/round binding.
- CT-210 tests evidence, objective, pair-epoch and round-close races in both commit orders.
- CT-211 tests atomic bilateral state release and concurrent read consistency; counterpart disclosure semantics remain Owner-reserved.
- CT-212 tests priority binding to exact qualified-set and queue-policy snapshots.
- CT-213 tests mutation receipt and alternate-surface projection against the adopted authorization matrix; rationale confidentiality assertions remain Owner-reserved.
- CT-214 tests facade-only agent construction and separation of raw-store/audit capability (initial architectural test).
- CT-215 defines the durable bilateral-release commit point, crash-before/after-commit recovery, idempotent acknowledgement-loss handling and snapshot-consistent reader oracle.
- CT-216 requires runtime proof of capability non-reachability across injection, containers, alternate routes, ambient credentials and process/storage boundaries; static dependency inspection alone is insufficient.

These eight cases are proposed HOST EXTENSION tests, not newly inferred canonical policy. No test has been executed and no implementation or production exposure is claimed. TG-A is now more explicitly specified, but remains unexecuted and subject to independent review.


## 8. Revision 004 — CT-215 storage and CT-216 capability-boundary design

Orville's concrete proposal is `proposals/SEIP-CANDIDATE-ROUND-RELEASE-STORAGE-AND-CAPABILITY-BOUNDARY-001.md` (proposal-only; current PR #3 branch).

- **CT-215 / HOST EXTENSION:** the bounded single-host reference uses SQLite WAL, `synchronous=FULL`, and one `BEGIN IMMEDIATE` transaction. Durable COMMIT of the second submission, release row, conditional round transition, unique event and optional outbox is the release linearization point. The design specifies uniqueness/idempotency, pre-commit rollback, post-commit acknowledgement-loss recovery and fresh/long-lived snapshot behavior.
- **CT-216 / HOST EXTENSION:** proposed topology separates agent runtime, Candidate persistence service and audit reader into distinct process/service identities. The agent has no database/WAL/SHM access or audit credential; the audit reader has a separate read-only authority. OS/container ACLs and network rules, not facade convention, must enforce non-reachability.
- **Evidence status:** both remain DESIGN / NOT EXECUTED. The inspected source does not identify an actual host, database deployment/filesystem, workload identity provider, process topology or audit service. CT-215 filesystem durability and CT-216 deployed non-reachability are therefore BLOCKED pending provider/Owner selection and exact deployment evidence.

These proposals do not adopt counterpart-rationale confidentiality or any other Owner-reserved disclosure policy. They do not change canonical SEI requirements or claim implementation/production conformance.


## 9. Revision 005 — CT-215 acknowledgement-loss retry ordering

Wilbur's independent review found a deterministic ordering contradiction in the first CT-215 design: the transaction checked that the round was OPEN before resolving the idempotency key. A successful release changes the round to RECONCILIATION_READY, so an acknowledgement-loss retry would be rejected before reaching the stored receipt.

The proposal and CT-215 oracle now require:
- authenticate the same assessor first;
- resolve `(round_id, assessor_id, idempotency_key)` and compare the canonical digest **before** OPEN/current-version preconditions;
- same key/digest returns the exact durable receipt and release ID under the current receipt-projection policy;
- same key/changed digest conflicts;
- only a new key proceeds to OPEN/current pinned-version checks; the unique round/assessor constraint prevents a second vote.

CT-216 was also refined after Wilbur's WAL/SHM observation: the separate audit reader uses a dedicated authenticated audit RPC/export by default, rather than assuming it can open live SQLite WAL/SHM files read-only. Any direct live-WAL access must be proven for the exact SQLite version and filesystem.

Current parent spec row and detailed proposal are updated on the PR #3 branch. These are design corrections only; CT-215/216 remain DESIGN / NOT EXECUTED, and deployed storage/host qualification remains BLOCKED.
