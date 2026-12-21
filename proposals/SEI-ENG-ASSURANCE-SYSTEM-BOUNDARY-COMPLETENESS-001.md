# Assurance of System-Boundary Completeness and Dependency Perimeter

**Record:** SEI-ENG-ASSURANCE-SYSTEM-BOUNDARY-COMPLETENESS-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary technical proposal in Owner-authorized SEI-Proposals; not adopted policy or an active Task  
**Related:** SEI-ENG-ASSURANCE-DEPENDENCY-GRAPH-001; SEI-ENG-ASSURANCE-INCOMPLETE-OBSERVABILITY-001; SEI-ENG-ASSURANCE-EVIDENCE-ACQUISITION-001; SEI-ENG-ASSURANCE-COMMON-MODE-FAILURE-001; SEI-ENG-ASSURANCE-REQUIREMENT-INTEGRITY-001; SEI-ENG-DIAGNOSTIC-INVENTORY-TRUST-BOUNDARY-001  
**Boundary:** Research/proposal only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or production changes.

## 1. Executive summary

An assurance result is only as meaningful as the system boundary to which it applies. A repository, package, process, service or declared component list may be internally inspected correctly while critical behavior depends on unlisted adapters, external services, identity providers, queues, scheduled jobs, runtime-loaded modules, deployment configuration, shared storage or human-operated procedures.

This proposal defines a claim-scoped **System Boundary Assurance Record (SBAR)** and a layered method for describing, discovering, reconciling and monitoring the evaluated system perimeter.

The central distinction is between:
- **declared boundary:** what an owner or evaluator says is in scope;
- **observed boundary:** what the specified observation methods actually discover;
- **required boundary:** what the intended assurance claim needs to include;
- **effective boundary:** the combined set of components and dependencies capable of affecting the claim under the stated operating conditions.

These sets may differ. No single repository tree, dependency manifest, deployment inventory, runtime trace or architecture diagram proves the complete effective boundary.

**Core rule:** Never claim whole-system assurance from a partial inventory. State exactly which boundary layers were observed, how their populations were reconciled, what remains unknown, and which claim dimensions those unknowns limit.

## 2. Problem statement

A bounded audit can pass while the real system remains outside the audit perimeter.

Examples:
- source code is reviewed but the production adapter is external;
- package dependencies are inventoried but runtime-loaded plugins are omitted;
- API code is assessed but identity, authorization or policy services are not;
- a service is inspected but its queues, scheduled jobs and retry workers are excluded;
- a repository is clean while deployment configuration injects different behavior;
- a declared integration list omits a webhook or callback path;
- a browser/agent workflow invokes tools through a separate host process;
- external services are represented by mocks, but production behavior depends on undocumented contracts;
- a data store is included but backups, replicas, caches or migration jobs are not;
- an architecture diagram is treated as current despite configuration drift.

The result may be a technically correct statement about a small component, misleadingly presented as assurance of the larger system.

## 3. Definitions

- **System under evaluation (SUE):** the subject whose properties a specific assurance claim addresses.
- **Boundary:** an explicit rule for deciding which components, actors, interfaces, data flows and dependencies are included, excluded or conditionally included.
- **Declared boundary:** the perimeter asserted by the scope authority or assessment plan.
- **Observed boundary:** the perimeter discovered through specified collection and observation methods.
- **Required boundary:** the minimum perimeter necessary to support the intended claim.
- **Effective boundary:** the set of elements that can materially influence the claimed behavior in the specified environment and time interval.
- **Boundary gap:** a material difference among declared, observed, required and effective boundary sets.
- **Dependency:** an element or service whose behavior, state, authority or availability can influence the SUE.
- **Integration path:** a communication or control path connecting the SUE to another component or actor.
- **Boundary evidence:** evidence supporting inclusion, exclusion, connectivity, influence, version or operational relevance of a boundary element.
- **Perimeter denominator:** an independently defined population against which inventory coverage can be reconciled.
- **Unobserved dependency:** a plausible or known dependency whose existence, behavior or scope cannot be sufficiently established.
- **Boundary drift:** a change in components, dependencies, configuration, interfaces, actors or deployment topology after an assessment snapshot.

Boundary is claim-specific. The perimeter needed to assess a pure function differs from the perimeter needed to assess an end-to-end agent action or operational security claim.

## 4. Boundary dimensions

A useful boundary model distinguishes at least the following layers.

### 4.1 Source and build layer
- repositories and submodules;
- tracked and generated source;
- package manifests and lockfiles;
- build scripts and compiler/toolchain;
- code generation and vendored artifacts;
- dependency resolution and artifact registries;
- build-time secrets/configuration references;
- reproducible-build inputs and provenance.

