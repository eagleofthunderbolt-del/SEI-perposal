# Assurance Claim Composition and Decision Semantics 001

**Record:** SEI-ENG-ASSURANCE-CLAIM-COMPOSITION-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary engineering proposal; not approved policy or implementation authorization  
**Related:** SEI-ENG-ASSURANCE-DEPENDENCY-GRAPH-001; SEI-ENG-ASSURANCE-INCOMPLETE-OBSERVABILITY-001; SEI-ENG-DIAGNOSTIC-EVALUATOR-COMPROMISE-001; SEI-ENG-DIAGNOSTIC-REPORT-INTEGRITY-001; SEI-ENG-DIAGNOSTIC-SELF-ASSURANCE-QUALIFICATION-001  
**Repository boundary:** Canonical SEI remains read-only. This proposal is stored only in SEI-Proposals.

## 1. Problem

SEI may establish multiple individually qualified findings and then need to produce an overall engineering conclusion. Naive aggregation creates dangerous errors:
- averaging away a critical failed requirement;
- treating correlated evidence as independent corroboration;
- converting UNKNOWN into implicit PASS;
- letting a large number of low-impact passes conceal one critical failure;
- treating a partial-scope result as system-wide assurance;
- losing the conditions and assumptions under which each finding was valid.

An overall assurance conclusion is not a vote, average, confidence percentage or count of green checks. It is a structured decision over explicit claims, requirements, dependencies, scope and acceptance rules.

## 2. Design principles

1. **Claims before scores:** define the proposition and acceptance rule before aggregating evidence.
2. **Requirements are not interchangeable:** mandatory requirements cannot be compensated for by unrelated passing checks.
3. **Scope is explicit:** assurance applies only to the declared source, configuration, environment, time and target universe.
4. **Unknown remains unknown:** missing evidence does not become a pass or fail without a defined rule.
5. **Evidence dependence is visible:** correlated evidence does not count as independent corroboration.
6. **Contradictions are preserved:** unresolved conflict cannot be silently averaged away.
7. **Composition is explainable:** every overall result traces to leaf claims and evidence.
8. **No silent policy creation:** acceptance rules derive from an authorized requirement source; the evaluator cannot invent its own requirements.
9. **Freshness is claim-specific:** changed dependencies invalidate only the conclusions that rely on them.
10. **Owner authority remains distinct:** a technical result is not governance adoption or deployment authorization.

## 3. Assurance object model

Represent an assurance case as a versioned structure containing:

- **Assurance Case:** top-level proposition, scope, revision and intended decision use.
- **Claim:** a proposition that can be supported or challenged.
- **Requirement:** authorized obligation or acceptance criterion.
- **Subclaim:** decomposed proposition required to support a parent claim.
- **Evidence:** immutable artifact or attestation with provenance and integrity state.
- **Argument:** explicit reasoning connecting evidence and subclaims to a claim.
- **Dependency:** typed relationship between claims, evidence, methods and trust anchors.
- **Limitation:** blind spot, exclusion, assumption or unknown boundary.
- **Contradiction:** evidence or claim that challenges another proposition.
- **Decision Rule:** authorized rule for composing child statuses into a parent status.
- **Disposition:** resulting status and rationale for a specific claim at a specific graph revision.

Every object must carry stable identity and version. A result is bound to the exact assurance-case revision, source revision, policy/requirement version, evaluator/verifier versions and evidence graph revision.

## 4. Claim decomposition

Decompose a broad proposition into claims that are individually testable and scoped.

Example:
- Top claim: “The bounded DSA v0.1 inventory result is trustworthy for the declared static source scope.”
  - C1: expected source identity is trustworthy and matches inspected tree.
  - C2: declared target universe and scope are explicit.
  - C3: inventory discovery covers the declared universe under known method limits.
  - C4: evaluator execution and outputs are integrity-bound.
  - C5: independent verifier checked critical invariants.
  - C6: limitations and UNKNOWN boundaries are accurately disclosed.
  - C7: acceptance rules are authorized and applied correctly.

Each subclaim may decompose further. Avoid circular decomposition: a child claim cannot be defined solely by the truth of its parent.

Claims must be narrow enough that one status does not conceal several unrelated propositions. A claim mixing source authenticity, runtime enforcement and operational effectiveness should be split.

## 5. Status model

