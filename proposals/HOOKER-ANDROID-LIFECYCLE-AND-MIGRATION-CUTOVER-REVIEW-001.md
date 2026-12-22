# Android Process Lifecycle and Migration Cutover Review 001

**Status:** PROPOSAL — NOT ADOPTED  
**Reviewed baseline:** Hooker PR #18 head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`  
**Related:** `proposals/HOOKER-EXECUTION-JOURNAL-AND-CRASH-RECOVERY-DESIGN-001.md`; `proposals/HOOKER-LEGACY-WORKFLOW-MIGRATION-ANALYSIS-001.md`  
**Scope:** Static Android lifecycle and storage-boundary review. No Hooker code, build, device test, or data migration performed.

## 1. Executive assessment

The reviewed app targets API 35 (minimum API 26). The workflow store uses synchronous `SharedPreferences.commit()`; the accessibility service reads and writes this store during accessibility callbacks. Response records are stored independently as files.

The central risk is not a demonstrated concurrent Activity/service writer race in this snapshot. The deeper problem is the absence of a coordinated durable execution boundary across:
- MainActivity workflow creation/reset and the possibility of orphaning unresolved execution history;
- accessibility-service state transitions and event/window freshness;
- independent response-file creation/status updates;
- external UI side effects whose outcome may be unknown after interruption.

A safe migration cannot assume that stopping or recreating one Activity freezes the accessibility service. Nor can it assume that process death is a reliable lock or quiescence mechanism.

**Recommendation:** introduce a single serialized repository boundary and explicit migration mode in a future approved implementation. The migration cutover must be a transactional protocol, not an Activity lifecycle callback.

## 2. Static source facts

At the reviewed PR #18 head:

- `app/build.gradle.kts` declares `targetSdk = 35`, `minSdk = 26`.
- `HookerAccessibilityService.onAccessibilityEvent()` loads a snapshot, inspects UI, and calls state-saving methods from the service callback path.
- `MainActivity` creates and resets workflows through `WorkflowStore`.
- `WorkflowStore.save()` writes all snapshot fields via SharedPreferences editor and synchronous `commit()`.
- `WorkflowStore.clear()` clears the preference store.
- `ResponseMemoryStore` persists response records separately as files, using temp-file write/fsync/rename logic.
- There is no transaction spanning SharedPreferences and response files.
- No migration lock, repository-wide serialized command queue, service quiescence handshake, or durable migration phase is present in the inspected source.

These are source observations, not measured Android runtime behavior.

## 3. Lifecycle distinctions

### Activity lifecycle

An Activity can be paused, stopped, recreated, or destroyed while the process and accessibility service continue to exist. Activity lifecycle callbacks are not a system-wide transaction boundary.

Therefore:
- `onPause()` or `onStop()` must not be treated as proof that workflow writers have stopped.
- Recreating MainActivity does not prove the accessibility service has quiesced.
- A UI reset button must not be treated as a migration barrier or as a safe way to discard unresolved execution history. In the reviewed default-process configuration, callbacks are serialized on the main executor; the remaining reset concern is loss/orphaning of durable operation history, not a proven mid-callback stale-snapshot overwrite.

### Process lifecycle

Android may kill an app process under memory pressure or other system conditions. A committed SharedPreferences update is intended to be durable, but the app must still handle missing, corrupt, stale, or partially coordinated data across its separate stores.

The process may be restarted later; in-memory locks, pending callbacks, and volatile service references do not survive that boundary.

A crash after external Send dispatch but before outcome persistence leaves the external result uncertain. Local storage durability cannot resolve that uncertainty.

### Accessibility service lifecycle

The accessibility service has its own connection/interruption/destruction callbacks. It can be interrupted or disconnected independently of Activity UI state. The service's volatile active-instance pointer is process-local and is not a durable liveness or ownership record.

A migration protocol must explicitly stop new workflow commands and wait for active repository operations to drain. It must not assume that an Activity transition or service callback alone creates a global barrier.

## 4. Concurrency and stale-snapshot reassessment

### 4.1 The previously described overlapping-writer race is not established for this PR snapshot

The earlier version of this section described MainActivity starting/resetting an execution while an accessibility callback was midway through a read/modify/write. That example should not be treated as a demonstrated or reachable race in the reviewed PR #18 configuration.

The source and platform dispatch contract materially narrow the conclusion:

- The manifest does not assign a separate `android:process` to either MainActivity or HookerAccessibilityService. They therefore use the app's default process in this manifest.
- The app module declares only the Android application and Kotlin plugins plus JUnit; the reviewed app module has no coroutine or concurrency-library dependency.
- The inspected MainActivity and HookerAccessibilityService paths contain no explicit thread, executor, coroutine, worker, or handler dispatch for workflow mutations.
- Android 35's `AccessibilityService.onBind()` constructs its `IAccessibilityServiceClientWrapper` with `getMainExecutor()`; the wrapper dispatches service callbacks through that executor. The platform source describes the callback interface as being invoked from the service main thread.
- Activity lifecycle and UI listener callbacks are also delivered on the app main thread.

Given those facts, the inspected Activity UI handlers and accessibility callback execute serially on the same app main thread in the reviewed default-process configuration. A synchronous callback cannot be interleaved by a MainActivity click handler halfway through its own call stack. The concrete four-step overlapping-writer scenario above is therefore withdrawn for this snapshot.

This is a static conclusion from the inspected manifest/source and Android 35 framework dispatch implementation, not a device test. It does not cover future worker threads, custom executors, additional processes, external components, or later code changes.

### 4.2 A distinct event-to-window freshness/binding gap remains

The absence of concurrent callback interleaving does not make the event context safe to use as a binding for the current active window.

In `onAccessibilityEvent()`, the service:
1. reads `packageName` from the delivered AccessibilityEvent;
2. compares that event package name with the workflow's expected package;
3. independently obtains `rootInActiveWindow`;
4. traverses that current root and may insert text or click Send based on the resulting nodes.

