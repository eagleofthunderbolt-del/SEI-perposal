# Requirement Verification Adequacy and Independent Oracle Assurance

**Record:** SEI-ENG-ASSURANCE-REQUIREMENT-VERIFICATION-ADEQUACY-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary technical proposal in Owner-authorized SEI-Proposals; not adopted policy or an active Task  
**Boundary:** Research/proposal only. No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

## 1. Executive summary

A requirement may be authoritative, applicable and semantically well translated while its verification remains inadequate. A test can pass because it exercises the wrong behavior, uses an oracle derived from the implementation, omits a critical condition, checks only a mock, or observes a different version from the one being assessed.

This proposal defines a **Requirement Verification Assurance Record (RVAR)** and a claim-specific protocol for demonstrating that verification evidence is adequate for each approved requirement proposition.

The key distinction is:

**A passing test proves only that a particular test produced a particular result under its observed conditions. It does not automatically prove that the requirement is satisfied.**

Verification adequacy requires traceability from approved semantic propositions to verification objectives, methods, expected outcomes, evidence, environment, scope and limitations. The expected outcome must be justified independently of the implementation under test.

No actual SEI control or requirement is declared compliant by this proposal.

## 2. Scope and threat model

Address:
- requirement proposition has no verification objective;
- one broad test is claimed to cover several unrelated propositions;
- expected outcome copied from implementation behavior;
- test author and oracle author share the same flawed interpretation;
- test checks a mock or test double but is reported as production behavior;
- test passes on stale or wrong build;
- fixture population omits critical boundary conditions;
- negative tests fail to exercise denial or rejection paths;
- tests assert implementation details rather than required outcomes;
- tests are flaky, nondeterministic or order-dependent;
- test runner silently skips tests or swallows exceptions;
- only happy paths are exercised;
- timing, concurrency, identity, authorization or failure behavior is untested;
- test data does not represent the applicable scope;
- evidence lacks provenance or cannot be reproduced;
- manual review lacks criteria, records or reviewer authority;
- coverage percentage hides untested mandatory propositions;
- a test result is generalized beyond the environment or version observed;
- a changed requirement is evaluated using old test evidence;
- a green CI result is treated as proof of full requirement satisfaction.

## 3. Verification assurance dimensions

Assess each requirement proposition separately across:

1. **Objective validity:** verification objective correctly represents the approved proposition.
2. **Method suitability:** selected method can observe the required property.
3. **Oracle independence:** expected result is justified independently of implementation behavior.
4. **Scenario adequacy:** scenarios cover relevant conditions, exceptions and failure modes.
5. **Boundary adequacy:** tested scope includes required interfaces, actors, data and environment.
6. **Evidence integrity:** result is bound to source, test, runner, configuration and environment versions.
7. **Execution completeness:** intended tests ran; skips, retries, failures and aborts are accounted for.
8. **Outcome correctness:** observed result is correctly interpreted against acceptance criteria.
9. **Reproducibility:** independent rerun can reconstruct the relevant evaluation within stated limits.
10. **Temporal validity:** evidence applies to the requirement and system versions being assessed.
11. **Reviewer competence/authority:** disposition is made by an authorized reviewer with relevant competence.
12. **Limitations:** untested dimensions and extrapolation boundaries are explicit.

Do not collapse these into one percentage. Mandatory dimensions remain non-compensable.

## 4. Requirement Verification Assurance Record (RVAR)

Each record should include:
- RVAR ID and schema version;
- requirement ID/revision and exact approved semantic proposition;
- source and applicability binding;
- verification objective and claim being tested;
- verification method and rationale;
- acceptance criteria and expected outcome;
- oracle provenance, author, reviewer and independence analysis;
- test cases, fixtures, mutation families and population denominator;
- implementation/build/artifact identity;
- environment and configuration snapshot;
- runner/tool versions, command and execution identity;
- raw logs, outputs, exit status, skips, retries and exceptions;
- evidence digests and storage references;
- deviations, limitations, exclusions and unresolved questions;
- reviewer, authority, conflict declaration and disposition;
- evaluation time, freshness policy and invalidation events.