### 4.2 Application and module layer
- packages, modules and public interfaces;
- plugin/extension loading;
- reflection and dynamic imports;
- entry points, callbacks and event handlers;
- feature flags and conditional paths;
- embedded interpreters or scripting engines;
- native extensions and foreign-function interfaces.

### 4.3 Host and execution layer
- processes, containers, virtual machines and serverless functions;
- operating system, runtime and system libraries;
- sidecars, proxies and service meshes;
- process supervisors and scheduled tasks;
- environment variables, mounted files and runtime configuration;
- host-level agents and security controls.

### 4.4 Integration and control-plane layer
- API gateways and reverse proxies;
- application adapters and tool routers;
- identity providers and authorization services;
- policy engines and workflow services;
- webhooks, callbacks and event buses;
- message queues, brokers and retry/dead-letter paths;
- secrets managers, key services and certificate authorities;
- orchestration and deployment control planes.

### 4.5 Data and persistence layer
- primary databases and event stores;
- caches, search indexes and materialized views;
- object/blob storage;
- backups, replicas and failover stores;
- migration and maintenance jobs;
- data import/export and synchronization pipelines;
- retention, deletion and recovery procedures.

### 4.6 External service layer
- third-party APIs and hosted services;
- model/inference providers;
- payment, identity, notification and analytics services;
- external package and artifact registries;
- DNS, certificate and time services;
- upstream data feeds and external policy sources.

### 4.7 Human and operational layer
- operators, reviewers and administrators;
- manual approval and exception procedures;
- incident response and recovery roles;
- deployment and change-management workflows;
- support processes and emergency access;
- human-in-the-loop actions that can change system state.

### 4.8 Environment and deployment layer
- development, test, staging and production environments;
- region, tenant and account boundaries;
- network zones and trust boundaries;
- deployment manifests and infrastructure-as-code;
- runtime feature configuration;
- rollout, rollback and blue/green paths;
- environment-specific dependency substitutions.

A claim may intentionally exclude a layer. The exclusion must be explicit, justified and reflected in the claim wording.

## 5. System Boundary Assurance Record (SBAR)

The SBAR is an immutable, versioned assessment bundle for one SUE, claim, environment and observation interval.

Minimum sections:

### 5.1 Claim and authority
- SBAR identifier and schema version;
- claim ID and exact claim revision;
- SUE identity and version;
- intended use and environment;
- scope authority and source revision;
- assessment interval and snapshot timestamp;
- declared exclusions and rationale.

### 5.2 Boundary set register
Each element should include:
- stable element ID;
- element class and layer;
- name and role;
- owner/operator where known;
- version, revision or deployment identity;
- environment and location/account/tenant scope;
- inclusion/exclusion/conditional disposition;
- source and evidence references;
- confidence/status and observation limits;
- upstream/downstream dependencies;
- criticality to the claim;
- first-seen/last-seen and freshness state.

### 5.3 Interface and flow register
For each interface or flow:
- source and destination element IDs;
- direction and protocol/channel;
- identity and authorization context;
- data/control type;
- trigger and execution conditions;
- authentication and trust model;
- retry, timeout and failure behavior;
- expected volume/population where relevant;
- evidence source and version;
- whether flow is observed, declared, inferred or unknown.

### 5.4 Dependency and trust register
- dependency ID and type;
- provider/consumer relationship;
- authority and trust anchor;
- shared/common-mode dependencies;
- failure modes and blast radius;
- availability and fallback behavior;
- data custody and retention;
- version and change mechanism;
- evidence and unresolved questions.

### 5.5 Inventory and reconciliation record
- independent perimeter denominator;
- discovery methods and tool versions;
- collection start/end and pagination accounting;
- raw observation references;
- duplicates, aliases and shared identities;
- inaccessible or excluded populations;
- discrepancy disposition;
- known blind spots and unobserved areas.

## 6. Four-boundary reconciliation

Do not treat one inventory as ground truth. Reconcile four distinct sets.

### 6.1 Declared boundary (D)
What the scope authority says is included or excluded. This is a normative or planning input, not empirical proof.

### 6.2 Observed boundary (O)
What specified collection methods discovered. Every observation must include method, scope, timestamp, source and limitations.

### 6.3 Required boundary (R)
What must be included to support the exact assurance claim. Derive this from claim semantics, intended use, threat model, architecture dependencies and mandatory constraints.

### 6.4 Effective boundary (E)
What can actually influence the behavior or outcome in the declared environment and interval. This may include undocumented or indirect dependencies.

