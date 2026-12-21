# Adversarial Review — Assurance Role Independence and Authority Compatibility Matrix 001

- **Reviewed artifact:** `proposals/SEI-ENG-ASSURANCE-ROLE-INDEPENDENCE-AUTHORITY-COMPATIBILITY-001.md`
- **Source branch:** `main`
- **Source commit:** `ef0c6b108a9c97ac23f963787938eed26dd295b5`
- **Source blob SHA:** `550825cb4daad2dda7e458c17668635de7d7e5dd`
- **Review workspace:** `restart/memory-gate-preflight-001` in SEI-perposal
- **Review status:** Design challenge; not an independent authenticated Wilbur review, not Owner policy, not implementation authorization.
- **Method:** Static document review only. No tests or implementation run.

## Executive disposition

The proposal is a strong conceptual improvement: it separates identity, attribution, authority, competence, independence, integrity and correctness; treats independence as a vector; identifies ten dimensions; and rejects account-counting, model labels and weighted scores as substitutes for mandatory separation.

It is **not yet a closed, mechanically applicable compatibility contract**. Its largest gaps are incomplete role-pair coverage, ambiguity about what counts as a distinct accountable principal when two accounts share one controller, and the absence of a whole-assignment conflict analysis for people/principals holding several roles. These are design issues, not evidence that the proposal has been implemented incorrectly.

## Findings

### RIM-F01 — High: Unlisted role pairs have no explicit disposition

The catalogue defines 19 roles, which create 171 unordered distinct role pairs before considering self-pair conflicts. Section 6 lists only 24 pair rules. It does not say whether every omitted pair is P, C, X, G or NOT_ASSESSED.

Section 5 defines G as governance-defined and says absent an explicit rule, permission must not be inferred. But the text does not explicitly apply that rule to omitted rows. The presence of a compatibility matrix can therefore be misread as exhaustive when it is only a partial list.

**Required revision**
- State that the table is a partial set of explicit constraints, not a complete allowlist.
- Set every unlisted pair to NOT_ASSESSED or GOVERNANCE_DEFINED/BLOCKED until resolved; never default to P.
- Add an automated completeness check over the role catalogue, including self-pairs where relevant.
- Record why a pair is omitted and who may resolve it.

**Acceptance cases**
- Unknown role pair cannot authorize a consequential action.
- Adding a new role automatically invalidates completeness until its pair rules are reviewed.
- A matrix renderer distinguishes explicit P from absent/unassessed.

### RIM-F02 — High: “Different accountable principals” does not define operator independence

Section 7 requires different accountable principals for several mandatory separation gates. Section 8 correctly warns that two accounts may share one operator, session, prompt context, tool credentials or runtime, and says two accounts do not prove independent agents. RIAC-03 also says a shared operator defeats an independent-actor claim.

However, the mandatory gates do not define whether two distinct principals controlled by the same human/operator can satisfy the gate, or whether the required separation depends on the decision class. “Accountable principal” may mean a platform principal, an organization, a human operator, or a workload identity. These are not interchangeable.

**Required revision**
- Define principal, controller/operator, workload, application account, session, credential set and delegation chain as separate identity subjects.
- For each mandatory separation rule, state the minimum required identity and operator-independence dimensions.
- Where the same operator controls both principals, explicitly prohibit an independent-actor claim; decide separately whether any narrower technical verification claim remains permissible.
- Do not require organizational independence universally unless the relevant risk policy says so; make the threshold decision-specific and explicit.

**Acceptance cases**
- Two accounts under one operator cannot satisfy a rule that requires independent operators.
- Two workloads under one principal cannot satisfy distinct-principal separation.
- Two principals with a shared operator can receive only the narrowly supported claim, never a blanket independent-agent claim.
- Missing controller/operator evidence remains UNKNOWN, not implicitly distinct.

### RIM-F03 — High: Pairwise compatibility is insufficient for multi-role assignments

The proposal evaluates role pairs, but a participant can hold three or more roles. Pairwise conditional permissions can compose into a prohibited cycle or collapse the independence chain. Example: one principal authors fixtures and expected labels; a second reviews labels but also controls evaluation; a third assesses the result but delegates the verification step back to the first. Individual pair records may appear conditionally acceptable while the complete assurance chain is circular.

