# ORVILLE — Shouter Integration Lineage and Candidate-Path Assessment

**Date:** 2026-12-22  
**Task:** SEIP-RESTART-001  
**Classification:** Read-only cross-repository lineage review; proposal-side assessment only  
**Write boundary:** SEI-perposal only  
**Canonical SEI / Shouter / Odin / Hooker / Notion:** read-only

## 1. Procedural context

Procedural context check: **PASS_WITH_LIMITATIONS** for read-only inspection and proposal-side reporting. The technical Memory Gate remains BLOCKED for gated engineering. No implementation, tests, builds, device actions, or external messages were performed.

The purpose of this review is to correct a limitation in the previous runtime-host report: Shouter's default branch is not the only available implementation evidence. Several draft branches and stacked pull requests contain more recent app-shell and command-effect work. These branches must be assessed separately; they are not merged or released product.

## 2. Executive conclusion

Shouter's accessible development history contains **multiple partial implementation tracks**, but no single reviewed candidate currently demonstrates the complete current Owner contract and two-surface runtime.

The most relevant evidence:

1. **PR #22** is an older integrated Android app-shell candidate. It claims support for both target packages and contains notification, preferences, accessibility and composer behavior. It remains draft/unmerged, is stacked on PR #17 rather than main, and an independent GitHub-account review requested changes on an earlier exact head. Its later body says the emulator run had not executed any tests and that fresh-emulator verification was pending.
2. **PRs #25, #26 and #28** form a cleaner fail-closed core path: durable Owner controls, bounded snapshot construction, and a command effect coordinator. Their descriptions explicitly exclude the live AccessibilityService and platform side-effect adapters. Exact-head Android CI runs passed for the referenced heads, but this proves only the CI tasks run, not device integration.
3. **PR #37** adds an origin-aware focused-composer insertion component and explicitly says no Send/submit action occurs. It also says real app-tree validation is not yet established.
4. **PR #40** connects the ImDeactivating recognizer to focused, empty-composer insertion, with ACTION_SET_TEXT only. NotifyOwner and NotifyButContinue remain recognition-only in that increment. Exact-head Android CI had a successful run, but physical tablet acceptance is still required.
5. **PR #41** then adds automatic IME submission and notification delivery. Automatic submission conflicts with the later Owner-confirmed insertion-only boundary. It must not be treated as an acceptable integration base for the current contract.
6. **PR #43** addresses a genuine command-ingress hazard: partial composer typing was being recognized as command text. It rejects editable source nodes and blocks fallback when the source node is unavailable. Its description says the existing insertion/send path can run after a posted command is recognized, so it does not remove PR #41's automatic-send incompatibility.

No inspected PR establishes an SEI Memory Gate invocation, trusted SEI agent principal, task/role resolver, or protected-action enforcement point.

## 3. PR lineage and exact-head evidence

All pull requests below were OPEN / DRAFT / UNMERGED at the last metadata retrieval. They are proposals, not adopted or released implementation.