The inspected path does not establish that the event's source window/package identity and the subsequently acquired active root refer to the same window and same UI generation. A queued or delayed event can be processed after the active window has changed. The package check is against the event, not a verified binding of the root actually traversed. The code also does not compare a captured window ID, event source identity, or per-node package identity before side effects.

This is a potential stale-event/current-root mismatch, not proof that a wrong-app action has occurred. No runtime reproduction or device test was performed.

Required controls before any side effect:
- bind the callback to a specific event window identity and capture time/generation;
- verify the acquired root and relevant nodes belong to the expected package/window;
- reject a root whose identity cannot be established or whose window has changed;
- revalidate the binding immediately before text insertion and immediately before Send;
- expire queued events when workflow/execution identity or expected window changes;
- add deterministic tests that deliver an event for app A after switching the active root to app B, and verify that no node action occurs.

### 4.3 The configured event subscription conflicts with Android's documented window-tracking guidance

The PR #18 accessibility service configuration at the reviewed head subscribes only to:
- `typeWindowContentChanged`;
- `typeWindowStateChanged`;
- `typeViewScrolled`;
- `typeViewFocused`;
- `typeViewTextChanged`.

It sets `android:notificationTimeout="80"`. The callback independently filters to the same five event types.

Android's `AccessibilityService` documentation explicitly warns that a service receiving only a subset of event types may be unaware that the active window has changed. For services retrieving window content, the documented strategy is to register for all event types with no notification timeout, track the last event's window ID, and compare it with each retrieved node's window ID. The same documentation warns that asynchronous cross-process dispatch can still make retrieval fail even when following that strategy.

This makes the concern concrete: the current configuration intentionally requests a subset and batches notifications, while the transfer code assumes that the package name on the delivered event is sufficient to authorize traversal of the current active root. It is not. The source does not currently compare `event.windowId` with `root.windowId`, nor bind the nodes used for insertion/Send to that window ID.

**Required fail-closed contract:**
1. For any callback that can lead to a side effect, capture the event window ID and event time before any asynchronous work.
2. Ensure the service receives the window-change information needed to maintain active-window state. Follow Android's all-event/no-timeout guidance where window content retrieval is required; if operational constraints require filtering or a nonzero timeout, prove an equivalent complete window-tracking design rather than assuming it.
3. Obtain a root tied to the intended window, preferably through the event's source/known window where the API permits, rather than assuming `rootInActiveWindow` still denotes the event's window.
4. Compare `event.windowId`, `root.windowId`, and every action target node's `windowId`; reject unknown, mismatched, stale, or unavailable identities.
5. Revalidate the target node/window immediately before `ACTION_SET_TEXT` and immediately before `ACTION_CLICK`. Any failed refresh, changed window, or expired event must abort without side effect.
6. Do not treat a matching package name, view ID, visible text, or event timestamp alone as a window-binding proof.

**Proposed deterministic conformance cases:**
- deliver an event for target app A, then expose app B as active root before callback processing; assert no traversal-derived action;
- same package, different window IDs (dialog, embedded/secondary window); assert mismatched roots are rejected;
- active window changes between root acquisition and node action; assert refresh/revalidation prevents action;
- omit a window-state event under the configured subset/timeout; assert the coordinator does not retain a stale active-window assumption;
- node refresh returns false or node window ID differs; assert no insertion/click;
- verify all event configuration and notification-timeout behavior on API 26 through supported target devices, since the app's minSdk is 26 and API-specific behavior must be tested.

**Evidence:** Android framework `AccessibilityService.java` documents the all-event/no-timeout and event-window/node-window comparison guidance, and explicitly states that dispatch is asynchronous across process boundaries. Android API references define `AccessibilityNodeInfo.getWindowId()` as the ID of the window that created the node. Hooker PR #18's exact XML configuration is included in the reviewed patch at `app/src/main/res/xml/accessibility_service_config.xml`.

This is a source-backed configuration/design gap. It is not evidence that a wrong-window action has occurred; no runtime reproduction or device test was performed.

### 4.4 API-level correction: there is no public root-by-window-ID service method

The previous section's recommendation to obtain a root "tied to the intended window" needs an API-accurate implementation path. The public `AccessibilityService` API does **not** expose `getRootInActiveWindow(windowId)`. Its `getRootInActiveWindow()` method returns the currently active window's root, which is exactly the unstable lookup that caused the concern.

The public window-specific path is:

1. Enable `AccessibilityServiceInfo.FLAG_RETRIEVE_INTERACTIVE_WINDOWS` (or the corresponding XML flag `flagRetrieveInteractiveWindows`) while `canRetrieveWindowContent=true`.
2. Obtain the interactive `AccessibilityWindowInfo` collection through `getWindows()` on API 21+, or the per-display collection through `getWindowsOnAllDisplays()` on API 30+ where required.
3. Find the window whose `getId()` equals the event's `windowId`.
4. Obtain that window's root using `AccessibilityWindowInfo.getRoot()` (API 21+) or the prefetch overload on API 33+.
5. Verify the root's `getWindowId()` equals the selected window ID, and verify every target node remains bound to that same window before acting.

The Android API documentation states that without `FLAG_RETRIEVE_INTERACTIVE_WINDOWS`, `getWindows()` returns an empty list, the service will not receive `TYPE_WINDOWS_CHANGED` events, and `AccessibilityNodeInfo.getWindow()` returns null. The current Hooker XML sets `canRetrieveWindowContent=true` but its flags are only `flagDefault|flagReportViewIds`; it does not set `flagRetrieveInteractiveWindows`. Thus the current configuration cannot implement the proposed window-list lookup as written.

