# Shouter pilot task and terminal-command contract reconciliation — 2026-12-21

## Purpose and authority boundary

This is an R0 evidence-reconciliation record for `SEIP-RESTART-001`. It corrects the accessible-task inventory and the earlier HEI-PILOT-002 assessment using later Owner decisions and Shouter task records.

All writes in this work item are confined to `eagleofthunderbolt-del/SEI-perposal`. The Shouter, Odin, canonical SEI and other repositories were inspected read-only. No task is promoted, no role is assigned, and no implementation, test, build, device action, notification, live UI interaction or outbound collaboration message is authorized or claimed here.

The Notion pages cited below have verification metadata `unverified`; their contents are treated as documentary Owner decisions/records, not proof of technical enforcement or authenticated runtime identity.

## 1. Corrected findings

### 1.1 HEI-PILOT-002 does contain a concrete proposed Shouter work item

The HEI-PILOT-002 page contains a section titled “Proposed Shouter activation-repeater engineering task”. It proposes a bounded R1 local implementation with separate R2 physical-device/live-permission testing. It is explicitly marked **PROPOSED TASK IDENTIFIED; NOT YET QUALIFIED OR PROMOTED**.

The proposed brief describes detecting a response-finish command and injecting the fixed text “Wake up and read”. Its listed prerequisites include identifying the actual producer, selecting the Shouter target platform/build environment, converting proposed criteria into executable procedures, obtaining bilateral agreement, and completing pilot preflight.

Therefore, the earlier statement “no task candidate exists” was too broad. A proposed candidate exists. The correct status is still **not qualified / not promoted / not assigned / not started**.

### 1.2 The proposed finish-signal design is stale against later Owner direction

The Notion implementation record “UI Finish Command and Odin Integration” (last edited 2026-12-15) says each AI UI response should end with a finish command and that Shouter should inject “Wake up and read”. It records the Odin implementation as Owner-reported, not independently verified, and leaves exact syntax and emitter source unspecified.

Later Shouter project records materially refine/supersede that model:

- The Shouter architecture page says the AI appends one of the designated literal commands at the end of its response; Shouter recognizes only the designated terminal command. It distinguishes GPT Web/Chrome and ChatGPT Android as separate integration targets.
- The Shouter parallel-workstream contract records a later Owner clarification that the existing specification already defines the semantic terminal protocol: exact literal command strings at the end of the response. No extra sentinel, wrapper, Markdown fence, resume token or separate wire marker is required.
- The same addendum says the earlier requirement for a separate response-completion/generation-finality signal is superseded. TC-005/TC-006 should qualify the intended application surface, designated assistant-message scope, fully captured current message-text snapshot, exact terminal command grammar and fail-closed negative cases. A Stop-button heuristic, quiet-period timer or generation-finality inference is not required.
- The parallel-workstream contract further says Shouter remains insertion-only; automatic Send/Submit must not be copied from Odin unless the Owner explicitly changes that decision and the applicable gates are met.

These later project records mean the HEI-PILOT-002 “finish-command activation repeater” wording cannot be used unchanged as a current engineering brief. It must be reconciled to the current three-command terminal grammar and insertion-only product contract before any promotion.

### 1.3 An existing Shouter task is real, but its scope is narrower than the proposed pilot

The SHOUTER-T-002 Task Record states:
- Task state: STARTED after its task-start gate.
- Scope: platform-independent normalized-event processing core and local durable state layer.
- It accepts validated events under separate GPT Web and ChatGPT Android adapter contracts and creates typed local activation or Owner-notification requests.
- It explicitly excludes live GPT Web or ChatGPT Android interaction and finish-signal producer implementation.
- Implementer/Reviewer labels and the task-start gate are recorded in that separate Shouter workflow; the record expressly discloses identity and runtime-verification limitations.
- The task-start disposition is PASS WITH LIMITATIONS for the bounded local R1 core only.

The PR #20 handoff record says its parser/typed-request increment was accepted with limitations, but explicitly says that increment does not complete or close all of SHOUTER-T-002. The Shouter task cannot be represented as a completed two-application end-to-end pilot, because its scope excludes the live platform adapters/producers and its own records leave those downstream workstreams unpromoted/unassigned/unstarted.

This is important counter-evidence to the prior “no existing task anywhere” inventory, but it does not automatically make SHOUTER-T-002 a valid HEI-PILOT-002 trial. Its implementation began before this pilot qualification and it does not exercise the complete pilot lifecycle on the two selected application surfaces.

### 1.4 Current Shouter PR evidence shows unresolved contract reconciliation

Read-only GitHub inspection returned:
- Shouter PR #46, open/draft/unmerged at head `ed3312d4f462c72616c32ae42c515d9c7c8751bd`, proposes completion/finality/snapshot-completeness dispositions and holds live Android commands absent a trustworthy completion signal.
- The later Owner clarification in the Shouter Notion workstream explicitly removes response-completion/generation-finality proof as a prerequisite, retaining full-snapshot and terminal-command checks instead.
- Shouter PR #62 is a browser scrolling change and its description says command detection, UUID deduplication, activation injection and Send handling are untouched.

