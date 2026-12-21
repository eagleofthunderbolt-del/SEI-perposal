# ORVILLE — Runtime Host Discovery: Android Accessibility Applications

**Date:** 2026-12-22  
**Task:** SEIP-RESTART-001  
**Classification:** Read-only source discovery and proposal-side assessment  
**Workspace for any write:** SEI-perposal only  
**Canonical SEI / Shouter / Odin / Hooker:** read-only

## 1. Procedural context check

**Result: PASS_WITH_LIMITATIONS** for this read-only source inspection and proposal-side report.

Sources retrieved:
- Canonical SEI `AGENTS.md`, `reconciliation/sei-workflow-identity`, blob `9cfa08705b36299f8d38784dd670ed78fd6e0b48`.
- Canonical SEI `PROJECT-IDENTITY.md`, same branch, blob `3f60451486a68ade35c6efcf489af83b0bb56bf0`.
- SEI-perposal task record `governance/tasks/SEIP-RESTART-001.md`, blob `9182cb0154b4f189bae20c48ff527b5e902247e5`.
- Shouter default branch at commit `0aa85d4306a6d90f83cf7aa82153c1320432b2b8`.
- Odin Chat Bridge default branch at commit `65d7814efa0c58ee87861cc69c5159a9db3ae3a2`.
- Odin Bridge Diagnostic default branch at commit `83ce2a388eddf4a9510b0466943226b931347cee`.
- Connected-account repository inventory: eight repositories owned by `eagleofthunderbolt-del` were visible in the account listing. This is only the connected account's accessible inventory, not a global search of private or deployed infrastructure.

The technical Memory Gate remains BLOCKED for gated engineering. No VALID Gate result is asserted. This report is a bounded read-only investigation, not implementation.

## 2. Executive conclusion

A concrete Android accessibility application exists in the accessible repository set that targets **both** selected app surfaces:

- Native ChatGPT Android: `com.openai.chatgpt`.
- ChatGPT in Chrome on Android: `com.android.chrome`.

That application is **Shouter**, whose default-branch source describes one Android Accessibility Service inspecting both target windows and routing actions through the profile/window where a command was detected.

This materially narrows the application-adapter discovery gap. However:

1. Owner-confirmed SEI project identity explicitly says Shouter is a separate project, not part of the SEI workflow.
2. The inspected Shouter source contains no identified SEI Memory Gate, trusted task/role resolver, agent-principal issuer or protected-action enforcement integration.
3. Its current default-branch behavior is inconsistent with later Owner-confirmed Shouter product semantics: it automatically submits activation text and calls Android `disableSelf()` for NotifyOwner.
4. Shouter's own README explicitly says this is an initial implementation, not a verified working integration, and that actual target UI selectors and device behavior remain unvalidated.

Therefore Shouter is a **candidate two-surface Android UI adapter**, not a demonstrated SEI runtime host or Gate enforcement point.

## 3. Repository inventory and method

The connected GitHub account exposed eight Owner repositories:
- `oden-bridge-diagnostic`
- `odin-chat-bridge`
- `Hooker`
- `Shouter`
- `HEI-Implementer-Memory` (private; not inspected in this task)
- `SEI`
- `Shouter-the-second-`
- `SEI-perposal`

The accessible account inventory does not include an explicitly named SEI orchestration-host or agent-runtime repository. This is a bounded inventory observation, not proof that no external/private/deployed host exists.

Repository code-search indexing was unavailable for the listed repos in the inventory response, so this audit used direct Git tree and file retrieval rather than treating empty code-search results as proof of absence.

## 4. Shouter: concrete two-surface Android adapter candidate

### 4.1 Source evidence

Default branch commit: `0aa85d4306a6d90f83cf7aa82153c1320432b2b8`.

