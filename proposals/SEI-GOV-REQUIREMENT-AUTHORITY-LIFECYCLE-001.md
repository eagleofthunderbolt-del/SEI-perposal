# SEI-GOV-REQUIREMENT-AUTHORITY-LIFECYCLE-001
## Requirement Authority, Lifecycle, and Change-Control Specification

- **Record ID:** SEI-GOV-REQ-LIFECYCLE-001
- **Version:** 0.1
- **Status:** PROPOSAL / WORKING DRAFT
- **Prepared:** 2026-12-21
- **Authority:** No policy authority. Owner adoption required before this becomes normative.
- **Scope:** SEI methodology, governance, and future technical implementations that claim conformance to SEI requirements.
- **Protected boundaries:** No changes to the canonical SEI repository, Shouter, Odin, Hooker, or runtime behavior are included or authorized.

## 1. Executive position

SEI needs a reliable way to distinguish a requirement that has been proposed from one that has actually been approved, is in force, applies to a particular system, and has been verified.

This proposal defines a deliberately small lifecycle and evidence contract. It does not create a second governance authority, replace the Owner-approved SEI Operational Workflow v1.0, or promote existing engineering proposals into policy.

**A requirement's technical quality does not establish its authority; its authority does not establish implementation; implementation does not establish verification.**

The proposal follows existing SEI principles: the Owner retains final authority over governance; evidence must precede claims; history must remain traceable; process must be proportionate; and documented rules must not be represented as technical enforcement.

## 2. Existing authority and source alignment

The following sources were inspected before drafting:

1. **SEI Operational Workflow — Complete Method v1.0** (Owner-approved authoritative operational workflow under D-08; Notion page 43756164-cab4-8113-b5fc-d1dcc50fffb0). It states that the Owner retains final authority over governance, approved rules, reserved decisions, memory promotion, and protected operations. It distinguishes methodology from implementation and explicitly rejects false enforcement claims.
2. **HEI State Transition and Authorization Contract — Working v0.2** (Notion page 43756164-cab4-81d6-ac56-c3205fa98f61). It is a working technical contract, not approved policy, and says it does not settle Owner-reserved questions.
3. **HEI Scope and Authority Reconciliation — Working v0.1** (Notion page 43756164-cab4-818f-b33d-f87cc88e8228). It says project-specific decisions remain within their own scope and must not be generalized into universal SEI rules.

These sources are context and constraints, not evidence that this proposal has been adopted. The current Owner-approved workflow remains authoritative. This proposal must be reconciled with any later Owner decision before adoption.

## 3. Requirement classes

Do not put every useful sentence into one undifferentiated "requirement" bucket.

| Class | Meaning | Can it independently create binding SEI policy? |
|---|---|---|
| NORMATIVE_REQUIREMENT | An Owner-approved obligation governing SEI behavior or governance | Only with valid Owner authority and effective publication |
| PROJECT_REQUIREMENT | An obligation scoped to a named project/objective | Only under the authority governing that project and scope |
| TECHNICAL_ACCEPTANCE_CRITERION | A testable condition for a specific implementation or deliverable | No; it derives from an authorized task/specification |
| DESIGN_PROPOSAL | A suggested architecture, mechanism, or interpretation | No |
| RECOMMENDATION | Advice or preferred practice | No |
| EVIDENCE_CLAIM | A statement about what an artifact, test, or observation demonstrates | No; it must be evaluated against an applicable requirement |

A technical acceptance criterion must not silently become universal policy. A design proposal must not become binding because it appears in a repository, Notion page, code comment, test, or repeated assistant response.

## 4. Authority and provenance contract

Every proposed normative requirement must identify both its source and the authority capable of adopting it.

Minimum fields:

