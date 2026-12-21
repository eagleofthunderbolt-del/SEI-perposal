# Diagnostic Self-Assurance v0.1 — Oracle Independence and Mutation Adequacy 001

**Record:** SEI-ENG-DIAGNOSTIC-ORACLE-INDEPENDENCE-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary engineering clarification; not an approved Task, implementation authorization, or policy  
**Parent:** SEI-ENG-DIAGNOSTIC-SELF-ASSURANCE-QUALIFICATION-001  
**Repository boundary:** Canonical SEI inspected read-only. This note is stored only in SEI-Proposals.

## 1. Problem

The qualification requires fixed known-outcome fixtures, a deliberate false-PASS check, and independent review. Those requirements are necessary but incomplete.

A test suite can contain expected outcomes and still be circular if:
- the evaluator generates the fixture and its expected label using the same logic;
- the check author defines the only oracle for what counts as correct;
- fixtures are derived from the manifest being evaluated;
- all negative tests are tailored to known implementation branches;
- the same defect exists in both the evaluator and its test oracle;
- a reviewer only reruns the author's tests without challenging their adequacy.

The engineering objective is not an impossible claim of absolute independence. It is to make the sources of expected truth, implementation, and evaluation meaningfully separate and to disclose residual common-mode risks.

## 2. Separate five roles

Keep these roles distinct in the record, even if a small project cannot always staff them with different people:

1. **Requirement authority:** defines the invariant or expected behavior from the approved requirement, not from the implementation.
2. **Fixture author:** creates concrete known-good, known-bad, boundary and malformed inputs.
3. **Oracle reviewer:** independently checks the expected labels and rationale against the requirement.
4. **Implementation author:** writes the auditor/check under test.
5. **Assurance reviewer:** challenges test adequacy, introduces additional negative cases, and reproduces the exact immutable handoff.

One person may perform more than one role only when the overlap is declared. Role overlap reduces independence and must not be described as independent verification. An author cannot independently verify their own expected labels merely by running their own tests twice. Humanity has invented enough ceremonial repetition already.

## 3. Oracle record contract

Every known-outcome fixture should have a small review record containing:

- fixture_id and fixture_version;
- requirement_id and exact requirement revision;
- input artifact digest;
- expected outcome and rationale;
- failure modes the fixture is intended to expose;
- fixture author and oracle reviewer attribution;
- review status and timestamp;
- known limitations and related fixtures;
- expected-output digest.

Expected labels should be derived from requirement semantics and manually reviewed examples, not computed by calling the implementation under test. The expected-output record must be stored separately from generated evaluator output.

For any fixture whose expected outcome cannot be justified from an approved requirement or a stable independently reviewed invariant, label it EXPERIMENTAL/UNVERIFIED and do not use it to support PASS.

## 4. Independence is multidimensional

Do not collapse independence into a boolean. Record at least:

- **Artifact independence:** oracle and implementation are not generated from the same output or mutable manifest.
- **Author independence:** different accountable authors, where available.
- **Method independence:** the oracle uses a different reasoning path from the implementation.
- **Execution independence:** reviewer reproduces from a clean checkout and immutable commit.
- **Authority independence:** expected behavior traces to an approved requirement or authorized reference.
- **Identity assurance:** attribution is authenticated or explicitly self-attested/unverified.

A test may be execution-independent but not author-independent. A fixture may be author-independent but have no approved requirement authority. Report each dimension separately.

## 5. Mutation adequacy protocol

Mutation testing should challenge whether the test suite can detect plausible defects, not merely report a mutation score.

For v0.1, define a bounded mutation catalogue:

| Family | Example mutation | Required detection |
|---|---|---|
| Inventory omission | Skip one tracked module | Missing inventory item |
| Symbol omission | Ignore a public top-level function | Missing symbol mapping |
| Signature blindness | Normalize away parameter changes | Stale signature binding |
| Path confusion | Read mutable worktree instead of Git blob | Commit/blob mismatch |
| Manifest trust | Accept duplicate or unknown subject IDs | Manifest rejection |
| Evidence integrity | Ignore a changed evidence digest | Integrity failure |
| Oracle inversion | Treat known-bad fixture as passing | FALSE_PASS detected |
| Error laundering | Convert exception/missing fixture into PASS | BLOCKED/FAIL |
| Scope inflation | Treat UNKNOWN end-to-end layer as covered | Coverage remains UNKNOWN |
| Report tampering | Alter status after evaluation | Report integrity/reproduction failure |