**Compatibility boundary:** `getWindows()`, `AccessibilityWindowInfo.getId()`, and `getRoot()` are available from API 21, so they are within Hooker's minSdk 26. `getWindowsOnAllDisplays()` is API 30+, and `getRoot(prefetchingStrategy)` is API 33+; these require guarded use or a baseline-compatible alternative. Do not make API 30/33 methods unconditional in a minSdk 26 application.

**Additional fail-closed conditions:**
- If the event window ID is invalid, not present in the current interactive-window snapshot, or the root cannot be retrieved, do not fall back to `rootInActiveWindow`.
- If `getWindows()` does not expose the target window because it is non-interactive, obscured, or otherwise unavailable, do not infer a match from package name or title.
- `AccessibilityWindowInfo` is a snapshot; reacquire/revalidate the window and target node immediately before side effects. The platform may still revoke access or change windows between retrieval and action.
- Treat window ID as a short-lived binding within the active UI context, not a globally durable identity across app restarts or window recreation.
- The event's source node may be useful as an additional event-bound reference, but it must not be treated as a complete root or proof that a later independently retrieved root is identical.

**Proposed tests added to the existing six-case set:**
- With `FLAG_RETRIEVE_INTERACTIVE_WINDOWS` disabled, verify the implementation refuses to act when no window list is available.
- With the flag enabled, retrieve the root for the exact event window and assert root/node window IDs match.
- Change or remove the window between list acquisition and root retrieval; assert fail-closed behavior.
- Verify API 26–29 use only baseline APIs, API 30–32 guard all-display APIs, and API 33+ guard prefetch overloads.
- Verify there is no fallback from missing event-window root to `getRootInActiveWindow()`.

**Evidence:** Android Developers API references for `AccessibilityService.getWindows()`, `AccessibilityService.getWindowsOnAllDisplays()`, `AccessibilityServiceInfo.FLAG_RETRIEVE_INTERACTIVE_WINDOWS`, `AccessibilityWindowInfo.getId()`, `AccessibilityWindowInfo.getRoot()`, and `AccessibilityNodeInfo.getWindowId()`; Hooker PR #18 exact XML at `app/src/main/res/xml/accessibility_service_config.xml`.

This correction narrows the implementation recommendation to public APIs and identifies the missing configuration prerequisite. It remains a static design assessment; no Hooker implementation or device test was performed.

### 4.8 Additional tested helpers are not connected to endpoint discovery or source acquisition

A broader pass over the same exact PR #18 snapshot found two more helper/test pairs whose runtime reachability must be kept separate from their unit-test coverage.

**Target application classification**
- `TargetAppClassifier.kt` defines package-plus-launcher-label classification and duplicate/missing endpoint rejection.
- `TargetAppClassifierTest.kt` tests those rules.
- The inspected `MainActivity` does not call `TargetAppClassifier.classify()` or `uniqueEndpoints()`. Its `endpoints` list is hard-coded to `agogo.browser` and `com.openai.chatgpt`, filtered only by whether `getLaunchIntentForPackage()` returns a launch intent.
- The accessibility service uses package-name checks and workflow-selected package strings; it does not establish launcher-label classification through this helper.

**Response segment assembly**
- `ResponseSegmentAssembler.kt` defines strict response-ID, contiguous-ordinal, start/end-boundary, and truncation checks.
- `ResponseSegmentAssemblerTest.kt` exercises those assembly rules.
- The inspected service's `navigateAndCopy()` does not collect response segments or call `ResponseSegmentAssembler.assemble()`; it unconditionally marks the workflow UNKNOWN because it cannot prove latest-response identity, boundaries, and generation completion.
- Therefore the assembler tests validate a standalone algorithm, not an active source-capture pipeline.

**Conclusion:** The classifier and segment-assembly unit tests cannot be counted as runtime enforcement or operational source-capture capability in this PR snapshot. The source path remains deliberately fail-closed for acquisition, while endpoint selection uses a simpler hard-coded package-availability check.

**Required traceability rule:** For each safety helper, maintain an explicit status: (a) production-called and covered through the caller; (b) production-called but only helper-tested; (c) unused/dead for this snapshot; or (d) test-only reference model. Do not report test coverage of an uncalled helper as evidence that the workflow enforces its contract.

**Proposed tests:**
- A runtime endpoint-discovery test proves that launcher-label and package classification is invoked before endpoints become selectable; duplicate/missing roles fail closed.
- A source-acquisition integration test proves that captured segments flow through the production assembler and that incomplete/truncated/mixed-response segments cannot be persisted as a complete response.
- A static call-graph or architecture test flags production helpers with security-relevant tests but no production caller.
- Workflow tests assert that source acquisition remains UNKNOWN until a complete response has passed the production assembly and identity checks.

**Scope:** Static inspection of exact PR #18 source and tests only. No build or test execution; no Hooker source changes.

### 4.7 Composer policy tests are not wired into the service decision path

The exact PR #18 source also separates the tested composer policy from the runtime composer-selection logic.

- `ChatGptComposerPolicy.kt` defines `ComposerCandidateEvidence` and `ChatGptComposerPolicy.recognize()`, requiring integration-identity match, visibility, editability, focusability, expected structural context, and plausible geometry.
- `ChatGptComposerPolicyTest.kt` exercises those policy rules, including distinct Android-app and web-origin/browser/tab identities.
- `HookerAccessibilityService.kt` references the policy's placeholder constant, but does not construct `ComposerCandidateEvidence`, call `ChatGptComposerPolicy.recognize()`, or use `IntegrationIdentity`.
- Instead, `insertSourceResponse()` independently filters nodes by visibility, enabled/editable state, EditText class or view-ID substrings or the placeholder string, then requires one match.
- The event handler's destination identity check is package-name equality. The service path does not bind a web destination to origin plus browser package plus tab context, despite those dimensions existing in the policy model.
- `submitVerifiedEntry()` independently locates any visible editable node containing the exact response and a Send-labelled clickable node. It does not re-run the tested composer policy.