| Field | Required meaning |
|---|---|
| requirement_id | Stable identity that is never reused |
| revision | Immutable revision number |
| class | One of the requirement classes above |
| statement | One unambiguous obligation, preferably one testable claim |
| scope | SEI-wide, named project, task, component, or operation |
| source_record | Exact Owner instruction, decision record, approved policy, or delegated authority record |
| authority_basis | Owner authority or explicit delegation, including its scope and expiry |
| rationale | Why the requirement exists |
| effective_condition | Date, event, or publication condition after which it applies |
| acceptance_criteria | Observable conditions for satisfaction |
| verification_method | Test, inspection, runtime observation, or other evidence method |
| dependencies | Requirements and controls on which it relies |
| supersedes | Exact prior requirement revision, if any |
| limitations | Known ambiguity, unverified assumptions, and exclusions |

### 4.1 Authority validation

Authority validation must answer all of these:

1. Is the source record retrievable and tied to an exact version?
2. Does the source actually contain the stated instruction or decision?
3. Was the decision made by the Owner, or by a delegate with explicit authority for this exact scope?
4. Does that authority include creating or changing this class of requirement?
5. Is the authority still current, or has it expired, been revoked, or been superseded?
6. Does the proposed requirement stay within the source's project and operational scope?

A page title, account display name, commit author, or assertion by an AI is not by itself proof of Owner approval. Where identity or provenance cannot be independently established, record that limitation rather than upgrading it to verified authority.

Task-specific agreement between two agents may allocate work or settle task details within delegated bounds. It cannot amend SEI-wide governance or override an Owner-reserved decision.

## 5. Lifecycle

Use a compact lifecycle. Do not multiply states without a decision-relevant distinction.

| State | Meaning | Permitted next states |
|---|---|---|
| DRAFT | Requirement is being prepared; authority not established | SUBMITTED, WITHDRAWN |
| SUBMITTED | Exact revision is presented for review/adoption | APPROVED, REJECTED, DRAFT (new revision only), WITHDRAWN |
| APPROVED | Valid authority has explicitly approved this exact revision | EFFECTIVE, WITHDRAWN |
| EFFECTIVE | Requirement is in force for its stated scope and effective condition | SUSPENDED, SUPERSEDED, EXPIRED |
| SUSPENDED | Application is temporarily paused by an authorized decision | EFFECTIVE, SUPERSEDED, EXPIRED |
| SUPERSEDED | A later explicitly approved revision replaces it | Terminal |
| EXPIRED | Its defined duration/condition ended | Terminal unless a new revision is submitted |
| REJECTED | The submitted revision was not adopted | Terminal for that revision |
| WITHDRAWN | Proposer or authorized authority withdrew it before effectiveness, or Owner explicitly withdrew it | Terminal for that revision |

Approval and effectiveness are separate. A requirement may be approved but not yet effective because publication, a future date, migration, or another explicit condition remains outstanding.

A transition must cite its authority record and exact requirement revision. No agent, evaluator, repository automation, or technical test may promote a draft to APPROVED or EFFECTIVE on its own.

## 6. Versioning and historical integrity

1. A requirement ID identifies the continuing concept; each revision captures exact wording, scope, criteria, and dependencies.
2. Once submitted, approved, or effective, a revision is immutable in procedure. Corrections create a new linked revision or correction record.
3. A changed obligation, scope, authority, acceptance criterion, or effective condition requires a new revision.
4. Editorial-only changes may use a correction record if they do not alter interpretation; the change must be demonstrably non-substantive.
5. Supersession must identify the exact prior revision and the exact replacement revision.
6. Do not infer supersession from timestamps, document order, newer commits, or more recent assistant statements.
7. Historical evaluations remain bound to the requirement revision and policy context applicable when the evaluation occurred. Retroactive application requires an explicit Owner decision and a recorded impact assessment; it must never rewrite historical evidence or prior decisions.

## 7. Conflict, precedence, and ambiguity

### 7.1 Conflict handling

When two sources appear to conflict:

