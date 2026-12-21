# DSA-Minimal-01 — Object Closure and Source-Binding Fixture Plan 001

**Record ID:** SEI-DSA-MINIMAL-01-OBJECT-CLOSURE-FIXTURE-PLAN-001  
**Date:** 2026-12-22  
**Disposition:** FIXTURE PLAN ONLY; NOT EXECUTED; NOT INDEPENDENTLY REVIEWED; NOT FROZEN.

## 1. Purpose

Define reproducible fixtures for the object-closure and source-binding obligations in the proposed pinned Git adapter interface. This is a test-design artifact, not a fixture bundle, test run, or approval of DSA-Minimal-01.

The test target is the adapter boundary:
- Does the supplied immutable object source contain the exact expected commit and tree?
- Does the commit resolve to the expected root tree?
- Can the adapter enumerate the declared scope without silently fetching missing objects?
- Does it distinguish unavailable objects, wrong object types, malformed objects, and interruption?
- Does it preserve source identity and raw path bytes?

## 2. Fixture construction model

Build each case from a tiny synthetic bare object database, not from a working checkout. Use a deterministic fixture builder outside the DSA evaluator. The builder records:
- exact Git version and executable SHA-256;
- object format;
- every object payload and computed object ID;
- commit, root tree, scope tree and selected blob IDs;
- refs present (prefer none);
- config and environment;
- exact mutation applied;
- expected adapter result and DSA status;
- cleanup receipt.

The baseline graph is:

~~~text
commit C
  |
  +--> root tree R
          |
          +--> blob README (optional unrelated entry)
          |
          +--> tree hei_core H
                    |
                    +--> blob __init__.py B1
                    +--> blob cli.py       B2
                    +--> blob diagnostics.py B3
~~~

Keep this object-closure fixture family separate from malformed raw-tree parser fixtures. For object-closure cases, every tree payload must be valid and accepted by the pinned Git implementation before the single missing/wrong-type mutation is applied.

## 3. Oracle layers

Use three distinct oracles and never conflate them:

1. **Fixture-construction oracle:** independently recomputes each Git object ID from the exact object header and payload bytes. Prefer a second implementation that does not call Git for the SHA-1 calculation.
2. **Git-runtime oracle:** pinned Git 2.47.3 accepts the complete baseline database and returns the expected object types and NUL-delimited tree entries.
3. **Adapter/DSA oracle:** expected stable adapter outcome and top-level DSA status for each mutation.

An adapter result is not independently validated merely because Git accepted the fixture. The expected outcome table must be reviewed blind by a reviewer who did not author the fixtures.

## 4. Fixture matrix

| ID | Single mutation | Expected adapter outcome | DSA status | Purpose |
|---|---|---|---|---|
| OC-01 | No mutation; complete baseline graph | COMPLETE | Continue | Positive control for complete closure |
| OC-02 | Remove commit C from object database | OBJECT_UNAVAILABLE | BLOCKED | Missing pinned commit |
| OC-03 | Expected commit OID is actually a blob OID | OBJECT_WRONG_TYPE | ERROR | Commit identifier resolves to wrong type |
| OC-04 | Keep C but remove root tree R | OBJECT_UNAVAILABLE | BLOCKED | Missing root tree |
| OC-05 | Expected root-tree OID resolves to a blob | OBJECT_WRONG_TYPE | ERROR | Root tree wrong type |
| OC-06 | Valid R contains no hei_core entry | SCOPE_TREE_UNAVAILABLE | BLOCKED | Declared scope absent |
| OC-07 | R references H, but H is absent | OBJECT_UNAVAILABLE | BLOCKED | Missing scope tree |
| OC-08 | Root entry hei_core points to a blob OID | OBJECT_WRONG_TYPE | ERROR | Scope entry type mismatch |
| OC-09 | H references selected blob B2, but B2 is absent | OBJECT_UNAVAILABLE | BLOCKED | Missing selected source blob |
| OC-10 | H entry with Python path points to a tree OID | OBJECT_WRONG_TYPE | ERROR | Selected path resolves to non-blob |
| OC-11 | Valid baseline plus unrelated unreachable object omitted | COMPLETE | Continue | Distinguish required closure from whole-database completeness |
| OC-12 | Valid baseline with unrelated root-level blob present | COMPLETE | Continue | Ignore unrelated valid root entries |
| OC-13 | Replace expected root tree ID with another valid root tree ID | SOURCE_BINDING_MISMATCH | BLOCKED | Commit-to-root binding mismatch |
| OC-14 | Replace refs namespace contains alternate commit; expected C unchanged | COMPLETE | Continue | Replace refs cannot redirect identity |
| OC-15 | Alternate object directory env var points to missing-object supplement | Must remain missing; OBJECT_UNAVAILABLE | BLOCKED | Environment cannot silently extend object source |
| OC-16 | Partial-clone/promisor metadata with required blob absent | OBJECT_UNAVAILABLE; no network attempt | BLOCKED | No lazy fetch |
| OC-17 | Interrupt enumeration after root tree retrieval | ENUMERATION_INTERRUPTED | BLOCKED | Interrupted source read |
| OC-18 | Read permission denied for required object | SOURCE_READ_UNAVAILABLE | BLOCKED | Source unreadable |
| OC-19 | Object bytes corrupt under the expected loose-object path | MALFORMED_SOURCE_OBJECT or stable Git corruption outcome | ERROR | Corrupt object versus absent object |
| OC-20 | Required object is present but its hash does not match requested OID | MALFORMED_SOURCE_OBJECT or stable Git corruption outcome | ERROR | Object integrity failure |