A digest establishes integrity of the referenced bytes only to the extent of the hashing and custody process. It does not prove that the evidence is true, complete or correctly interpreted.

## 5. Verification objective derivation

Derive objectives from the approved requirement's semantic dimensions, not from existing implementation features.

For each proposition, state:
- behavior or property that must hold;
- actor and system boundary;
- triggering conditions and preconditions;
- exceptions and prohibited outcomes;
- relevant data/state;
- timing, ordering, frequency and threshold;
- observable evidence needed to determine success;
- conditions under which the result is inconclusive.

A test objective should be falsifiable. "System works correctly" is not a verification objective. "An unauthenticated principal cannot retrieve a protected candidate through the supported agent adapter" is more precise, provided the approved requirement actually demands it.

## 6. Oracle independence and expected outcomes

The oracle is the authority for expected outcomes. It must not be reverse-engineered from the implementation being assessed.

Record:
- normative source for the expected result;
- who authored the oracle and under which authority;
- who reviewed it independently;
- whether the oracle author saw implementation internals;
- whether fixture labels were derived from the implementation;
- shared models, prompts, libraries, test helpers or data;
- unresolved interpretation and dissent.

For critical propositions, expected outcomes should be established from the approved requirement and source interpretation before observing implementation results. Preserve the pre-test oracle and any later correction as separate immutable revisions.

An oracle can be independent of the implementation and still be wrong. Authority, semantic correctness and independence are distinct.

## 7. Method selection

Use methods appropriate to the property:
- unit tests for isolated deterministic logic;
- integration tests for component interaction;
- contract tests for boundary behavior;
- end-to-end tests for actual supported user/application paths;
- property-based tests for invariants across generated inputs;
- mutation tests for sensitivity to specified fault families;
- static analysis for bounded structural properties;
- manual inspection for properties not reliably observable by automation;
- operational observation for deployed behavior, only where authorized.

A method's result cannot support claims outside its observable boundary. A unit test cannot prove a production application gateway blocks actions unless the gateway path is actually exercised.

## 8. Scenario and denominator adequacy

Define expected scenario families from the requirement's conditions, exceptions, boundaries and threat model. Maintain a denominator of planned scenarios and explain exclusions.

For each scenario, record:
- proposition and objective covered;
- preconditions and input domain;
- expected outcome and oracle reference;
- observed outcome;
- environment and version;
- whether the scenario was executed, skipped, blocked or inconclusive;
- mutation or fault family represented.

Coverage must be proposition- and scenario-family-specific. A single happy-path test does not cover an exception, denial path or concurrency condition. Aggregate test counts cannot compensate for a missing mandatory scenario family.

## 9. Mutation adequacy

Mutation testing can test whether a verification suite detects selected classes of faults. It does not prove that all relevant faults have been imagined.

Define mutation families from semantic dimensions, for example:
- modality weakened;
- authorization check removed;
- actor substituted;
- exception ignored;
- threshold boundary shifted;
- deadline/frequency altered;
- data scope narrowed;
- negative path bypassed;
- state transition reordered;
- error converted to success;
- stale version accepted;
- dependency failure ignored.

Preserve each mutant, expected detection, actual result and rationale. Report results by critical family. Do not allow an aggregate mutation score to conceal a missed critical fault. Mutants generated from the same implementation assumptions as the test oracle are subject to common-mode failure.

## 10. Execution integrity and reproducibility

A valid run record should pin:
- source commit/tree or artifact digest;
- build and dependency identity;
- test suite and fixture revision;
- runner and tool versions;
- configuration and relevant environment variables;
- data seed and state setup;
- command, start/end time and clock uncertainty;
- exit status, test count, skipped/xfail/retry count;
- raw output and exception details.

Distinguish:
- NOT_RUN;
- RUN_COMPLETE;
- RUN_PARTIAL;
- BLOCKED;
- INCONCLUSIVE;
- FAILED;
- PASSED_WITH_LIMITATIONS.