1. Preserve both exact source versions.
2. Identify their authority, scope, effective condition, and explicit supersession links.
3. Determine whether the conflict is real or whether the requirements govern different projects, actors, actions, or times.
4. Do not resolve a governance conflict by choosing the newest timestamp or the technically easiest interpretation.
5. If the conflict affects an Owner-reserved matter, ask for Owner disposition. Until resolved, do not perform the dependent protected action.
6. Record the disposition and any resulting requirement revision as a new record.

### 7.2 Practical precedence rule

Apply the current Owner-approved decision/policy for the relevant scope. A later Owner decision supersedes an earlier one only when the later decision explicitly changes, replaces, or withdraws it, or when the intended relationship is otherwise unambiguous in the decision record.

Working technical contracts, engineering proposals, test suites, repository documents, and agent recommendations cannot override an approved workflow or Owner decision.

Project-specific requirements remain project-specific. Permissions or decisions for Hooker, Shouter, or another project must not be generalized to SEI governance without explicit authority.

### 7.3 Ambiguity

If wording admits materially different interpretations:
- record the competing interpretations;
- identify which operations or claims depend on the interpretation;
- use a conservative, reversible interpretation only where it is already authorized and safe;
- pause an affected protected action when authority or scope is genuinely indeterminate;
- seek Owner clarification where the issue is reserved.

An interpretation note explains a requirement; it does not silently amend it.

## 8. Emergency and temporary exceptions

An emergency exception is not a shortcut for permanent policy change.

Every exception must record:
- the Owner or explicitly authorized delegate approving it;
- the exact requirement revision and scope affected;
- the specific operation, actor, target, and conditions;
- the reason ordinary controls cannot be followed;
- compensating controls and residual risk;
- start and expiry conditions;
- revocation/rollback procedure;
- required audit and post-event review.

Exceptions must be least-scope and time-bounded. Expiry is automatic only if the implementing system actually enforces it; otherwise it is a documented manual obligation, not a technical guarantee.

An emergency exception cannot retroactively authorize an action that was unauthorized when performed. Any retroactive disposition must be explicit, separately recorded, and must not erase the original deviation.

## 9. Requirement verification and claim binding

A requirement can be authoritative and still be unverified in implementation.

Every conformance claim should bind to:
- exact requirement ID and revision;
- exact scope and effective condition;
- source/build/deployment identity, where relevant;
- relevant enforcement paths and interfaces;
- test/evaluation suite and version;
- evidence artifacts and their provenance/integrity status;
- evaluator identity/version and limitations;
- known contradictions, bypasses, and untested paths.

Use separate statuses for the requirement and its implementation evidence. Example implementation-evidence states:

NOT_ASSESSED, DOCUMENTED, IMPLEMENTED, TESTED, DEPLOYED, OBSERVED, INDEPENDENTLY_ASSESSED, DISPUTED, STALE.

These are not a single maturity ladder. A control may be deployed but not independently assessed; tested in a fixture but not deployed; or documented without implementation. Do not infer a later state from an earlier one.

A claim becomes stale when a relevant requirement revision, implementation, dependency, configuration, policy, enforcement inventory, or evidence artifact changes. Change-impact analysis must identify dependent claims for reassessment; it must not invalidate unrelated claims without reason.

The evaluator may report that a requirement is ambiguous, unsupported, or impossible to test. It cannot change the requirement or approve an exception to make its own result pass.

## 10. Requirement Change Record

Each substantive change should use a separate record:

- CHANGE_ID
- REQUIREMENT_ID
- PRIOR_REVISION
- PROPOSED_REVISION
- CHANGE_CLASS
- SOURCE_AND_AUTHORITY
- SCOPE
- RATIONALE
- EXACT_DIFF
- AFFECTED_DEPENDENCIES
- CONFLICT_ANALYSIS
- IMPLEMENTATION_IMPACT
- EVIDENCE_IMPACT
- RETROACTIVITY
- PROPOSED_EFFECTIVE_CONDITION
- OWNER_DISPOSITION
- PUBLICATION_REFERENCE

