# SEI Task-State Snapshot — Append-Only Update 66 — 2026-12-22

## 1. Integrated DSA contract draft created

Artifact:
- `pilot-candidates/specifications/SEI-DSA-MINIMAL-01-DETERMINISTIC-CONTRACT-001.md`
- Commit: `62351c8ff177503b34e5f47eb4458d80dbf76715`
- Verified fetched blob: `3e471f55fc47b93e813ed864d8b73e3be29f42d6`
- Fetched content length: 16,017 characters.
- Disposition: INTEGRATED DESIGN DRAFT; NOT FROZEN; NOT INDEPENDENTLY REVIEWED; NOT OWNER-APPROVED.

The contract integrates the existing qualification packet, test adequacy findings, raw Git tree fixture bundle, executed Git parser observations, Unicode/case-fold observations, and Python canonical JSON probe.

## 2. Main specification decisions proposed for review

- Separate raw Git path-byte identity from UTF-8 display and portability normalization.
- Preserve raw paths losslessly as lowercase hex in the manifest/report identity field.
- Apply Git directory-aware tree ordering; ordinary Unicode/string sorting is not sufficient.
- Recognize regular blob, symlink, gitlink and tree modes explicitly. For the proposed v0.1 scope, only regular blob modes 100644 and 100755 qualify; symlink/gitlink beneath scope block rather than being followed.
- Treat invalid UTF-8 and Unicode/case-fold collisions as DSA portability-policy conditions, not as Git tree validity failures.
- Use a constrained schema-specific JSON profile: duplicate-key rejection, no NaN/Infinity/floats, fixed ASCII keys, explicit array/null semantics, compact UTF-8, one LF, stable typed errors, and profile/runtime binding. It is not RFC 8785/JCS.
- Define PASS, FAIL, BLOCKED and ERROR separately. Only PASS can carry COMPLETE_WITHIN_DECLARED_SCOPE.
- Separate path-set acceptance from provenance object metadata; path-plus-object identity would require a separately approved profile.
- Require read-only enforcement and attempted-write detection. Offline execution alone is not a no-write proof.
- Expand the previous ten composite tests into individually observable subcases.

## 3. Source basis and evidence limits

Reopened and inspected:
- Qualification packet blob `2af47eb503010f48a045373092992e99b370cfb7`.
- Raw Git tree fixture bundle blob `c6fba59c964ec095ebbaf8397c70acecb98f0268`.
- Test adequacy review blob `b756e1a373113d98e6fde4567a65c0e4ad1473ec`.
- Canonical JSON probe blob `6bf5a7d6fa88e30958580a1c4b4a202d409e6507`.
- Reference inventory blob `2312c555443ce1f043d2730f6544fc9b14f6ea50`.
- Latest prior task-state snapshot 65 blob `10551353577484c1972e995981652b29847d494a`.

The reference inventory binds candidate commit `3fef0d93d0438209a50f014eb65cf5cddd349c1c`, root tree `4389b30729f371406b25a43efa4f714a6ca567db`, and six tracked Python paths directly beneath `hei_core/`. It explicitly states the commit is unsigned and the scope is not a complete system boundary.

The local Git 2.47.3 and Python 3.13.5 experiments are bounded observations. They do not constitute independent oracle approval or cross-runtime verification.

## 4. Current DSA and operational state

- DSA-Minimal-01: CANDIDATE ONLY.
- Integrated contract: DRAFT; NOT FROZEN.
- Atomic fixture matrix: NOT FROZEN.
- Independent oracle review: NOT ESTABLISHED.
- Evaluator implementation: NOT STARTED.
- DSA acceptance tests: NOT RUN.
- Owner selection/task promotion/assignment: NOT ESTABLISHED.
- Bilateral qualification/authenticated Orville review: NOT ESTABLISHED.
- Baseline: ASSEMBLED — NOT FROZEN.
- Operational entry: BLOCKED / PREFLIGHT INCOMPLETE.
- Full HV-12: NOT RUN.
- SNR full event reconciliation: NOT COMPLETED.
- Memory Gate C6 Owner decision: UNRESOLVED.
- Phase 2: PAUSED.

## 5. Protected boundaries

The contract and this snapshot were added only to SEI-Proposals. Canonical SEI remains read-only. No Shouter, Odin, Hooker, connected application, governance baseline or runtime was modified. No evaluator code was created and no DSA acceptance test was run.

**Disposition:** One integrated specification draft was created and fetched back by blob identity. It is a reviewable candidate artifact, not an approved engineering task or implementation authorization.
