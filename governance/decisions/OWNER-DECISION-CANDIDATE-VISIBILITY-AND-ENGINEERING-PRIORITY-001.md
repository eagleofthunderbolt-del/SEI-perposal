# Owner Decision Brief — Candidate Visibility and Next Engineering Candidate

- **Task workspace:** SEI-perposal
- **Task:** SEIP-RESTART-001
- **Date:** 2026-12-21
- **Status:** decision brief; no task selection or implementation
- **Canonical SEI:** read-only

## 1. Decisions requested

Two questions should be resolved before selecting an engineering task:

1. What is the intended visibility policy for Candidate assessments?
2. Which bounded engineering concern should be prioritized once the Memory Gate and task prerequisites are genuinely satisfied?

This brief does not choose policy or create a Task.

## 2. Candidate assessment visibility

### Confirmed source behavior

At canonical SEI PR #4 head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`:

- `assess_candidate()` authenticates an agent and checks that the agent belongs to the Candidate's recorded pair.
- `record_priority_assessment()` performs corresponding agent and pair checks.
- Both mutation paths return `get_candidate(candidate_id)`.
- `get_candidate()` has no ActorContext parameter and returns all candidate assessment and priority assessment rows.
- `list_events()` has no ActorContext parameter and returns full event payloads.
- Candidate assessment event payloads include recommendation, rationale and evidence references; priority assessment events include rationale.
- The reference contract says two separate assessments and explicit agreement are required for qualification. It does not expressly state that Candidate assessments/rationales are confidential from the counterpart before both submissions.

### Policy options

| Option | Visibility | Benefits | Costs / risks |
|---|---|---|---|
| A. Immediate shared visibility | Both agents can see both assessments as soon as submitted | Simple; transparent; matches no explicit confidentiality rule | Later assessor can be influenced by earlier assessment; weakens independence as an experimental property |
| B. Private until both submit | Each agent sees own submission; shared view appears after both have submitted | Stronger independent assessment; clearer separation of independent judgment and discussion | Requires a precise policy for edits, retries, withdrawals, pair changes, failed submissions and release |
| C. Staged visibility | Recommendations or structured outcomes are shared at a defined point; rationales/evidence remain restricted or are shared selectively | Allows a balance between independent judgment and transparency | More complex access matrix; risks ambiguity unless every field and transition is specified |

### Decision detail needed

If B or C is selected, define separately whether the following are visible before and after the defined release event:

- recommendation / priority key;
- rationale;
- evidence references;
- assessor identity;
- submission timestamp;
- prior or superseded assessments;
- event-history payloads.

Also define who may access full audit records and whether the same visibility rule applies to Candidate qualification and priority assessment.

**No option is currently adopted by the source contract.** Until the Owner decides, hidden-until-bilateral-release behavior, a release state machine and rationale redaction must not be implemented as if they were existing requirements.

## 3. Candidate engineering concerns compared

### A. Candidate read authorization

**Evidence:** unscoped getter, mutation-return and event-list behavior confirmed at the exact PR #4 source head above.

**Assessment:** a real reference-store authorization-boundary concern if agents can reach these APIs outside a trusted host. Whether premature disclosure violates Candidate policy is unresolved. Whether a production caller can reach the methods is unknown.

**Minimum proof:** trace both application entry points to the store; demonstrate whether raw methods are reachable; define Owner-approved visibility; test every direct getter, mutation response, event response, serializer and error path with authenticated principals.

### B. Handoff artifact integrity

**Evidence:** at the same exact PR #4 head, `submit_handoff()` validates that `artifact_sha256` is syntactically a 64-character SHA-256 digest, stores the caller-supplied `artifact_ref` and digest, appends an event, then returns the handoff record. No artifact resolver or dedicated digest-verification interface is present in the inspected EventStore source. A generic Stage 1 host callback receives the stored reference and digest and could perform this check, but its production implementation is external and unknown. The workflow contract requires review to bind to one immutable artifact version and says the Reviewer verifies exact artifact identity.

**Assessment:** stronger direct contract-alignment concern than Candidate confidentiality because exact-artifact review is explicit. The EventStore itself does not prove that the supplied reference resolves to immutable content matching the supplied digest. A separate trusted host may perform that check, but no such verifier was identified in the connected repository inventory. Production exposure remains unknown.

**Minimum proof:** identify the artifact-reference scheme and trust owner; trace the handoff submission and Reviewer retrieval path; determine whether the host fetches the immutable object and independently recomputes the digest; test mismatched digest, mutable reference, missing object, wrong repository/commit, changed tree, and artifact substitution.

### Provisional ranking for further investigation

| Rank | Concern | Contract basis | Confidence in source finding | Production exposure |
|---:|---|---|---|---|
| 1 | Handoff artifact verification | Explicit exact immutable artifact / exact artifact identity review requirement | High: no verification in submit_handoff(); generic Stage 1 host callback exists, but its production behavior is unknown | Unknown |
| 2 | Candidate read authorization | Actor/task-role authorization architecture; Candidate visibility policy unresolved | High: raw API is unscoped; policy violation is not established | Unknown |
| 3 | Broader Task/Handoff/Review/event read isolation | Identity, role and Stage 1 visibility requirements | High for unscoped raw methods previously inspected; host reachability unknown | Unknown |

This is a technical investigation ranking, not a bilateral Candidate selection or task authorization.

## 4. Recommended next bounded investigation

Once the workflow prerequisites permit engineering activity, compare two possible task scopes:

- **Artifact-reference verification boundary:** define a trusted resolver/verifier contract and ensure handoff acceptance and review bind to the exact immutable object actually retrieved.
- **Actor-scoped read authorization:** trace and enforce role/task-scoped reads across the raw store and every application response path, after the Owner has defined Candidate visibility.

The first appears more directly anchored in explicit workflow requirements. The second may be more security-sensitive but depends on Owner policy and the actual host boundary. Neither is selected by this brief.

## 5. Current workflow status

- Canonical PR #4 remains draft/open/unmerged at head `3fef0d93d0438209a50f014eb65cf5cddd349c1c`.
- SEI-perposal PR #1 remains draft/open/unmerged.
- Latest observed fail-closed preflight job steps completed successfully; the overall run status had not yet returned a terminal conclusion at the time checked. This is not a Memory Gate pass.
- Memory Gate remains BLOCKED by absent independently trusted agent identity and task/role context.
- No separate authenticated Wilbur runtime has been established.
- No bilateral task agreement exists.
- No tests were run in this investigation cycle.
- No canonical SEI, Shouter, Odin or Hooker files were modified.


## 6. Source precision addendum — Stage 1 verifier interface

A deeper exact-source pass refines the artifact finding. `EventStore.__init__()` accepts an injected `stage1_access_verifier`. During Stage 1, the EventStore passes that callback an attestation containing the stored `artifact_ref` and `artifact_sha256`, along with the packet and isolation fields. Therefore it would be inaccurate to say that the EventStore has no verifier callback of any kind.

The callback is an external host integration point and could independently resolve the artifact and recompute its digest. Its production implementation was not found in the connected repository inventory. The test harness callback only checks that the artifact digest field is truthy; it does not fetch content or recompute the digest. The handoff submission method itself still performs only digest-format validation and does not resolve or verify artifact bytes.

The finding is therefore narrowed to: **the reference EventStore does not itself establish reference-to-content binding at handoff submission; a later Stage 1 host callback could establish it, but the inspected test callback does not and production callback behavior remains unknown.**

The dedicated proposal `proposals/SEIP-ARTIFACT-VERIFY-001.md` records source locations, trust-boundary options and proposed acceptance tests. No implementation or tests were run.
