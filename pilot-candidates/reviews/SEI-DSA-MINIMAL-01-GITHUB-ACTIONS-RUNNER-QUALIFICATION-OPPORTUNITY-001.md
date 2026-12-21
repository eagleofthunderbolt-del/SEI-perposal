# DSA-Minimal-01 — GitHub Actions Runner Qualification Opportunity Assessment 001

**Date:** 2026-12-22  
**Disposition:** ENVIRONMENT CANDIDATE IDENTIFIED; NOT QUALIFIED; NO WORKFLOW CHANGE OR RUN INITIATED.

## 1. Evidence inspected

Repository: `eagleofthunderbolt-del/SEI-perposal`.

Repository metadata:
- Default branch: `main`.
- Main branch head observed: `e8e8f55f6cfc67dbfc2b6e93fdaa01b395870683`.
- Repository is public; current Little Big man connection has push access but no admin permission.
- `.github/workflows` directory lookup against main returned HTTP 404. This assessment does not infer a workflow is installed on main.

Existing workflow branch:
- Branch: `restart/memory-gate-preflight-001`.
- Workflow path: `.github/workflows/memory-gate-preflight.yml`.
- Workflow name: `Memory Gate preflight (fail-closed)`.
- Triggers: push to `restart/memory-gate-preflight-001`; pull requests targeting `main`.
- Permissions: `contents: read`.
- Job runner label: `ubuntu-latest`.
- Steps: checkout v4, setup Python 3.12, run `governance/memory_gate/run_preflight.py`.
- No `workflow_dispatch` trigger is defined in the fetched workflow.

Recorded Actions run:
- Run ID: `50918512335`.
- Head SHA: `7f8727fe9e0dff268ac124491a33dfcfefef90cb`.
- Job ID: `157181022101`.
- Runner label: `ubuntu-latest`.
- Runner name: `GitHub Actions 1000004090`.
- Runner group: `GitHub Actions`.
- Run completed successfully. The job ran only the Memory Gate negative preflight; success means the expected fail-closed validation completed, not that any isolation capability was tested.

Pull request context:
- PR #1 remains open and draft.
- Head branch: `restart/memory-gate-preflight-001`.
- Base branch: `main`.
- PR is not merged.
- No PR changes were made during this assessment.

## 2. Opportunity

A GitHub-hosted `ubuntu-latest` runner is a concrete, separately provisioned environment candidate. Its actual mount, namespace, Landlock, user separation, and network restrictions have not been measured. The prior restricted local runner's results must not be projected onto it.

## 3. Proposed bounded qualification experiment

If the workflow gate and task authorization permit a dedicated run, add a separate no-secret, read-only qualification job on a dedicated branch. It should:
1. Record OS/kernel, runner identity, effective UID/GID, capabilities, installed confinement tools, and relevant security interfaces.
2. Test user/mount/network namespace creation independently, each with explicit timeout and exit status.
3. Test a disposable bind mount and read-only remount only if namespace creation succeeds; never touch workspace or host paths outside a temporary directory.
4. Query Landlock support and, if available, apply a minimal read-deny/write-deny policy to a child process with positive and negative controls.
5. Test a separate non-root evaluator identity, source-path denial, staged-directory write denial, and staged-object digest stability.
6. Record whether network denial can be enforced and independently observed; do not infer this from Git configuration or Trace2.
7. Emit machine-readable results and a concise text report; do not upload secrets, tokens, source credentials, or unrelated workspace data.

Do not install privileged daemons, alter host configuration, run untrusted pull-request code with write credentials, or treat a hosted-runner capability result as proof of production suitability. GitHub-hosted runner instances are ephemeral and their behavior can vary by image and policy.

## 4. Gate and risk

This assessment only identifies an existing execution path. It does not create or modify a workflow, trigger a run, consume additional Actions minutes, provision infrastructure, or authorize implementation. The current workflow's read-only permissions are a useful precedent but not a complete security design.

## 5. Disposition

- GitHub-hosted runner: AVAILABLE AS AN EXISTING CI EXECUTION PATH.
- Runner isolation capabilities: NOT TESTED.
- Dedicated qualification workflow: NOT CREATED.
- Qualification run: NOT INITIATED.
- Stager/adapter: NOT IMPLEMENTED.
- Evaluator: NOT STARTED.
- DSA acceptance tests: NOT RUN.
- DSA-Minimal-01: CANDIDATE ONLY.
- Independent oracle/review: NOT ESTABLISHED.
- Phase 2: PAUSED.
- Canonical SEI and protected systems: untouched.

**Conclusion:** A GitHub-hosted runner is the best concrete next environment candidate found so far. It must pass a dedicated capability qualification before any DSA security boundary is implemented or claimed.