**Conclusion:** The unit tests demonstrate the behavior of a standalone policy function, not that the runtime automation path enforces that policy. The tested identity/structure/geometry constraints therefore cannot be credited as runtime safeguards in this PR snapshot. This is a test-to-production traceability gap, not evidence that the policy itself is incorrect.

**Required design correction:** Make the runtime decision path call one authoritative profile evaluator using evidence derived from the current event-bound window and target node. Require the same integration identity and structural profile at composer discovery, immediately before text insertion, and immediately before Send. Test the service orchestration (or an extracted production decision component), not only the isolated policy helper. For web integration, bind origin and tab context using evidence actually available to the accessibility provider; if the provider cannot prove them, return UNKNOWN rather than treating browser package as sufficient.

**Proposed conformance tests:**
- A policy-recognized candidate is the only candidate eligible for insertion.
- A candidate with matching placeholder but wrong structural context is rejected by the service path.
- A candidate with wrong integration identity is rejected even if editable and uniquely visible.
- A web candidate with matching browser package but wrong origin or tab context is rejected.
- The composer is re-evaluated immediately before Send; a replaced or changed node cannot inherit prior recognition.
- A source-level/service test fails if runtime orchestration bypasses the production policy evaluator.

**Scope:** Static inspection of exact PR #18 source and its unit test only. No tests were executed and no Hooker code was modified.

### 4.6 Destination postcondition: distinguish entry, action, rendering, and persistence

A fresh source inspection of Hooker PR #18 head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce` clarifies the actual submission-verification boundary.

**Observed implementation path:**
- `insertSourceResponse()` invokes `ACTION_SET_TEXT`, refreshes the composer node, and compares its text with the exact source response. This establishes a composer read-back condition only.
- `submitVerifiedEntry()` checks for a uniquely matching editable node and a recognized enabled Send control, persists `SUBMITTING_DESTINATION`, invokes `ACTION_CLICK`, then persists `VERIFYING_SUBMISSION`.
- In `onAccessibilityEvent()`, both `VERIFYING_SUBMISSION` and `SUBMITTING_DESTINATION` are dispatched to `reconcileSubmission()`.
- `reconcileSubmission()` searches for exact visible text and editable nodes. If a unique exact text match is found outside the composer, it still marks UNKNOWN because user-message identity is not established. All other paths also mark UNKNOWN.
- A separate `verifySubmission()` method exists, but the inspected event-dispatch path does not call it. Even its positive-looking branch (empty composer plus exact visible text) marks UNKNOWN because the destination user-message identity anchor is absent.
- `WorkflowPhaseTest` asserts that SUBMITTING, VERIFYING, and COMPLETED are distinct phases, but does not test any successful evidence-backed transition to COMPLETED.

**Conclusion:** On the inspected source path, submission success is not reachable through the implemented reconciliation handler. This is more precise than saying the workflow "does not prove delivery": it currently has no positive success transition in the inspected handler. This does not show a lost message, duplicate send, or failure in the destination app.

**Evidence ladder for future design:**

| Level | Observable | What it supports | What it does not support |
|---|---|---|---|
| E0 | Exact text read back from editable composer | Text entry into a candidate composer | Send action or message creation |
| E1 | Accessibility `performAction(ACTION_CLICK)` returns true | Framework reports the click action was performed | Destination accepted or persisted a message |
| E2 | Composer clears after click | A UI state change consistent with submission | Identity or persistence of the submitted message |
| E3 | Exact text appears in a non-editable conversation node | Text is rendered somewhere in the visible conversation UI | That it is the current user's message, belongs to this send attempt, or is persisted |
| E4 | Exact text is bound to a destination-specific user-message node and a stable conversation/turn identity | Strong UI evidence that the intended user message exists in that conversation | Backend durability unless the destination exposes an authoritative receipt |
| E5 | Authoritative destination receipt or documented API response bound to operation/conversation/message IDs | Destination-level acceptance/persistence within that API's documented semantics | Read by another person or downstream delivery |

The labels E0–E5 are proposal vocabulary, not existing Hooker states or official Android guarantees. In particular, E2–E4 require a destination-specific profile and stable semantic anchors that are not established by the current source snapshot. E5 is unavailable for the reviewed consumer ChatGPT UI path on the evidence currently collected.

**Required design correction:**
1. Name the state being claimed: `COMPOSER_ENTRY_VERIFIED`, `ACTION_DISPATCHED`, `UI_MESSAGE_RENDERED`, `DESTINATION_PERSISTENCE_CONFIRMED`, and `DOWNSTREAM_DELIVERY_CONFIRMED` must not be collapsed into `SENT`.
2. Bind each observation to workflow ID, execution ID, source-response digest, destination integration identity, conversation identity where observable, event/window identity, and observation time.
3. Require an explicit user-message semantic anchor and an attempt-correlated postcondition before any UI-rendered success state.
4. Keep UNKNOWN when the destination UI exposes only text or composer clearing without sufficient role/attempt identity.
5. Do not claim durable persistence or downstream delivery from accessibility-tree observations alone.
6. Preserve the one-shot send rule: a missing or ambiguous postcondition after dispatch is UNKNOWN, never an automatic second click.

**Proposed conformance tests:**
- E0 only: exact composer read-back must not advance to a submission-confirmed state.
- E1 only: `performAction()` true must not advance to `SENT` or `COMPLETED`.
- E2 only: composer clears, but no user-message anchor appears; remain UNKNOWN.
- E3 only: exact text is rendered in a non-editable node with ambiguous role; remain UNKNOWN.
- E4: attempt-correlated user-message node under the expected conversation may advance only to the explicitly named UI-rendered state.
- E5: persistence state requires a separately documented authoritative receipt; no inference from UI rendering.
- Dispatch event routes through the actual reconciliation function; tests must assert that a positive transition exists only when its evidence contract is satisfied.
- Ensure the currently uncalled `verifySubmission()` cannot be mistaken for active verification; either wire it through the tested state machine or remove/rename it in a future authorized implementation.