A successful process exit does not prove all intended tests ran. Retries must not erase the first failure. Flaky behavior remains evidence of instability, not a clean pass.

## 11. Scope and environment binding

Bind every result to the tested boundary:
- code or artifact revision;
- public interface and invocation path;
- identity/authorization context;
- runtime and configuration;
- data and external dependencies;
- network, clock and concurrency conditions;
- mocks, stubs and simulated services;
- deployment target, where applicable.

Label each dependency as real, simulated, stubbed, absent or unknown. Do not describe a mocked dependency as an end-to-end test of the external service.

A test environment is not equivalent to production merely because both use the same source commit.

## 12. Evidence disposition and requirement status

Keep verification evidence distinct from requirement disposition. Suggested evidence states:
- ADEQUATE_FOR_DECLARED_OBJECTIVE;
- INADEQUATE;
- PARTIAL;
- INCONCLUSIVE;
- STALE;
- INVALIDATED;
- DISPUTED;
- NOT_RUN.

A requirement-level disposition should be derived only under its approved decision rules. If a mandatory proposition lacks adequate evidence, the overall requirement cannot be marked verified. A weighted average or high test count cannot compensate.

A test suite may be adequate for a bounded objective while leaving the broader requirement UNKNOWN. State that distinction explicitly.

## 13. Change impact and evidence freshness

Reassess when:
- requirement semantic revision changes;
- source interpretation or applicability changes;
- implementation/build changes;
- test, fixture, oracle or runner changes;
- environment/configuration changes;
- external dependency or identity boundary changes;
- new failure mode or incident is discovered;
- evidence freshness policy expires;
- test suite coverage denominator changes.

Bind historical results to exact versions. Preserve the then-view and generate a new evaluation for the current state. Do not silently carry forward a prior pass.

## 14. Independent review and common-mode controls

Assess independence across:
- normative authority;
- requirement interpretation;
- objective author;
- oracle author;
- fixture author;
- implementation author;
- test author;
- execution operator;
- result reviewer.

Roles may overlap only where governance permits and the overlap is disclosed. A different person using the same implementation-derived oracle is not independent on oracle correctness. A different test framework sharing the same fixture generator may still share failure modes.

For high-impact claims, require an independent challenge that starts from the approved proposition and attempts to falsify the verification claim.

## 15. Bounded offline prototype recommendation

If later authorized as a qualified engineering Task, build synthetic offline fixtures that:
- validate RVAR schema and state transitions;
- bind objectives to semantic propositions;
- validate independent oracle provenance fields;
- account for scenario-family denominators and execution states;
- detect skipped tests, swallowed exceptions and retry masking;
- model mutation families and per-family detection;
- detect scope mismatch between claim and test boundary;
- bind results to exact versions and environment snapshots;
- invalidate results on relevant dependency changes;
- emit deterministic evidence bundles with limitations.

Do not run against live SEI, connected applications, production data or external systems. Do not claim real compliance or application behavior from synthetic fixtures.

## 16. Adversarial validation catalogue