Relevant source:
- `working-app/README.md`, blob `c9bec71994a9bfdc6a6721786dfd16cf797ba695`.
- `working-app/docs/GPT_ANDROID_SPEC.md`, blob `4ce11fd192419a063f03e614d0751b5aae3d274a`.
- `working-app/docs/GPT_WEB_CHROME_SPEC.md`, blob `9ae6fea9b1e880d3316bdc8aa9d88a0e2f124ea7`.
- `working-app/android/app/src/main/AndroidManifest.xml`, blob `e12d9fbcbc1701302bb691b90b3bd905c62fe6a1`.
- `working-app/android/app/src/main/res/xml/shouter_accessibility_service.xml`, blob `7cf929fba2bde182a65873cb57871c5db64779f4`.
- `working-app/android/app/src/main/java/com/shouter/app/ShouterAccessibilityService.kt`, blob `b0091920f0c373bccadab9aa95131f3ad39ce00f`.
- `working-app/android/app/src/main/java/com/shouter/app/AppPluginRegistry.kt`, blob `e182e572bb070b3d4ac4a805b4341d2339497d5a`.
- `working-app/android/core/src/main/java/com/shouter/app/AppProfile.kt`, blob `ac379b12879c1cf17e65c8b36aed552ee84c5d55`.
- `working-app/android/plugins/plugin-gpt-android/src/main/java/com/shouter/app/GptAndroidProfile.kt`, blob `98b7e163911c7c6da5f1e477431a512e28b180d5`.
- `working-app/android/plugins/plugin-gpt-web/src/main/java/com/shouter/app/GptWebProfile.kt`, blob `fd4eb0cc28844504636a5a31f3538c0f44d39d4b`.

### 4.2 What the code actually does

- One Android `AccessibilityService` scans available accessibility windows.
- `AppPluginRegistry` recognizes native ChatGPT and Chrome package names and selects a corresponding profile.
- The accessibility service obtains each window root, identifies the package, invokes the profile's command parser, and passes the originating window ID into action handling.
- The generic profile reads visible accessibility nodes, parses command lines, and locates editable nodes.
- The profile's activation routine sets text in the composer and subsequently attempts to locate and activate Send in the originating app/window.
- The Android manifest declares the accessibility service with `BIND_ACCESSIBILITY_SERVICE` and does not declare the Android `INTERNET` permission.
- The README says no Chrome extension is used; GPT Web means ChatGPT in Chrome on Android.

This is source evidence of an implemented Android accessibility adapter design. It is not evidence that the APK is installed, that Accessibility permission is enabled, that the target UI selectors work on the Owner's device, or that either live surface is currently operational.

### 4.3 Explicit implementation limits in Shouter's own README

The README labels this an initial implementation and says:
- app-specific selectors have not been validated against the actual ChatGPT Android or Chrome UI on the Owner's tablet;
- Chrome's accessibility tree may expose the page differently;
- split-screen visibility has not been verified;
- notification permission and real-device interaction still need testing;
- handled UUIDs are held only in memory during the service session.

Therefore the correct status is **SOURCE IMPLEMENTED / DEVICE VALIDATION NOT DEMONSTRATED**.

## 5. Critical contract mismatch in Shouter default branch

The inspected default-branch source is not aligned with later Owner-confirmed Shouter semantics recorded in the existing project context.

Observed in `AppProfile.kt`:
- It sets the activation text in the composer.
- It then proceeds to reacquire the originating window and identify/click Send.

Observed in `ShouterAccessibilityService.kt`:
- `IM_DEACTIVATING` calls `attemptActivation`.
- `NOTIFY_BUT_CONTINUE` posts a notification and then calls `attemptActivation`.
- `NOTIFY_OWNER` posts a notification and calls Android `disableSelf()`.

Later Owner-confirmed contract requires:
- automatic submission is not approved; Shouter is insertion-only;
- NotifyButContinue sends the exact parenthesized payload as a notification and leaves Master ON;
- NotifyOwner sends the exact payload as a notification and switches Master OFF until the Owner manually turns it ON;
- NotifyOwner does not use the former authenticated Resume flow.

The current main-branch code's automatic Send path and `disableSelf()` behavior are therefore not acceptable evidence of current Owner-approved behavior. They are a source/contract mismatch, not a request to modify Shouter. Shouter is outside this task's write boundary and remains untouched.

The current default-branch README also describes older command behavior. Do not treat it as the authoritative current Owner contract.

## 6. Odin projects: adjacent but not SEI runtime hosts

### 6.1 Odin Chat Bridge

Default branch commit: `65d7814efa0c58ee87861cc69c5159a9db3ae3a2`.

README blob: `69e42295f215244525ba6d8102a4c06ae1f264ab`.

The README describes a user-controlled text-transfer utility:
- capture is explicitly user-triggered;
- text is reviewed and edited;
- insertion requires a deliberate Accessibility-button press;
- target is the official ChatGPT Android app;
- the user manually chooses the destination and presses Send;
- no background monitoring or automatic sending is performed.

This is not a two-surface GPT Web/Android observer, and no SEI Gate integration was identified in the inspected manifest/README/MainActivity source.

### 6.2 Odin Bridge Diagnostic

Default branch commit: `83ce2a388eddf4a9510b0466943226b931347cee`.

README blob: `ddbdc033e23b6a7641b57ca2dbdfb8e896b5874f`.

