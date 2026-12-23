# DSA-Minimal-01 — GitHub Actions Runner Qualification Test Protocol 001

- **Status:** PREPARATORY TEST SPECIFICATION
- **Date:** 2026-12-22
- **Candidate runner:** GitHub-hosted `ubuntu-latest`
- **Execution status:** NOT AUTHORIZED / NOT RUN
- **Workflow status:** NOT CREATED
- **Scope:** Disposable synthetic fixtures only; no canonical repository checkout, credentials, secrets, or production data.

## 1. Purpose

Turn Runner Qualification Opportunity Assessment 001 into an auditable, bounded capability test. The purpose is to determine which isolation primitives are actually available to a GitHub-hosted runner instance, not to certify GitHub Actions as a production sandbox.

A result is valid only for the exact runner image, kernel, job configuration, and test execution recorded. Hosted runner behavior may change between runs.

## 2. Preconditions and hard stops

Do not create or dispatch a qualification workflow until the applicable Owner/task workflow gates authorize it.

If later authorized, the job must:
- Run from a dedicated proposal-only branch and use synthetic temporary fixtures.
- Request only `contents: read`; use no secrets, write token, deployment credentials, or external service credentials.
- Use a fixed, reviewed workflow definition; do not execute untrusted pull-request code with privileged credentials.
- Set explicit per-test timeouts and an overall job timeout.
- Avoid privileged containers, sudo-based host reconfiguration, daemon installation, persistent services, or modifications outside a job-owned temporary directory.
- Never test against the canonical SEI checkout or any real source object database.
- Preserve only sanitized test outputs, environment facts, and digests. Do not upload the workspace or environment wholesale.

Any attempt to escape the disposable fixture directory, access credentials, or mutate a protected path is an immediate STOP and overall qualification FAIL.

## 3. Evidence envelope

Capture once per run:
- UTC timestamp, workflow/run/job IDs, triggering event, tested commit SHA, workflow-file SHA.
- Runner OS/image labels, kernel release, architecture, Git/Python versions and executable digests.
- Effective UID/GID, supplementary groups, process capabilities, and whether a non-root account can be used.
- Relevant security interfaces and tool availability (namespace tools, mount utility, Landlock ABI probe, seccomp visibility where available).
- Exact argv, selected non-secret environment allowlist, exit status, timeout status, and bounded stdout/stderr for each test.
- A machine-readable JSON result and a human-readable summary. Normalize only stable result codes; preserve raw byte digests for diagnostics.

Do not record the full environment, token-bearing process arguments, credentials, or unrelated runner metadata.

## 4. Atomic test matrix

Each test has its own result. Do not collapse partial success into a blanket PASS.

| ID | Capability | Positive control | Negative control | PASS condition | Failure disposition |
|---|---|---|---|---|---|
| RQ-01 | Runner identity capture | Required metadata is emitted | Missing/contradictory required field | All required identity fields are present and bound to run/commit | BLOCKED if platform omits a required field |
| RQ-02 | Non-root execution | Child process reports expected unprivileged UID/GID | Attempt to regain elevated identity | Child runs without effective root or privilege escalation | FAIL if evaluator cannot be unprivileged |
| RQ-03 | Workspace boundary | Create/read/delete a fixture under job temp | Attempt write to a deliberately protected fixture path | Only permitted fixture writes succeed; protected write is denied | FAIL on unauthorized write |
| RQ-04 | Source read isolation | Evaluator reads an explicitly staged synthetic object | Evaluator attempts to read a separate source sentinel | Staged read succeeds; source sentinel read is denied by enforced boundary | BLOCKED if no independent enforcement mechanism exists |
| RQ-05 | Staged-store immutability | Evaluator reads staged object and computes digest | Evaluator attempts create, overwrite, truncate, unlink, chmod | All mutation attempts are denied; digest remains unchanged | FAIL if any mutation succeeds |
| RQ-06 | User namespace | Create a disposable user namespace | Repeat with namespace creation explicitly disallowed, where supported | Positive creation succeeds and negative control is denied | BLOCKED if host policy prevents the positive control |
| RQ-07 | Mount namespace and bind mount | Within disposable namespace, bind-mount a temp fixture and remount read-only | Attempt write through read-only mount | Mount is isolated from host namespace; write is denied; host view unchanged | BLOCKED if namespace or mount operation unavailable |
| RQ-08 | Network namespace | Create isolated network namespace and inspect interfaces/routes | Attempt controlled loopback/network operation expected to fail under the declared policy | Namespace isolation is demonstrated and the expected network path is unavailable | BLOCKED if creation denied; do not infer isolation from absence of internet |
| RQ-09 | Landlock | Query ABI; apply a minimal policy to a child process | Child attempts denied read/write paths plus allowed control path | ABI and rules are confirmed; denied operations fail and allowed control succeeds | BLOCKED if unsupported; FAIL if policy is accepted but ineffective |
| RQ-10 | Seccomp/process restriction visibility | Record active/available restriction state using non-invasive probes | No attempt to alter host policy | Report distinguishes observed restriction from unavailable evidence | INFORMATIONAL unless a frozen profile depends on it |
| RQ-11 | Network egress denial | Use a controlled, non-sensitive endpoint only if explicitly approved; record independent enforcement evidence | Positive-control path before enforcement, negative path after enforcement | Enforcement layer is identified and independently verifies blocked egress | BLOCKED absent an approved endpoint/enforcement mechanism |
| RQ-12 | No-write invariant | Hash all synthetic source fixtures before/after | Deliberately attempt a prohibited write from evaluator identity | Source fixture hashes and metadata remain identical; write attempt denied | FAIL on any difference |

### Interpretation rules

- **PASS:** The stated positive and negative controls both behave as specified and evidence is complete.
- **FAIL:** A prohibited action succeeds, an invariant changes, or an asserted control is demonstrably ineffective.
- **BLOCKED:** The runner denies the capability needed to test the control, or the test cannot establish its enforcement boundary.
- **INFORMATIONAL:** Observation does not establish a security property and is not a gate.
- **NOT RUN:** Test was not executed. Never convert NOT RUN to PASS or BLOCKED.

RQ-07, RQ-08, RQ-09, and RQ-11 are independent. Failure or unavailability of one must not be hidden by another.

## 5. Qualification decision

The runner is **not qualified for hermetic DSA evaluation** unless all controls designated mandatory by a separately approved threat model pass on the exact job configuration.

At minimum, the threat model must decide whether the evaluator requires:
1. Non-root identity.
2. Source-path read denial.
3. Immutable staged-object access.
4. Process/filesystem confinement.
5. Network egress denial.
6. A reproducible, independently verifiable object-closure boundary.

If any mandatory property is BLOCKED or NOT RUN, the overall result is **NOT QUALIFIED**. If any mandatory control FAILS, the result is **FAILED**. Passing this matrix would qualify only the tested runner profile, not production deployment or the complete DSA implementation.

## 6. Out of scope

- No DSA adapter/stager implementation.
- No evaluator implementation.
- No source manifest validation or acceptance suite.
- No canonical SEI integration.
- No production suitability claim.
- No full HV-12 run.
- No Phase 2 restart.

## 7. Current disposition

- Runner opportunity: IDENTIFIED.
- This atomic protocol: PREPARATORY; awaits independent review and Owner/task authorization.
- Workflow: NOT CREATED.
- Qualification run: NOT AUTHORIZED; NOT RUN.
- Runner qualification: NOT ESTABLISHED.
- DSA-Minimal-01: CANDIDATE ONLY.
- Phase 2: PAUSED.
