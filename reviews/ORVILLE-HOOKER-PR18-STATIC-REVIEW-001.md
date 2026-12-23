# Hooker PR #18 Static Review: Workflow Reachability and Partial-Tree Authorization 001

**Status:** STATIC REVIEW — PROPOSAL WORKSPACE ONLY  
**Reviewed repository:** `eagleofthunderbolt-del/Hooker`  
**Reviewed PR:** #18, `fix/stability-crash-diagnostics-launchers`  
**Exact reviewed head:** `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`  
**Base:** `main`, base SHA `421294d54539a3feba56a329dd4491c486844b15`  
**Review date:** 2026-12-22  
**Method:** GitHub source and PR diff inspection only. No build, test, device, or runtime execution.

## Executive summary

PR #18 is titled as a stability/crash-diagnostics/launcher change, but its diff includes a substantially broader accessibility-driven transfer workflow. The inspected branch contains code that reads UI text, inserts text into a composer, and invokes a Send click. This differs materially from the current Hooker main-branch README, which describes a read-only diagnostics app.

The transfer workflow is not shown to be operationally complete. In the inspected exact head, its source-acquisition path transitions to UNKNOWN unconditionally; its submission-reconciliation path also has no positive SENT transition; and destination capture explicitly requires SENT. Separately, the service's bounded node collector does not report truncation, while downstream code uses the resulting partial list for uniqueness decisions before an external side effect.

These are source-level findings, not observed runtime failures. PR #18 is open and unmerged. No Hooker files were changed.

## Scope and evidence

Inspected at exact PR head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`:

- `app/src/main/java/com/hooker/HookerAccessibilityService.kt`
- `app/src/main/java/com/hooker/MainActivity.kt`
- `app/src/main/java/com/hooker/ResponseMemoryStore.kt`
- `app/src/main/java/com/hooker/WorkflowStore.kt`
- `app/src/main/AndroidManifest.xml`
- `app/src/main/res/xml/accessibility_service_config.xml`
- `app/src/main/java/com/hooker/HookerApplication.kt`

Also inspected the current main-branch `README.md` at blob `ef03eb60c439172d464ca8513dd985114c6416fc`. It describes Hooker as read-only and states functional extraction, insertion, sending, HTTP communication, and automated loops are not implemented or authorized in that diagnostic build. This statement describes main, not the unmerged PR #18 branch.

## Findings

### F-01 — Source acquisition is unconditionally terminal

**Severity: High — workflow cannot progress as implemented in the inspected source path**

In `HookerAccessibilityService.onAccessibilityEvent()`, phase `FINDING_SOURCE_LATEST` dispatches to `navigateAndCopy(state, nodes, "source")`.

The implementation of `navigateAndCopy()` does not navigate, identify a response, or request a copy. It unconditionally calls `markUnknown(...)` explaining that app-specific identity, start/end boundaries, and generation-completion evidence are required.

Therefore, after `MainActivity.startWorkflowSafely()` stores `FINDING_SOURCE_LATEST` and launches the source application, the first qualifying accessibility event reaches this unconditional UNKNOWN transition. No source response is acquired by this path.

**Required disposition:** Either keep the feature explicitly disabled/inert until a validated app-specific acquisition profile exists, or implement and test that profile before representing the workflow as usable. Do not weaken the response-boundary or generation-completion requirements.

### F-02 — No reachable positive SENT transition is evident

**Severity: High — destination capture precondition cannot be satisfied by the inspected service path**

The destination capture handler in `MainActivity.captureClipboardSafely()` requires the stored source response's `transferStatus == SENT`; otherwise it stores UNKNOWN and refuses to accept the destination response.

In the inspected `HookerAccessibilityService.kt`:
- `reconcileSubmission()` ends in UNKNOWN for both its matching-text candidate path and its inconclusive path. It explicitly refuses to treat visible text alone as proof of a user-authored destination message.
- The event dispatcher routes `VERIFYING_SUBMISSION` and `SUBMITTING_DESTINATION` to `reconcileSubmission()`.
- `verifySubmission()` exists but is not called by the inspected event dispatcher. Its visible success-like UI observations also do not write `TransferStatus.SENT`.
- The inspected call sites for `updateSourceTransferStatus()` are failure/UNKNOWN paths; no positive SENT update is present.

Consequently, the destination capture guard has no demonstrated positive path in this exact source snapshot. This aligns with the stated fail-closed policy but means the end-to-end transfer cannot complete.

**Required disposition:** Preserve the no-blind-retry rule. Define an independently validated destination user-message identity anchor and a single explicit reconciliation transition that can mark SENT only when the full acceptance contract passes. Add tests proving every ambiguous state remains UNKNOWN and that SENT is reachable only through the verified path.

### F-03 — Bounded node collection silently produces partial evidence used for uniqueness checks

**Severity: High — potential unsafe action under truncated accessibility trees**

The private `collect(node, out, depth)` method stops when `depth > 80` or `out.size >= 3000`, but it returns no completeness/truncation result and does not persist an incomplete marker in the workflow state.

The collected list is then used by action-sensitive logic:
- `insertSourceResponse()` requires exactly one composer candidate.
- `submitVerifiedEntry()` requires exactly one matching editable composer and selects an enabled Send control from the collected nodes.
- The Send action can be invoked with `performAction(ACTION_CLICK)`.

Because the collector can silently omit later nodes, “exactly one candidate in the returned list” is not proof that exactly one candidate exists in the full accessibility tree. A second composer or Send control beyond the traversal limit could be omitted, making an ambiguous UI appear unique.

This is a potential flaw inferred from control flow; no runtime tree demonstrating the condition was available.

**Required disposition:** Return a structured collection result containing visited count, depth/node truncation, inaccessible-child count, and traversal errors. Require complete collection for all uniqueness-based action decisions. Any incomplete result must stop before ACTION_SET_TEXT or ACTION_CLICK. Add tests for a second matching control positioned beyond both limits.

### F-04 — PR scope and user-facing product boundary are inconsistent

**Severity: Medium — release and consent clarity**

The PR title is “Fix/stability crash diagnostics launchers”, while its diff includes:
- accessibility service label changed to “Hooker AI automation”;
- workflow phases and persistent response memory;
- reading UI text;
- composer insertion through `ACTION_SET_TEXT`;
- Send-control clicking through `ACTION_CLICK`.

The current main-branch README still describes Hooker as read-only diagnostics and says functional extraction, insertion, and sending are not implemented or authorized in that diagnostic build. Since PR #18 is unmerged, this is not evidence that main already contains those actions. It is, however, a substantial mismatch between the PR's title and the actual proposed branch scope.

**Required disposition:** Split the diagnostics/stability work from any functional transfer workflow, or retitle and document the PR so the proposed permissions, data handling, and side effects are unmistakable. Keep the diagnostic-only release boundary explicit.

## Positive controls observed

The inspected branch also contains useful safeguards worth preserving:
- workflow state is persisted before dispatching the Send click;
- automatic retry is disabled after an uncertain Send result;
- destination response capture requires source transfer status SENT;
- response records are written through temporary files, fsynced, and renamed;
- exact response bytes are checked using length and SHA-256;
- diagnostic records redact text and explicitly warn that hashes are not anonymization;
- the accessibility service is protected by `BIND_ACCESSIBILITY_SERVICE`.

These controls do not resolve F-01 through F-04.

## Recommended disposition

**Do not treat PR #18 as a completed or validated transfer workflow.**

Before any functional transfer release:
1. Establish a reachable, tested source acquisition path with complete response identity/boundary and generation evidence.
2. Establish an independently verifiable destination acceptance signal and the only valid SENT transition.
3. Make collection completeness a hard prerequisite for composer and Send uniqueness checks.
4. Separate diagnostics-only scope from side-effecting transfer scope and clearly disclose the latter.
5. Run exact-head unit tests/build and physical-device acceptance tests; CI alone cannot prove accessibility behavior on the target tablet.

## Limitations

- Static source review only; no compilation, unit tests, CI run, emulator, physical device, or live app interaction performed.
- No production exploit or data loss is claimed.
- No changes to Hooker, canonical SEI, Odin, or Shouter.
- This report is a review artifact in SEI-perposal only. It is not Hooker policy, an implementation instruction, or an Owner adoption decision.
- No independent Wilbur review is represented.


## Follow-up — F-02 storage and test-contract refinement

A targeted inspection of the exact PR #18 versions of `ResponseMemoryStore.kt`, `MainActivity.kt`, `HookerAccessibilityService.kt`, and the response-memory tests refines the delivery-state finding:

- `ResponseMemoryStore.updateTransferStatus(id, status)` accepts any `TransferStatus` value and rewrites the record. It does not enforce a legal transition graph, require a reconciliation proof, or distinguish an authorized SENT transition from arbitrary caller mutation.
- `ResponseMemoryStoreTest.transferStatusCanBeUpdatedWithoutLosingResponse()` directly changes a newly saved PENDING record to SENT. This verifies storage mechanics only; it does not test delivery evidence.
- In the inspected production call sites, `MainActivity.fail()` moves PENDING to FAILED or UNKNOWN, and the service's `updateSourceTransferStatus()` is used for failure/UNKNOWN paths. No inspected production call site writes SENT.
- The destination capture guard trusts the stored enum value SENT as its prerequisite. Thus the store's unrestricted setter is the only exposed state mutation API in the inspected source, while the workflow provides no verified SENT-producing path.

**Refined finding:** The design has both (a) no reachable verified SENT transition in the inspected workflow and (b) an unrestricted storage mutation method that permits callers to set SENT without evidence. The unit test confirms that this unrestricted mutation is intentional at the storage API level, but does not establish a real-world unauthorized caller or exploit.

**Required disposition:** Move SENT transition authority behind a narrow reconciliation method that requires a typed, validated destination-acceptance result bound to workflow ID, execution ID, source-response ID, destination app, and exact submitted content. Enforce legal state transitions atomically; make arbitrary status assignment unavailable to general callers. Test that PENDING cannot become SENT without the validated proof, terminal states cannot be silently downgraded, mismatched workflow/execution IDs are rejected, and retries remain idempotent.

This remains a static design finding. Tests were inspected, not executed.


## Follow-up — F-03 diagnostic serializer distinction

A further exact-head review found that the PR does include a separate, better-instrumented traversal implementation for **diagnostic serialization**:

- `AccessibilityTreeDumper` uses `TraversalState` and reports `visitedNodes`, `emittedNodes`, `truncated`, and `truncationReason`.
- `TraversalBoundsTest` exercises depth 80/81 and node counts 3000/3001 against that serializer.
- This is a positive control and should not be described as absent from the repository.

However, the action dispatcher in `HookerAccessibilityService` does **not** use that serializer's traversal state. It separately collects `AccessibilityNodeInfo` values with a recursive `collect(node, out, depth)` function that silently returns at depth > 80 or out.size >= 3000. Its result is passed directly to composer/Send selection logic, with no completeness flag. The serializer's truncation tests therefore do not establish completeness for the action path.

**Refined F-03:** Truncation reporting and boundary tests exist for read-only diagnostic serialization, but the separate action-sensitive collector remains uninstrumented and does not fail closed on truncation. The finding is limited to that action collector; it is not a claim that all Hooker accessibility traversal lacks truncation reporting.

The required correction remains to share a completeness-aware traversal result with action code, or otherwise expose and enforce an explicit complete/incomplete result before any uniqueness-based side effect. Add action-path tests with the second matching composer/Send control beyond each traversal bound.


## Follow-up — action-collector ownership and incompleteness audit

A targeted comparison of the exact Hooker PR #18 head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce` examined `HookerAccessibilityService.collect()`, `AccessibilityTreeDumper`, `AccessibilityDiagnostics.appendNodeTree()`, and `TraversalBoundsTest`.