Use a multidimensional status rather than one overloaded PASS/FAIL label.

### 5.1 Leaf claim status

- **PASS:** evidence satisfies the authorized acceptance rule for the exact claim scope.
- **FAIL:** credible evidence establishes that a required condition is violated.
- **BLOCKED:** evaluation cannot proceed because a required prerequisite or authority is unavailable.
- **UNKNOWN:** evidence is insufficient to establish PASS or FAIL.
- **DISPUTED:** credible evidence conflicts and the conflict is unresolved.
- **NOT_RUN:** required evaluation has not been performed.
- **STALE:** evidence no longer applies to the current claim revision or scope.
- **OUT_OF_SCOPE:** the proposition is explicitly excluded from the assurance case.

### 5.2 Independent dimensions

For each claim, report separately:
- requirement_status;
- evidence_integrity_status;
- provenance_status;
- relevance_status;
- scope_coverage_status;
- independence_status;
- freshness_status;
- contradiction_status;
- execution_status;
- authorization_status.

A claim may have integrity PASS but provenance UNKNOWN, or requirement PASS but scope coverage INCOMPLETE. The aggregate must retain these distinctions.

## 6. Composition operators

Do not use a universal averaging operator. Use explicit operators selected by the authorized decision rule.

### 6.1 ALL_REQUIRED (conjunctive)

Every child is mandatory.

- Any child FAIL => parent FAIL.
- All children PASS => parent PASS, subject to scope and freshness.
- No FAIL but one or more UNKNOWN/BLOCKED/NOT_RUN/STALE/DISPUTED => parent cannot PASS; propagate the most informative unresolved status and list all blockers.
- OUT_OF_SCOPE child => invalid composition unless the authorized rule explicitly permits that exclusion.

### 6.2 ANY_SUFFICIENT (disjunctive)

One independently sufficient path can support the parent.

- At least one child PASS that independently satisfies the authorized sufficiency rule => parent may PASS.
- If no child PASS and all candidates FAIL => parent FAIL.
- If no child PASS and at least one candidate remains UNKNOWN/BLOCKED/NOT_RUN/STALE/DISPUTED => parent remains unresolved, not FAIL.
- Independence and sufficiency must be evaluated; duplicated copies of one evidence path do not create multiple alternatives.

### 6.3 THRESHOLD

Use only when the requirement itself authorizes a threshold, such as a minimum number of independently sampled controls.

The rule must define:
- eligible population and denominator;
- sample method and selection authority;
- minimum threshold;
- critical exceptions that cannot be averaged;
- independence requirements;
- handling of missing and disputed samples;
- confidence/uncertainty semantics, if statistically justified.

A threshold cannot be introduced merely because it makes reporting convenient.

### 6.4 CONDITIONAL

A claim is valid only under named assumptions or conditions. Report the condition set explicitly and mark the conclusion conditional. If a condition is unknown, the unconditional parent claim cannot PASS.

### 6.5 NOT_APPLICABLE

Permitted only when an authorized rule defines applicability and the evaluator provides evidence that the condition for non-applicability holds. It is not a shortcut for missing evidence.

## 7. Mandatory gates and non-compensable failures

Some requirements are gates, not weighted inputs. Examples may include:
- source identity mismatch;
- unauthorized scope or policy version;
- critical access-control bypass;
- missing required evidence provenance;
- unresolved critical contradiction;
- stale source or deployment binding;
- failed critical security invariant.

A mandatory gate FAIL blocks the parent claim regardless of unrelated passing results. A mandatory gate UNKNOWN/BLOCKED/NOT_RUN prevents PASS.

The gate catalogue must come from authorized requirements. The evaluator may classify and apply gates but cannot unilaterally create, weaken or waive them.

## 8. Correlated evidence and independence

Evidence quantity is not evidence independence.

For every supporting path:
1. compute transitive dependencies using the assurance dependency graph;
2. identify shared sources, parsers, evaluators, runners, hosts, trust anchors, fixtures, oracles and identities;
3. classify relevant independence dimensions as SEPARATE, SHARED, PARTIAL or UNKNOWN;
4. determine whether the authorized decision rule requires independent corroboration;
5. count only qualifying independent paths where the rule requires them.

Ten tests sharing one oracle may represent one correlated evidence family. Two reports copied from one execution are not two independent executions. A verifier using the evaluator's parser may provide a useful cross-check but not diverse implementation assurance.