**Scope:** Static source and test inspection only. No Hooker source change, build, test execution, emulator/device test, or live ChatGPT UI inspection was performed. This proposal does not authorize implementation.

### 4.5 Window-ID matching is necessary but not an atomic side-effect guarantee

A final limit matters for the threat model: matching the event, window, root, and target-node window IDs does not create an atomic transaction with the target app's UI.

Android documents `AccessibilityNodeInfo.refresh()` as refreshing a node to the latest state of the represented view; it returns false if that view is no longer in the view tree. The same API documents `performAction()` as performing an action on the node and returning whether the action was performed. Neither API offers an atomic "assert this window/UI generation is still current and then perform this action" primitive.

Therefore the design must not overstate what window binding proves:
- Window ID establishes a window association, not a stable identity for a particular composer/message/send control across UI re-rendering.
- A successful `refresh()` says the represented view remains in the view tree; it does not prove the semantic role or conversation state is unchanged.
- A true return from `performAction()` is not proof that the destination accepted, persisted, or delivered the intended message.
- The target app can change UI state between the last check and processing the action request. Accessibility calls cross a process boundary; the client cannot lock the target app's UI.

**Required control sequence for any future side effect:**
1. Reacquire the event-bound window and root; reject if missing or mismatched.
2. Re-identify the exact target using an app-specific profile and required semantic anchors, not just class/text/visibility.
3. Refresh the target node; reject if refresh fails, the node's window ID differs, or required properties changed.
4. Perform at most the one authorized action against that freshly acquired node.
5. Treat the API boolean only as an accessibility-action result, not delivery evidence.
6. Independently observe and verify the intended postcondition using destination-specific evidence. If the outcome is ambiguous, persist UNKNOWN and do not automatically repeat a non-idempotent action.

**Conformance additions:**
- Node refresh returns false immediately before action: no action attempted.
- Node refresh succeeds but semantic anchor changes: no action attempted.
- UI re-renders within the same window ID and replaces the target control: stale node rejected; newly identified node must satisfy the complete profile.
- `performAction()` returns true but no destination postcondition appears: remain UNKNOWN, not SENT.
- Process/service interruption occurs after action request but before postcondition evidence is persisted: recover UNKNOWN and never auto-resend.

**Evidence:** Android Developers `AccessibilityNodeInfo.refresh()` and `performAction()` API reference. This is an API-contract limitation and required design constraint, not a claim of a demonstrated Hooker failure.

### 4.3 Repository API hardening remains useful, but for a narrower reason

`WorkflowStore.save()` still accepts arbitrary snapshots and has no transition graph, identity-continuity check, or version contract. The inspected default execution path does not establish concurrent writers, so this is not by itself evidence of a currently reachable concurrent overwrite. It remains a weak repository boundary and becomes a real concurrency concern if future code introduces background work, multiple processes, or additional writers.

A future repository API should require:
- workflow ID and execution ID;
- expected projection version;
- operation/event ID;
- legal transition validation;
- one serialized transactional append/update;
- rejection of stale writes.

Do not rely on a process-local Mutex alone if multiple Android processes or external components may be introduced later. The database transaction should remain the authority.

**Evidence references:** Hooker PR #18 exact head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`, especially `MainActivity.kt`, `HookerAccessibilityService.kt`, `WorkflowStore.kt`, `AndroidManifest.xml`, and `app/build.gradle.kts`; Android 35 framework source for `AccessibilityService` callback dispatch: https://android.googlesource.com/platform/prebuilts/fullsdk/sources/%2B/refs/heads/androidx-constraintlayout-release/android-35/android/accessibilityservice/AccessibilityService.java.

### 4.9 Clipboard capture is not bound to a source copy operation, and exported activity accepts capture commands

**Exact source snapshot:** Hooker PR #18 head `80e653b55459448b8d4bd0c2507c455d6d8fc3ce`.

The reviewed `MainActivity` exposes two capture action constants, `ACTION_CAPTURE_SOURCE` and `ACTION_CAPTURE_DESTINATION`. `handleIntent()` accepts either action, and `handlePendingCapture()` calls `captureClipboard()` once the Activity has window focus. The manifest declares `.MainActivity` with `android:exported="true"` and no activity-level permission. The capture action strings are not registered as intent filters, but an exported Activity can still be addressed by an explicit component intent.

The capture routine reads the current primary clipboard item and accepts it when its SHA-256 differs from `clipboardBeforeCopyHash`, which was recorded when the workflow started. That check establishes only that the current clipboard text differs from the earlier baseline. It does not bind the text to:
- a copy action initiated by Hooker;
- the expected source/destination package or window;
- a capture nonce or one-time request token;
- a clipboard-change event occurring after a particular copy request;
- an expected clipboard clip identity or provenance.

The Activity therefore has a reachable capture handler whose acceptance condition is weaker than a source-copy attestation. Because the Activity is exported, an external explicit-intent caller may be able to invoke the handler while the Activity is foregrounded. This is a static reachability and trust-boundary finding, not a demonstrated exploit or evidence that arbitrary apps can bypass Android clipboard restrictions on every supported OS version.

A second, independent call-path fact strengthens the conclusion: the inspected `HookerAccessibilityService.kt` contains no references to either capture action, `ClipboardManager`, or `primaryClip`. Its `FINDING_SOURCE_LATEST` path calls `navigateAndCopy(..., "source")`, which fails closed to UNKNOWN in this snapshot. No in-repository producer for the capture actions was identified in the reviewed Activity/service paths. Thus the intended source-capture flow is not connected to the capture handler in the inspected code, while the exported Activity still accepts the action if another caller supplies it.

