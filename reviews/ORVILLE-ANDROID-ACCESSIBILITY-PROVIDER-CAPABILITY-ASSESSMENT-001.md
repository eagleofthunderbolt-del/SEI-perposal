# Android Accessibility Provider Capability Assessment for DMSC

- Assessment: SEIP-DMSC-ANDROID-001
- Related proposal: SEIP-DMSC-001
- Task: SEIP-RESTART-001
- Status: Evidence-based design assessment; no implementation
- Date: 2026-12-22
- Write boundary: SEI-perposal only

## 1. Executive result

Android Accessibility APIs provide useful UI observation primitives: event type/time/package/window identifiers, event source nodes, window hierarchies, and focused-node queries. They do not, by themselves, provide a documented guarantee that a node or event text is the complete text of one semantically designated ChatGPT message.

Official Android documentation warns that:
- an accessibility service may receive only a subset of event types and therefore be unaware of hierarchy changes;
- node information may be outdated because window content can change at any time;
- an event source can be null when the originating window is no longer active;
- event text is structured by event semantics and can be limited to properties relevant to that event;
- a window ID identifies the window that sent the event, but embedded SurfaceView windows may report the embedding window ID.

**Native ChatGPT Android:** Accessibility is a plausible observation and UI-effect adapter, but complete designated-message capture remains NOT DEMONSTRATED.

**ChatGPT Web in Chrome:** Android Accessibility package/window identity is insufficient to prove the browser's active web origin. A separate trusted browser-origin signal is required. Complete designated-message capture remains NOT DEMONSTRATED.

Neither surface currently qualifies for command effects under SEIP-DMSC-001.

## 2. Sources inspected

### Official Android documentation

1. AccessibilityService API reference: https://developer.android.com/reference/android/accessibilityservice/AccessibilityService
   - Service receives UI state-transition callbacks; can query window content through event source, focus queries, windows, and active-window root.
   - Service may miss hierarchy changes if it subscribes to only a subset of events.
   - Nodes may be outdated because content can change at any time.

2. AccessibilityEvent API reference: https://developer.android.com/reference/android/view/accessibility/AccessibilityEvent
   - Event is fired by an individual view.
   - Event source is a snapshot of a View state.
   - Event carries event-specific properties.
   - Source may be unavailable if window-content capability is not requested.
   - Sensitive views may omit event properties.

3. Create an accessibility service guide: https://developer.android.com/guide/topics/ui/accessibility/service
   - Event source is used to inspect a UI hierarchy.
   - rootInActiveWindow can be null.
   - Input focus and accessibility focus are distinct.

4. Accessibility Views service guide: https://developer.android.com/guide/topics/ui/accessibility/views/service
   - getSource() returns a source only while the originating window remains active; otherwise it can be null.
   - Window updates can produce separate events.
   - Event records and source nodes expose view hierarchy context, not a semantic message-completeness attestation.

5. AccessibilityEvent API Kotlin reference: https://developer.android.com/reference/kotlin/android/view/accessibility/AccessibilityEvent
   - getWindowId() identifies the window that sent the event; embedded SurfaceView events may identify the embedding window.
   - Event text list items have priority ordering and are not specified as a complete semantic message.

The documentation establishes API behavior and caveats, not how ChatGPT's own Android or web UI exposes message boundaries in a particular release.

### Shouter source evidence

Inspected source patches in Shouter PR #37, #40 and #43, all draft/unmerged at the previously recorded exact heads:
- #37: df42153c6d02105ad3dde0fca38f0445d5e9b674
- #40: bda4a9a77b8c005abf45892ef2a5dffc56311086
- #43: 8af3e9a21970d535d75bb51034031dbf2652e176

The earlier source audit found package allowlisting, individual event-source/event-text inputs, editable-source checks, source-unavailable fallback for some window-content events, and composer insertion via active-window focus. These are source findings on draft PR patches, not device evidence.

## 3. Capability matrix