**Required revision**
- Evaluate the complete role-assignment set for the same assurance object, revision, proposition and time interval.
- Represent author/source/oracle/operator/assessor/verifier/disposition relationships as a dependency graph.
- Detect cycles, common controllers, shared credentials, shared data/oracles and delegated self-review paths.
- Require explicit analysis of the complete chain before a composite assurance claim.

**Acceptance cases**
- A three-role cycle is rejected even when each isolated pair has a conditional mitigation.
- A delegated verifier who routes approval to the implementation author is detected as a circular authority path.
- Reassigning one role creates a new epoch and recomputes the full graph.

### RIM-F04 — Medium: Conditional compatibility lacks a bounded mitigation contract

Section 5 says C requires disclosure, mitigation and independent review. It does not define what qualifies as adequate mitigation, who accepts residual risk, how the reviewer is selected, or what happens when the proposed independent reviewer shares the same source, operator or oracle.

**Required revision**
For every C entry, require:
- affected proposition and risk;
- required mitigation control and evidence;
- mitigation owner and independent challenger;
- residual-risk decision authority;
- expiry/reassessment trigger;
- explicit failure disposition if mitigation evidence is missing.

The reviewer of a mitigation must itself be checked against the role matrix and dependency graph. “Add another reviewer” is not a universal repair.

### RIM-F05 — Medium: The role catalogue and action table need explicit scope and lifecycle binding

The proposal says role assignments are bound to immutable IDs, delegation epochs and time intervals. It should make the role assignment's subject binding normative: task, assurance object, artifact revision, phase, permitted action, environment, audience and applicable policy version.

Without that binding, a valid role assignment for one task or artifact can be replayed as authority for another.

**Required revision**
- Define a canonical role-assignment record and versioned serialization.
- Bind role, principal, controller, task, object, revision, action, environment, policy version, issuer, validity interval, revocation epoch and delegation chain.
- Require authorization at action time and record both then-view and now-view.
- Define clock uncertainty and stale/revoked assignment behavior.

### RIM-F06 — Medium: Independence-vector aggregation needs explicit non-compensable rules per claim type

The proposal correctly rejects arithmetic compensation. It still leaves the composite disposition described as “claim- and decision-specific” without a table mapping claim classes to mandatory dimensions and allowed states.

**Required revision**
- Define claim profiles (for example: development feedback, test execution evidence, independent verification, audit, claim restoration, reliance authorization).
- For each profile, specify mandatory dimensions, acceptable statuses, evidence requirements and blocked/unknown behavior.
- Keep NOT_APPLICABLE_WITH_AUTHORITY tied to the exact authority record and scope.
- Do not allow a broad “independence supported” label when one mandatory dimension is UNKNOWN.

## Positive findings retained

1. The seven-way distinction among identity, attribution, authority, competence, independence, integrity and correctness is essential.
2. Independence as a vector is preferable to a single score.
3. The proposal correctly distinguishes technical access separation from procedural requests.
4. Prior access, authorship, shared dependencies and temporal revocation are explicitly considered.
5. The prohibition on self-verification of implementation, oracle, repair and enforcement is directionally sound.
6. Owner-reserved authority is not treated as delegable merely because a role label exists.
7. The proposal does not claim that current Orville/Wilbur labels prove distinct authenticated principals.

## Required next revision order

1. Resolve RIM-F01: closed-world default for unlisted pairs.
2. Resolve RIM-F02: define principal/controller/workload identity and mandatory separation thresholds.
3. Resolve RIM-F03: add whole-assignment dependency graph and cycle detection.
4. Define the C-class mitigation/acceptance contract.
5. Bind role assignments to exact task/object/revision/action/policy/time.
6. Add claim-profile-specific independence acceptance rules.

## Status and limitations

- Source reviewed from SEI-perposal `main`, exact commit and blob SHA recorded above.
- Review artifact is being recorded only in the Owner-authorized SEI-perposal restart branch.
- No changes to canonical SEI, Shouter, Odin, Hooker or connected applications.
- No tests run; no implementation started.
- Memory Gate remains BLOCKED for engineering execution.
- No independent Wilbur review, bilateral agreement, Owner adoption or policy change is claimed.
