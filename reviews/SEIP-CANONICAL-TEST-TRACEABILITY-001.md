# Canonical-to-Test Traceability and Coverage Gap Register 001

**ID:** SEIP-CANONICAL-TEST-TRACEABILITY-001  
**Status:** DESIGN AUDIT / NOT ADOPTED / TESTS NOT EXECUTED  
**Scope:** SEI-perposal only  
**Canonical baseline:** `eagleofthunderbolt-del/SEI@3fef0d93d0438209a50f014eb65cf5cddd349c1c`  
**Inputs:** `AGENTS.md`, `docs/WORKFLOW-IMPLEMENTATION-CONTRACT.md`, `proposals/SEIP-UNIFIED-THREAT-MODEL-CONFORMANCE-001.md`, `proposals/SEIP-UNIFIED-CONFORMANCE-TEST-SPEC-001.md`  
**Disposition:** Existing 62-case specification has meaningful coverage, but is not a complete test map for the full canonical implementation contract.

## 1. Purpose and classification

This register maps canonical requirements to the current CT-001–CT-062 test design. It distinguishes:

- **DIRECT:** the canonical source explicitly requires the behavior.
- **HOST EXTENSION:** a proposed security/control implementation that supports the canonical requirement but is not itself stated as a canonical requirement.
- **OWNER-RESERVED:** requires a decision expressly reserved to the Owner.
- **GAP:** no adequate test currently exists in CT-001–CT-062.
- **PARTIAL:** related cases exist but do not establish the complete requirement.

A test may support more than one requirement. Mapping a requirement to a test does not mean the test ran, passed, or proves deployed enforcement.

## 2. Traceability matrix

