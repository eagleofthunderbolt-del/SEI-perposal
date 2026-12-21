# Orville Review: Diagnostic Self-Assurance Design-Stack Integration 001

**Record:** ORVILLE-DSA-STACK-INTEGRATION-REVIEW-001  
**Date:** 2026-12-21  
**Status:** Bounded proposal-level consistency review; not approval or implementation authorization  
**Boundary:** SEI-perposal only; canonical SEI and adjacent repositories remain read-only.

## 1. Review basis

Reviewed the following exact files from `SEI-perposal/main`:

| Artifact | Blob SHA |
|---|---|
| Diagnostic Self-Assurance v0.1 — Technical Qualification Addendum 001 | `3e8ba42761ead4bff73d414560690e4e41022940` |
| Diagnostic Self-Assurance v0.1 — Inventory Trust-Boundary Clarification 001 | `65fdf0147939694ff45f10a30035e601a9a79f69` |
| Diagnostic Self-Assurance v0.1 — Oracle Independence and Mutation Adequacy 001 | `b78be1dd2e5792e80cb52627a3105b2d51cfb7fe` |
| Diagnostic Assurance Report Integrity and Reproducibility 001 | `baecee16e261124a4c1654b84df59a2fb95b6534` |
| Diagnostic Assurance Evaluator Compromise and Independent Verification 001 | `7a551253132d9dbcf4c0772aa1dd95d71b6c6ea6` |

This is a document-level review. No code, schemas, tests, CI execution or runtime behavior were inspected in this review.

## 2. Executive conclusion

**Result: STRONG DESIGN DIRECTION; IMPLEMENTATION CONTRACT STILL HAS OPEN TRUST AND ACCEPTANCE BOUNDARIES.**

The five documents are broadly aligned on the essential principle: a repository-local diagnostic tool must not certify its own completeness, expected outcomes, execution or report. They correctly separate auditor assurance from declared-scope coverage and preserve UNKNOWN, BLOCKED, stale and excluded states.

The design is not yet a single implementable v0.1 contract. The main remaining issue is not missing feature detail. It is the need to identify exactly which inputs and execution observations are trusted, how much independence can actually be claimed on a local host, and what combination of statuses constitutes an acceptable result.

No implementation should begin merely because the documents now look comprehensive.

## 3. Findings

### DSA-INT-01 — Expected source identity has no identified operational trust provider
**Severity: BLOCKING**

The qualification and inventory clarification correctly require the expected commit/tree to originate outside the repository snapshot under evaluation. The report-integrity and evaluator-compromise documents repeat this requirement.

However, the current evidence inventory has not identified an actual trusted invocation provider, task/handoff authority, or external source that supplies the expected commit/tree for this diagnostic candidate.

A field called `expected_commit` is not a trust anchor. A digest copied into a local configuration file controlled by the same operator is not independent authorization.

**Required resolution before implementation:**
- identify the actual provider and authenticated principal;
- define the source and authority for expected commit/tree and permitted scope;
- bind the invocation to the exact diagnostic task and evaluator version;
- if no provider exists, explicitly limit the prototype to SELF_REPORTED or locally supplied input and prohibit any authorization/provenance claim.

### DSA-INT-02 — The local supervisor improves process evidence but does not establish host independence
**Severity: HIGH**

The evaluator-compromise proposal recommends an external wrapper/supervisor to capture process status, outputs and execution metadata. It also correctly admits that a compromised host can alter both evaluator and wrapper.

The term “external” must mean external to the evaluator process, not necessarily an independent trust domain. A wrapper launched by the same user on the same host is not independent against host compromise.

**Required resolution:**
- name the threat boundary precisely: process-level separation on one host;
- record supervisor/evaluator shared user, host, filesystem, kernel, clock and toolchain;
- cap the verification tier accordingly;
- do not claim host-compromise resistance or independent attestation.

### DSA-INT-03 — Registry and invocation trust are not yet bound as one contract
**Severity: HIGH**

The qualification says the manifest is data and checks must resolve through a statically declared trusted registry. The inventory clarification binds the registry and evaluator into report evidence. The report-integrity proposal requires digests for registry, ruleset and test collection.

But the reviewed design does not fully specify who authorizes the expected registry digest and permitted check set. If the registry, evaluator, manifest and expected digests all come from the same untrusted source tree, their internal consistency does not establish that the registered checks were authorized.

**Required resolution:**
- define the trusted registry identity and version source;
- bind the allowed check IDs and their code digests from invocation context or an independently controlled release record;
- distinguish “registry matches its declared digest” from “registry is authorized”;
- treat an untrusted registry as UNKNOWN, not trusted by virtue of being statically declared.

### DSA-INT-04 — PASS semantics across assurance, coverage, oracle and reproduction remain underspecified
**Severity: HIGH**

The qualification separates `assurance_status` from `coverage_status`. The oracle proposal adds multiple independence dimensions and mutation adequacy. The report-integrity proposal adds integrity/provenance/reproducibility states. The evaluator-compromise proposal adds verification tiers V0–V4.

These are valuable dimensions, but the documents do not yet define one explicit acceptance table showing which combinations permit a scoped assurance PASS.

For example:
- Can assurance be PASS when the evaluator executes correctly but invocation authority is UNKNOWN?
- Can it be PASS when the host and supervisor are shared but host compromise is explicitly out of scope?
- Does missing independent reviewer reproduction force BLOCKED, or does it cap the result at a lower tier?
- Can coverage be COMPLETE_WITHIN_DECLARED_SCOPE while META and END_TO_END remain UNKNOWN? The report must make this limitation impossible to miss.

