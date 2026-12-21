# Denominator Authority and Cross-Inventory Reconciliation Contract

**Record:** SEI-ENG-ASSURANCE-DENOMINATOR-AUTHORITY-RECONCILIATION-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary integration proposal; not adopted policy or an active Task  
**Boundary:** Bounded research in SEI-Proposals only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

## 1. Finding

The requirement, policy, system-boundary, evidence-acquisition, claim-decomposition and dependency-graph proposals all require independently justified expected populations. They do not all mean the same population, and they must not be collapsed into one universal denominator.

The cross-proposal gap is the **authority and reconciliation contract between domain-specific denominators**. A graph may contain every item in its expected list while the requirement, policy or boundary inventory omitted an entire class. Conversely, an item may legitimately appear in one inventory and not another because their scopes differ. Counts and labels cannot resolve that distinction.

This proposal defines a Denominator Authority and Reconciliation Record (DARR) that preserves each domain's authority, scope, time, identity rules and evidence lineage while reconciling overlaps and dependencies.

## 2. Source proposals reconciled

This contract supplements:
- Requirement Integrity: Requirement Assurance Record (RAR), authoritative source inventory, semantic requirement denominator.
- Policy Source Completeness: Policy Source Inventory (PSI) and Policy Source Reconciliation Record (PSRR).
- Policy Discovery Independence: Independent Discovery Assurance Record (IDAR), multi-path discovery and common-mode analysis.
- System Boundary Completeness: System Boundary Assurance Record (SBAR), declared/observed/required/effective boundaries.
- Evidence Acquisition: Observation Contract and acquisition-completeness assessment.
- Evidence Sufficiency and Claim Composition: expected claim/subclaim denominator and non-compensable missing children.
- Dependency-Graph Completeness: DGCR expected node/edge populations and graph closure.

No source proposal is replaced. Their records remain authoritative only within their own declared purpose and adopted authority basis.

## 3. No universal denominator

Maintain separate, typed denominators:
- normative authority/source population;
- applicable requirement proposition population;
- policy source and policy-version population;
- system boundary/component/interface/dependency population;
- evidence-source and observation population;
- claim/subclaim and required-condition population;
- dependency-graph node and relationship population;
- enforcement-point and affected-reliance population.

Each denominator has its own scope, time, inclusion rules, identity semantics, authority and completeness evidence. A cross-domain DARR references these records; it does not merge them into a single count or assume one can substitute for another.

## 4. Authority ownership model

For each denominator element and each population rule, record:
1. **Domain authority:** the adopted source or role empowered to define the normative domain and its scope.
2. **Delegation:** exact delegated authority, limits, conditions, validity interval and revocation epoch.
3. **Inventory custodian:** who maintains or exports the candidate population; custody does not itself confer normative authority.
4. **Discovery operator:** who performs collection and under which principal/access/query scope.
5. **Reconciliation assessor:** who compares expected and observed populations.
6. **Oracle authority:** who establishes expected outcomes or seeded omissions independently of the evaluated inventory.
7. **Disposition authority:** who may approve exclusions, resolve ambiguity, accept residual unknowns or narrow a claim.

One actor may perform multiple roles only where the applicable governance permits it; role overlap and common-mode risks must be explicit. A technical evaluator cannot invent missing authority or approve its own exclusion.

Repository ownership, administrator status, file authorship, connector access, account visibility, number of reviewers or a successful retrieval do not independently establish normative authority.

## 5. Authority-to-inventory binding

Each domain record must bind:
- authority record ID and immutable revision;
- domain and claim scope;
- expected source/population classes and why each is expected;
- permitted exclusions and the authority that approved them;
- source custodians and discovery channels;
- access principal, permissions and query/filter scope;
- valid-time and observed-time boundaries;
- identity/alias rules and version;
- expected/observed population snapshots;
- independent oracle and reviewer lineage;
- unresolved, inaccessible, disputed and unknown items.

If the authority map itself is incomplete or disputed for a material domain, the corresponding denominator authority is UNKNOWN. A custodian list cannot bootstrap itself into an authoritative expected population.

## 6. Cross-domain reconciliation

DARR reconciles by stable identity and typed relationship, never by count alone.

For each pair of domain records, define:
- shared identity namespace or explicit crosswalk;
- whether an entity is expected to appear in both domains;
- permitted one-to-many and many-to-one mappings;
- temporal/version mapping;
- provenance for each mapping;
- unresolved alias, duplicate and conflict dispositions.

Examples:
- A requirement may reference a policy source, but it is not the policy source itself.
- A system component may implement several requirements; the relationship must be explicit.
- An evidence artifact may support a claim while being acquired from a system-boundary component; those are distinct edges.
- A graph node may represent a policy or evidence record, but its presence does not prove that the underlying domain inventory is complete.
- An enforcement point belongs in the relevant operational boundary and enforcement denominator; it cannot be assumed present because an authorization record names it.

