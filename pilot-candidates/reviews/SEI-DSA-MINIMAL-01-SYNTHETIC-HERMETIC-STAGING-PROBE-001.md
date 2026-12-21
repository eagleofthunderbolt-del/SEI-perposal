# DSA-Minimal-01 — Synthetic Hermetic Staging Probe 001

**Date:** 2026-12-22  
**Disposition:** BOUNDED LOCAL EXPERIMENT; FOUR OBSERVATIONS RECORDED; NOT AN IMPLEMENTATION; NOT AN ACCEPTANCE TEST; NOT INDEPENDENTLY REVIEWED.

## 1. Purpose and boundary

Exercise a small subset of Hermetic Object-Database Staging Design Note 001 using disposable synthetic Git repositories. The experiment checks whether a reachable commit graph can be packed into a fresh bare object database, whether the pinned original tree survives replacement-ref interference when replacement processing is disabled, whether source alternate metadata can be detected before traversal, and whether missing required objects cause pack generation to fail.

Only temporary directories under a fresh `/tmp` directory were used. A shell cleanup trap removed the entire fixture root at process exit. Git version was 2.47.3. System and global Git configuration were disabled; a controlled empty HOME and `/dev/null` global config were used. No network transport or external endpoint was configured or used.

## 2. Results

### STG-01 — Complete ordinary repository: PASS

A synthetic worktree contained `hei_core/a.py` and an unrelated documentation file. Its commit was pushed to a temporary bare source repository. The source commit was supplied to:

- `git --git-dir=<source> pack-objects --stdout --revs`
- `git --git-dir=<fresh-target> index-pack --stdin`

Both commands ran with `GIT_NO_REPLACE_OBJECTS=1` and `GIT_NO_LAZY_FETCH=1`.

Observed:
- Commit: `ff0a4f4c5616ee96a2131085bf80daf3aa108703`
- Original root tree: `5f00e88d695fdd953f4b64df0afe1ec231225bb3`
- Selected Python blob: `11b15b1a4584b08fa423a57964bdbf018b0da0d5`
- Pack stream length: 359 bytes.
- Staged commit resolved to the exact original root tree.
- Selected blob was present in the staged object database.
- No alternates file or `.promisor` pack marker was present in the staged target.

This establishes a positive synthetic pack/import control for this fixture only. It does not establish exact graph minimality, deterministic pack bytes, or source authenticity.

### STG-07 — Replacement-ref interference: PASS

A second synthetic commit with a different tree was created. A replacement ref was installed in the source repository so default object resolution of the original commit returned the replacement tree.

Observed:
- Default replacement-aware tree: `8d26436e75ecc545f50a1288e6938ca880bee8fe`
- Original tree with replacement processing disabled: `5f00e88d695fdd953f4b64df0afe1ec231225bb3`
- Tree resolved from the staged database with `GIT_NO_REPLACE_OBJECTS=1`: `5f00e88d695fdd953f4b64df0afe1ec231225bb3`

The staging command used `GIT_NO_REPLACE_OBJECTS=1`; the staged result preserved the pinned original tree in this fixture.

### STG-04 — Source alternates metadata detection: PASS (detection only)

An `objects/info/alternates` file was added to a disposable source repository and detected by the fixture preflight check before traversal.

This test verifies detection of a non-empty alternates file only. It does **not** demonstrate that a production stager rejects it, nor that alternate objects cannot be read if traversal is mistakenly allowed to proceed.

### STG-02 — Missing required object: PASS (fail-closed observation)

A valid synthetic commit was created and pushed to a temporary bare source repository. The loose object for its required file blob was then removed. Running `pack-objects --stdout --revs` for that commit exited unsuccessfully with:

`fatal: unable to read 74b7bc04b4b48366befb01898339cafabfb15edc`

No pack success was reported. This is a bounded missing-object failure observation, not proof against all lazy-fetch, alternate, or transport paths.

## 3. Limitations

Not tested:
- reachable promisor remote positive control within the stager;
- OS-level network denial or kernel-level network monitoring;
- process-tree monitoring;
- inherited environment-variable attack matrix;
- alternate-only object retrieval after detection;
- pack corruption, shallow repositories, SHA-256 repositories, malformed objects, or object hash validation adversarial cases;
- object-graph completeness against an independent oracle;
- staged-store immutability or read-only mount enforcement;
- evaluator access to source paths, credentials, or staging workspace;
- stager/evaluator process identity separation;
- repeatability across operating systems or Git builds;
- independent review or Owner approval.

The experiment did not invoke a network namespace or claim network isolation. Git trace and command outcomes are not kernel-level proof of process or network restrictions.

## 4. Disposition

Four bounded observations were recorded: STG-01 PASS, STG-07 PASS, STG-04 detection-only PASS, and STG-02 fail-closed PASS. These results support continuing the staging investigation but do not qualify the proposed architecture as hermetic.

No adapter or evaluator was implemented. No DSA acceptance suite was run. DSA-Minimal-01 remains CANDIDATE ONLY. Phase 2 remains PAUSED. Only SEI-Proposals was used as a publication target; canonical SEI and other protected systems were not modified.