**Impact boundary:** a caller able to launch the exported Activity with a matching action may cause the current clipboard text to be persisted as a source or destination response, provided a workflow exists and the baseline-hash check passes. This can misattribute unrelated clipboard content to the workflow. It does not by itself prove remote code execution, cross-app clipboard access outside platform rules, or delivery of a message.

**Required design changes before implementation:**
1. Remove external reachability for internal capture commands, or protect the entry point with a narrowly scoped permission and authenticated caller contract. Do not treat an unguessable action string as authentication.
2. Replace free-form action strings with an internal typed capture request bound to workflow ID, execution ID, expected package/window, operation ID, and a one-time nonce.
3. Create the capture request only after the intended copy action is issued by the trusted coordinator. Bind it to a monotonic timestamp and the expected clipboard-change observation.
4. Verify the active package/window and capture request immediately before reading the clipboard; reject stale, replayed, mismatched, or unsolicited requests.
5. Record provenance separately from content integrity. A matching digest proves byte consistency, not that the content came from the intended source.
6. Add tests for explicit external intents, missing/stale/replayed nonces, unrelated clipboard changes, user clipboard updates, wrong package/window, process restart between copy and capture, and duplicate capture delivery.
7. Keep source acquisition UNKNOWN when the platform does not expose sufficient evidence to bind the clipboard contents to the intended copy operation.

**Disposition:** confirmed static trust-boundary/design gap in the exact PR #18 snapshot; no exploit demonstrated; no runtime or device testing performed. This does not authorize changing Hooker or implementing the proposed control.

### 4.10 Clipboard API capability boundary: change notifications and timestamps provide timing, not source authentication

**Platform source basis:** Android public API references for `ClipboardManager` and `ClipDescription`, plus Android's secure clipboard guidance. The target Hooker PR #18 snapshot declares min SDK 26 and target SDK 35.

The public clipboard API offers useful temporal signals:
- `ClipboardManager.addPrimaryClipChangedListener()` (API 11+) notifies the app that the primary clip changed.
- `ClipboardManager.getPrimaryClip()` retrieves the current clip, subject to platform access rules.
- `ClipDescription.getTimestamp()` (API 26+) reports the time the clip was copied to the global clipboard, in the `System.currentTimeMillis()` time base.
- `ClipDescription.getLabel()`, MIME types, and extras describe clip content/metadata, but do not authenticate the producing application or the user's intended copy action.

These signals can strengthen a capture protocol's temporal checks, but none is a public source-identity attestation. A clipboard-change listener does not identify the operation that caused the change. A timestamp can show that a clip was copied at a particular wall-clock time, but cannot prove that Hooker's intended copy control produced it. A label, MIME type, text match, or content digest likewise does not prove source provenance.

Android's clipboard access restrictions also need precise interpretation. Android 10 (API 29) restricts background clipboard reads: a normal app generally must be the default IME or have input focus to retrieve clipboard data. The reviewed Hooker capture path deliberately waits for `MainActivity` to gain window focus before reading. Thus the background-read restriction is not, by itself, a mitigation for the exported-Activity capture path: if an external explicit intent successfully brings Hooker's exported Activity to the foreground, the app may then satisfy the focus condition. This is a platform-behavior inference from the documented API contract, not a demonstrated cross-version exploit. Android 13 (API 33) clipboard auto-clear is a privacy feature, not provenance authentication.

**Recommended capture protocol for API 26–35:**
1. Create a coordinator-owned, one-time capture operation record before invoking the source copy action. Bind workflow ID, execution ID, expected package/window, operation ID, nonce, and monotonic start time.
2. Register/arm the clipboard-change listener for that operation before requesting the copy. Treat callbacks as notifications only; do not accept their occurrence as proof of the intended source.
3. After the expected source copy action, require a newly observed clip timestamp later than the operation's recorded wall-clock baseline where the platform reports a nonzero timestamp. Also record monotonic observation time locally. Reject zero, stale, or implausibly future timestamps. Do not compare wall-clock and monotonic clocks as if they share an epoch.
4. Revalidate expected foreground package/window and the still-pending one-time operation immediately before reading the clip. A focus check is necessary for clipboard access on modern Android, but it is not source authentication.
5. Snapshot the clip description, timestamp, MIME types, label, and exact text together. Hash the exact captured bytes and bind the resulting immutable record to the operation nonce and execution identity.
6. Consume the nonce exactly once. Reject duplicate listener callbacks, replayed intents, unsolicited changes, stale operations, and any mismatch between operation, package/window, and capture state.
7. Classify this evidence honestly as **time-correlated clipboard capture**, not authenticated source provenance. If the product requires cryptographically or platform-authenticated source identity, the public ClipboardManager contract inspected here does not provide it; use a different source acquisition interface or remain UNKNOWN.

**Required API/device conformance cases:**
- API 26 baseline timestamp behavior and zero timestamp handling;
- API 28 clipboard access and clear behavior;
- API 29+ background read returning null absent focus;
- API 29+ Activity foreground transition followed by clipboard read;
- API 33+ clipboard auto-clear timing and callback behavior;
- multiple clipboard changes during one pending capture;
- repeated listener callbacks for one observed state;
- unchanged content copied again with a new timestamp;
- unrelated app changes clipboard after Hooker's copy request;
- user clipboard replacement between notification and read;
- wall-clock adjustment while monotonic operation timing remains stable;
- missing clipboard permission/focus or null clip/description;
- process death between copy request, callback, and durable capture commit.

**Disposition:** public API contract review only. No runtime behavior was tested on API 26–35 devices. The proposal must not claim that timestamp/listener correlation authenticates source identity or that Android clipboard restrictions universally prevent the exported Activity path.

## 5. Proposed migration cutover protocol

Use a durable state machine in the new database:

`NOT_STARTED → REQUESTED → QUIESCING → SNAPSHOT_FROZEN → INVENTORIED → IMPORTING → VERIFIED → CUTOVER_COMPLETE`