| DMSC capability | Android API primitive | What it establishes | What it does not establish | Result |
|---|---|---|---|---|
| Event package | AccessibilityEvent.packageName | Package associated with event | Intended app sub-surface or web origin | PARTIAL |
| Event window | AccessibilityEvent.windowId | Window that sent/owns UI event, subject to embedded-window caveat | Stable tab/document identity or semantic message identity | PARTIAL |
| Event source | AccessibilityEvent.source | Source node snapshot for event | Full message text or freshness after UI changes | PARTIAL |
| Window enumeration | AccessibilityService.windows with required capability | Available interactive windows and roots | Message completeness, stable content version | PARTIAL |
| Active window root | rootInActiveWindow | Current active window root when available | Same window as an earlier event | PARTIAL |
| Focused input | findFocus(FOCUS_INPUT) | Current input-focused node | That it belongs to originating event/window without extra binding | PARTIAL |
| Event text | AccessibilityEvent.text | Text values associated with event records | Complete message, stable transcript ordering, no omitted fragments | INSUFFICIENT |
| Node text | AccessibilityNodeInfo.text | Text exposed for a particular node | Complete semantic message or non-clipped rendering | INSUFFICIENT |
| Node hierarchy | parent/child traversal | Exposed accessible view structure | All app-internal content; hierarchy may change | PARTIAL |
| Freshness | event time, node refresh/query | Some temporal context | Atomic stable snapshot across a changing UI | NOT ESTABLISHED |
| ChatGPT Web origin | Android package/window metadata | Chrome process/window context | Verified chatgpt.com origin or correct tab | NOT ESTABLISHED |
| Designated message boundary | Generic accessibility tree | UI nodes and relationships | One authoritative assistant-message boundary | NOT ESTABLISHED |
| Completeness attestation | No generic API field | Nothing by itself | Proof all message text captured without clipping/omission | NOT ESTABLISHED |
| Same-window effect | event window ID + active root | Possible comparison of window identifiers | Atomic check-and-mutate on same target | PARTIAL / platform race |

## 4. Critical interpretation

### 4.1 A node is not a message

Android describes AccessibilityNodeInfo as a representation of a view in the UI hierarchy. It does not define a universal semantic message object. ChatGPT may expose a message as one node, multiple nodes, nested nodes, virtual nodes, or a structure that changes between releases. That is application-specific behavior and requires empirical evidence.

A node's text property cannot be promoted to MessageSnapshot.COMPLETE solely because it is non-null and non-editable.

### 4.2 An event is not a complete transcript update

Accessibility events communicate notable UI changes. The event's text list is event-specific. A view can fire an event for a local change while the message as a whole contains more content in sibling or descendant nodes. Event coalescing, notification timeouts, partial event subscriptions, and changing view trees prevent inferring full-message completeness from one event.

A service may query the window hierarchy after an event, but the documented hierarchy can change at any time and node information may be outdated. A traversal is a candidate capture strategy, not proof by itself.

### 4.3 Window ID is useful but not enough

AccessibilityEvent.getWindowId() is materially stronger than package-only checks and should be retained in any future Android adapter. However:
- embedded SurfaceView events may report the embedding window ID;
- the API does not supply a stable browser tab/document identity as part of the event contract;
- the event's window ID does not identify a semantic message;
- the platform does not document an atomic transaction combining window revalidation and ACTION_SET_TEXT.

Use window ID as one binding input, not as the entire identity proof.

### 4.4 Chrome package is not origin

For Chrome on Android, packageName=com.android.chrome identifies Chrome, not the active site. Accessibility content may expose address-bar text in some UI states, but scraping an address bar is not equivalent to a trusted origin attestation: it can be absent, stale, obscured, spoofed in page content, or unavailable under UI changes. This assessment found no inspected Shouter adapter evidence of a trusted browser-origin API.

Do not accept arbitrary Chrome pages as GPT Web.

## 5. Surface-by-surface decision

### Native ChatGPT Android

Plausible role: observe UI changes, identify a candidate window, inspect accessible hierarchy, locate focused composer, perform a constrained insertion action.

Unproven requirements: stable designated-message boundary, complete message text, capture completeness, reliable non-clipping, whole-message ambiguity scan, and atomic same-window effect binding.

**Decision: NOT QUALIFIED for command-triggered effects under DMSC.** Continue only passive capability investigation or user-triggered/manual workflows. Do not convert event/node text into a complete snapshot without a demonstrated app-specific acquisition contract.

### ChatGPT Web in Chrome on Android