### F-03 refinement: acquired child handles can escape cleanup at action-collector bounds

The action collector obtains each child with `node.getChild(i)` before recursively calling `collect(child, out, depth + 1)`. The recursive method returns immediately when `depth > 80` or `out.size >= 3000`, before adding that child to `out`. The service's `finally` block recycles only entries in `nodes`. Consequently, a child obtained at either stopping boundary is not added to the cleanup list and is not recycled by this path. At the node cap, later siblings can each be obtained and immediately rejected by the same early return, multiplying the unrecycled handles. This is a source-level resource-lifecycle defect; no runtime leak measurement was performed.

The collector also silently skips a null/inaccessible child and has no structured result for traversal completeness, truncation, or child-access errors. The resulting partial list is still consumed by composer and Send uniqueness checks. This strengthens, but does not change the scope of, F-03.

### Positive controls and separation of traversal implementations

- `AccessibilityTreeDumper` wraps an obtained root and obtained children in `AndroidDiagnosticNode`; its `visit()` recycles each child in `finally` and the root in its own `finally`.
- `AccessibilityDiagnostics.appendNodeTree()` checks node/depth bounds, marks capture incomplete, counts unavailable children, and recycles each acquired child in `finally`.
- `TraversalBoundsTest` tests the diagnostic serializer at depth 80/81 and 3000/3001 nodes. Its fake-node recycle method is a no-op, and these tests do not invoke the action collector.

These are positive controls for the diagnostic paths only. They do not fix or test the separate action collector.

### Recommended correction

Use a single ownership-safe traversal abstraction that returns an explicit result such as `Complete(nodes, visitedCount)` or `Incomplete(reason, partialMetadata)`. Every acquired Android node must be placed under a guaranteed `try/finally` ownership scope, including nodes rejected by a bound. Track depth/node truncation, unavailable children, and traversal exceptions. Do not allow action selection to consume a partial node list as complete; incomplete collection must stop before `ACTION_SET_TEXT` or `ACTION_CLICK`.

Add focused action-collector tests with an instrumented fake node that counts acquisition/recycling, including depth overflow, node-limit overflow with multiple siblings, unavailable children, and duplicate composer/Send controls beyond the bounds. The existing serializer tests are not substitutes.

**Method limitation:** exact-head static source/test inspection only. No tests, build, emulator, physical-device run, or runtime leak measurement was performed. Hooker remains read-only in this review; no Hooker files were changed.


## Follow-up — unresolved execution can be overwritten by a new workflow

A targeted state-machine and UI audit of the same exact Hooker PR #18 head inspected `WorkflowStore.kt`, `MainActivity.startWorkflowSafely()`, the Reset workflow handler, and `HookerAccessibilityService.onAccessibilityEvent()` / `markUnknown()`.

### F-05 — New workflow can replace an unresolved execution without an explicit disposition

**Severity: Medium — recovery continuity and auditability; possible duplicate-work risk after an uncertain external action.**

The workflow journal stores `workflowId`, `executionId`, and `sourceResponseId`, which are useful identity anchors. The normal submission recovery path uses the stored identifiers to load and validate the source response, and deliberately does not click Send again.

However:

- `MainActivity.startWorkflowSafely()` unconditionally saves a fresh `WorkflowSnapshot` with new random workflow and execution IDs after validating only endpoint selection and accessibility-service connectivity. It does not inspect or require an explicit disposition for an existing nonterminal or uncertain workflow.
- This means a user can invoke Start transfer while the prior journal is in `SUBMITTING_DESTINATION`, `VERIFYING_SUBMISSION`, or `UNKNOWN`; the new snapshot replaces the prior journal entry.
- The service treats `UNKNOWN` as a terminal phase and ignores further workflow events for it. No in-place resume or operator reconciliation path is exposed in the inspected event handler.
- The Reset workflow button calls `WorkflowStore.clear()` and explicitly reports that stored responses are retained. It does not reconcile, archive, or mark unresolved records as abandoned.
- Response records are keyed separately and retain their original workflow/execution IDs, but after the journal is replaced there is no active workflow pointer to those identifiers in this implementation path.

