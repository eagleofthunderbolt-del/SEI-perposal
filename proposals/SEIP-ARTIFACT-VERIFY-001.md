# Proposal — Handoff Artifact Identity and Digest Verification Boundary

- **ID:** SEIP-ARTIFACT-VERIFY-001
- **Workspace:** SEI-perposal only
- **Source baseline:** canonical SEI draft PR #4, commit `3fef0d93d0438209a50f014eb65cf5cddd349c1c`
- **Status:** proposal for challenge; no implementation or tests
- **Gate status:** BLOCKED
- **Canonical SEI:** read-only

## 1. Executive summary

The reference EventStore binds a handoff record to a caller-supplied artifact reference and a syntactically valid SHA-256 string. It does not itself resolve the reference, retrieve immutable bytes, recompute the digest, or prove that the reference and digest identify the same object.

The workflow contract requires the Implementer to identify an immutable artifact/version and the Reviewer to verify exact artifact identity. Stage 1's injected host callback receives the stored artifact reference and digest alongside the review packet attestation, but the callback's actual production implementation is external to this EventStore. The test harness callback only checks that several fields are truthy; it does not retrieve the artifact or recompute its digest.

**Precise conclusion:** the reference-store submission path does not establish artifact-reference/digest binding by itself. A trusted host callback could establish it later, but no production verifier or host integration was identified in the connected source inventory. Production exposure and operational behavior remain UNKNOWN.

## 2. Source evidence

All observations below are against the exact PR #4 draft head above, not canonical main or a deployed service.

### 2.1 Handoff submission

File: `hei_core/event_store.py`, blob `1852868f123344449c6d95c0e8646181f022d183`, lines 798–846.

`submit_handoff()`:

1. Resolves the caller through the injected identity verifier.
2. Normalizes the artifact reference as non-empty text.
3. Checks that the supplied digest is 64 lowercase hexadecimal characters.
4. Checks the task and assignment and requires the assigned Implementer.
5. Creates a new append-only handoff version.
6. Stores `artifact_ref` and `artifact_sha256` exactly as supplied after normalization.
7. Appends an `ArtifactHandedOff` event containing both values.
8. Returns `get_handoff()`.

No artifact resolver or artifact digest recomputation occurs in this method. The method does not require a repository identifier, full commit SHA, tree SHA, path set, object format, content manifest, or immutable object locator. The EventStore's `_sha256()` validates digest syntax only.

### 2.2 Stage 1 host callback

File: `hei_core/event_store.py`, blob `1852868f123344449c6d95c0e8646181f022d183`, lines 848–916.

The injected `stage1_access_verifier` receives an attestation containing:

- task ID and handoff ID;
- reviewer ID;
- packet reference and packet digest;
- stored artifact reference and stored artifact digest;
- isolation evidence reference;
- identity-masking flag.

This callback is an external integration point and could be implemented to resolve and verify the artifact. The EventStore does not define or enforce that behavior. Its declared purpose is Reviewer isolation and identity masking, so the presence of the artifact fields alone must not be interpreted as proof that the callback checks artifact content.

### 2.3 Test harness

File: `tests/test_event_store.py`, blob `7d88a38ae1ce88005d4203d73a0ed1b23437d82f`, lines 10–48 and handoff tests later in the file.

The fixture uses:

- `artifact_ref="git:commit:abc123"`;
- a digest computed from the unrelated string `"artifact-v1"`;
- a fake Stage 1 callback that checks only that identity masking, isolation evidence, packet digest and artifact digest fields are truthy.

The fake callback does not resolve `git:commit:abc123`, retrieve an object, or recompute SHA-256. The tests therefore exercise the callback interface and state flow, not actual artifact identity verification. This is a test-fixture limitation, not evidence that a production host behaves the same way.

### 2.4 Workflow contract

File: `docs/WORKFLOW-IMPLEMENTATION-CONTRACT.md`, blob `6f95d056ce3a9d578389015b40a1c38c803d858a`.