PR #46 is therefore a specific reconciliation target: its completion/finality gate appears inconsistent with the later Owner clarification. This report does not determine the current default-branch implementation or whether another later change has already reconciled it. PR #46 is unmerged and must not be treated as adopted code.

## 2. Updated pilot assessment

| Requirement | Evidence-based status |
|---|---|
| Two participant applications selected | OWNER-DECIDED: GPT Web and ChatGPT Android (C7) |
| GPT Web browser target | OWNER-DECIDED in Shouter task record: Google Chrome |
| Proposed Shouter engineering candidate | IDENTIFIED; not qualified/promoted |
| Existing Shouter R1 core task | SHOUTER-T-002 STARTED in its own workflow; bounded core only |
| SHOUTER-T-002 live app adapters/producers | EXCLUDED from its scope |
| Current terminal command contract | Later Owner clarification: exact terminal command grammar; no separate finish signal |
| Actual producer/runtime evidence | NOT ESTABLISHED by inspected Odin bridge repositories |
| Android and GPT Web integration qualification | Downstream candidate workstreams remain unpromoted/unassigned/unstarted in retrieved register |
| HEI-PILOT-002 bilateral qualification | NOT ESTABLISHED |
| Resource-specific two-application retrieval, handoff, Stage 1 and diagnostic evidence | NOT VERIFIED / NOT RUN in the retrieved partial preflight |
| Full operational pilot | NOT RUN |

The current candidate should be re-baselined against the later Owner-approved Shouter contract and explicitly distinguish:
1. the already-started platform-neutral SHOUTER-T-002 core;
2. separate GPT Web/Chrome and ChatGPT Android surface qualification;
3. any future live adapter/insertion work and its separate action-specific authorization;
4. the HEI-PILOT-002 end-to-end lifecycle evidence.

No retrospective relabelling of prior SHOUTER-T-002 work as a completed pilot is justified.

## 3. Recommended next steps (proposal only)

1. Treat the current three-command terminal grammar and insertion-only rule as the controlling Shouter product contract, subject to retrieval of the exact latest Owner decision source in the Shouter project.
2. Reconcile PR #46's completion/finality dispositions against that later clarification before relying on its design. Do not edit or merge it from this SEI-perposal task.
3. Inspect the current Shouter default-branch code and the exact downstream qualification records for TC-005/TC-006/TC-008/TC-009. Report each surface independently.
4. Ask the Owner/authorized Shouter workflow to identify whether any downstream candidate has since been promoted, assigned and task-started. Do not infer this from open PRs.
5. Re-qualify HEI-PILOT-002 only after the actual deliverable, eligible scope, measurable local tests, two-application evidence plan, immutable handoff, Stage 1 disclosure/isolation and independent diagnostic access are grounded in current records.
6. Keep all work in this restart task proposal-only. The SEIP-RESTART-001 Memory Gate remains blocked for gated engineering, and this work item does not bypass it.

## 4. Source register and limitations

- Notion “HEI Owner Decision Record — D-01 through D-08”, page `43756164-cab4-81b8-bb0a-f43d51e4bd21`: C7 selects GPT Web and ChatGPT Android; D-01 risk/authorization and D-05/D-06 boundaries.
- Notion “HEI Pilot Task Candidate — HEI-PILOT-002”, page `43756164-cab4-81a0-af58-c7f2d1711c6b`: proposed Shouter activation-repeater task and its promotion blockers.
- Notion “UI Finish Command and Odin Integration — Implementation Record”, page `43756164-cab4-8179-9ab9-dd514c28d4ff`: earlier finish-command design; exact producer/syntax left unverified.
- Notion “Odin”, page `43856164-cab4-8117-a3aa-fda0fd7e4755`: command-listener architecture, platform separation and later Android background requirement.
- Notion “SHOUTER-T-002 — Task Record, Assignment and Task-Start Gate”, page `43856164-cab4-810f-a805-d3fd22584fbc`: active bounded R1 core task, exclusions and role/gate record.
- Notion “SHOUTER-T-002 — PR #20 Parser and Typed-Request Implementation Handoff”, page `43956164-cab4-81a0-8ce9-cf71e676ef5e`: limited acceptance of parser increment, not full task closure.
- Notion “Shouter — Parallel Workstream Contract and Qualification Register”, page `43856164-cab4-8180-a86f-d7e76ec38b86`: later Owner contract corrections and downstream qualification status.
- GitHub Shouter PR #46: `https://github.com/eagleofthunderbolt-del/Shouter/pull/46`, open/draft/unmerged at the fetched head above.
- GitHub Shouter PR #62: `https://github.com/eagleofthunderbolt-del/Shouter/pull/62`, open/draft; described scope is browser scrolling only.

The Notion pages report verification state `unverified`. GitHub PR descriptions are author-provided summaries, not substitutes for source diff/CI/device verification. This reconciliation is a bounded documentary assessment, not an independent authenticated Wilbur review.
