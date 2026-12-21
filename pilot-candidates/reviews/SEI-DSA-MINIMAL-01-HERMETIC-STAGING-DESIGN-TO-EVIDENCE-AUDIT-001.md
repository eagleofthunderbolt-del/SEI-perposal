# DSA-Minimal-01 — Hermetic Staging Design-to-Evidence Audit 001

**Date:** 2026-12-22  
**Disposition:** SELF-REVIEW / EVIDENCE TRACEABILITY ONLY; NOT INDEPENDENTLY REVIEWED; NOT FROZEN; NO IMPLEMENTATION.

## 1. Purpose

Compare Hermetic Object-Database Staging Design Note 001 against the fetched-back staging probes and runner capability checks. The question is not whether individual Git behaviors were reproduced, but whether the proposed stager/evaluator boundary has been implemented and qualified.

Sources inspected:
- `pilot-candidates/specifications/SEI-DSA-MINIMAL-01-HERMETIC-OBJECT-DATABASE-STAGING-DESIGN-001.md`
- `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-SYNTHETIC-HERMETIC-STAGING-PROBE-001.md`
- `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-SYNTHETIC-HERMETIC-STAGING-PROBE-002.md`
- `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-NONROOT-STAGING-ACCESS-CONTROL-PROBE-001.md`
- `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-READONLY-MOUNT-CAPABILITY-CHECK-001.md`
- `pilot-candidates/reviews/SEI-DSA-MINIMAL-01-PROCESS-FILESYSTEM-CONFINEMENT-CAPABILITY-CHECK-001.md`

## 2. Claim-to-evidence matrix

| Design claim / requirement | Existing evidence | Audit disposition |
|---|---|---|
| Ordinary reachable graph can be packed and imported into a fresh bare DB | Probe 001 STG-01: one synthetic commit/tree/blob successfully packed/imported | DEMONSTRATED for one positive fixture only |
| Missing required object causes pack generation to fail | Probe 001 STG-02: one removed loose blob caused pack-objects failure | DEMONSTRATED for one fixture; no general transport guarantee |
| Replacement refs cannot change pinned tree during staging | Probe 001 STG-07: replacement-aware and replacement-disabled tree IDs differed; staged DB retained original | DEMONSTRATED for one synthetic fixture |
| Source alternates are detected before traversal | Probe 001 STG-04: fixture preflight detected an alternates file | DETECTION ONLY; no production rejection path |
| Alternate-only objects are reachable when alternates are configured | Probe 002 STG-09 reproduced alternate-only object visibility | THREAT REPRODUCED; enforcement absent |
| Inherited object-directory redirection can redirect writes | Probe 002 STG-10 reproduced GIT_OBJECT_DIRECTORY redirection | THREAT REPRODUCED; environment sanitizer absent |
| Promisor lazy fetch can occur | Probe 002 STG-08 local positive control observed fetch child and blob retrieval | THREAT REPRODUCED for local file transport |
| Guarded production stager rejects promisor sources without fetching | No integrated stager; earlier separate probe showed GIT_NO_LAZY_FETCH suppressing fetch in a tested command | NOT DEMONSTRATED as a stager policy |
| Read-only object lookup is non-mutating | Probe 002 STG-11: one object-file inventory unchanged | NARROW OBSERVATION ONLY |
| Staged DB is immutable against evaluator | Probe 002 STG-12 chmod failed under root; non-root DAC probe denied writes for UID 65534 | PARTIAL DAC CONTROL; NO MOUNT OR PRIVILEGED-RESISTANCE QUALIFICATION |
| Evaluator cannot access source path | Non-root DAC probe denied traversal of one mode-0700 source path | NARROW PATH CONTROL; no evaluator process or production boundary |
| Evaluator receives no credentials, remotes, source FDs, or inherited Git redirection | No integrated evaluator launch or hostile environment matrix | NOT TESTED |
| Stager/evaluator identities and process state are separated | Non-root DAC probe used UID 65534 for a shell command, not an integrated stager/evaluator pair | NOT ESTABLISHED |
| Network access is denied and independently observed | No network namespace; no kernel process/network monitor; local file:// positive controls only | NOT TESTED |
| Exact object closure and allowed extra-object policy are independently verified | No independent graph oracle or exact inventory comparison | NOT TESTED |
| Stable failure classifications and deterministic result serialization | No adapter/evaluator implementation or acceptance suite | NOT TESTED |
| Independent reviewer validates fixtures and oracle | No independent reviewer evidence | NOT ESTABLISHED |

## 3. Main engineering finding

The current evidence supports three separate conclusions, which must not be collapsed:

1. **Git threat behaviors have been reproduced.** Lazy fetch, alternate-object visibility, environment redirection, replacement-ref interference, and root's ability to bypass chmod were observed in bounded synthetic experiments.
2. **A narrow DAC boundary has been demonstrated.** UID 65534 could read a staged file, could not write/create in the staged directory, and could not traverse one protected source path.
3. **The proposed security boundary has not been implemented or qualified.** No single run has exercised the proposed stager policy, staged-store sealing, evaluator launch, source-path denial, and network restrictions as an integrated system.

The design's strongest statements therefore remain requirements, not demonstrated properties. In particular, detecting an alternates file in a test fixture is not equivalent to a production stager rejecting it. Demonstrating that a non-root shell is denied by mode bits is not equivalent to proving evaluator isolation or immutable staging.

## 4. Required closure sequence

Do not spend more cycles repeating capability discovery in the current runner. The mount operations were denied; Landlock returned ENOSYS; systemd was offline; no visible AppArmor/SELinux policy interface or bubblewrap/firejail helper was found.

A future target runner should be qualified first, before adapter implementation:

1. Demonstrate an enforced read-only view or a tested process-level filesystem policy against the evaluator's actual identity and privilege set.
2. Demonstrate source-path denial and staged-store write denial using the actual evaluator process, with positive controls proving the tests detect access when policy is absent.
3. Demonstrate stager environment sanitization by injecting each relevant Git redirection/config variable and proving it is removed or rejected before Git invocation.
4. Run promisor and alternate-only positive controls through the actual stager entry point; prove fail-closed behavior and absence of retrieval/import from unapproved stores.
5. Independently enumerate and compare the required object graph, commit/tree bindings, and allowed extra-object policy.
6. Capture process/network enforcement evidence separately. Git Trace2 alone is not a kernel-level monitor.
7. Obtain a reviewer who did not author the implementation, fixtures, or this audit to challenge the oracle and failure cases.

If a suitable runner is unavailable, retain the current candidate and defer implementation. Do not relabel the current runner's DAC result as hermetic staging.

## 5. Disposition

- Design proposal: remains PROPOSED.
- Evidence audit: completed as a self-review only.
- Stager/adapter: NOT IMPLEMENTED.
- Evaluator: NOT STARTED.
- DSA acceptance tests: NOT RUN.
- Independent oracle/review: NOT ESTABLISHED.
- DSA-Minimal-01: CANDIDATE ONLY.
- Owner selection/task promotion/assignment: NOT ESTABLISHED.
- Phase 2: PAUSED.
- Canonical SEI and protected systems: untouched.

**Conclusion:** The next meaningful engineering dependency is a runner with enforceable filesystem/process isolation, not another design revision. This audit does not authorize implementation or candidate promotion.