**Impact boundary:** This does not demonstrate an automatic resend or prove that a duplicate message occurs. It demonstrates that an unresolved execution can lose its active recovery reference. If the previous Send may have succeeded, starting a fresh workflow can cause the operator to repeat work without first resolving the prior delivery state. Retained records provide forensic residue, not an implemented recovery workflow.

**Required disposition:** Before starting a new workflow, detect an existing nonterminal or uncertain execution and require an explicit, durable disposition. Preserve the prior execution in an append-only or multi-entry journal rather than overwriting its only snapshot. Provide a reconciliation/abandonment record bound to the old workflow ID, execution ID, source-response ID, and current transfer status. Do not permit Reset to erase the only active pointer to an unresolved submission without first recording an explicit abandonment decision. A new execution must never inherit or silently reuse the old execution's delivery state.

**Tests to add:**
1. Starting a new workflow while the old one is SUBMITTING or VERIFYING is rejected until the old execution is reconciled or explicitly abandoned.
2. Reset preserves an auditable unresolved-execution record and cannot silently orphan PENDING/UNKNOWN response records.
3. Process restart preserves the same workflow and execution IDs for reconciliation.
4. An explicitly abandoned execution cannot later transition to SENT through a stale callback.
5. Starting a fresh execution cannot cause the old execution's source response to be selected by ID or treated as delivered.

**Method limitation:** Static source inspection only. No test/build/device execution was performed. This is a recovery-design gap, not an observed duplicate delivery or production incident.


### F-05 UI-path confirmation

A further check of `MainActivity.renderStatus()` and `fail()` confirms that the visible status surface is informational: it renders the current phase and failure reason, but exposes no reconcile, resume, archive, or explicit-abandon operation. The Reset button clears the sole `WorkflowStore` snapshot; it does not enumerate `ResponseMemoryStore.list()` or create a disposition record. The generic failure handler conservatively maps `SUBMITTING_DESTINATION` and `VERIFYING_SUBMISSION` to `UNKNOWN`, and other phases to `FAILED`, while updating a PENDING source record accordingly. That is a useful fail-closed status choice, but it does not repair the missing durable recovery/disposition workflow.

This confirmation is source inspection only and does not establish that a user has actually lost data or caused duplicate delivery.


## Follow-up — test-suite coverage check for recovery and delivery state

Inspected the exact PR #18 head's `WorkflowPhaseTest.kt`, `ResponseMemoryStoreTest.kt`, and `ResponseMemoryIntegrityTest.kt`.

- `WorkflowPhaseTest` asserts that SUBMITTING, VERIFYING, and COMPLETED are distinct enum values and that a short manually constructed list of phases excludes composer-insertion phases. It does not exercise a transition function or persisted workflow lifecycle; no transition function is present in the inspected `WorkflowStore` implementation.
- No test covers starting a new workflow over an existing nonterminal/UNKNOWN snapshot, Reset while a submission is uncertain, process-death recovery of the active workflow, or explicit reconciliation/abandonment.
- `ResponseMemoryStoreTest.transferStatusCanBeUpdatedWithoutLosingResponse()` directly calls `updateTransferStatus(..., SENT)` from the freshly saved PENDING state. It verifies storage round-trip, not evidence-gated delivery confirmation or legal transition enforcement.
- The store's `list()` method returns every stored response ordered by capture time; despite its comment saying “Lists pending responses for recovery,” it does not filter by PENDING (or UNKNOWN) status. No caller of `list()` was found in the inspected MainActivity/service paths. This means the API offers a raw inventory, not a recovery coordinator.
- Integrity tests validate text byte length and SHA-256. They do not authenticate the origin of a delivery-status update or bind a status transition to destination-side evidence.

This is a test-coverage and API-contract gap, not proof of a runtime incident. Tests were read, not executed.


## CI evidence — exact reviewed Hooker PR #18 head

After the static review, GitHub Actions was checked for exact Hooker PR head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`.

- Pull-request workflow run #625: completed successfully. Job `assemble-debug` passed both `Build debug APK` and `Run unit tests`.
- Pull-request workflow run #621: completed successfully. Job `assemble-debug` passed both `Build debug APK` and `Run unit tests`.
- The #625 job log includes `> Task :app:testDebugUnitTest` followed by `BUILD SUCCESSFUL`.

This corrects the scope of the earlier “tests not executed” caveat: Orville did not run tests locally, but CI did execute the unit-test task successfully at the exact reviewed PR head. Passing tests do not negate the identified coverage gaps; they establish only that the existing unit-test suite passes. No emulator or physical-device execution is evidenced by these runs.


## F-06 — Exported capture activity accepts unauthenticated capture intents (High; static reachability)

Exact PR #18 manifest sets `MainActivity` to `android:exported="true"` and declares no permission on the activity. The activity's intent handler accepts the custom actions `com.hooker.action.CAPTURE_SOURCE` and `com.hooker.action.CAPTURE_DESTINATION`. On window focus, `handlePendingCapture()` calls `captureClipboard()`, which reads the current primary clipboard and persists its text if non-empty and different from the workflow's prior clipboard hash. No caller identity, explicit user confirmation, capture nonce, source-app foreground binding, or copy-operation token is checked in this path.

This creates a reachable trust-boundary concern: another app able to launch the exported activity with one of these action strings may cause Hooker to process the clipboard during an active workflow. Android background-activity-launch restrictions and clipboard-access rules may constrain when this can happen; no device test or exploit attempt was performed, so this is not claimed as a demonstrated cross-app exploit. The static design nevertheless exposes a capture entry point without an app-level authorization check.

The freshness comparison does not bind clipboard content to the selected source app or intended copy event. It only rejects a value whose hash equals the earlier snapshot. A different clipboard value can have been produced by another app or user action. The later SHA-256 integrity check proves that the stored bytes match the captured bytes, not that the capture was authorized or originated from the intended source.

**Recommendation:** make capture entry points non-exported where external invocation is unnecessary. If external invocation is required, protect it with a signature-level permission or authenticated, one-time capability. Bind capture to a workflow/execution ID, expected source package, bounded capture window, explicit copy event, and one-time nonce. Require the expected source to be foreground at capture and present a user-confirmed fallback where origin cannot be proven. Record capture provenance separately from content integrity.

## F-07 — Capture action has no demonstrated internal positive producer (Medium; workflow reachability)

In the inspected PR #18 `MainActivity`, the two capture actions are consumed by `handleIntent()` and handled on window focus. The inspected accessibility service's `navigateAndCopy()` implementation always transitions the workflow to `UNKNOWN`; it does not dispatch either capture action. No internal action producer was identified in the reviewed call paths. The manifest exposes the activity, so an external intent can reach the handler, but that is not a trusted source-capture mechanism.

This means the reviewed source-navigation path does not itself establish a successful copy-and-capture sequence. This finding is bounded to the inspected PR snapshot and call paths; it is not proof that no external integration or uninspected caller exists.

**Recommendation:** make the source-capture state machine explicit and testable. A trusted capture controller should bind the copy request, expected app/window identity, clipboard-change event, capture token, and response record. If no trustworthy origin signal exists, remain UNKNOWN rather than treating arbitrary changed clipboard text as a source response.


## Cross-file confirmation of F-07 and capture-state reachability

A complete read of `HookerAccessibilityService.kt` at the same PR head confirms:

- The service's `FINDING_SOURCE_LATEST` branch calls `navigateAndCopy(..., "source")`.
- `navigateAndCopy()` immediately calls `markUnknown()` because app-specific message identity, response boundaries, and generation-completion evidence are not established.
- The service contains no references to `ACTION_CAPTURE_SOURCE`, `ACTION_CAPTURE_DESTINATION`, clipboard APIs, or a launch of `MainActivity` with either capture action.
- The activity's capture handler is therefore not reached by the inspected service workflow. The exported activity can consume a matching intent, but no trusted in-repository producer was found in this exact snapshot.

This independently confirms the functional boundary: the current source-navigation phase stops before copy/capture. It does not establish that all possible external integrations are absent; the conclusion is limited to the inspected PR tree and call paths.


## F-08 — Response recovery API does not implement pending-only recovery (Medium)

At exact Hooker PR #18 head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`, `ResponseMemoryStore.list()` returns every `.hkr` record sorted by capture time. It does not filter by `TransferStatus`, despite its KDoc saying “Lists pending responses for recovery”. The method has no caller in the inspected `MainActivity`/accessibility-service workflow paths. Thus the advertised pending-recovery API is not implemented as described and is not integrated into the active workflow recovery path.