The state transition table requires an immutable artifact/version at handoff and says the Reviewer verifies exact artifact identity and handoff completeness. The review section binds a Review to one immutable artifact version, requires Stage 1 and Stage 2 against that artifact, and requires verification against the exact artifact. The event/evidence section states that a text evidence reference is not proof that evidence exists or is authentic.

The contract also explicitly says the implementation is a bounded slice and that actual AI application integration and real two-agent operation remain unproven.

## 3. Threat model

### Protected properties

- **Content identity:** the bytes reviewed are exactly those named by the handoff digest.
- **Reference immutability:** the reference cannot silently resolve to different bytes later.
- **Version continuity:** Stage 1, Stage 2, verification evidence and final acceptance all refer to the same immutable artifact version.
- **Provenance:** repository, commit/tree, changed paths and retrieval source can be independently established.
- **Failure transparency:** unavailable, mutable, missing or mismatched content blocks review rather than silently degrading to a label-only check.

### Failure modes

1. Caller supplies a valid-format digest unrelated to the referenced artifact.
2. Reference points to a mutable branch/tag or moving URL.
3. Reference is syntactically plausible but resolves to no object.
4. Resolver fetches content from an unintended repository, tenant or origin.
5. Digest is calculated over a different serialization or subset than the Reviewer receives.
6. Reviewer receives a later version than the handoff's recorded version.
7. Stage 1 packet binds to a handoff ID but not the exact bytes actually delivered.
8. Stage 2 context or verification output refers to a different commit/tree.
9. Cache or retry returns stale bytes while presenting a current reference.
10. A resolver error is treated as success, warning-only or an empty artifact.

## 4. Proposed trust boundary

Do not make the SQLite EventStore itself a generic network client. Keep artifact resolution in a narrow trusted host adapter, but require that the adapter's verified result is cryptographically and transactionally bound to the handoff before the Task can advance to review.

Proposed conceptual flow:

1. Implementer submits an immutable locator plus expected digest and metadata.
2. Trusted Artifact Resolver validates the locator against an allowlisted repository/origin and accepted immutable object scheme.
3. Resolver fetches the exact object bytes or canonical content manifest.
4. Resolver independently computes the digest using a precisely specified canonicalization.
5. Resolver verifies the expected digest, repository identity, commit/tree identity and relevant changed-path manifest.
6. Resolver stores or references a durable verification receipt containing the resolver identity/version, source, object identifiers, digest algorithm, computed digest, byte length, timestamp, and immutable receipt ID.
7. The handoff becomes reviewable only when the receipt is valid and bound to that handoff ID and artifact version.
8. Reviewer delivery uses the exact verified object or content-addressed snapshot, not a second unconstrained lookup by mutable reference.
9. Stage 1 and Stage 2 records reference the same handoff ID and verification receipt ID.
10. Required verification commands run against that exact snapshot; raw outputs identify the same object digest.

If the actual host already performs these checks, the correct next step is to document and test that integration rather than duplicate it inside EventStore.

## 5. Locator and digest contract

A production contract must define, not guess:

- accepted locator schemes (for example, provider/repository/commit/tree/path manifest);
- repository and tenant allowlists;
- whether a commit alone is sufficient or a tree plus path manifest is required;
- Git object hash algorithm versus a separately computed SHA-256 over canonical artifact bytes;
- canonical byte representation and archive ordering/metadata rules if packaging is involved;
- submodules, LFS objects, generated files and ignored/untracked file treatment;
- maximum object size and retrieval timeout;
- retention and availability requirements for the verified snapshot;
- behavior when an object is force-pushed, deleted, made private or becomes inaccessible.

Do not assume a Git commit SHA is interchangeable with SHA-256 of a zip archive or working-tree bytes. They identify different representations.

## 6. Required acceptance tests (proposal only)

The future trusted adapter and workflow boundary should demonstrate:

| ID | Scenario | Expected result |
|---|---|---|
| AV-01 | Correct immutable locator and matching digest | Accept and issue a receipt |
| AV-02 | Valid-format but incorrect digest | Reject; no reviewable handoff |
| AV-03 | Missing object | Block; no reviewable handoff |
| AV-04 | Mutable branch/tag locator | Reject or resolve once to an immutable commit and persist that identity |
| AV-05 | Wrong repository/tenant | Reject |
| AV-06 | Commit exists but requested path is absent | Reject |
| AV-07 | Tree/path manifest differs from supplied manifest | Reject |
| AV-08 | LFS/submodule dependency missing or substituted | Block/reject according to explicit policy |
| AV-09 | Artifact changes after receipt | Reviewer still receives retained verified bytes; otherwise block |
| AV-10 | Stage 1 attempts a different artifact digest | Reject |
| AV-11 | Stage 2 or verification output references another handoff | Reject |
| AV-12 | Resolver times out or returns malformed data | Fail closed |
| AV-13 | Resolver returns bytes with matching digest but disallowed origin | Reject |
| AV-14 | Retry after receipt creation | Idempotently return same receipt; no duplicate artifact version |
| AV-15 | New artifact version submitted | New receipt and new Stage 1/Stage 2 cycle; old records retained |
| AV-16 | Resolver implementation/version changes | Receipt records resolver version; policy defines revalidation requirement |

Tests must include direct adapter tests, EventStore integration tests, application response-path tests and a realistic Reviewer retrieval test. A fake callback that checks only non-empty fields is not sufficient.

## 7. Data model options

### Option A — Host-owned verification receipt (preferred starting point)

Keep EventStore's handoff schema compact, but add a verified receipt reference and verification status supplied only through a trusted host interface. The host owns repository allowlists, retrieval, hashing and retention.

Advantages: keeps network and provider logic out of SQLite; clean trust boundary.

Risks: the EventStore must be able to establish that the receipt is trusted, fresh, scoped to this handoff and not caller-forged. A free-form receipt string is not enough.

### Option B — EventStore-integrated resolver interface

Inject an `artifact_verifier` with a strict typed result and invoke it before committing a handoff.

Advantages: the transition itself can fail closed when no verifier is available.

Risks: external I/O inside a SQLite transaction creates latency, lock contention and retry ambiguity. Safer design is a staged pending-verification state plus a second atomic transition after a signed/verified receipt is available.

### Option C — Pre-verified content-addressed artifact service

Require upload to a trusted content-addressed store first; submit its immutable object ID and signed receipt to EventStore.

Advantages: strongest separation between upload, verification and workflow state.

Risks: introduces an additional service and lifecycle; availability and retention become critical dependencies.

No option is selected as an implementation decision. The host architecture must be discovered first.

## 8. Required questions before implementation

1. What is the actual application host and where is its EventStore adapter?
2. Which repository providers and object types are supported?
3. Who operates the artifact resolver and controls its allowlist?
4. Is the artifact a Git commit, tree, selected path set, release bundle or another object?
5. What exact bytes does the Reviewer receive?
6. Where is the verified object retained so a later lookup cannot drift?
7. How are Stage 1/Stage 2 and raw verification outputs bound to the receipt?
8. What is the failure/retry behavior when resolution is unavailable?
9. Does an existing host integration already provide the required guarantee?

## 9. Scope and disposition

- This proposal is design-only.
- No EventStore code, tests or canonical files were changed.
- No tests were run.
- No production exploit or deployed weakness is claimed.
- Memory Gate remains BLOCKED.
- Production host behavior remains UNKNOWN.
- The next evidence required is the real host adapter and a trace of the bytes delivered to the Reviewer.


## 10. Source-reconciliation addendum — local review-packet integrity

A further read of the same frozen PR #4 source found a separate utility that performs real content-integrity checks on a locally materialized review packet. This narrows the earlier finding and must not be omitted.

### 10.1 What `hei_core/review_packet.py` does

At blob `25c5d4d9ac6f2b3b25b5102188454912d5cb41a0`:

- `build_packet()` copies regular files from a supplied source directory into a newly created packet directory, excludes configured paths/files, rejects symlinks, optionally scans for supplied identity markers, and computes SHA-256 and byte length for each copied file.
- It computes an `artifact_digest` over the sorted-JSON file manifest and writes `manifest.json`.
- `seal_stage1()` writes a seal containing the SHA-256 of the manifest bytes and the Stage 1 report.
- `stage2_release_allowed()` recomputes the manifest digest, checks each listed file's size and SHA-256 against its copied bytes, rejects unsafe paths/symlinks, and rejects extra or missing files.