The README describes an Android device-side bridge for the ChatGPT Android app, including accessibility-based detection and guarded actions. It explicitly distinguishes this app from Odin Chat Bridge. Its manifest declares an Accessibility Service and INTERNET permission; the README explains that the app also supports update checks/staging. No GPT Web Chrome adapter or SEI Gate binding was identified in the inspected files.

These projects may be useful adjacent device tooling, but neither establishes the missing SEI workflow authority or two-surface enforcement chain.

## 7. Host classification

| Candidate | GPT Android | GPT Web in Android Chrome | SEI Memory Gate / task-role authority | Assessment |
|---|---:|---:|---:|---|
| Shouter Android app | Source adapter present | Source adapter present | Not identified | Candidate UI adapter only; source/device and contract validation gaps |
| Odin Chat Bridge | User-triggered capture/insertion | Not identified | Not identified | Manual transfer utility |
| Odin Bridge Diagnostic | Source adapter present | Not identified | Not identified | ChatGPT Android device bridge |
| SEI reference implementation | Workflow/EventStore reference code on divergent branches | No concrete app adapter identified in reviewed branch evidence | Trusted caller callbacks specified, actual host unresolved | Workflow/reference implementation, not demonstrated app host |

## 8. Findings

### F-HOST-01 — A two-surface Android accessibility adapter exists in source

**Confidence:** High for source contents at the pinned Shouter main commit.  
**Disposition:** Source implemented; device validation not demonstrated.

### F-HOST-02 — Shouter is not an SEI host by project identity

Owner-confirmed `PROJECT-IDENTITY.md` says Shouter is a separate project, not part of SEI. No evidence found in inspected Shouter files that it consumes SEI Memory Gate context or blocks actions on SEI policy decisions.

**Confidence:** High for Owner-confirmed project identity; bounded for inspected integration files.  
**Disposition:** Not an SEI enforcement host.

### F-HOST-03 — Shouter main source conflicts with current Owner product semantics

Automatic Send and Android `disableSelf()` behavior conflict with insertion-only and Master OFF/manual re-enable semantics.

**Confidence:** High for source behavior and recorded Owner contract.  
**Disposition:** Stale/incompatible implementation baseline; no write performed.

### F-HOST-04 — No trusted agent principal or task/role issuer was identified

The Android service identifies target apps by package name, not authenticated participating AI-agent principal. App package identity is not agent identity. No task/role authority or Memory Gate adapter was identified in the inspected source.

**Confidence:** High for inspected files; not proof of absence in an external deployment.  
**Disposition:** Unresolved.

### F-HOST-05 — Device operation remains unverified

Shouter's own README says the actual selectors, split-screen behavior and real-device operation are not validated.

**Confidence:** High.  
**Disposition:** Not demonstrated.

## 9. Required next evidence

The next useful evidence should be concrete and bounded:

1. Establish whether Shouter is actually installed and enabled on the Owner's target Android device; source code cannot establish this.
2. Obtain a device/build identity tied to the exact Shouter commit and APK digest.
3. Verify current Owner-approved command behavior before any device interaction; the current main-branch behavior is incompatible.
4. Identify whether any separate runtime component invokes the SEI Memory Gate before protected workflow actions.
5. Identify how GPT Web on Chrome and native ChatGPT Android each bind to the same active task/role context, if that integration exists.
6. Demonstrate fail-closed behavior at the actual dispatch/release boundary, not merely in a parser or local Android accessibility callback.

No live-device, installation, permission, notification, send, or app interaction was attempted in this audit.

## 10. Current status and boundaries

- Two-surface Android adapter source: **IDENTIFIED in Shouter**.
- Shouter as current Owner-contract-conforming implementation: **NOT ESTABLISHED; observed source mismatch**.
- Shouter as SEI workflow host: **NOT DEMONSTRATED; separate project by Owner-confirmed identity**.
- Odin Chat Bridge as SEI host: **NOT DEMONSTRATED**.
- Odin Bridge Diagnostic as SEI host: **NOT DEMONSTRATED**.
- Trusted SEI agent identity and task/role issuer: **UNRESOLVED**.
- SEI protected-action enforcement: **NOT DEMONSTRATED**.
- Physical device deployment/operation: **UNKNOWN / NOT TESTED**.
- Memory Gate for gated engineering: **BLOCKED**.

No tests, builds, deployments, device actions, permission changes, live app interactions or external messages were performed. Only SEI-perposal may be modified. Canonical SEI, Shouter, Odin, Hooker and Notion remain untouched.