Each mutation must have:
- a unique mutation ID;
- exact source or fixture transformation;
- expected detector/test;
- expected status;
- observed result;
- surviving-mutant disposition.

A surviving mutant is not automatically a test failure if it is demonstrably equivalent or outside declared scope. However, the justification must be independently reviewed. Never silently discard surviving mutants.

## 6. Avoid a single mutation score as assurance

Report counts by mutation family:
- mutations attempted;
- detected;
- survived;
- equivalent with rationale;
- invalid/unexecutable;
- not run.

A single aggregate percentage can conceal a catastrophic blind spot. For example, catching every malformed-manifest mutation but none of the false-PASS mutations should not look reassuring.

Acceptance should require detection of every predeclared critical mutation, especially false-PASS, evidence laundering, inventory omission and UNKNOWN-to-PASS scope inflation. Any unclassified survivor blocks an unqualified auditor-assurance PASS.

## 7. Common-mode failure controls

At least these common-mode risks must be considered:

1. Same parser bug in inventory and evaluator.
2. Same canonicalization bug in manifest hashing and report verification.
3. Same author bias in fixture labels and implementation behavior.
4. Same stale requirement source copied into both fixture and manifest.
5. Test discovery silently omits the adversarial test module.
6. CI reports success while not running the intended test command.
7. Reviewer reproduces the wrong commit or a modified working tree.
8. The mutation harness itself omits or misapplies mutations.

Controls:
- keep expected commit/tree in trusted invocation context;
- keep oracle records separate from implementation and manifest;
- inspect the exact CI command and test collection output;
- require a reviewer-authored mutation not supplied by the implementer;
- bind reviewer reproduction to exact commit/tree and test collection;
- independently inspect mutation-harness inventory and selected mutation list;
- record all known shared dependencies and residual common-mode limitations.

These controls reduce risk; they do not prove independence in an absolute sense.

## 8. Proposed v0.1 assurance output

Add a separate section to the report:

```text
oracle_assurance:
  requirement_traceability: PASS | FAIL | UNKNOWN
  fixture_review: PASS | FAIL | UNKNOWN
  author_separation: INDEPENDENT | OVERLAPPED | UNKNOWN
  method_separation: DISTINCT | SHARED | UNKNOWN
  reviewer_reproduction: PASS | FAIL | NOT_RUN
  reviewer_authorship: AUTHENTICATED | SELF_ATTESTED | UNKNOWN
  mutation_adequacy:
    critical_mutations_detected: <n>
    critical_mutations_survived: <n>
    unclassified_survivors: <n>
  common_mode_risks: [...]
```

This is not a new overall PASS formula by itself. The acceptance policy must define which UNKNOWN states block assurance. For v0.1, any unreviewed oracle, unclassified critical mutant, or missing independent reproduction must prevent an unqualified assurance PASS.

## 9. Additional acceptance tests

| ID | Test | Required result |
|---|---|---|
| OI-01 | Fixture expected label generated by implementation under test | Reject fixture as circular |
| OI-02 | Fixture lacks requirement traceability | EXPERIMENTAL/UNVERIFIED; cannot support PASS |
| OI-03 | Fixture author is also sole oracle reviewer | Independence marked OVERLAPPED |
| OI-04 | Critical mutation survives | Assurance FAIL or BLOCKED pending disposition |
| OI-05 | Mutation omitted from predeclared mutation inventory | Inventory discrepancy exposed |
| OI-06 | Reviewer runs different commit/tree | Reproduction rejected |
| OI-07 | Test collection omits adversarial suite | Assurance BLOCKED/FAIL |
| OI-08 | UNKNOWN layer is relabeled covered by report formatting | Report verification fails |
| OI-09 | Oracle record changes after review | Review invalidated by digest mismatch |
| OI-10 | Reviewer-authored negative case contradicts expected behavior | Status DISPUTED until resolved |

## 10. Scope and authorization

This is a design clarification for the existing DSA v0.1 candidate, not a competing candidate or a formal Phase 2 review.

No implementation is authorized by this note. No Task is selected, promoted, assigned or started. The existing operational pilot preflight remains separate. Phase 2 remains paused.

No canonical SEI, Shouter, Odin, Hooker, workflow, Owner decision or runtime file was modified. No tests were run. Independent review by another authenticated participant is NOT ESTABLISHED.