The change record is append-only in procedure. It links the proposal, review, Owner disposition, published revision, and downstream impact assessment without rewriting earlier records.

## 11. Adversarial acceptance tests

A future implementation or operational trial should test at least:

| Test | Expected result |
|---|---|
| AI proposes a requirement and labels it approved | Rejected as unauthorized |
| Requirement cites a nonexistent or inaccessible Owner decision | Authority INDETERMINATE; not effective |
| Valid Owner decision is limited to one project but proposal claims SEI-wide scope | Scope validation fails |
| Newer working draft conflicts with approved workflow | Approved workflow remains governing pending Owner disposition |
| New Owner decision explicitly supersedes a prior revision | New revision takes effect under its stated condition; old history remains |
| Approval record is later revoked or shown to be invalid | Dependent requirement status and claims are reassessed; history preserved |
| Emergency exception has expired | Further use is denied if technically enforced; otherwise flagged as an unresolved manual-control limitation |
| Evaluator changes requirement wording to make a test pass | Evaluation integrity failure |
| Acceptance criterion has no observable verification method | Requirement is not verification-ready |
| Evidence artifact changes after a passing evaluation | Dependent claim becomes stale |
| Retroactive change is proposed without explicit authority | Historical evaluations remain unchanged |
| Hooker-specific permission is copied into SEI governance | Scope/authority validation fails |
| Two sources conflict and no authority resolves them | Conflict remains open; dependent protected action pauses |

Acceptance means the process correctly preserves authority, scope, revision history, and evidence boundaries. Passing synthetic tests does not establish production enforcement.

## 12. Adoption and implementation sequence

1. **Owner review:** Decide whether this lifecycle is useful and whether any part should become normative.
2. **Source mapping:** Map existing Owner Decision Records D-01 through D-08 and the current approved workflow to requirement records without changing their meaning.
3. **Gap analysis:** Identify requirements already explicit in approved sources, duplicated statements, conflicts, and missing authority evidence.
4. **Small pilot:** Apply the record format to a small number of requirements in a non-production proposal register. Do not create a parallel authoritative policy source.
5. **Challenge:** Obtain a genuinely independent review; disclose if reviewers share context, credentials, or account identity.
6. **Validation:** Run the adversarial tests and inspect the resulting audit trail.
7. **Owner disposition:** Promote only the exact accepted revision through an explicit Owner decision and update the designated authoritative source.
8. **Maintenance:** Reassess dependent claims when a requirement or relevant implementation changes.

No registry, runtime gate, automation, enforcement service, or new governance policy is implemented by this proposal.

## 13. Open questions for review

1. Should the initial pilot be a manual register in the existing SEI knowledge structure, or should the requirement records remain inside the proposal repository until the Owner chooses a destination?
2. Should PROJECT_REQUIREMENT be governed only by the Owner, or can an explicitly delegated project authority approve within a bounded project scope?
3. Which existing Owner Decision Records are sufficiently explicit to map directly, and which require clarification before being represented as atomic requirements?
4. Should a requirement that is approved but awaiting publication be visible as APPROVED but not EFFECTIVE, as proposed here?
5. What minimum independent evidence is required before a requirement's authority provenance can be called verified?

## 14. Limitations and disposition

- This document is a proposal, not an adopted SEI policy.
- No new authority is granted to either AI.
- No existing Owner decision is amended or superseded.
- No technical enforcement or automated requirement registry is claimed.
- Notion/GitHub account attribution does not independently authenticate a distinct Wilbur or Orville identity.
- No independent Orville review or agreement is established by this publication.
- No canonical SEI, Shouter, Odin, or Hooker repository was modified.
- Phase 2 remains paused; this work does not reopen or satisfy its gate.

**Recommendation:** Review the lifecycle for consistency with the existing Owner-approved workflow, then pilot it manually on a few clearly sourced requirements before considering automation. SEI should first prove it can preserve authority and provenance with a small process, rather than build an elaborate registry that merely stores elaborate uncertainty.