| PR | Exact head | Base | Scope / evidence | Assessment |
|---|---|---|---|---|
| #22 | 88c437f48dd6c03d152a934633d0a85a5a982c55 | 469156f88832ace4cb8900cf1e16fa45e3503c13 | Integrated app shell; Android notifications/preferences/instrumentation; both target surfaces claimed in branch architecture | Stale candidate; independent review requested changes on earlier head; emulator acceptance pending in PR body |
| #25 | a76f0c1d779e1668e26f66bb9ddbcd8fc70f7904 | 9c924cb3c4e847fcf08df4c61c9c5d89707eb9cf | Durable Owner controls, fresh-install Master OFF, explicit consent, fail-closed migration | Useful control-surface increment; no live AccessibilityService/effects |
| #26 | 07b7fa165f53ecee42b61066958d514c5c1885db | a76f0c1d779e1668e26f66bb9ddbcd8fc70f7904 | Bounded in-memory snapshots and platform-neutral effect coordinator | Useful fail-closed core; no live Android capture or adapters |
| #28 | 179b8a3b19351822af8ae75cbf559f1e8c5c633a | e86ea474a9096e733ab848a9162014c7265cedf2 | Master short-circuit/recheck, incomplete-capture rejection, insertion-only command effect, NotifyOwner disable semantics | Useful core design; platform ports not connected |
| #37 | df42153c6d02105ad3dde0fca38f0445d5e9b674 | 04c07cd3ebd97c09980fe0521820566f60cd005c | Origin-scoped focused, editable, empty-composer insertion; no Send | Insertion-only candidate; event/message-scope limitations remain |
| #40 | bda4a9a77b8c005abf45892ef2a5dffc56311086 | 5a2a2fa320e7261b1d91f6b8b732934e3e9f8a38 | Connects ImDeactivating to focused empty composer; ACTION_SET_TEXT only; no Send | Closest observed insertion-only Android effect increment; not end-to-end accepted |
| #41 | 701a7a9ed82cd5f93f644a8a382cc6d9b4060a91 | bda4a9a77b8c005abf45892ef2a5dffc56311086 | Adds IME Enter/send and notification effects | Incompatible with current insertion-only/no-auto-submit Owner boundary |
| #43 | 8af3e9a21970d535d75bb51034031dbf2652e176 | 71de29b4ab3422ae1a95272d1cd5f15f1b51b7ba | Rejects editable-source command recognition and unsafe event-text fallback | Useful ingress hardening, but description retains the inherited insertion/send path; not a current-contract candidate |

### 3.1 Exact-head CI records

The following GitHub Actions runs were retrieved for the exact listed commits using the push event:

- PR #25 head  a76f0c1d...: run IDs 50118681824, 50118258563, 50118153029, all SUCCESS.
- PR #26 head  07b7fa16...: run ID 50118433124, SUCCESS.
- PR #28 head  179b8a3b...: run IDs 50120552888, 50120482393, 50120459679, all SUCCESS.
- PR #40 head  bda4a9a7...: run 50245736303 SUCCESS; a separate run 50246074367 was CANCELLED.
- PR #41 head  701a7a9e...: run 50247752129 SUCCESS; a separate run 50247820622 was CANCELLED.
- PR #43 head  8af3e9a2...: runs 50268864761 and 50267219433 SUCCESS; run 50277010212 CANCELLED.

These are CI run outcomes, not a blanket claim about every test type. The retrieved run summaries do not by themselves establish physical-device acceptance, live ChatGPT compatibility, complete message capture, notification receipt, or end-to-end operation. PR #22's own body explicitly says its previous emulator run executed no tests and fresh-emulator verification was pending.

## 4. Important review evidence on PR #22

PR #22's discussion contains a CHANGES_REQUESTED review from the second connected GitHub account, at exact earlier head dba7e2d41aa1b802651968d710a02d66f5f245f0. The current PR head is later, 88c437f48dd6c03d152a934633d0a85a5a982c55; the earlier review must not be misrepresented as a review of the current head.

The review identified:
- flattening multiple visible messages into one command scope, contrary to one-command-per-message handling;
- command payload content exposed in Android notification content, contrary to the generic-notification privacy contract then under review;
- unsafe legacy preference migration on corrupt/wrong-typed values;
- Auto Follow selecting the first scrollable node rather than the intended conversation viewport;
- insufficient evidence for notification privacy behavior.

The reviewer identity is a distinct connected GitHub account, but this does not authenticate the reviewer as Wilbur or prove the independent-agent role required by SEI. No current-head independent review of PR #22 is established here.

## 5. Contract analysis against later Owner decisions

### 5.1 Insertion-only boundary

- PR #37 and PR #40 explicitly use ACTION_SET_TEXT only and do not send or submit.
- PR #41 explicitly adds ACTION_IME_ENTER to attempt submission.
- PR #43 says the existing insertion/send path can run after a posted command is recognized.

Therefore #41 and descendants that retain its send effect are not acceptable as current-contract baselines unless the Owner changes the no-auto-submit decision. No such change is assumed.

### 5.2 Notification behavior

- PR #26/#28 describe NotifyOwner as attempting notification and then persisting Master OFF across success, denial, failure, or exception; NotifyButContinue does not disable Master.
- PR #41 adds Android notifications containing the validated command payload.
- The later Owner contract requires exact payload delivery and the correct Master transitions, but actual Android delivery remains an adapter-level effect and notification permission/receipt cannot be inferred from a local call.
- PR #22's earlier reviewer specifically objected to exposing payload content in notifications under the then-reviewed privacy contract. Current Owner-confirmed exact-payload notification semantics supersede that earlier generic-notification requirement; the implementation still needs to match the latest Owner decision, not an obsolete review requirement.