The reconciliation should classify:
- D ∩ O ∩ R: declared, observed and required;
- O  D: observed but undeclared elements;
- D  O: declared but not observed;
- R  O: required but not observed;
- O  R: observed but not required for this claim;
- plausible E  O: suspected effective dependencies not observed;
- D  R: declared scope that may be unnecessary or overbroad;
- R  D: required elements omitted from declared scope.

Set relationships are only as trustworthy as element identity resolution and population completeness. Record aliasing and uncertain identity explicitly.

A boundary result should not be summarized as "complete" without stating the perimeter denominator, discovery methods and the exact dimensions covered.

## 7. Independent perimeter discovery

The declared component list cannot be its own completeness oracle.

A bounded discovery plan should combine multiple independent sources, where available:
1. repository and build metadata;
2. package/dependency lockfiles and resolved artifact records;
3. deployment manifests and infrastructure configuration;
4. runtime process/container inventories;
5. network and service-discovery observations;
6. API gateway, webhook and event-bus configuration;
7. identity-provider application and service-principal inventories;
8. secrets and certificate dependency metadata;
9. data-store, queue and scheduled-job inventories;
10. operational runbooks and change records;
11. external service contracts and provider configuration;
12. owner/operator interviews and documented manual procedures.

For each source, state whether it is:
- authoritative for a defined population;
- independently maintained;
- self-reported;
- derived from another source;
- partial or sampled;
- stale or inaccessible.

Two exports from the same control plane are not independent perimeter evidence. Multiple views may improve coverage but share one omission risk.

## 8. Discovery methods and their limits

### 8.1 Static source and build inspection
Can identify declared dependencies, imports, entry points and build configuration. May miss dynamic loading, environment-specific configuration, runtime injection, generated code not retained, external adapters and behavior selected by remote configuration.

### 8.2 Deployment/configuration inspection
Can identify declared resources, services, networks and environment bindings. May miss manual changes, out-of-band resources, runtime drift and external provider internals.

### 8.3 Runtime observation
Can reveal active processes, network calls, tool invocations, loaded modules and observed data flows. It is bounded by the observation window, workload, permissions, instrumentation and environment. Unobserved during a test does not mean absent.

### 8.4 Contract and integration inspection
Can establish declared endpoints, schemas and expected behaviors. It does not prove that the production implementation follows the contract or that all paths are documented.

### 8.5 Operational interviews and records
Can reveal manual steps, exceptions and shadow dependencies. They are subject to recall, incomplete documentation and self-report limitations.

### 8.6 Negative evidence
A search or trace that did not find a component supports only a bounded statement about the method, source, scope, time and detection sensitivity. It cannot establish universal absence.

## 9. Boundary completeness statuses

Use explicit statuses for each layer and claim:
- COMPLETE_WITHIN_DECLARED_DENOMINATOR;
- PARTIAL;
- UNKNOWN;
- NOT_OBSERVED;
- NOT_ACCESSIBLE;
- OUT_OF_SCOPE_WITH_RATIONALE;
- DISPUTED;
- STALE;
- DRIFT_DETECTED;
- NOT_ASSESSED.

Avoid a single global PASS if critical layers are UNKNOWN or unobserved.

A top-level status may be:
- BOUNDARY_ADEQUATE_FOR_CLAIM;
- BOUNDARY_INADEQUATE;
- BOUNDARY_UNKNOWN;
- BOUNDARY_DISPUTED;
- BOUNDARY_STALE.

"BOUNDARY_ADEQUATE_FOR_CLAIM" means only that the documented evidence supports the specified claim within the stated scope and limitations. It does not imply that every hidden dependency has been discovered.

## 10. Claim-specific materiality

Not every dependency is equally relevant to every claim. Assess each element by:
- ability to alter the claimed behavior;
- ability to bypass or weaken a control;
- ability to alter evidence or evaluation results;
- authority over identity, policy, data or execution;
- failure/compromise blast radius;
- whether it is a single point of failure or common-mode trust anchor;
- whether the claim relies on its availability, integrity or correctness.

A dependency may be non-critical to a local formatting claim but critical to an authorization or end-to-end safety claim.

Do not use a generic "low-risk dependency" label without identifying the claim and failure modes.

## 11. Boundary drift and temporal validity

A boundary snapshot becomes stale when a relevant component, interface, configuration, provider, identity, trust anchor or operating procedure changes.

Potential drift triggers:
- new or removed package/module;
- dependency version or artifact digest change;
- new endpoint, webhook, callback or queue;
- new service principal, credential or delegated permission;
- deployment or network topology change;
- new feature flag or remote configuration;
- provider/model version or contract change;
- schema or data migration;
- new scheduled job or retry path;
- ownership or operator change;
- incident, compromise or trust-anchor rotation.