Any failure transitions to a durable `MIGRATION_BLOCKED` or `MIGRATION_FAILED` record with diagnostics. Never delete legacy state as part of a failed transition.

### Phase A: Request migration

- Persist a migration request and unique batch ID.
- Reject new workflow starts and reset/clear commands.
- Keep diagnostics available, but disable workflow side effects.
- Do not clear any existing execution pointer.

### Phase B: Quiesce writers

- Route all workflow commands through a single repository/coordinator.
- Stop admitting new workflow mutations.
- Allow already-started repository transactions to finish.
- Ensure accessibility callbacks observe migration mode and do not start new side effects.
- Track in-flight operation count in the repository, not only in an Activity field.
- Wait for the count to reach zero under a bounded timeout.
- If quiescence cannot be established, abort migration without touching legacy data.

An accessibility callback that began before migration mode must re-check repository mode immediately before every side effect and every state commit. A stale in-memory snapshot is never sufficient authority.

### Phase C: Freeze a consistent legacy inventory

- Obtain a repository-level write barrier.
- Read SharedPreferences snapshot and response-file inventory while writes are blocked.
- Compute raw digests and record the complete inventory manifest.
- Include temp files as quarantined inventory items.
- Verify no legacy writer can mutate inputs during the snapshot window.
- Persist the frozen inventory manifest in the new database.

A simple copy performed while writers remain active is not a consistent snapshot.

### Phase D: Import transactionally

- Import snapshot and response metadata as legacy-unverified facts.
- Preserve raw original values and content digests.
- Record dangling pointers, detached records, identity mismatches, and contradictory statuses.
- Do not convert legacy `SENT` or `COMPLETED` into evidence-backed success.
- Use deterministic migration keys and uniqueness constraints.
- Commit import batches transactionally and idempotently.

### Phase E: Verify before cutover

- Compare source inventory counts and raw digests against imported source references.
- Verify every response pointer resolves or has a conflict record.
- Verify all quarantined files have reasons.
- Rebuild projections from imported events and compare with stored projections.
- Verify no unresolved execution disappeared.
- Produce a human-readable report.
- If any check fails, remain in legacy/read-only mode and preserve both stores.

### Phase F: Cut over

- Atomically set the new repository as the sole writer and reader for workflow state.
- Keep legacy data read-only for the approved rollback period.
- Do not dual-write operational state to both stores; that recreates split-brain consistency.
- If rollback is required, disable the new writer under a barrier and use only the preserved legacy view. Do not silently replay uncertain sends.

## 6. External side-effect fence

Migration and recovery must never infer whether a Send click happened from process lifecycle.

Before dispatch:
1. Verify migration mode is inactive.
2. Verify workflow/execution identity and expected projection version.
3. Commit durable operation intent.
4. Re-check that operation is still dispatchable.
5. Dispatch once.

If migration is requested after intent commit, the operation is treated as in-flight. The coordinator waits for the local dispatch call to return, but the result remains uncertain until independently reconciled.

If process death occurs after intent commit, startup recovery marks the operation uncertain. It must not click Send again.

A migration cutover must never convert an unresolved operation into a retryable operation merely because the service disconnected.

## 7. Android-specific engineering considerations

- Use a transactional database such as Room/SQLite for the authoritative journal and projection.
- Use database transactions and unique constraints for event ordering, idempotency, and stale-writer rejection.
- If response files remain external, use immutable content objects and a staged write protocol; otherwise consider SQLite BLOB storage with explicit size, privacy, backup, and retention analysis.
- Use application-scoped repository/coordinator objects for in-process access, but keep durable database constraints as the cross-restart authority.
- Avoid blocking the main thread with long inventory, digest, or import operations. Run bounded migration work off the UI thread.
- Make migration progress resumable and idempotent.
- Treat Android process restart, service reconnection, Activity recreation, storage-full errors, and database migration exceptions as explicit failure-injection scenarios.
- Verify actual Android API behavior on supported OS/device versions before relying on lifecycle or filesystem assumptions.

## 8. Required tests

### Repository concurrency
- stale service snapshot attempts to overwrite a newer execution;
- MainActivity start/reset races with service callback;
- two callbacks append concurrently;
- migration request races with send preparation;
- in-flight operation blocks cutover;
- quiescence timeout leaves legacy data unchanged.

### Process lifecycle
- process death before migration request commit;
- process death after request but before quiescence;
- process death after frozen inventory;
- process death during each import batch;
- process death after verification but before cutover;
- service reconnects while migration is active;
- Activity recreated during migration;
- storage-full and commit failure at every stage.

### Side effects
- crash before send intent commit;
- crash after intent commit before click;
- crash during/after click;
- crash after candidate receipt capture but before reconciliation;
- migration request during unresolved submission;
- startup recovery never redispatches unresolved operation.

### Integrity
- legacy response file changes during attempted inventory;
- dangling snapshot pointer;
- temp file appears during inventory;
- database projection rebuild mismatch;
- duplicate migration retry;
- rollback with unresolved executions.

## 9. Acceptance criteria

1. A durable migration state is visible after process restart.
2. New workflow mutations are rejected once quiescing begins.
3. No stale callback can commit against a superseded projection.
4. All repository writers are drained before inventory freeze.
5. Inventory is stable and digest-verifiable.
6. Every legacy record is imported, quarantined, or explicitly accounted for.
7. Migration retry is idempotent.
8. Failed migration leaves legacy sources intact.
9. No uncertain external operation is automatically repeated.
10. Cutover switches one authoritative writer atomically.
11. Rollback cannot erase event history or create duplicate side effects.
12. Lifecycle tests run across supported Android versions/devices.

## 10. Limitations and disposition