OC-11 is deliberate: the proposed claim is completeness of the explicitly required object closure, not every unreachable object that might exist in the database. If the intended claim is whole-object-database integrity, that is a separate profile requirement and must not be implied by this fixture family.

## 5. Required details per fixture

Every finalized fixture record must contain:
- fixture ID and version;
- baseline graph ID;
- exact source commit/tree/blob IDs;
- object format and Git runtime identity;
- exact raw object payloads or reproducible payload-generation instructions;
- object presence table before and after mutation;
- expected Git command sequence and exact exit/output bytes where stable;
- expected adapter outcome code;
- expected DSA top-level status and terminal phase;
- whether the case is positive, negative, or interruption control;
- fixture-builder and oracle identities;
- independent reviewer verdict and any dissent;
- teardown confirmation.

Never place credentials, real user data, or references to the canonical repository's mutable state into a fixture.

## 6. Important classification rules

### Missing versus wrong type

- An expected OID that is absent from the staged object database is OBJECT_UNAVAILABLE => BLOCKED.
- An OID that exists and resolves to a different Git object type than required is OBJECT_WRONG_TYPE => ERROR.
- A path entry whose mode/type combination violates the expected Git representation is a malformed or unsupported source entry; classify it according to the frozen parser-versus-scope policy, not by guessing from stderr text.

### Missing versus corrupt

Git may expose missing and corrupt objects through overlapping command failures. The fixture harness must determine whether the pinned Git plumbing gives stable distinguishable observations. If it does not, collapse them into one documented ERROR/BLOCKED category only after explicit contract revision. Do not invent a distinction the observable interface cannot support.

### Required closure versus entire database

The adapter needs the commit, root tree, scope tree, and selected blobs. It need not require unrelated unreachable objects unless the product claim is expanded. A successful scoped inventory must not be described as proving every object in the database is healthy.

### Lazy fetch

A partial clone is not an acceptable source. The no-network fixture must include an observable network-attempt monitor or a hermetic network-denied environment with a positive control proving that attempted network access would be detected. Merely setting GIT_NO_LAZY_FETCH is not sufficient proof.

## 7. Corrections required to the current adapter interface

The current adapter interface is a proposal. Before freeze, amend it to:
1. Define the exact observable distinction between missing, corrupt and unreadable objects for the pinned Git version.
2. State that `cat-file -t` is a type lookup, not a standalone proof of full object-database completeness.
3. Explicitly define whether root tree enumeration failure caused by an unrelated malformed entry blocks the entire scope evaluation. Current proposal says it does.
4. Define how alternate object directories, replace refs, grafts, promisor remotes, and environment overrides are excluded or detected.
5. Define a network-denial positive control, not just a no-fetch command policy.
6. State whether OC-11 is accepted: unreachable unrelated objects are outside the required closure.
7. Specify exact process timeout and output/resource caps before fixture execution.

## 8. Execution sequence after independent review

1. Reviewer checks fixture graph and expected outcomes without seeing author conclusions.
2. Fixture builder creates baseline and records all object bytes/IDs.
3. Second implementation independently recomputes object IDs.
4. Pinned Git accepts baseline and outputs exact expected tree records.
5. Apply one mutation per fixture.
6. Run adapter only in a disposable, network-denied environment.
7. Capture stdout/stderr bytes, exit status, network monitor, filesystem mutation monitor and cleanup receipt.
8. Compare observed outcomes to the blind oracle.
9. Record deviations and update the interface/contract before any evaluator implementation.
10. Only after Owner task selection and all workflow gates pass may implementation be considered.

## 9. Current status

- Fixture plan: CREATED AS PROPOSAL; NOT EXECUTED.
- Concrete object database fixtures: NOT CREATED IN THIS STEP.
- Independent hash oracle: NOT RUN.
- Pinned Git runtime checks: NOT RUN IN THIS STEP.
- Adapter implementation: NOT STARTED.
- DSA evaluator: NOT STARTED.
- Acceptance tests: NOT RUN.
- Independent review: NOT ESTABLISHED.
- DSA-Minimal-01: CANDIDATE ONLY.
- Phase 2: PAUSED.
- Canonical SEI and connected runtime repositories remain untouched.