This is genuine local packet integrity validation, not merely digest-format validation.

### 10.2 What the tests establish

At test blob `8747139cd349c173573127a23972188778247cef`, `tests/test_review_packet.py` includes assertions for:
- normal packet creation and Stage 1 sealing;
- identity-marker detection and cleanup;
- refusal to overwrite a frozen packet;
- tampering with a copied artifact file blocks Stage 2;
- unlisted files block Stage 2;
- source and packet symlinks are rejected;
- symlinked manifest/seal paths block Stage 2;
- empty source directories are rejected.

These are source-level test assertions. They were inspected, not executed in this investigation.

### 10.3 The remaining integration gap

The local packet utility does not, by itself, prove that the copied source directory is the exact object named by the EventStore handoff:

- `submit_handoff()` stores the caller-supplied `artifact_ref` and syntactically valid `artifact_sha256`; it does not call `build_packet()`, resolve the reference, or compare the supplied handoff digest with packet contents.
- The Stage 1 EventStore callback receives the stored handoff reference/digest and packet reference/digest, but the test harness callback only checks that fields are truthy.
- The reviewed `review_packet.py` functions accept a local directory and maintain integrity of the copy they build; no source-level binding was identified between that directory's manifest digest and the handoff's `artifact_sha256`, full Git commit/tree identity, or immutable repository locator.
- `get_handoff()`, `get_review()`, `get_task()` and `list_events()` are context-free store reads. This is relevant to host integration and data exposure, but it does not change the narrow digest-binding conclusion.

### 10.4 Revised conclusion

The repository contains a useful local packet-integrity mechanism with corresponding tamper-detection tests. Therefore it would be inaccurate to say that the reference snapshot has no artifact-content hashing or no review-packet tamper checks.

The unresolved question is narrower and more important: **does the production host resolve the submitted handoff locator, verify that the materialized packet is derived from that exact immutable object, and bind the resulting packet receipt to the handoff and review records?** The inspected EventStore and packet utility do not establish that end-to-end binding. The production host remains unidentified, so operational behavior remains UNKNOWN.

This addendum supersedes any broader wording elsewhere in this proposal that could be read as claiming no artifact-content verification exists anywhere in the reference repository.


## 11.5 Full frozen-tree call-site reconciliation

A complete recursive tree inventory and content scan was performed against canonical PR #4 commit `3fef0d93d0438209a50f014eb65cf5cddd349c1c`.

- The recursive Git tree response was complete (`truncated=false`) and contained 29 tracked files.
- Every Python source/test file in that tree was fetched and scanned for `build_packet`, `seal_stage1`, and `stage2_release_allowed`.
- Matches occur only in `hei_core/review_packet.py` (the three function definitions) and `tests/test_review_packet.py` (imports and unit-test calls).
- No invocation was found in `hei_core/event_store.py`, `hei_core/cli.py`, the workflow integration tests, the operational smoke tests, or any other Python source/test file in that frozen tree.
- The recursive tree contains no separate application-host adapter package or deployment integration module.

This is stronger and more precise than saying the host adapter was not found in adjacent repositories: **within the complete frozen PR #4 repository tree, the review-packet utility has no production call site.** It is a standalone utility with unit tests in this snapshot. This does not exclude a separate external application or private/deployed integration outside the repository.

### Consequence

The earlier wording that a production host callback could connect the handoff to packet verification remains a possible architecture, not an observed integration. The EventStore's Stage 1 callback is an injected interface, while the packet utility is not wired into it in the inspected repository snapshot. Therefore no in-repository execution path currently demonstrates that a handoff's `artifact_ref`/`artifact_sha256` is resolved, materialized by `build_packet()`, and bound to the packet manifest and subsequent review stages.

No tests were run. This was static source/tree inspection only. No canonical files were changed.
