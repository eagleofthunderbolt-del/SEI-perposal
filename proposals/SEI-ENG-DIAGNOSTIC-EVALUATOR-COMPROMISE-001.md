# Diagnostic Assurance Evaluator Compromise and Independent Verification 001

**Record:** SEI-ENG-DIAGNOSTIC-EVALUATOR-COMPROMISE-001  
**Prepared:** 2026-12-21  
**Status:** Supplementary engineering proposal; not approved policy or implementation authorization  
**Parent:** SEI-ENG-DIAGNOSTIC-SELF-ASSURANCE-QUALIFICATION-001  
**Related:** SEI-ENG-DIAGNOSTIC-REPORT-INTEGRITY-001; SEI-ENG-DIAGNOSTIC-ORACLE-INDEPENDENCE-001; SEI-ENG-DIAGNOSTIC-INVENTORY-TRUST-BOUNDARY-001  
**Repository boundary:** Canonical SEI remains read-only. This proposal is stored only in SEI-Proposals.

## 1. Problem

The report-integrity design binds a report to inputs and execution metadata. That is insufficient if the evaluator itself is compromised and controls both the claimed result and the evidence bundle.

A malicious or defective evaluator could:
- claim checks ran when they did not;
- omit failing checks from its own execution record;
- fabricate stdout, exit codes, timestamps or test-collection results;
- hash fabricated outputs and produce a self-consistent bundle;
- report a trusted source commit while actually evaluating different bytes;
- bypass or replace the registered check implementation;
- alter the report renderer so limitations disappear;
- generate a false PASS and then correctly sign or hash that false PASS.

A perfectly consistent bundle can therefore be false. Internal self-consistency is not independent verification.

## 2. Threat model

Distinguish at least these adversaries/failure sources:

- **T1 — Accidental evaluator defect:** ordinary implementation error, exception handling bug or stale dependency.
- **T2 — Compromised evaluator process:** evaluator code deliberately lies about checks, inputs or outputs.
- **T3 — Compromised build/dependency:** evaluator is modified through its build toolchain, package or dependency.
- **T4 — Compromised execution host:** host can falsify process observations, files, clock, environment or storage.
- **T5 — Compromised invocation authority:** expected commit/tree, policy or test command supplied by an untrusted caller.
- **T6 — Compromised verifier:** verifier repeats evaluator assumptions or trusts evaluator-generated claims.
- **T7 — Colluding producer and reviewer:** nominally separate roles share control or coordinate a false result.

The assurance claim must state which threats are in scope. A local offline v0.1 tool cannot credibly claim resistance to a fully compromised host or colluding authority.

## 3. Trust-boundary principle

Do not ask the evaluator to be the sole witness to its own execution.

Separate:
1. **Invocation authority:** supplies expected source commit/tree, permitted command, scope, ruleset and fixture-set identity.
2. **Execution supervisor:** launches the evaluator and captures process-level facts independently of evaluator-authored report fields.
3. **Evaluator:** performs the inventory and checks; treated as the system under evaluation.
4. **Evidence collector:** captures raw artifacts, process status and immutable references without accepting evaluator claims as verified facts.
5. **Independent verifier:** checks bundle structure, provenance, execution evidence and selected outcomes using a materially different path.
6. **Assurance reviewer:** decides whether the evidence supports the stated assurance claim, including residual risks.

These are logical trust roles. They need not be separate services in a prototype, but any co-location must be declared and reduces independence. If all roles run inside one compromised process or host, they do not provide independent assurance against that compromise.

## 4. Minimum independent execution envelope

For a bounded offline prototype, a trusted wrapper or harness outside the evaluator process should:
- receive expected commit/tree and allowed scope from the invocation context;
- resolve source objects from the expected immutable Git tree, not a moving branch;
- record the exact executable, evaluator artifact digest, command and dependency lock;
- launch the evaluator with a constrained environment;
- capture start/end observations, exit status, stdout/stderr and output file digests;
- record timeout, signal, crash and incomplete-output conditions;
- reject unexpected output paths or writes outside a designated output directory;
- seal a supervisor-generated execution record separately from evaluator-generated results.

This improves separation against a dishonest evaluator process, but does not defeat a compromised host or wrapper. State that limitation explicitly.

Do not describe wrapper-captured process status as proof that every claimed internal check ran. It proves only the process-level observations the wrapper can independently make.

## 5. Independent verification paths

The verifier should not simply parse the evaluator's final PASS field. It should independently:
- verify expected commit/tree against trusted invocation context;
- read Git blobs by object ID and check tree entry modes;
- recompute source, evaluator, manifest, fixture and raw-output digests;
- reconstruct the declared module inventory using an independent or materially different method where feasible;
- compare evaluator inventory output with the independently reconstructed inventory;
- inspect the execution supervisor record and test-collection evidence;
- rerun a selected, predeclared subset of critical checks from immutable inputs;
- execute independently authored known-good/known-bad fixtures;
- compare actual results against separately reviewed expected outcomes;
- validate that exclusions, UNKNOWN layers and failed checks remain visible in the report.

A second verifier that imports the same evaluator module, uses the same parser and trusts the same manifest is not a materially independent path. Shared components must be listed as common-mode dependencies.

## 6. Independent verification tiers

Use explicit tiers rather than a binary independent/not-independent claim:

- **V0 — Self-reported:** evaluator-generated report only. No independent verification.
- **V1 — Envelope checked:** external invocation and supervisor record checked; report/result digests recomputed.
- **V2 — Evidence cross-check:** verifier independently checks source inventory, artifact bindings and test collection.
- **V3 — Critical-path replay:** verifier independently reruns selected critical checks and adversarial fixtures.
- **V4 — Diverse evaluator:** materially separate evaluator implementation or independent assurance system evaluates the same immutable inputs.

V1–V4 are not automatic guarantees against host compromise or collusion. Record exact verifier version, shared dependencies, execution boundary and limitations. A higher tier cannot compensate for an untrusted expected source identity.

## 7. Independence matrix

For each run, record whether these boundaries are separated or shared:

| Boundary | Separate | Shared | Unknown |
|---|---|---|---|
| Invocation authority / evaluator | | | |
| Supervisor / evaluator process | | | |
| Evidence collector / evaluator | | | |
| Verifier / evaluator implementation | | | |
| Inventory method / evaluator inventory | | | |
| Oracle author / implementation author | | | |
| Reviewer / producer | | | |
| Host / evaluated process | | | |
| Trust store / bundle | | | |

Do not infer separation from different filenames, classes, accounts or labels. Record actual execution and control boundaries.

## 8. Failure handling

- Missing supervisor record: execution provenance UNKNOWN; no unqualified PASS.
- Supervisor/evaluator commit mismatch: FAIL.
- Evaluator reports success but process exits abnormally: BLOCKED/FAIL.
- Output set differs from declared schema: FAIL.
- Inventory disagreement: INCOMPLETE or DISPUTED pending resolution.
- Critical replay disagrees with evaluator: DISPUTED; preserve both evidence sets.
- Verifier shares a critical dependency with evaluator: disclose common-mode risk and cap the independence claim.
- Invocation authority cannot be authenticated or independently trusted: source authorization UNKNOWN; no authorization claim.
- Host compromise in threat scope with no trusted measurement mechanism: assurance against that threat NOT ESTABLISHED.

Never resolve disagreement by overwriting the losing result. Preserve both bundles, exact inputs, verifier output and disposition.

## 9. Adversarial tests

| ID | Scenario | Required result |
|---|---|---|
| EC-01 | Evaluator fabricates a PASS without running checks | Supervisor/replay detects absent execution evidence |
| EC-02 | Evaluator omits a failing check from its report | Independent registry/collection comparison detects omission |
| EC-03 | Evaluator claims expected commit but reads different tree | Blob/tree verification detects mismatch |
| EC-04 | Evaluator fabricates exit code in its report | Supervisor-captured process status prevails |
| EC-05 | Evaluator writes undeclared output files | Envelope detects unexpected outputs |
| EC-06 | Evaluator suppresses an exception and reports PASS | Replay or process/evidence checks detect inconsistency |
| EC-07 | Verifier imports evaluator's inventory function | Independence classification records shared method |
| EC-08 | Evaluator and verifier share compromised parser | Common-mode risk disclosed; diverse verification not claimed |
| EC-09 | Invocation supplies attacker-selected expected digest | Trusted-context validation rejects or marks source trust UNKNOWN |
| EC-10 | Host alters both evaluator and wrapper | Host threat remains unmitigated; assurance claim explicitly limited |
| EC-11 | Reviewer and producer share one unverified identity | Independent authorship NOT ESTABLISHED |
| EC-12 | Critical replay disagrees with evaluator | DISPUTED; both results preserved |
| EC-13 | Supervisor record is missing or malformed | BLOCKED; no PASS |
| EC-14 | Evaluator changes its own report after supervisor capture | Digest mismatch |
| EC-15 | Test collection differs from authorized invocation | FAIL/BLOCKED |

## 10. v0.1 recommendation

Do not attempt a heavyweight remote attestation architecture in v0.1. Instead:
- make the evaluator explicitly self-reporting and not a trusted witness;
- define a minimal external invocation record and process supervisor;
- bind expected commit/tree outside the evaluated bundle;
- independently recompute artifact digests;
- independently reconstruct the narrow declared inventory;
- replay a small critical subset of checks and fixtures;
- report a capped verification tier and common-mode limitations;
- make no claim of protection against a compromised host, compromised invocation authority or colluding actors.

If no genuinely separate supervisor/verifier boundary is available, label the result SELF_REPORTED and limit its use accordingly.

## 11. Acceptance criteria

A future implementation cannot claim independent-verification PASS unless:
1. trusted invocation context supplies the expected source identity and allowed scope;
2. evaluator and supervisor execution records are distinct;
3. supervisor captures process status and output digests independently;
4. verifier recomputes all bound digests;
5. inventory is cross-checked through a materially different path;
6. critical replay fixtures are independently authored/reviewed;
7. missing, conflicting or incomplete evidence blocks PASS;
8. common-mode dependencies and role overlaps are disclosed;
9. verification tier matches the work actually performed;
10. adversarial tests EC-01 through EC-15 pass or have explicitly approved, scoped dispositions;
11. the report states which threat classes remain unmitigated;
12. no report claims host-level attestation or authenticated identity without evidence.

## 12. Authorization and current status

This is a supplementary engineering proposal for the existing DSA v0.1 candidate. It is not a new Task, formal Phase 2 review, implementation authorization, governance amendment or pilot approval.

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