The test `listsPendingResponsesForRecoveryInCaptureOrder()` saves two records, calls `list()`, and asserts only capture order. It never changes one record to SENT/FAILED/UNKNOWN or asserts pending-only selection. The test therefore does not verify its name's pending-only claim.

**Recommendation:** expose explicit status-filtered queries or a recovery projection with a documented inclusion policy for PENDING and UNKNOWN. Recovery must also join records to durable workflow/execution state and require explicit reconciliation for uncertain delivery; a status filter alone is not enough.

## F-09 — Storage API and unit test permit unsupported delivery-state promotion (High, evidence provenance)

`ResponseMemoryStore.updateTransferStatus(id, status)` accepts any enum value and rewrites the record without validating a legal transition or requiring a typed delivery-evidence object. The unit test `transferStatusCanBeUpdatedWithoutLosingResponse()` directly changes a newly saved PENDING record to SENT and asserts success, with no simulated destination acceptance or delivery proof.

This is a storage-layer capability gap, not proof that an attacker or production caller has exploited it. In the inspected production call paths, no positive SENT writer was found; the destination-capture gate trusts the persisted SENT value. Together, these facts mean the trustworthiness of SENT is not enforced by the storage abstraction.

**Recommendation:** remove generic status mutation from the public store surface. Permit SENT only through a dedicated reconciliation operation that accepts a validated, immutable delivery receipt bound to workflow ID, execution ID, source-response ID, destination package, exact content digest, and destination message identity. Enforce an explicit transition graph and idempotency rules atomically. Unit tests should prove that PENDING→SENT without a valid receipt is rejected, mismatched receipts are rejected, retries are idempotent, and UNKNOWN requires explicit reconciliation.


## F-10 — Workflow journal persists phases without transition validation (High, lifecycle integrity)

At exact PR #18 head, `WorkflowStore.save(snapshot)` serializes any supplied `WorkflowSnapshot` directly to SharedPreferences. It does not load the prior snapshot, validate an allowed phase transition, enforce workflow/execution identity continuity, or require evidence for transitions such as CAPTURING_SOURCE→WAITING_DESTINATION_COMPOSER, VERIFYING_SUBMISSION→FINDING_DESTINATION_REPLY, or any terminal state. `clear()` removes the entire active journal.

The `WorkflowPhaseTest` checks that selected enum values differ and that a manually constructed list omits insertion phases. It does not exercise a transition function or journal invariants. No transition function was found in the inspected `WorkflowStore`/activity/service paths. The production workflow logic is distributed across direct `save(snapshot.copy(...))` calls, so the enum describes labels rather than an enforced state machine.

This compounds F-05 and F-09: uncertain work can be overwritten, and delivery state can be promoted without evidence, because the persistence boundary does not enforce lifecycle rules. It is a design/capability finding, not evidence that an external actor can directly write SharedPreferences.

**Recommendation:** centralize transitions in a state-machine API that accepts current state, expected workflow/execution IDs, an allowed transition, and typed transition evidence. Reject stale writes and illegal transitions atomically. Keep an append-only execution journal or durable disposition record so reset/new-run actions cannot erase the only reference to unresolved work. Add exhaustive transition-table tests, including process restart, concurrent/stale writes, reset during UNKNOWN, and prohibited direct terminal-state promotion.


## Follow-up — phase-specific Reset conformance mapping

Wilbur's correction is accepted: the original design already contained the durable-history invariant, the destructive Reset source finding and a generic unresolved-reset test. The remaining gap was phase-specific test-oracle precision, not absence of the general design intent.

The execution-journal design now adds H-RESET-01…H-RESET-05 in §11A, and the threat traceability matrix maps them to T-09 / INV-10. The five phases are pre-dispatch preparation, committed dispatch intent without acknowledgement, VERIFYING_SUBMISSION, UNKNOWN, and recovery already in progress. Each case names the permitted UI clearing, durable execution/recovery identity, abandonment disposition, Reset linearization point, crash-before/after behavior, repeated-request idempotency, stale callback handling and recovery fencing.

This is proposal/test design only. The reviewed Hooker source remains unchanged; no build, test, emulator or device execution is claimed.


## Runtime follow-up — exported capture-intent remediation and delivery boundary

Follow-up source review was performed against Hooker PR #20, branch `fix/phase-aware-workflow-reset`.

At exact Hooker head `06c079d6a608fffb4595be13f61e840c65533d11`, the exported `MainActivity` no longer parses or dispatches `ACTION_CAPTURE_SOURCE` / `ACTION_CAPTURE_DESTINATION`. Its custom action constants, `onNewIntent()` routing, window-focus capture dispatch, and now-unreachable clipboard capture path were removed. MainActivity remains exported for its launcher entry point. Repository-wide search at the prior head found no trusted in-repository producer for either custom action, so this is a narrow removal of an unproduced external IPC route, not a replacement authenticated capture architecture.

**Result:** the unauthenticated custom capture-intent entry point is removed from this source head. Response capture is intentionally unavailable until a non-exported internal component and trusted producer/capability boundary are designed and validated. This is a static source-level remediation only; no Android build, instrumentation test, device exploit test, or platform-version validation is claimed.

The same runtime follow-up also confirms that no production code writes `TransferStatus.SENT`. The current store transition graph is monotonic and phase-aware source reads fail closed, but a successful-delivery transition remains unavailable. Do not treat accessibility click success, composer text, or a matching visible string as delivery evidence. The minimum future receipt should be immutable and validated against workflow ID, execution ID, source-response ID, destination package, exact content digest, and a destination-owned message identity anchor, then committed atomically with a compare-and-set transition. A generic caller-provided boolean or unverified string is insufficient.

Wilbur was asked to review the exact remediation head and challenge remaining external entry points. Runtime implementation and proposal design remain separate; no canonical SEI files were changed.


## Runtime follow-up — incomplete accessibility traversal now fails closed

Hooker PR #20 exact head `31d87e2962d77cdefbedf9ce21587751fcf771f8` addresses the F-03 truncation behavior at the workflow consumer boundary.

The recursive accessibility traversal now returns an explicit completeness result. Depth and node-count limits are named policy constants. If any child subtree cannot be visited within those bounds, the incomplete result propagates to the event handler; it records UNKNOWN and returns before composer matching, Send recognition, or other workflow actions. A child rejected at a bound is recycled immediately; nodes admitted to the traversal list remain owned by the event callback's final cleanup. Added unit tests cover the exact depth and node-count policy boundaries.

This is a static implementation review only. The policy tests have been added but not executed; no Android build, CI, instrumentation or device validation is claimed. Wilbur has been asked to review nested early-return/recycling ownership and confirm that no partial-tree consumer remains.


## Runtime follow-up — geometric Send selection removed

Hooker PR #20 exact head `0da19aa761406bf841215ae84958eac8c05a3ea6` removes the prior geometric Send-control ranking. A uniquely verified exact-text composer is no longer sufficient to authorize a click. The workflow now records UNKNOWN and refuses dispatch until a destination-specific profile can prove a unique structural association between that composer/container and its Send control. No replacement coordinate or label-only heuristic was introduced.

This is a deliberate fail-closed restriction, not a completed structural-binding implementation. The dispatch path remains unavailable pending a taught app profile, hierarchy fixtures, and Android/device validation. No build/test/CI/device execution is claimed. Wilbur has been asked to review the exact head and inspect for any other production Send-click path.


A full production Kotlin source-tree audit at Hooker head `0da19aa761406bf841215ae84958eac8c05a3ea6` fetched all 15 files under `app/src/main/`. No production `AccessibilityNodeInfo.ACTION_CLICK` invocation remains. The guarded store dispatch primitive remains as an API, but the current production destination Send path is disabled. This is a source-tree static search, not proof about dynamically loaded code or runtime behavior.