Never force a one-to-one mapping where the underlying relationship is one-to-many, conditional or temporal.

## 7. Reconciliation dispositions

For each expected element and cross-domain relationship, use explicit states:
- MATCHED_WITH_AUTHORITY;
- EXPECTED_MISSING;
- OBSERVED_UNEXPECTED;
- MATCHED_WITH_SCOPE_DIFFERENCE;
- ALIAS_PENDING;
- DUPLICATE_CONFIRMED;
- INACCESSIBLE;
- NOT_QUERIED;
- DISPUTED;
- EXCLUDED_WITH_AUTHORITY;
- NOT_APPLICABLE_WITH_AUTHORITY;
- TEMPORALLY_UNALIGNED;
- UNKNOWN.

Counts are supporting diagnostics only. Equal counts do not prove equal populations; different counts do not by themselves prove an omission.

## 8. Completeness propagation

A domain denominator can be COMPLETE_WITHIN_SCOPE while a dependent cross-domain mapping remains UNKNOWN. Preserve both facts.

Rules:
1. A downstream graph cannot be more complete than a material upstream denominator on which its expected population depends.
2. A complete evidence acquisition contract does not prove the observation question or source perimeter was normatively correct.
3. A complete policy inventory does not prove requirement decomposition is complete.
4. A complete requirement inventory does not prove system boundary discovery is complete.
5. A complete system boundary does not prove all evidence and enforcement relationships were acquired.
6. A complete graph traversal cannot repair an incomplete graph denominator.
7. Unknown identity mapping or temporal alignment blocks claims that depend on the unresolved join.
8. An unresolved mandatory domain cannot be averaged away by complete unrelated domains.

A narrower claim may be supportable if the limitation is explicitly reflected in the claim scope and the omitted domain cannot affect that proposition under an authorized rationale. The evaluator may not narrow scope after seeing a failure merely to obtain PASS.

## 9. Temporal and version consistency

Each domain inventory records:
- normative valid time;
- source publication/effective revision;
- acquisition/observation time;
- assessment/evaluation time;
- decision and enforcement time where relevant.

Cross-domain joins must use compatible versions and time intervals. If a requirement maps to a policy version that was not effective for the evaluated period, do not silently join it to the current policy version. If the time mapping is uncertain, report TEMPORALLY_UNALIGNED or UNKNOWN.

A later-discovered source or alias creates an append-only reconciliation event and impact assessment. It does not overwrite historical denominator snapshots or imply that earlier assessors knew the newly discovered information.

## 10. Independence and common-mode controls

Independence is assessed across authority, source lineage, principal/access, discovery method, query/filter, oracle, evaluator and failure domain.

Two inventories are not independent merely because they have different owners, file names, tools or reviewers. If both inherit the same omitted source register, access restriction, taxonomy or identity crosswalk, record that common-mode dependency.

Where a material denominator has no independent authority or discovery basis:
- retain the observed population as a bounded observation;
- mark completeness UNKNOWN;
- prohibit universal absence or full-closure claims;
- disclose the exact common-mode limitation.

## 11. Adversarial validation cases