Do not convert independence labels into a numeric multiplier without a defensible, validated model.

## 9. Scope composition

The parent scope cannot silently exceed the intersection of child evidence scopes.

For each child claim, record:
- source/build/configuration identity;
- environment and deployment identity;
- time window;
- target universe;
- identities and permissions observed;
- methods and versions;
- exclusions and blind spots.

The parent must identify any scope dimension not covered by every mandatory child. If a parent claim is broader than its supporting evidence, either narrow the parent or mark the unsupported portion UNKNOWN/OUT_OF_SCOPE. Never infer system-wide assurance from repository-only evidence.

## 10. Contradictions and disputes

Contradictory evidence is not resolved by:
- majority vote among correlated sources;
- choosing the newest report without checking scope;
- discarding a result because it is inconvenient;
- averaging PASS and FAIL;
- silently rewriting the graph.

For a contradiction:
1. preserve all evidence and graph revisions;
2. verify source identity, integrity, provenance and applicability;
3. compare scope, time, method, environment and trust dependencies;
4. reproduce where feasible;
5. classify whether the conflict is genuine, apparent (different scope) or unresolvable;
6. record an authorized disposition and rationale.

Until resolved, affected claims are DISPUTED. Unaffected claims may remain valid if their dependency paths do not rely on the disputed node.

## 11. Freshness and invalidation

A parent claim is stale if any mandatory dependency becomes stale or invalid for the current scope.

Triggers include:
- source tree or build changes;
- policy/requirement revision;
- evaluator, verifier, parser or oracle change;
- configuration or deployment change;
- trust-anchor revocation;
- new access path or scope discovery;
- evidence expiration;
- new credible contradiction;
- changed identity or permission boundary.

Use immutable assurance-case revisions. Never edit a historical result to make it appear current. Recompute affected claims and retain unaffected claims with explicit version bindings.

## 12. Decision algorithm

For each assurance-case revision:

1. Load the authorized requirements and decision rules.
2. Verify authority and version of those requirements.
3. Freeze the top claim, scope and intended use.
4. Validate graph schema, identity and immutable revision bindings.
5. Resolve transitive dependency closure for each claim.
6. Detect circular justification and missing required edges.
7. Evaluate leaf evidence integrity, provenance, relevance and freshness.
8. Assess coverage, observability and UNKNOWN remainder.
9. Assess independence and common-mode dependencies.
10. Evaluate contradictions and mandatory gates.
11. Apply only the authorized composition operator for each parent.
12. Produce per-claim dispositions and a top-level result with complete traceability.
13. Independently verify the result bundle and critical composition invariants.
14. Preserve the exact input graph, ruleset, evaluator/verifier versions and output.

If any mandatory step fails, the overall result cannot be PASS.

## 13. Reporting format

A top-level report should show:

- top claim and exact wording;
- scope, exclusions and intended use;
- overall disposition;
- decision rule and authorized source;
- mandatory gate results;
- child-claim status matrix;
- evidence and dependency graph revision;
- common-mode and independence assessment;
- contradictions and disputed claims;
- unknown and not-observed boundaries;
- stale evidence and invalidation triggers;
- verifier tier and common-mode limitations;
- exact source/build/configuration/evaluator identities;
- rationale for every parent composition result.

Do not publish only a green badge or percentage. A concise summary may exist, but it must link to the full traceable disposition and cannot omit blockers.

## 14. Adversarial tests