Each trigger should create an immutable change event and impact assessment. Reassessment should target affected claims and dependencies rather than blindly rerunning everything or silently retaining stale results.

A "last checked" timestamp alone is not freshness evidence. Freshness must be tied to monitored change sources and their completeness.

## 12. Unknown and inaccessible dependencies

If an external service or runtime host cannot be inspected:
- identify the dependency and claimed role;
- state the evidence available (contract, attestation, telemetry, owner statement);
- classify inaccessible internals as UNKNOWN or NOT_ACCESSIBLE;
- identify which claims depend on the unknown behavior;
- narrow the assurance claim or obtain additional evidence;
- do not assume the provider behaves as documented without evidence;
- do not infer that a missing integration is absent because it is outside the repository.

An external dependency can be accepted as a bounded trust assumption only when the assumption is explicit, authorized where required, and reflected in the residual risk.

## 13. Boundary discrepancy and containment

When observed or required elements fall outside the declared boundary:
1. preserve the original SBAR and raw observations;
2. identify affected claims and control paths;
3. determine whether the omitted element is material;
4. mark affected claims UNKNOWN, DISPUTED, STALE or INADEQUATE as appropriate;
5. record the authority and rationale for any scope change;
6. update dependency and common-mode graphs;
7. conduct targeted evidence acquisition and reassessment;
8. preserve unaffected claims only with dependency-based justification.

This proposal does not itself authorize operational shutdown, access revocation or production changes.

## 14. Bounded offline validation recommendation

If later selected as an authorized engineering Task, a deterministic offline prototype may:
- validate SBAR schema and stable element IDs;
- normalize and reconcile fixture inventories;
- detect duplicate/aliased element IDs;
- compare declared, observed and required fixture sets;
- detect required-but-unobserved elements;
- identify unreferenced interface endpoints and dependency edges;
- validate evidence references, versions and freshness fields;
- calculate synthetic dependency closure and claim impact;
- reject unsupported whole-system claims when critical layers are UNKNOWN;
- verify explicit exclusions and their rationales;
- detect boundary drift between pinned snapshots;
- generate a report with denominators, limitations and per-layer dispositions.

It must not claim to discover real runtime dependencies without collection integrations. It must not execute arbitrary code or trust manifest-provided commands. The first prototype should operate on static, deterministic synthetic fixtures and declared source inventories only.

## 15. Adversarial test catalogue