| ID | Scenario | Required behavior |
|---|---|---|
| DAR-01 | One universal denominator is used for every domain | Reject type/scope collapse |
| DAR-02 | Repository administrator is treated as policy authority | Reject authority inference |
| DAR-03 | Custodian export defines its own expected population | Denominator authority UNKNOWN |
| DAR-04 | Two reviewers inspect same incomplete list | No independent completeness claim |
| DAR-05 | Equal counts but different identities | Detect population mismatch |
| DAR-06 | One source maps to several requirements | Preserve one-to-many relation |
| DAR-07 | One requirement maps to multiple policy versions over time | Preserve temporal mapping |
| DAR-08 | Alias resolution collapses distinct records | Reject unsupported merge |
| DAR-09 | Duplicate records are counted as independent sources | Deduplicate identity; preserve occurrences |
| DAR-10 | Policy inventory complete but requirement denominator missing | Cross-domain completeness UNKNOWN |
| DAR-11 | Requirement denominator complete but boundary population unknown | Limit dependent claim |
| DAR-12 | Graph contains every supplied node but upstream source class omitted | DGCR completeness not PASS |
| DAR-13 | Evidence acquisition complete against incorrect observation question | Do not infer assurance completeness |
| DAR-14 | Enforcement point named in grant but absent from boundary inventory | Enforcement denominator unresolved |
| DAR-15 | Exclusion approved by unauthorized actor | Exclusion invalid |
| DAR-16 | Delegation expired before denominator approval | Reject approval authority |
| DAR-17 | Two discovery paths share same principal and filter | Record common-mode limitation |
| DAR-18 | Different tools query same restricted API scope | Do not claim access independence |
| DAR-19 | Cross-domain identity crosswalk is stale | Mark mapping temporally unaligned |
| DAR-20 | Counts reconcile but source revisions differ | Require version reconciliation |
| DAR-21 | Newly discovered source overwrites historical inventory | Preserve prior snapshot and append event |
| DAR-22 | Unknown item treated as out of scope | Reject unsupported exclusion |
| DAR-23 | Inaccessible source silently omitted | Preserve INACCESSIBLE/UNKNOWN |
| DAR-24 | Claim scope narrowed after failure without authority | Reject scope change |
| DAR-25 | One incomplete mandatory domain averaged with complete domains | Reject aggregate PASS |
| DAR-26 | Domain owner approves own exclusion despite prohibited role conflict | Require authorized independent disposition |
| DAR-27 | Oracle generated from evaluated inventory | Reject oracle independence |
| DAR-28 | Source population is time-varying but snapshot time absent | Completeness UNKNOWN |
| DAR-29 | Policy effective time inferred from file modification time | Reject temporal inference |
| DAR-30 | A graph edge is inferred solely from matching names | Require relationship evidence |
| DAR-31 | Same logical source appears in two repositories with divergent versions | Preserve conflict and authority resolution |
| DAR-32 | Requirement source includes an attachment/comment not enumerated | Source denominator incomplete |
| DAR-33 | System boundary excludes human approval path | Boundary gap remains |
| DAR-34 | Evidence collector's returned row count is treated as independent denominator | Reject |
| DAR-35 | Claim decomposition omits mandatory condition | Parent claim cannot be complete |
| DAR-36 | One domain is legitimately N/A with authority and scope basis | Permit bounded N/A |
| DAR-37 | N/A is used for unobserved domain | Reject |
| DAR-38 | Cross-domain join combines incompatible time intervals | Mark temporal mismatch |
| DAR-39 | Unknown cross-domain edge treated as no dependency | Propagate UNKNOWN |
| DAR-40 | Independent authority cannot be identified | No completeness PASS |
| DAR-41 | Different actor identities share one underlying control plane | Disclose common mode |
| DAR-42 | Population is sampled without authorized statistical basis | No deterministic completeness claim |
| DAR-43 | Reconciliation sees all IDs but ignores semantic class | Semantic completeness UNKNOWN |
| DAR-44 | Material denominator rule changes during evaluation | Pin revision; rerun assessment |
| DAR-45 | Delegation revoked but cached authority remains | Reject stale authority epoch |
| DAR-46 | Source is discovered after an earlier operational decision | Preserve then-view; create now-view impact |
| DAR-47 | Partial positive mapping is reported as global cross-domain closure | Reject overclaim |
| DAR-48 | Unresolved conflict is resolved by evaluator convenience | Preserve DISPUTED/UNKNOWN |
| DAR-49 | Complete source populations but missing cross-domain relationship population | DARR incomplete |
| DAR-50 | DARR itself is used as proof of its own authority/completeness | Require independent governance and review |

## 12. Bounded validation recommendation

If later authorized as a qualified Task, validate synthetic typed inventories and crosswalks with independent expected populations. Include missing classes, aliases, duplicates, one-to-many relations, inaccessible partitions, common-mode discovery, temporal misalignment, delegation expiry and unauthorized exclusions. Verify that completeness never propagates beyond its upstream prerequisites.

Synthetic validation demonstrates only deterministic behavior in the tested harness. It cannot establish actual Owner authority, legal applicability, live source completeness, independent identity, production boundary coverage or enforcement effectiveness.

## 13. Governance questions not answered here

Explicit governance is still needed to determine:
- who owns each normative domain and expected source perimeter;
- who may approve cross-domain identity mappings and exclusions;
- required reviewer independence by risk class;
- which unresolved domains block which classes of claim or reliance;
- which scope-narrowing decisions require Owner approval;
- retention and correction rules for historical population snapshots.

This proposal does not invent these authorities.

## 14. Status and limitations

- Proposal only; Owner adoption NOT REQUESTED.
- Implementation NOT STARTED; tests NOT RUN.
- No active engineering Task established.
- DSA remains Candidate only.
- Baseline remains ASSEMBLED — NOT FROZEN.
- Operational entry remains BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12 NOT RUN; Phase 2 PAUSED.
- No canonical SEI, Shouter, Odin, Hooker, application or runtime changes.
- No actual assurance claim, authorization, hold, suspension or revocation created.

**Disposition:** cross-domain denominator authority and reconciliation clarification for bounded background research only.