**Required resolution:**
Define a status decision table with separate axes:
1. execution correctness;
2. inventory/coverage;
3. oracle quality;
4. report integrity;
5. provenance/identity;
6. independent verification tier;
7. declared threat-model coverage.

Do not collapse them into one numeric score. Any mandatory unknown must remain visible and block only the claim that depends on it. The CLI must never print an unqualified PASS.

### DSA-INT-05 — Mutation adequacy and independent replay need a frozen test-collection authority
**Severity: HIGH**

The oracle proposal requires predeclared mutations and reviewer-authored negative cases. The evaluator-compromise proposal requires independent replay of selected critical checks. The report-integrity proposal binds the exact test collection.

These requirements are mutually supportive, but the reviewed design needs a single source of truth for the expected mutation catalogue, test collection and oracle review status. Otherwise, a compromised or incomplete test runner could omit the very adversarial tests intended to detect its omissions.

**Required resolution:**
- freeze the required test/mutation inventory outside the evaluator-generated report;
- record expected test IDs and collection rules in the trusted invocation/release context;
- capture actual collected test IDs independently;
- fail or block when required tests are absent, skipped, filtered or not collected;
- preserve reviewer-added tests as separately attributable evidence.

### DSA-INT-06 — “Independent” roles must be reported as actual control boundaries, not labels
**Severity: MEDIUM**

The oracle and evaluator proposals correctly distinguish requirement authority, fixture author, oracle reviewer, implementation author, supervisor, evidence collector and assurance reviewer. They also warn that different filenames, classes or accounts do not prove independence.

The remaining integration requirement is a single per-run boundary matrix covering the actual people/principals, processes, hosts, repositories, trust stores and methods. The same person may occupy multiple roles, but the assurance result must disclose this and lower the independence claim.

**Required resolution:** use one normalized independence record with explicit SEPARATE, SHARED, OVERLAPPED or UNKNOWN values and evidence references. Do not infer independence from role names.

### DSA-INT-07 — Scope completeness must remain independent from diagnostic execution success
**Severity: MEDIUM**

The qualification correctly says a successful auditor self-test is not proof of coverage. The inventory clarification also correctly limits AST discovery to tracked Python modules and public top-level functions/classes under `hei_core/`, while leaving INTERACTION, END_TO_END and META unknown or not implemented.

**Required resolution:**
- preserve the two-result model;
- keep explicit package and repository exclusions;
- show the exact inventory perimeter and uncovered layers in every summary;
- do not call the repository “fully assured” or “SEI assured”;
- do not infer operational coverage of either live AI application.

## 4. Recommended integrated v0.1 contract

Before implementation, consolidate the existing documents into one short normative implementation contract or an explicit cross-reference map. It should contain:

1. **Invocation record:** trusted source commit/tree, scope, permitted checks, registry digest, evaluator digest, fixture/oracle set, test collection and task context.
2. **Inventory record:** exact Git-tree paths/modes/blobs, package perimeter, AST method/version, manifest reconciliation and exclusions.
3. **Execution envelope:** supervisor observations, process result, raw outputs, environment, shared-host limitations and completion state.
4. **Oracle/mutation record:** requirement traceability, fixture author/reviewer, expected labels, mutation catalogue, survivors and common-mode risks.
5. **Verification record:** digest/schema checks, independent inventory comparison, critical replay, test collection comparison and achieved V-tier.
6. **Result model:** separate execution, coverage, oracle, integrity, provenance and independence dispositions.
7. **Human report:** exact limitations, UNKNOWN layers, threat exclusions, failed checks and no-unqualified-PASS rule.

Do not create another generic assurance lifecycle. The existing documents already contain the core design. The missing work is contract integration and explicit acceptance semantics.

## 5. Bounded next steps

1. Produce the integrated acceptance/status table from the existing requirements.
2. Produce a single field-ownership and evidence-provenance map across the five documents.
3. Identify which trust inputs can actually be supplied in the intended environment.
4. If the external trust provider remains unavailable, define a clearly capped local-only prototype claim rather than inventing a trust service.
5. Only then seek the required task qualification and independent responsibility agreement.

## 6. Priority relationship to the Owner Idea Portfolio

This diagnostic candidate supports IDEA-07, Diagnostic Self-Assurance. It does not displace the higher-priority external application integration and pilot-readiness work identified in the separate Orville portfolio assessment.

It should remain a bounded third-priority stream. Do not allow detailed diagnostic design to become another substitute for the real operational pilot.

## 7. Status and non-actions

- Document review: COMPLETED for the five listed revisions.
- Contract integration: NOT COMPLETED.
- Integrated status/acceptance table: NOT CREATED.
- Implementation: NOT STARTED.
- Tests/schema compilation: NOT RUN.
- Runtime or host probes: NOT RUN.
- Task promotion/assignment: NONE.
- Memory Gate: no VALID result established.
- Independent authenticated Wilbur review: NOT ESTABLISHED.
- Canonical SEI and adjacent repositories: UNCHANGED.

**Disposition:** retain the DSA v0.1 candidate, resolve DSA-INT-01 through DSA-INT-05 before implementation, and keep it behind the real application integration and pilot-readiness priorities.