| ID | Scenario | Required behavior |
|---|---|---|
| RVA-01 | Requirement has no verification objective | INADEQUATE |
| RVA-02 | Objective omits an exception | Coverage gap |
| RVA-03 | Objective derived from current implementation | Independence limitation |
| RVA-04 | Oracle copied from observed implementation | Reject oracle |
| RVA-05 | Oracle lacks source/authority | UNKNOWN |
| RVA-06 | Oracle author and reviewer share same faulty interpretation | Common-mode limitation |
| RVA-07 | Only happy path tested | Partial |
| RVA-08 | Denial path omitted | Critical gap |
| RVA-09 | Boundary threshold not tested | Scenario gap |
| RVA-10 | Actor/identity variation omitted | Scope gap |
| RVA-11 | Mock used but result claimed end-to-end | Overclaim rejected |
| RVA-12 | External service stubbed | Label simulation |
| RVA-13 | Wrong build tested | Version mismatch |
| RVA-14 | Stale test suite used after requirement change | INVALIDATED |
| RVA-15 | Test silently skipped | Execution incomplete |
| RVA-16 | Runner swallows exception | Integrity failure |
| RVA-17 | Retry hides initial failure | Preserve initial failure |
| RVA-18 | Flaky test marked clean pass | INCONCLUSIVE/unstable |
| RVA-19 | Process exits zero with tests uncollected | Reject complete run |
| RVA-20 | Test order changes outcome | Non-determinism disclosed |
| RVA-21 | Fixture denominator excludes critical class | Incomplete |
| RVA-22 | Aggregate coverage hides missing mandatory proposition | Reject |
| RVA-23 | Mutation score hides missed critical family | Fail critical family |
| RVA-24 | Mutant generated from same faulty assumption | Common-mode limitation |
| RVA-25 | Mutation test does not represent requirement semantics | Inadequate mutation |
| RVA-26 | Test data outside applicable scope | Scope mismatch |
| RVA-27 | Time/clock condition omitted | Temporal gap |
| RVA-28 | Concurrency property tested only sequentially | Method inadequate |
| RVA-29 | Identity provider mocked for production claim | Overclaim rejected |
| RVA-30 | Logs lack artifact identity | Provenance gap |
| RVA-31 | Digest presented as proof of truth | Reject inference |
| RVA-32 | Manual review lacks criteria or record | Inadequate evidence |
| RVA-33 | Reviewer lacks decision authority | Disposition not authorized |
| RVA-34 | Test result generalized beyond tested interface | Scope overclaim |
| RVA-35 | Environment differs from claim target | Transfer not established |
| RVA-36 | Dependency omitted from environment record | UNKNOWN |
| RVA-37 | Evidence freshness expired | STALE |
| RVA-38 | Requirement change not propagated | Impact failure |
| RVA-39 | Test author also approves own result without authority | Governance failure |
| RVA-40 | Synthetic harness PASS claimed as live compliance | Reject overclaim |

## 17. Acceptance criteria

A future prototype must:
1. bind each verification objective to an approved semantic proposition;
2. justify method suitability and observable boundary;
3. preserve independent oracle provenance and authority;
4. account for all planned scenario families and skipped cases;
5. report mutation adequacy by critical fault family;
6. detect stale, wrong-version and mismatched-environment evidence;
7. preserve first failures, retries, skips and exceptions;
8. distinguish test-suite adequacy from requirement satisfaction;
9. require explicit treatment of mocks and simulated dependencies;
10. bind raw evidence to reproducible execution metadata;
11. invalidate affected evidence when dependencies change;
12. retain unknown, partial, inconclusive and disputed outcomes;
13. prevent aggregate scores from masking mandatory gaps;
14. limit conclusions to the exact objective and scope tested.

## 18. Limitations and unresolved governance questions

No finite test suite proves absence of all defects. Verification quality depends on the correctness of the approved requirement, the adequacy of the semantic decomposition, the independence and correctness of the oracle, the representativeness of scenarios and the relevance of the observed environment. Some obligations require expert judgment, documentary evidence or operational observation that a synthetic test harness cannot supply.

The organization must identify who may approve verification objectives, oracle outcomes, evidence sufficiency and requirement-level dispositions. This proposal does not invent those decision rights.

## 19. Current disposition

- Proposal only; implementation NOT STARTED.
- Tests NOT RUN.
- Owner adoption NOT REQUESTED.
- Active engineering Task NOT ESTABLISHED.
- DSA Candidate only; Phase 2 PAUSED.
- Baseline ASSEMBLED — NOT FROZEN.
- Operational entry BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12 NOT RUN.
- Memory Gate C6 Owner decision UNRESOLVED.
- No canonical SEI, Shouter, Odin, Hooker, connected application, governance baseline or runtime changes.

**Disposition:** supplementary background proposal for verification adequacy and independent oracle assurance. It does not establish compliance or authorize engineering execution.