## Runtime follow-up — traversal ownership and diagnostic precision (2026-12-23)

Hooker PR #20 exact head `e89134890eac7b542994a1017e2d2949957b49b7` now has successful GitHub Actions run `51330822564`: `assembleDebug`, `testDebugUnitTest`, and debug APK artifact upload passed. The added tracking-fake regression verifies that a diagnostic dump marked CHILD_UNAVAILABLE retains an already retrieved sibling and recycles the retrieved child and root exactly once. This remains JVM/fake-node evidence, not Android platform lifecycle evidence.

A focused follow-up was opened as Hooker PR #22, branch `fix/report-specific-traversal-failures`, exact head `d1ca581a4912a65a93c3113af4d7c9e9990899b8`. It distinguishes a reported-but-unavailable child (including parent depth, child index, and reported child count) from maximum-depth and maximum-node exhaustion. Any failure still marks the workflow UNKNOWN and exits before composer matching or workflow actions. The event callback's ownership path admits a node to its cleanup list before reading childCount or retrieving descendants; exceptions in those operations therefore reach the callback's finally cleanup. Bound-rejected nodes are recycled by the collector.

PR #22 CI run `51331711275` completed successfully on that exact head: `assembleDebug`, `testDebugUnitTest`, and debug APK artifact upload passed. This is build/JVM CI only. It does not qualify real Android `AccessibilityNodeInfo` recycling, child-retrieval revocation, or device behavior. Hooker Issue #21 remains open and assigned to Wilbur for Android-backed instrumentation and independent lifecycle review; no collaborator result is recorded yet.

**Current safety boundary:** no production `ACTION_CLICK` Send path remains in the audited source; production Send dispatch and response capture remain disabled. No merge or deployment is claimed. These runtime follow-ups do not modify canonical SEI or turn the proposal into adopted policy.


## Runtime follow-up — directly tested workflow traversal collector (2026-12-23)

Hooker PR #22 was extended on branch `fix/report-specific-traversal-failures`. The active Android service now delegates its traversal to a generic `AccessibilityWorkflowTraversal` helper, parameterized by child-count, child-retrieval, and recycle adapters. The production adapter continues to use `AccessibilityNodeInfo.childCount`, `getChild(index)`, and `recycle()`.

New JVM tests cover: (1) the exact child-unavailable reason, including parent depth, child index, and reported count, while retaining ownership of already admitted nodes for callback cleanup; (2) a throwing childCount accessor; and (3) a throwing child-retrieval accessor. The exception tests mirror the event callback's catch/finally ownership pattern and verify admitted nodes are recycled once by the caller.

Commits on Hooker PR #22:
- `edf784147546e7ed6280e3426857ccdff1ef362f` — extract the fail-closed workflow collector.
- `4667abaf8540d5c8582fc173bcb4abeaed4918c1` — add direct JVM tests for unavailable-child classification and exception cleanup.

GitHub Actions run `51332246340` was observed in progress on exact head `4667abaf8540d5c8582fc173bcb4abeaed4918c1`; Gradle setup was still running when this note was written. Therefore the new tests and current head are **not yet validated by CI**. The earlier head `d1ca581a4912a65a93c3113af4d7c9e9990899b8` did pass run `51331711275`, but that result does not cover these additional commits.

Wilbur was explicitly asked on PR #22 to independently review the extraction and challenge whether generic cleanup preserves Android node ownership. Issue #21 remains open and assigned to Wilbur for real Android instrumentation; no instrumentation evidence or collaborator review response has been received in the checked project state. JVM fake-node tests do not establish platform lifecycle semantics.

No production Send click or response-capture path was enabled. No merge/deployment is claimed, and canonical SEI remains untouched.


## Runtime follow-up — PR #22 exact-head CI completion (2026-12-23)

The latest Hooker PR #22 head `4667abaf8540d5c8582fc173bcb4abeaed4918c1` has now completed GitHub Actions run `51332246340` successfully. The `assemble-debug` job completed all steps successfully, including `Build debug APK`, `Run unit tests`, and `Upload debug APK`. The run was independently looked up against the exact commit SHA.

This validates the generic active-workflow collector extraction and the three added JVM tests on the current PR head. It does not establish Android platform ownership/recycling semantics, instrumentation behavior, or emulator/physical-device correctness. Those remain open under Hooker Issue #21, assigned to Wilbur. At the latest check, no collaborator review or instrumentation update had been posted.

PR #22 remains open and draft. No merge or deployment is claimed. Production Send dispatch and response capture remain disabled; canonical SEI remains untouched.


## Runtime follow-up — active workflow traversal bound tests (2026-12-23)

A review of Hooker PR #22 found that the newly extracted `AccessibilityWorkflowTraversal` helper had direct tests for unavailable children and accessor exceptions, but its depth/node-bound behavior was not directly exercised after extraction. The existing depth/node boundary tests in `TraversalBoundsTest` exercised the diagnostic serializer, not the active workflow helper.

Two tests were added to Hooker PR #22:
- Depth 80 is admitted; a child at depth 81 is rejected and recycled by the collector, while all admitted nodes remain caller-owned and are recycled exactly once by callback cleanup.
- The collector admits 3000 nodes; the 3001st is rejected and recycled, while the 3000 admitted nodes are caller-cleaned exactly once.