Plausible role: Accessibility can expose portions of Chrome UI and page content.

Unproven requirements: trusted ChatGPT Web origin, correct tab/document identity, designated message boundary, complete message text, and same-tab composer binding.

**Decision: NOT QUALIFIED for command-triggered effects under DMSC.** Package allowlisting alone must not activate this surface. A trusted browser extension/native messaging host or another independently verifiable browser-origin provider would need to be identified and assessed; none is established by current evidence.

## 6. Candidate acquisition strategies and limits

| Strategy | Potential benefit | Blocking issue |
|---|---|---|
| Single event source node | Low latency; direct event relationship | Node may be fragment/stale; no completeness guarantee |
| Event text list | Easy to access | Event-scoped values, not full message contract |
| Traverse source node parents/children | More context around changed view | Exposed hierarchy may omit nodes and change during traversal |
| Enumerate windows and traverse roots | Can identify candidate window and larger hierarchy | Still no semantic message boundary or atomic snapshot |
| Re-query source/root and compare text | Can detect some concurrent changes | Equality across two reads does not prove no omitted text or stable semantic boundary |
| Screenshot/OCR | May expose rendered text not represented as text nodes | OCR uncertainty, clipping/viewport limits, visual ambiguity, origin still unverified |
| Chrome address-bar inspection | May help locate current URL | Not a trusted browser-origin attestation; tab/window ambiguity |
| Browser extension with origin and DOM access | Could supply origin and DOM-level message candidates | Requires separate extension, permissions, authenticated bridge, site UI selector stability and completeness validation; no such provider currently demonstrated |

No strategy is approved or implemented here.

## 7. Minimum evidence needed to change the decision

A candidate implementation must supply all of the following, independently for each surface:

1. Versioned UI capture dossier: device/OS version, target app/browser version, exact app build and test scenario.
2. Message-boundary evidence: explain how one designated message is identified without relying on guessed author labels.
3. Completeness experiment: compare captured text against a known test corpus with multiline, long, edited, streamed, virtualized, partially visible, nested and accessibility-hidden content.
4. Negative capture tests: null source, stale node, changing tree, event batching, event timeout, clipping, truncation, split nodes, multiple messages, quoted/fenced command text, and multiple active commands.
5. Origin evidence for Chrome: demonstrate a trusted source for scheme/host/origin and tab identity; do not use package name or page-provided text alone.
6. Window race tests: event window changes, active window switches, split-screen, embedded windows, overlay windows, and target composer replacement between observation and effect.
7. Privacy review: minimize capture/storage/logging of conversation text and notification payloads.
8. Independent reproduction: test artifacts and results reviewed/reproduced by a genuinely independent authorized reviewer.

Passing unit tests for a parser or fake AccessibilityNodeInfo does not satisfy these requirements.

## 8. Recommended architecture decision

Keep DMSC provider-neutral. Define two separate provider interfaces:
- NativeChatGPTSnapshotProvider: native application identity, event/window binding, designated message scope, complete snapshot evidence.
- ChatGPTWebSnapshotProvider: verified browser origin, tab/document identity, designated message scope, complete snapshot evidence.

Both return the same platform-neutral DMSC envelope. The parser does not know Android or Chrome. Effect adapters remain surface-specific and revalidate the exact originating context.

If the native provider cannot demonstrate completeness, native command execution stays disabled. If the web provider cannot establish trusted origin and complete scope, web command execution stays disabled. Do not lower the contract to fit the available API.

## 9. Status

- Android API event/window observation primitives: DOCUMENTED.
- Android node freshness/completeness guarantee: NOT PROVIDED BY GENERIC API CONTRACT.
- Native ChatGPT complete-message provider: NOT DEMONSTRATED.
- Chrome ChatGPT Web origin provider: NOT DEMONSTRATED.
- Same-window atomic effect binding: NOT DEMONSTRATED.
- Shouter draft adapter source: PARTIAL; no device acceptance established.
- DMSC proposal: DRAFT, NOT ADOPTED.
- SEI technical Memory Gate: BLOCKED for gated engineering.

No code, tests, builds, emulator/device actions, live app interactions, permission changes, notifications, sends, or external messages were performed. Only SEI-perposal is modified.