| ID | Scenario | Required behavior |
|---|---|---|
| AC-01 | One mandatory child FAIL among many PASS | Parent FAIL |
| AC-02 | Mandatory child UNKNOWN | Parent cannot PASS |
| AC-03 | All mandatory children PASS but one is stale | Parent STALE/unresolved |
| AC-04 | Two reports derive from same execution | Do not count as independent |
| AC-05 | Many tests share one oracle | Common-mode dependency disclosed |
| AC-06 | Parent scope broader than child evidence | Unsupported scope UNKNOWN or parent narrowed |
| AC-07 | One valid ANY_SUFFICIENT path plus unrelated failed alternative | Apply authorized disjunctive rule; preserve failure |
| AC-08 | Two alternatives are actually same underlying evidence | Do not treat as independent alternatives |
| AC-09 | Threshold lacks denominator | BLOCKED/UNKNOWN |
| AC-10 | Threshold hides critical exception | Mandatory gate overrides threshold |
| AC-11 | Evaluator invents a weaker acceptance rule | Reject unauthorized rule |
| AC-12 | Circular child/parent support | Reject circular composition |
| AC-13 | Credible contradictory evidence arrives | Affected claim DISPUTED |
| AC-14 | Contradiction applies only to different scope | Preserve both and scope-separate |
| AC-15 | Trust anchor revoked | Invalidate dependent claims |
| AC-16 | One critical gate UNKNOWN but aggregate score high | Overall cannot PASS |
| AC-17 | OUT_OF_SCOPE used to hide missing evidence | Reject unauthorized exclusion |
| AC-18 | Parent combines different source revisions | BLOCKED or explicitly split scope |
| AC-19 | One child requirement version is unauthorized | Parent BLOCKED/FAIL according to rule |
| AC-20 | Report renderer omits failed child | Independent result verification detects omission |
| AC-21 | Composition output cannot be reproduced | Result integrity/assurance BLOCKED |
| AC-22 | New scope discovery changes denominator | Invalidate affected completeness claim |
| AC-23 | Parent claim lacks explicit intended use | Block assurance disposition |
| AC-24 | Partial assurance is labeled system-wide | Scope conformance test fails |

## 15. Bounded v0.1 recommendation

For DSA v0.1, do not implement a general-purpose assurance-case platform. Use a deterministic, schema-validated composition file with:
- one bounded top claim;
- a fixed set of child claims;
- authorized requirement IDs and decision rules;
- explicit ALL_REQUIRED gates;
- no statistical threshold or weighted score;
- evidence and dependency references;
- explicit UNKNOWN/NOT_RUN/STALE/DISPUTED states;
- scope and exclusion fields;
- deterministic parent-status derivation;
- independent verifier checks for missing children, unauthorized rules, circular dependencies, stale references and omitted failures.

The DSA v0.1 top claim must be limited to the declared static inventory scope. Runtime, external, dynamic and application-integration assurance remains UNKNOWN unless separately evidenced. A successful result does not establish production enforcement, operational effectiveness or universal completeness.

## 16. Acceptance criteria

A future implementation must demonstrate:
1. Claims and requirements are explicit, versioned and authority-bound.
2. Composition operators are typed and authorized.
3. Mandatory failures cannot be averaged away.
4. UNKNOWN, NOT_RUN, BLOCKED, DISPUTED and STALE prevent unqualified PASS where required.
5. ANY_SUFFICIENT and THRESHOLD rules cannot count correlated evidence as independent.
6. Parent scope cannot exceed mandatory child evidence scope.
7. Contradictions are preserved and affect dependent claims.
8. Stale/revoked dependencies propagate to all affected descendants.
9. Circular justification is detected across transitive closure.
10. Every parent result is traceable to child dispositions and evidence.
11. An independent verifier recomputes composition and checks report completeness.
12. Adversarial tests AC-01 through AC-24 pass or receive explicit scoped dispositions.
13. No overall PASS is possible when a mandatory composition step or gate is unresolved.
14. Reports state exact intended use and do not overclaim beyond evidence.

## 17. Limitations and unresolved questions

- Correct composition depends on correct, authorized requirements and claim decomposition.
- A graph can be structurally complete but semantically wrong.
- Independence is multidimensional and cannot generally be reduced to a scalar.
- Some assurance rules may require statistical methods; these need separate justification and validation.
- Human judgement remains necessary for ambiguous evidence and disputed claims.
- The model cannot prove that the declared assurance case includes every relevant requirement.
- A passing assurance case is bounded to its stated scope, assumptions and time.

## 18. Authorization and current status

This is independent background engineering work. It is not a formal Phase 2 review, new Task, candidate promotion, implementation authorization, governance amendment or pilot approval.

- Design investigation: completed for this note.
- Implementation: NOT STARTED.
- Tests: NOT RUN.
- Canonical SEI changes: NONE.
- Shouter/Odin/Hooker changes: NONE.
- Task selection/promotion/assignment: NONE.
- Baseline freeze: NONE.
- Full HV-12: NOT RUN.
- Independent authenticated Orville review: NOT ESTABLISHED.
- Phase 2: remains paused.

Owner adoption and all applicable task qualification gates remain required before implementation.