### 5.3 Message-boundary and completeness gap

PR #37/#40/#43 describe recognition from individual Accessibility event source nodes or event text items. The later Owner contract requires a fully captured current message-text snapshot for the designated message and permits a standalone command line anywhere within that message, with prose before and after.

An event item or changed source node is not, by itself, proof that the full designated message was captured. A non-editable source node does not prove assistant-message provenance. A complete command line in one fragment does not prove that the message has no second active command elsewhere. The inspected descriptions do not establish an authoritative message-snapshot boundary, completeness attestation, or fail-closed behavior for clipped/partial designated messages.

This is a material gap, not a claim that the current implementation is necessarily exploitable.

### 5.4 SEI workflow authority gap

None of the reviewed PR descriptions or inspected diffs demonstrates:
- a trusted SEI runtime principal;
- authoritative task ID and role resolution;
- acquisition and verification of the current authoritative SEI task-state snapshot;
- invocation of Memory Gate before protected workflow actions;
- enforcement at both inbound action and outbound release boundaries;
- authenticated, replay-resistant binding between the Gate result and the exact action.

The Android package name identifies an app surface, not the participating AI agent or its assigned SEI role.

## 6. Candidate path recommendation

Do not treat Shouter main as the candidate integration baseline. Do not select PR #22 as the baseline. Do not select PR #41/#43 because of automatic-send behavior.

For proposal and future exact-head review only, the most defensible decomposition is:

1. Treat PR #25's durable Owner-control behavior as one candidate control-surface increment.
2. Treat PR #26/#28 as candidate platform-neutral fail-closed effect-core increments.
3. Treat PR #37/#40 as candidate focused-composer insertion-only increments, subject to source/message-scope and current contract review.
4. Treat PR #43's editable-source rejection as a useful safety requirement, but do not inherit its automatic-send ancestor without removing that effect through an Owner-approved change.
5. Do not compose these branches by guesswork. They have different bases and stack histories. First establish a reproducible exact source tree and dependency graph, then review the combined candidate at one immutable head.
6. Keep the SEI runtime/Gate integration as a separate unresolved boundary. Shouter can remain a UI adapter without becoming SEI itself; a trusted host would need to authorize and enforce workflow actions around it.

No branch should be merged, deployed, or represented as accepted based on this report.

## 7. Required next evidence

1. A single pinned candidate tree containing the Owner-approved parser, complete-message capture boundary, fail-closed effect coordinator, insertion-only composer adapter, and correct notification/Master transitions.
2. Tests that prove full designated-message capture, truncation/clipping rejection, source/surface scoping, multiple-command ambiguity rejection across the entire message, and editable-source exclusion.
3. Exact-head CI artifact provenance and emulator instrumentation evidence, followed by Owner-controlled physical-device checks on both selected app surfaces.
4. Current Owner-approved disclosure and persisted Master/Auto Follow controls tied to that exact build.
5. A separately identified SEI host/principal/task-role provider and an enforcement point that blocks protected actions when Gate/context is absent or invalid.
6. Independent review by an actually authenticated independent Reviewer, with exact artifact SHA and explicit role authority.

## 8. Final status

- Shouter has meaningful Android app-shell, control, parser, effect-core and composer-adapter development branches.
- No single branch reviewed here is a demonstrated, current-contract-conforming, end-to-end two-surface release.
- The insertion-only PR #37/#40 path is a better conceptual fit than PR #41/#43, but its source/message-snapshot contract remains insufficiently demonstrated.
- PR #25/#26/#28 provide useful candidate components but are not connected to the live app adapter.
- SEI Memory Gate / trusted workflow identity / task-role enforcement remain unresolved.
- No tests, builds, deployments, device actions, permissions, live app interactions or external messages were performed in this review.
- Only SEI-perposal is authorized for writes. Canonical SEI, Shouter, Odin, Hooker and Notion remain untouched.