| ID | Scenario | Required behavior |
|---|---|---|
| SB-01 | Repository assessed while production adapter is external | Claim narrowed; adapter UNKNOWN |
| SB-02 | Dynamic import absent from static import scan | Static coverage limitation exposed |
| SB-03 | Runtime plugin loaded from remote configuration | Runtime boundary gap detected if observed; otherwise UNKNOWN |
| SB-04 | Deployment injects environment-specific module | Build/runtime boundary mismatch recorded |
| SB-05 | API gateway omitted from declared scope | Observed-but-undeclared discrepancy |
| SB-06 | Webhook callback creates state changes | Callback path included in required boundary |
| SB-07 | Retry queue triggers privileged action | Queue/worker path included |
| SB-08 | Scheduled job mutates evaluated data | Job included or explicitly excluded with rationale |
| SB-09 | Identity provider controls authorization | Trust dependency included |
| SB-10 | Shared service principal serves multiple components | Shared identity/common-mode dependency recorded |
| SB-11 | Secret manager outage changes fallback behavior | Dependency and fallback path included |
| SB-12 | External model provider affects decisions | Provider is an explicit external dependency |
| SB-13 | Provider contract is stale | Boundary freshness UNKNOWN/STALE |
| SB-14 | Multiple inventories derive from same control plane | Common provenance disclosed; not counted as independent |
| SB-15 | Inventory pagination skips resources | Denominator reconciliation detects gap |
| SB-16 | Resource inaccessible to collector | NOT_ACCESSIBLE, not absent |
| SB-17 | No runtime call observed during short test | NOT_OBSERVED, not VERIFIED_ABSENT |
| SB-18 | Network trace omits encrypted/uninstrumented traffic | Observation limitation recorded |
| SB-19 | Sidecar handles authentication but is excluded | Claim boundary inadequate or narrowed |
| SB-20 | Service mesh injects policy behavior | Control-plane and sidecar dependencies represented |
| SB-21 | Cache can serve stale authorization | Cache and invalidation dependency included |
| SB-22 | Replica accepts writes during failover | Replica/failover path included |
| SB-23 | Backup restore bypasses current migration | Recovery path included where claim requires it |
| SB-24 | Data import pipeline bypasses API validation | Import path included |
| SB-25 | Generated code is omitted from source inventory | Build/generated artifact gap recorded |
| SB-26 | Vendored dependency differs from lockfile | Artifact provenance mismatch detected |
| SB-27 | Package manifest lists dependency not resolved in build | Declared/resolved distinction preserved |
| SB-28 | Runtime library differs from build lock | Runtime/build version mismatch recorded |
| SB-29 | Manual operator action changes production state | Human operational dependency included |
| SB-30 | Emergency access path bypasses normal workflow | Privileged path represented and assessed |
| SB-31 | Feature flag activates unassessed code path | Conditional boundary and configuration state recorded |
| SB-32 | New endpoint appears after assessment | Boundary drift and stale claims detected |
| SB-33 | Service ownership changes | Operational authority/freshness reassessed |
| SB-34 | External service internals unavailable | UNKNOWN trust assumption; no invented assurance |
| SB-35 | Architecture diagram conflicts with observed deployment | DISPUTED discrepancy preserved |
| SB-36 | Declared boundary is used as its own completeness denominator | Reject circular completeness claim |
| SB-37 | A component is duplicated under aliases | Identity resolution prevents double counting |
| SB-38 | A dependency is shared across two supposedly independent evaluators | Common-mode edge recorded |
| SB-39 | A required layer is excluded without rationale | Boundary INADEQUATE |
| SB-40 | A harmless observed component is outside claim relevance | O\R documented without automatically failing claim |
| SB-41 | An external DNS/time/certificate dependency is omitted | Trust dependency included if material |
| SB-42 | Tenant-specific resources are absent from global inventory | Tenant denominator gap exposed |
| SB-43 | Serverless function appears only during event trigger | Trigger-specific discovery limitation recorded |
| SB-44 | Dead-letter queue can replay privileged events | Recovery/replay path included |
| SB-45 | Test mocks replace production identity provider | Mock-to-production boundary difference explicit |
| SB-46 | Test and production use different configuration sources | Environment-specific boundary recorded |
| SB-47 | Boundary snapshot predates dependency update | STALE disposition |
| SB-48 | Change feed is incomplete but freshness says current | Freshness claim rejected |
| SB-49 | Report claims whole-system assurance from source-only scan | Unsupported claim wording rejected |
| SB-50 | All observed inventories agree but share one omitted source | Common-source limitation remains; independent denominator required |

## 16. Acceptance criteria

A future prototype must:
1. distinguish declared, observed, required and effective boundary concepts;
2. reconcile all four sets within its declared fixture denominator;
3. preserve inaccessible, unobserved and unknown elements as distinct statuses;
4. detect required-but-unobserved and observed-but-undeclared elements;
5. identify duplicate aliases and shared provenance;
6. bind every element and interface to versioned evidence;
7. detect synthetic boundary drift between snapshots;
8. compute claim-specific dependency impact;
9. reject whole-system claims unsupported by critical boundary evidence;
10. preserve justified exclusions without treating them as missing defects;
11. account for all test fixtures and expected outcomes;
12. state that static fixture success does not prove real-world perimeter completeness.

## 17. Limitations

- No finite scan proves discovery of every dynamic or hidden dependency.
- Effective boundary depends on claim, environment, workload and time interval.
- Runtime observation is sampling, not universal execution coverage.
- External provider internals may be inaccessible.
- Multiple inventories can share the same omission or control plane.
- Dependency identity and alias resolution can be uncertain.
- A boundary model can itself be incomplete or stale.
- Human procedures and emergency paths are difficult to observe exhaustively.
- A technically complete boundary does not prove component correctness or requirement adequacy.
- This proposal defines no universal numerical boundary-completeness score.

## 18. Current status and disposition

- Proposal authored in Owner-authorized SEI-Proposals.
- Implementation: NOT STARTED.
- Tests: NOT RUN.
- Owner adoption: NOT REQUESTED.
- Active engineering Task: NOT ESTABLISHED.
- DSA: Candidate only.
- Phase 2: PAUSED.
- Baseline: ASSEMBLED — NOT FROZEN.
- Full HV-12: NOT RUN.
- SNR full event reconciliation: NOT COMPLETED; restart notification remains NOT PUBLISHED.
- Canonical SEI, Shouter, Odin, Hooker, connected applications, governance baseline and runtime: UNCHANGED.

**Disposition:** background engineering proposal only. It defines how to make system-boundary claims explicit, claim-specific and evidence-bounded. It does not establish that the current SEI deployment has been fully inventoried, amend governance or authorize engineering execution.