This is a static design review. It does not establish actual device-specific process-kill timing, filesystem durability under power loss, service restart scheduling, or accessibility UI behavior. Those require implementation-level tests and physical-device validation.

**Recommendation:** do not implement migration by stopping the Activity, restarting the service, or copying files opportunistically. Build a repository-level quiescence protocol and transactional cutover.

**Implementation status: NO-GO.** Owner decisions, approved data-retention policy, evidence contract, and formal engineering authorization remain prerequisites. This proposal changes no Hooker or canonical SEI files.


### 4.11 User-mediated Android Sharesheet input is stronger than clipboard polling, but not source attestation

**Platform source basis:** Android Developers documentation for sending and receiving shared content, the Android `Intent.ACTION_SEND` API reference, and the `Activity.getCallingPackage()` API reference.

Android's standard share contract provides a materially better acquisition path than polling the global clipboard:

- A source application can launch `Intent.ACTION_SEND`, set a concrete MIME type such as `text/plain`, and supply `Intent.EXTRA_TEXT`.
- A receiving application can advertise a narrowly scoped `ACTION_SEND` / `text/plain` intent filter and handle the incoming payload in its Activity.
- The system Sharesheet is explicitly user-mediated target selection. Android also provides chooser-result reporting to the sending application, including the selected component where supported. That result is a sender-side indication of chooser selection, not a receipt from the receiving app that it validated or persisted the payload.
- For shared files, `EXTRA_STREAM` and content URI grants can provide scoped read access to the referenced content. A URI permission controls access to bytes; it does not authenticate the source application's semantic claims about those bytes.

**Trust interpretation:**

1. A genuine user interaction that selects Hooker as a share target is evidence of user-mediated transfer intent. It is stronger than an unsolicited exported capture action or a clipboard change that merely happened near a copy attempt.
2. The received `EXTRA_TEXT` value is still sender-supplied data. Text, MIME type, title, URI, labels, and other intent extras are not cryptographic source identity or proof that the content originated from a particular browser tab.
3. `Activity.getCallingPackage()` is not a general solution for share-target attribution. Android documents that it can be null when the sender did not start the receiving Activity for a result. A normal Sharesheet launch must therefore not be assumed to supply a usable calling package.
4. The chooser's selected component, where observed by the sender, identifies the selected target component; it does not prove the target accepted, processed, or durably stored the shared data.
5. A digest computed after receipt establishes the integrity of Hooker's local snapshot from that point onward. It cannot retroactively establish who created the original text or which tab/window it represented.

**Recommended acquisition contract:**

- Add a dedicated, narrowly scoped share-entry Activity or route for `ACTION_SEND` with `text/plain`; do not overload internal workflow/capture command actions.
- Treat every inbound share as a new, user-visible acquisition proposal. Display the payload and its declared metadata for confirmation before attaching it to a workflow or allowing downstream action.
- Create a fresh local acquisition ID and persist the exact received bytes, MIME type, receipt time, source package only if independently available through a documented platform mechanism, and a content digest.
- Preserve source attribution as `UNATTESTED_SHARE_SENDER` unless a separate authenticated source channel exists. Do not promote package name, referrer, URL, browser title, or caller-supplied extras into authenticated provenance.
- Bind user confirmation to the exact immutable payload digest and workflow/execution ID. Any payload change requires a new confirmation.
- Keep acquisition, user acceptance, downstream dispatch, and destination receipt as separate states. A completed Android share is not proof of ChatGPT conversation persistence.
- Reject unsupported MIME types, oversized payloads, malformed URI grants, empty content, duplicate/replayed internal acquisition IDs, and unexpected intent actions. Do not silently fall back to reading the global clipboard.

**Browser integration boundary:**

- Google Chrome for Android does not support installing desktop Chrome extensions; Google's Chrome Web Store help explicitly says extensions and themes are for computers, not mobile devices. Therefore a desktop Chrome extension/native-messaging design cannot be assumed to exist on Android Chrome.
- This does not establish the capabilities of Agogo Browser or any other Chromium-based Android browser. Its engine, extension support, share-target behavior, custom integration hooks, and application-level APIs must be verified against that product's own documentation and exact build.
- A browser's Android share action can be a practical user-mediated source-transfer mechanism if the browser exposes the desired content through `ACTION_SEND`. Whether it shares selected text, page URL, full page text, or another representation is browser-specific and must be measured; the platform contract does not guarantee full-page capture.
- Desktop browser extension messaging, Android Sharesheet intents, Android Custom Tabs, and an app's own embedded WebView are different integration surfaces. Do not treat one as evidence that another exists.

**Required conformance cases before implementation:**

- Browser shares selected text, URL only, full page text, and a page with no selection; record the exact payload each browser actually emits.
- Share to Hooker through the system chooser and through an explicit intent; distinguish user-mediated from non-chooser invocation.
- Verify behavior when `getCallingPackage()` is null and when sender-supplied referrer/metadata is forged.
- Confirm chooser selection callback semantics separately from receiver invocation, payload receipt, user confirmation, and durable local persistence.
- Test `text/plain`, unexpected MIME types, `ACTION_SEND_MULTIPLE`, missing/empty extras, malformed or revoked content URI grants, oversized payloads, duplicate delivery, and Activity recreation/process death.
- Confirm that an inbound share cannot trigger a downstream Send action without a separate explicit user confirmation and fresh execution authorization.
- Test each supported browser and exact version independently; do not infer Agogo Browser behavior from Chrome or Chromium generally.

**Disposition:** platform-contract design analysis only. This continuation did not re-open the exact Hooker PR #18 source tree successfully, did not establish whether that snapshot already contains an `ACTION_SEND` receiver, and did not test any browser or device. The proposal therefore makes no repository-specific claim that a share receiver is absent or present. No Hooker code, canonical SEI files, builds, or device tests were changed or run. Implementation remains NO-GO pending source verification, browser capability evidence, Owner decisions, and formal authorization.