The new Hooker head is `33cbe6db56d50164c39e344ad439c86a53534145`. GitHub Actions run `51340996818` (run #633) has started for this exact head; at the time of this note, Gradle setup was in progress and build/unit-test steps had not yet run. The earlier green run `51332246340` applies only to prior head `4667abaf8540d5c8582fc173bcb4abeaed4918c1`, not these new tests.

Wilbur was asked to independently review the boundary fixtures and ownership assertions, and to continue the separate Android instrumentation task on Hooker Issue #21. No collaborator review or Android instrumentation evidence had arrived at the latest check.

This remains build/JVM validation only. Android-backed `AccessibilityNodeInfo` lifecycle behavior remains unverified. No production Send or capture path is enabled; no merge/deployment is claimed; canonical SEI remains untouched.


## Runtime follow-up — PR #22 boundary-test corrections (2026-12-23)

The first CI attempt for the new active-workflow boundary tests, run `51340996818` on head `33cbe6db56d50164c39e344ad439c86a53534145`, exposed a test-source placement error: the two tests were outside `TraversalBoundsTest`. The tests were moved inside the class in Hooker commit `ab80256a1b26e283b85b65a8beaa612e5f567c10`.

CI run `51341333723` then built the debug APK successfully but failed `compileDebugUnitTestKotlin`: the two tests passed an `onRecycle` named argument that `WorkflowFakeNode` did not accept. The compiler reported “No parameter with name 'onRecycle' found” at both call sites. This was a test-fixture mismatch, not a production Kotlin compilation failure.

The fake was corrected in Hooker commit `fdb18eb58b26ed7f3668b4916ca9fcbc369908ff`: its constructor now accepts the optional callback, and `recycle()` increments the count and invokes that callback. The PR #22 body records the exact failure history and distinguishes earlier green CI on older heads from validation still required on the corrected head.

At the time of this note, no GitHub Actions run had yet appeared for exact head `fdb18eb58b26ed7f3668b4916ca9fcbc369908ff`. Therefore the boundary tests remain **not yet CI-validated**. Wilbur was asked on PR #22 to independently review the fixture and boundary assertions; no independent review response was present in the latest fetched discussion. Issue #21 remains the separate delegated Android instrumentation task; no emulator/API evidence or concrete blocker had been posted in the latest fetched issue comments.

This remains build/JVM validation only. Android-backed `AccessibilityNodeInfo` lifecycle behavior remains unverified. No production Send or capture path is enabled; no merge/deployment is claimed; canonical SEI remains untouched.


## Runtime follow-up — PR #22 corrected boundary tests pass exact-head CI (2026-12-23)

Hooker PR #22 exact head `fdb18eb58b26ed7f3668b4916ca9fcbc369908ff` completed GitHub Actions run `51341558666` (run #635) with conclusion **SUCCESS**. The `assemble-debug` job passed debug APK build, unit tests, and artifact upload. This exact-head run includes both active-workflow boundary tests (depth 80 accepted/depth 81 rejected and recycled; 3000 admitted/3001st rejected and recycled) and the corrected fake-node recycle callback.

The earlier failures remain part of the audit trail: head `33cbe6d...` placed the two tests outside their test class; head `ab80256...` fixed placement but failed because the fake lacked the named callback parameter. Both were corrected before the successful exact-head run. The PR body now identifies the exact passing SHA and validation limits.

This is build/JVM CI only. Android-backed `AccessibilityNodeInfo` lifecycle behavior and emulator/physical-device correctness remain unverified. Wilbur has been asked again to independently review exact head `fdb18eb...` and provide Android instrumentation evidence or a concrete blocker on Issue #21; no independent review or instrumentation result was present in the latest fetched discussion. PR #22 remains open and draft. No production Send or capture path is enabled; no merge/deployment is claimed; canonical SEI remains untouched.


## Runtime follow-up — diagnostics and workflow root ownership cross-check (2026-12-23)

A fresh static comparison at Hooker PR #22 exact head `fdb18eb58b26ed7f3668b4916ca9fcbc369908ff` inspected the service callback, `AccessibilityDiagnostics.appendNodeTree()`, and `AccessibilityTreeDumper`.

- `HookerAccessibilityService.onAccessibilityEvent()` obtains `rootInActiveWindow` and retains callback ownership. The diagnostics recorder receives that root as a borrowed reference and does not recycle it. The service callback recycles the root in its `finally` block when traversal has not admitted nodes; after workflow collection begins, the root is in the admitted-node list and is recycled through that list.
- `AccessibilityDiagnostics.appendNodeTree()` obtains child handles with `getChild()` and recycles each non-null child in a `finally` block. It does not recycle the borrowed root. The root traversal is wrapped in `runCatching`, so a root/descendant accessor failure is recorded as incomplete without taking root ownership.
- `AccessibilityTreeDumper.dump()` explicitly obtains a separate root copy via `AccessibilityNodeInfo.obtain(it)`, wraps it in an owning adapter, and `dumpNodes()` recycles that owned root in `finally`. Recursive child handles are recycled in each visit's `finally`.

No double-recycle or obvious ownership escape was identified in these three inspected paths by static inspection. This is a bounded source review, not Android platform proof; real `AccessibilityNodeInfo` behavior, service lifecycle races, and revocation semantics remain unverified. Wilbur is asked to independently challenge this root-borrowing/root-copy distinction as part of the delegated Android lifecycle review. This note does not close Issue #21 or replace device-backed evidence.


## Runtime follow-up — Android instrumentation prerequisite (2026-12-23)

At Hooker PR #22 exact head `fdb18eb58b26ed7f3668b4916ca9fcbc369908ff`, inspected `app/build.gradle.kts`. The module declares only `testImplementation("junit:junit:4.13.2")`; it does not configure `testInstrumentationRunner` or any `androidTestImplementation` dependencies. Thus the current passing `testDebugUnitTest` suite is JVM-only and the delegated Issue #21 Android-backed coverage lacks an instrumentation harness prerequisite.

Issue #21 was updated and remains assigned to Wilbur to establish a minimal isolated Android instrumentation harness, add real `AccessibilityNodeInfo` lifecycle/traversal tests, and report emulator/API version plus exact command/results or a concrete platform blocker. No instrumentation execution is claimed. PR #22 remains draft; no Send/capture, merge, or deployment is authorized.


## Runtime follow-up — diagnostic failure isolation and exact-head CI (2026-12-23)

Hooker PR #22 advanced to exact head `afe694215499800631cbc195351841cd6cfe1831`. A further static review found that `AccessibilityDiagnostics.record(event, root)` executes before workflow state is loaded, while an exception escaping it entered the service-wide catch and could mark an unrelated active workflow `UNKNOWN`. The service now wraps diagnostic recording in a local failure boundary and logs recorder failures, allowing workflow evaluation to continue. This preserves fail-closed handling for actual workflow traversal/action-path exceptions while preventing observational diagnostics from mutating workflow state on their own.

The new exact head completed GitHub Actions run `51342833070` (run #636) with conclusion **SUCCESS**. The `assemble-debug` job passed debug APK build, JVM unit tests, and artifact upload. The PR #22 body records this exact SHA and result. This remains JVM/build CI only; no Android instrumentation has been run, and the callback-owned borrowed-root contract still requires platform-backed validation. Wilbur was explicitly asked to independently review the diagnostic-isolation decision and continue the separately assigned Issue #21 instrumentation task; no collaborator-authored review or instrumentation evidence was present at the latest check.

PR #22 remains open and draft. No production Send or response capture is enabled; no merge/deployment is claimed; canonical SEI remains untouched.


## Runtime follow-up — fatal-error boundary refinement (2026-12-23)

A review of the diagnostic isolation guard identified that Kotlin `runCatching` catches all `Throwable`, not only ordinary exceptions. That could suppress fatal VM conditions such as `OutOfMemoryError` and continue workflow evaluation in an unsafe process state. Hooker PR #22 commit `f84aa8878d28b5feff961ede6e7f7fd03004c444` narrows the local diagnostics boundary to `catch (error: Exception)`: ordinary recorder exceptions are logged and do not poison workflow state, while fatal `Throwable` conditions propagate through the callback (with node cleanup still in `finally`).

The preceding exact head `afe694215499800631cbc195351841cd6cfe1831` passed CI run `51342833070` (run #636). The narrowed-guard head has a new CI run `51343810735` (run #637) queued at the time of this note; no success is claimed yet. Wilbur was informed and asked to independently review this boundary while retaining ownership of the separate Android instrumentation harness on Issue #21. No Android instrumentation evidence has been supplied yet.

PR #22 remains open and draft. No production Send or response capture is enabled; no merge/deployment is claimed; canonical SEI remains untouched.


## Runtime follow-up — nested broad-catch audit (2026-12-23)

The first Exception-only diagnostics guard did not fully preserve fatal-error propagation because `AccessibilityDiagnostics` still contained internal Kotlin `runCatching` calls around root traversal, package/device metadata, child retrieval, and child recycling. The service also used `runCatching` for callback node/root cleanup, transfer-status fallback, and status-UI launch. Since `runCatching` catches `Throwable`, those nested boundaries could still suppress fatal VM conditions.

Hooker PR #22 head `b7a0384777b24864e3867750b17dc9553fd1b617` replaces those broad catches with `Exception`-only handling. Ordinary diagnostic/cleanup errors remain best-effort or are logged; fatal `Throwable` conditions are not deliberately swallowed. Run #637 (`51343810735`) completed SUCCESS on prior head `f84aa8878d28b5feff961ede6e7f7fd03004c444`; fresh exact-head run #639 (`51344049783`) is in progress on the updated patch. Wilbur has been asked to independently challenge the cleanup semantics and complete the delegated Android instrumentation work; no collaborator-authored review or Android evidence is recorded yet.

PR #22 remains open/draft/unmerged. No production Send or response capture is enabled; canonical SEI remains untouched.


## Runtime follow-up — PR #22 exact-head CI and cleanup edge review (2026-12-23)

Hooker PR #22 exact head `b7a0384777b24864e3867750b17dc9553fd1b617` completed GitHub Actions run #639 (`51344049783`) with conclusion **SUCCESS**. The `assemble-debug` job completed all steps, including debug APK build, JVM unit tests, artifact upload, and job completion. The PR description was updated with this exact-head evidence. This supersedes the earlier statement that run #639 was still in progress.

A fresh static read of the exact-head source confirms the ownership split: the service callback obtains and owns the active-window root; diagnostics borrows that root and recycles only child handles it obtains; the workflow collector admits each node into the callback-owned list before reading childCount or retrieving descendants; and a bound-rejected child is recycled by the collector. Ordinary accessor exceptions therefore leave admitted nodes available to the callback's cleanup path.

One cleanup edge remains for independent review: the service and diagnostics cleanup loops catch `Exception` and continue, but a fatal `Throwable` from one node's `recycle()` propagates immediately and can prevent later handles in that loop from being attempted. This is not a claim that Android recycling throws fatal errors in practice; it is a control-flow limitation of the current best-effort cleanup. I posted this exact concern to Hooker PR #22 and asked Wilbur to challenge it alongside the Android ownership contract.

At the latest check, PR #22 remains open/draft/unmerged and has no collaborator-authored review submission. Hooker Issue #21 remains the delegated Android instrumentation workstream; no emulator/API evidence or concrete blocker from Wilbur is recorded. Run #639 is build/JVM CI only and does not qualify Android `AccessibilityNodeInfo` lifecycle behavior.

No production Send dispatch or response capture is enabled. No merge/deployment is claimed. This proposal-workspace update does not modify canonical SEI.


## Runtime follow-up — callback cleanup now defers fatal propagation (2026-12-23)

Hooker PR #22 exact head `08e6ed53214a328dab1c7d3ac85ef8cded167c3d` adds `AccessibilityNodeCleanup.recycleAll` for callback-owned nodes and the early-exit root. It attempts every handle in reverse order. Ordinary cleanup exceptions remain best-effort; fatal non-`Exception` `Throwable` values are retained and rethrown only after all remaining handles have had a cleanup attempt. This avoids the prior control-flow edge where a fatal recycle failure could interrupt the cleanup loop before later handles were attempted, without silently swallowing the fatal failure.

Two JVM tests cover ordinary recycle-exception continuation and deferred fatal `AssertionError` propagation. GitHub Actions run #641 (`51346106391`) is currently in progress on this exact head: Gradle/JDK setup and keystore verification completed; debug APK build is running; JVM tests and artifact upload have not yet run. No success is claimed.

This is build/JVM validation only, not Android platform lifecycle evidence. Wilbur retains the separate Android instrumentation harness and `AccessibilityNodeInfo` lifecycle assignment on Hooker Issue #21; an independent review of the cleanup semantics has been requested. PR #22 remains draft/open/unmerged. Production Send dispatch and response capture remain disabled. No canonical SEI files are changed.


## Exact-head follow-up — reverse-order fatal cleanup regression and CI (2026-12-23)

Hooker PR #22 advanced to exact head `75bfc53b7ae0513c2f62e1269155452a63a6406a`. A follow-up JVM test initially failed in run #642 (`51347956280`) because its expected primary fatal exception reflected forward-list order, while `AccessibilityNodeCleanup.recycleAll` deliberately iterates `nodes.asReversed()`. The test-only correction now asserts that the first fatal exception encountered in reverse cleanup order is rethrown, and the later distinct fatal exception is attached as suppressed. Production cleanup code was not changed by this correction.

Exact-head GitHub Actions run #643 (`51348491596`) passed: debug APK build, `testDebugUnitTest`, and artifact upload all succeeded. The unit test suite completed successfully. This is still JVM/build evidence only; it is not Android instrumentation or proof of platform `AccessibilityNodeInfo` recycling behavior.

The current static ownership read is unchanged: `AccessibilityDiagnostics.appendNodeTree` borrows the callback root and does not recycle it; each acquired child is recycled in `finally`; fatal non-`Exception` failures propagate through nested frames after acquired children receive cleanup attempts. The callback remains root owner if diagnostics returns normally. Wilbur was explicitly asked on PR #22 to independently verify this against Android API ownership semantics and to report instrumentation branch/PR, emulator/API level, exact command/results, or a concrete blocker on Issue #21. At the latest check there is still no collaborator-authored review or instrumentation evidence. Do not treat the requested assignment as accepted or complete.

PR #22 remains open, draft, and unmerged. No merge, deployment, production Send dispatch, or response capture is authorized or performed. This proposal-only record does not modify canonical SEI.


## Callback fatal-primary preservation — exact head update (2026-12-23)

Hooker PR #22 now targets `63aa017d1c86fdbbe01e1e5dddce735bbc07279d`. The callback records a fatal primary failure before rethrowing it; its `finally` cleanup still attempts every admitted node. If cleanup encounters a fatal failure while a primary failure is already in flight, the cleanup failure is attached as suppressed rather than replacing the original. If there is no primary failure, the first fatal cleanup failure remains rethrown after all attempts. Ordinary exceptions continue to be converted to the workflow's fail-closed UNKNOWN path. A JVM regression test covers attaching a fatal cleanup failure to an existing primary failure.

Exact-head GitHub Actions run #645 (`51351231808`) has passed the debug APK build step; JVM unit tests are currently running and artifact upload is pending at this record's update. This is not a completed CI result and is not Android instrumentation. Wilbur was asked on PR #22 and Issue #21 to independently review this failure-preservation change and the Android `AccessibilityNodeInfo` borrowed-root/child-recycling contract. No collaborator-authored review or device evidence has been observed in the latest checks. PR #22 remains open/draft/unmerged; no merge, deployment, production Send, or response capture.


## Kotlin trailing-lambda correction — exact head update (2026-12-23)

The first CI attempt for the callback fatal-primary change, run #645 (`51351231808`), successfully built the debug APK but failed compiling JVM tests. The cause was Kotlin trailing-lambda binding: adding optional `primaryFailure` after the `recycle` function parameter caused existing `recycleAll(nodes) { ... }` calls to bind incorrectly. The helper now puts optional `primaryFailure` before the final `recycle` function parameter, preserving the existing trailing-lambda API. The new primary-failure tests were updated to use the same call shape. Fix commits are `926120f1642def8ca27829e0b957e9fe90639e3a` and `66ba33c48d99fb457050d592f5d9bf9a07a2ff75`. Exact-head run #646 (`51351572821`) is queued; no success claim yet. This remains JVM/build work, not Android instrumentation. Wilbur's independent review and Issue #21 instrumentation evidence remain outstanding in the latest observed GitHub state.


## Runtime follow-up — callback fatal-primary preservation and exact-head CI (2026-12-23)

Hooker PR #22's current exact head is `66ba33c48d99fb457050d592f5d9bf9a07a2ff75`. The callback records an in-flight fatal primary failure before rethrowing it; callback-owned cleanup still attempts every admitted node. If cleanup encounters a fatal failure while a primary is already in flight, the cleanup failure is attached as suppressed rather than replacing the original. If there is no primary failure, the first fatal cleanup failure is rethrown after all cleanup attempts. Ordinary exceptions continue to take the fail-closed UNKNOWN path. The Kotlin helper parameter order and test call sites were corrected after run #645 exposed a trailing-lambda binding compile error.

Exact-head GitHub Actions run #646 (`51351572821`) on `66ba33c48d99fb457050d592f5d9bf9a07a2ff75` completed **SUCCESS**: debug APK build, JVM unit tests, and APK artifact upload all passed. This is build/JVM evidence only; it is not Android instrumentation or proof of platform `AccessibilityNodeInfo` lifecycle behavior.

Hooker PR #22 remains open, draft, and unmerged. Issue #21 remains the separate delegated Android instrumentation and independent ownership-review task for Wilbur. At the latest observed check, no collaborator-authored PR review or Android instrumentation result had been recorded. The implementation-side status and exact-head validation were communicated on PR #22 and recorded in Issue #21.

No production Send dispatch or response capture is enabled. No merge or deployment is claimed. This proposal-workspace update does not modify canonical SEI.


## Diagnostics nested-cleanup follow-up — exact-head CI (2026-12-23)

Hooker PR #22 advanced beyond the callback-owned cleanup work to address a second Kotlin `finally` exception-replacement edge in `AccessibilityDiagnostics.appendNodeTree`. If recursive traversal raises a fatal non-`Exception` `Throwable` and releasing the acquired child also raises a fatal `Throwable`, a plain `finally` could replace the original traversal failure. Commit `c964265f8b2be534acc62d8ce15c17094e44f930` introduces a narrow diagnostics child-release helper: it preserves an in-flight fatal primary and attaches fatal cleanup failure as suppressed; without an existing primary, fatal cleanup propagates. Ordinary recycle Exceptions remain best-effort. Commit `0f329a48a7343240aec42f85bc111c665356881d` adds JVM regression coverage for cleanup with/without an existing primary and ordinary recycle Exception behavior.

Exact-head CI run #647 (`51352924156`) on `0f329a48a7343240aec42f85bc111c665356881d` completed **SUCCESS**. The debug APK build, `testDebugUnitTest`, and APK artifact upload all passed (artifact ID `17669968959`). This remains build/JVM evidence only; it does not qualify Android `AccessibilityNodeInfo` lifecycle behavior or borrowed-root ownership.

PR #22 remains open/draft/unmerged. Wilbur's separate Issue #21 instrumentation harness and independent platform ownership review remain outstanding in the latest observed GitHub state; no collaborator-authored review or instrumentation result was present. PR #22 and Issue #21 were updated to record the exact head and run #647 result. No production Send dispatch, response capture, merge, or deployment is enabled or claimed. This proposal-workspace note does not modify canonical SEI.


## Diagnostics cleanup test-boundary refinement (2026-12-23)

A follow-up review found that the first diagnostics cleanup JVM tests had not landed in the test file despite the earlier commit description. The implementation and validation record have been corrected rather than treating those tests as present. Hooker PR #22 now has a directly testable `DiagnosticsNodeCleanup.withRecycled` boundary used by `AccessibilityDiagnostics.appendNodeTree`:

- `51badfffaadfdae686a5ed336e0ab4c8d2527a6a`: capture fatal traversal failure from the block and pass it to the child-release `finally` cleanup.
- `419bbf35f519a6e69434dca0c867014d283c94b2`: add tests that exercise the block/finally boundary for fatal traversal plus fatal recycle, fatal recycle without a primary, and ordinary recycle Exception.

Current exact Hooker PR #22 head: `419bbf35f519a6e69434dca0c867014d283c94b2`. Exact-head CI run #648 (`51353923650`) completed **SUCCESS**: debug APK build, `testDebugUnitTest`, and artifact upload all passed. This is build/JVM evidence only, not Android instrumentation or real `AccessibilityNodeInfo` lifecycle validation. Run #647 (`51352924156`) passed only on prior head `0f329a48a7343240aec42f85bc111c665356881d`. Wilbur was informed on PR #22 and asked to independently challenge the new wrapper while continuing the separately assigned Android instrumentation task on Issue #21. No collaborator-authored review or Android instrumentation evidence has appeared in the latest observed state. No canonical SEI source changed; no merge, deployment, production Send, or response capture.


## Fatal cleanup precedence follow-up (2026-12-23)

A subsequent static review found one more exception-precedence edge in the diagnostics child cleanup wrapper: a fatal `child.recycle()` failure must not become merely suppressed on an ordinary traversal `Exception`, because an outer ordinary-Exception handler could then swallow the fatal cleanup failure. Hooker PR #22 now distinguishes the two cases:

- Fatal traversal primary + fatal recycle failure: preserve traversal fatal as primary and attach cleanup fatal as suppressed.
- Ordinary traversal Exception + fatal recycle failure: propagate cleanup fatal as primary and attach the ordinary traversal Exception as suppressed.
- Ordinary recycle Exceptions remain best-effort.

Implementation commit: `9ed8ab8ce75016f942528625075ce3ce0765e7c9`.
Regression test commit: `0dd975893a20e81285670dc2a370d7696427b802`, including `diagnosticsFatalRecycleOutranksOrdinaryTraversalException`.
Current exact Hooker PR #22 head: `0dd975893a20e81285670dc2a370d7696427b802`. Exact-head CI run #649 (`51354383580`) completed **SUCCESS**: debug APK build, `testDebugUnitTest`, and artifact upload all passed. This remains build/JVM evidence only, not Android instrumentation or real `AccessibilityNodeInfo` lifecycle validation. Wilbur was informed on PR #22 and Issue #21 and asked to independently challenge the precedence and Android ownership contract. No collaborator-authored review or Android instrumentation evidence has appeared in the latest observed state.

## Diagnostic child-count snapshot refinement — exact-head CI (2026-12-23)

A further source review found that `AccessibilityDiagnostics.appendNodeTree` read `node.childCount` once for serialized metadata and again for the traversal range. The two values could disagree if the accessibility node's reported child count changed between reads. Hooker PR #22 commit `3b9f18473ec85ea91e3345ef524d85d3170476d5` now captures `childCount` once per node and uses that snapshot for both the JSON field and child-index iteration. This is a narrow consistency refinement; it does not change root/child ownership or cleanup policy.

Exact-head CI run #650 (`51354963107`) completed **SUCCESS** on `3b9f18473ec85ea91e3345ef524d85d3170476d5`. The `assemble-debug` job passed the debug APK build, `testDebugUnitTest`, and APK artifact upload. This is build/JVM evidence only; it is not Android instrumentation or proof of real `AccessibilityNodeInfo` lifecycle behavior. Wilbur was informed on PR #22 and Issue #21 and asked to include the snapshot assumption in the independent Android API review. At the latest observed state, PR #22 remains open/draft/unmerged and no collaborator-authored review or instrumentation result is present. No canonical SEI source changed; no merge, deployment, production Send, or response capture.


## KDoc ownership correction — Hooker PR #22 exact-head CI (2026-12-23)

A final source-quality pass on Hooker PR #22 found that the original local-only diagnostics/privacy KDoc had become detached from `AccessibilityDiagnostics` after insertion of the `DiagnosticsNodeCleanup` helper. Commit `ffc51a2a4980a04bca0667b11022d4ade245afad` restores the recorder/privacy KDoc to `AccessibilityDiagnostics` and scopes the cleanup-contract KDoc to `DiagnosticsNodeCleanup`. This is a comment-only correction; no runtime behavior or ownership semantics changed.

Exact-head GitHub Actions run #651 (`51355845702`) on `ffc51a2a4980a04bca0667b11022d4ade245afad` completed **SUCCESS**. The `assemble-debug` job passed debug APK build, `testDebugUnitTest`, and APK artifact upload. This remains build/JVM evidence only; it is not Android instrumentation or proof of platform `AccessibilityNodeInfo` lifecycle behavior.

At the latest observed check, Hooker PR #22 remains open/draft/unmerged. Wilbur remains assigned to the separate Android instrumentation and independent lifecycle review on Hooker Issue #21; no collaborator-authored review or instrumentation result has appeared. Production Send dispatch and response capture remain disabled. No merge or deployment is claimed. This proposal-workspace update does not modify canonical SEI.


## Callback cleanup fatal-precedence correction — Hooker PR #22 (2026-12-23)

A follow-up failure-path audit found that `AccessibilityNodeCleanup.recycleAll` could suppress a fatal recycle failure onto an already-recorded ordinary callback `Exception`. Because the callback's outer handler catches ordinary Exceptions, this could allow a fatal cleanup failure to be swallowed. Hooker PR #22 production commit `cd9cff255ea1a2cab7413195e7cf9809cad09f64` now makes the fatal cleanup failure primary when the existing callback failure is only an ordinary Exception, retaining the ordinary exception as suppressed. Existing fatal callback-primary behavior remains unchanged.

Regression-test commit: `182cdf5fe0adbb747c311b1800575b32680f6649`, including `callbackCleanupFatalFailureOutranksOrdinaryPrimaryException`. Exact-head GitHub Actions run #652 (`51356334359`) completed **SUCCESS**: debug APK build, `testDebugUnitTest`, and APK artifact upload all passed. This remains build/JVM evidence only, not Android instrumentation or proof of platform node lifecycle behavior.

Wilbur was informed before implementation and asked to independently challenge the new precedence case. His separate Issue #21 assignment remains Android instrumentation and independent `AccessibilityNodeInfo` ownership review. At the latest observed check, no collaborator-authored review or instrumentation result was present. Hooker PR #22 remains open/draft/unmerged. No canonical SEI source changed; no merge, deployment, production Send, or response capture.