| Canonical source | Requirement | Existing tests | Classification | Coverage assessment |
|---|---|---|---|---|
| AGENTS.md, Memory Gate steps 1–4 | Obtain active task and task-specific role, authenticated identity, and authoritative decisions/state/failed snapshot; preserve commit, inventory, hashes and retrieval time | CT-001–008, CT-005 | DIRECT / PARTIAL | Identity and resolver spoofing are covered conceptually. No test validates complete source retrieval, snapshot inventory, hashes, retrieval timestamp or consistency across the three authoritative files. |
| AGENTS.md, Memory Gate steps 5–8 | Preserve exact quotations, create event-specific manifest, invoke canonical validator with independently trusted expected values, include validated MEMORY header | CT-009–014 | DIRECT / PARTIAL | Gate missing/wrong/stale cases exist. Missing tests for exact quotation validation, manifest schema/provenance, invocation of the canonical validator implementation, header completeness and output binding. |
| AGENTS.md, fail-closed rules | Missing/invalid header blocks dependent work; unavailable is not NONE; conflict blocks; no fabricated evidence; unverified Gate disclosed; rerun after stale source | CT-009–012 | DIRECT / PARTIAL | Fail-closed outcomes are represented. No explicit UNAVAILABLE-vs-NONE, conflict-resolution, fabricated quotation/hash, validator-unavailable, or source-change freshness tests. |
| AGENTS.md, role and handoff rules | Task-specific roles; one Implementer; Reviewer does not edit production source/permanent tests; exact immutable handoff and receiver verification | CT-006–008, CT-021, CT-045 | DIRECT / PARTIAL | Assignment and route controls are represented. Missing end-to-end handoff completeness, exact commit verification, changed-file manifest, commands/raw outputs/environment/limitations/next-action checks, and Reviewer write-denial tests. |
| AGENTS.md, formal review and verification | ACCEPT/REJECT tied to exact commit; verification PASS/FAIL/BLOCKED/NOT_RUN separate; ACCEPT requires all required verification PASS; ACCEPT does not authorize merge/release | CT-036–045, CT-059–060 | DIRECT / PARTIAL | Stage 1/2 and some state semantics covered. Missing explicit verdict-to-exact-commit binding, complete verification aggregation, blocked/not-run acceptance denial, and merge/release separation tests. |
| Workflow contract §2 | Candidate, Task, Assignment, Authorization, Artifact, Handoff, Review, Verification and Diagnostic Evaluation are distinct records/state dimensions | None directly | DIRECT / GAP | CT-046 onward concerns operation journals, not the full workflow record model. No type-confusion or cross-state-dimension test suite. |
| Workflow contract §3 | Candidate qualification requires two separate current assessments, explicit agreement, active objective, evidence/uncertainty and duplicate/overlap checks; disagreement does not qualify | None directly | DIRECT / GAP | Candidate qualification and bilateral agreement are absent from CT-001–062. |
| Workflow contract §3 | Promotion requires separate priority/eligibility process; rejection, deferral and withdrawal preserve reasons/history | None directly | DIRECT / GAP | No promotion, eligibility, priority agreement, rejection, deferral, withdrawal or history-preservation cases. |
| Workflow contract §4 | Task creation, selection, assignment, activation and each lifecycle transition require specified guards; transitions are atomic and cannot be caller-set directly | CT-006–008, CT-015–017, CT-044–045, CT-056–058 | DIRECT / PARTIAL | Identity, authorization and stale-state themes are present. No full transition graph coverage, illegal-transition matrix, exact guard assertions, atomic version race for all transitions or state-history checks. |
| Workflow contract §4 | Exactly one Implementer and one Reviewer; authenticated identities and task roles; Implementer accepts before activation | CT-006–008, CT-045 | DIRECT / PARTIAL | Role mismatch and some independence checks exist. Missing duplicate-slot, missing-slot, same-principal incompatible assignment, acceptance-by-wrong-agent and activation-before-acceptance cases. |
| Workflow contract §4 | Handoff identifies immutable artifact/version, changed files, actual work, commands, outputs, environment, limitations and next action | None directly | DIRECT / GAP | CT-032 and CT-044 test Stage 1 packet/artifact binding, not the complete Implementer handoff contract. |
| Workflow contract §4 | Review-to-rework requires reasoned REJECT; new artifact version starts new review cycle; preserve old records | CT-038, CT-044 | DIRECT / PARTIAL | Append-only preservation and artifact version changes are tested, but REJECT-to-rework, new cycle linkage and retained prior findings are not fully asserted. |
| Workflow contract §4 | Review acceptance requires Stage 1 and Stage 2, reasoned ACCEPT for exact artifact, every required verification PASS and no unresolved blocker | CT-039–045, CT-059–060 | DIRECT / PARTIAL | Stage sequencing and some outcome distinctions exist. Missing a single integrated acceptance predicate across all required evidence and blocker state. |
| Workflow contract §4 | Block/recover, defer, cancel, complete and reopen preserve safe state, authority and history | CT-056–060 | DIRECT / PARTIAL | Dispatch/recovery state cases are not a substitute for Task lifecycle block/recovery, defer, cancel, completion authority or reopen cycle tests. |
| Workflow contract §5 | Identity authenticates independently; task role comes from assignment; action-specific authorization is separate and checked immediately before protected action | CT-001–008, CT-015–017, CT-056–058 | DIRECT / PARTIAL | Core separation is present. Need explicit task/project/objective binding, conditions, expected state, expiry/revocation, single-use and immediate-before-action tests across each protected workflow transition. |
| Workflow contract §5 | Implementer/Reviewer role boundaries and diagnostic-control prohibition | CT-020–021, CT-031, CT-045 | DIRECT / GAP | No test enumerates diagnostic control surfaces or proves neither agent can initiate, schedule, configure, suppress or control Central Diagnostics. |
| Workflow contract §6 | Review bound to one immutable artifact; prepare exact artifact, criteria and Stage 1 packet | CT-032, CT-036–037, CT-044 | DIRECT / PARTIAL | Artifact and packet digests are present, but explicit acceptance-criteria binding and exact review-cycle linkage need assertions. |
| Workflow contract §6 | Stage 1 limited to permitted artifact/technical context; implementation reasoning/history withheld; identity masked where feasible; actual visibility limits recorded | CT-032–035, CT-042–043 | DIRECT / PARTIAL | Main confidentiality/contamination themes are covered. Need explicit visibility inventory, packet source allowlist provenance and verification of all channels, not only DTO/event samples. |
| Workflow contract §6 | Preserve original findings, tests, limitations, packet hash and timestamp; never overwrite | CT-036–038 | DIRECT / PARTIAL | Seal and append-only correction tests are specified. Must explicitly bind original raw tests/results, timestamp source, reviewer visibility limitations and exact packet hash. |
| Workflow contract §6 | Stage 2 only after Stage 1 preservation; exact permitted release recorded | CT-039–041 | DIRECT / PARTIAL | Sequencing and exact bundle items are covered; explicit canonical record of release time, actor, policy basis and exact released context digest should be asserted. |
| Workflow contract §6 | Reassess findings and record each material change/reason; new artifact repeats full cycle; same artifact/new evidence repeats only affected assessment | CT-038, CT-044 | DIRECT / GAP | No test distinguishes new artifact cycle from same-artifact/new-evidence partial reassessment and verifies prior findings remain unchanged. |
| Workflow contract §6 | Contamination invalidates blind claims; BLOCKED is incomplete, not REJECT; BLOCKED/NOT_RUN cannot support unconditional ACCEPT | CT-042–043, CT-059 | DIRECT / PARTIAL | Contamination is covered. Missing verdict-state tests for BLOCKED vs REJECT and explicit ACCEPT denial when any required verification is BLOCKED/NOT_RUN. |
| Workflow contract §7 | Events contain required actor/role, timestamps, versions, transition, authorization, evidence hashes, correlation/causation, idempotency and runtime metadata | CT-023–027, CT-030 | DIRECT / PARTIAL | Event confidentiality and side channels are covered. No schema-completeness, provenance, clock-source, correlation/causation or idempotency metadata validation suite. |
| Workflow contract §7 | Atomically check expected version, permissions/guards, append event and update state; concurrent conflicting transitions cannot both commit | CT-046, CT-049, CT-056–058 | DIRECT / PARTIAL | Operation and dispatch races are covered, not the full state-transition transaction contract across EventStore lifecycle methods. |
| Workflow contract §7 | Evidence reference is not proof that evidence exists or is authentic | CT-050–052 | DIRECT / GAP | Digest and provenance cases are partial. No generic evidence-reference resolution, content retrieval, authenticity, source identity or hash recomputation test for workflow evidence. |
| Workflow contract §8 | Gate is a precondition at each covered application response/action boundary; Gate PASS is never sufficient authorization | CT-009–014 | DIRECT / PARTIAL | Logical distinction is explicit. No complete inventory and invocation test for both actual AI application entry points; no end-to-end per-response boundary proof. |
| Workflow contract §9 | SQLite is single-host; Notion is not an atomic lock; inspect both runtimes, shared access, identity credentials and retry behavior before deployment choice | CT-020, CT-031, CT-046, CT-061–062 | DIRECT + HOST EXTENSION / PARTIAL | Topology and distributed persistence themes are covered, but no deployment inventory or runtime evidence exists. |
| Workflow contract §10 | Owner-reserved decisions remain unresolved and must not be filled by invented defaults | CT-015–017, CT-034, CT-040 | OWNER-RESERVED / PARTIAL | Some action and visibility decisions are represented. Need a decision-register test that blocks dependent behavior until each applicable reserved decision has an authoritative recorded disposition. |
| Workflow contract §11 | Reject invalid Candidate/Task/review transitions, preserve blocked/recovery/rework/deferred/cancelled/reopened history, prevent conflicting concurrent updates | CT-038, CT-044, CT-046–049, CT-056–062 | DIRECT / GAP | Existing cases focus on identity/read isolation and operation flow. Broad workflow lifecycle acceptance remains untested. |

## 3. Highest-priority missing test groups

The following additions are required before describing the test specification as complete against the entire frozen implementation contract:

### TG-A — Candidate lifecycle
- Bilateral assessment and explicit agreement.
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

Until TG-A through TG-G are added or explicitly scoped out by an authoritative decision:

- call CT-001–CT-062 a **62-case trust, read-isolation and Stage 1-focused test design**;
- do not call it complete coverage of the full canonical implementation contract;
- do not report any CT case as executed or passed without exact raw evidence;
- keep canonical SEI and adjacent repositories unchanged;
- keep implementation NO-GO while identity provider, trusted assignment, positive Gate integration, Owner decisions and host topology remain unqualified.

**Disposition: TRACEABILITY AUDIT COMPLETE / MATERIAL COVERAGE GAPS IDENTIFIED / ADDITIONAL TEST DESIGN REQUIRED / NO IMPLEMENTATION AUTHORIZATION IMPLIED.**
