# Shouter reusable-core lineage and qualification boundary — 2026-12-21

## Executive finding

There is a reusable platform-independent parser/typed-request increment in the active SHOUTER-T-002 workstream, but the inspected evidence does **not** establish a complete reusable state core or a production-ready dual-app integration.

The evidence separates into three artifacts:

1. **PR #20** — T-002 parser/typed-request increment. Exact head `fea2a0a79f4931d3b22389fb3929095111e86fe4`; Core CI run #454 / `50112409106` SUCCESS. Open, draft, unmerged. It parses the Owner command grammar from a supplied conversation-text snapshot and produces typed local requests. It does not persist Master/Auto Follow state, deliver notifications, mutate a live composer, or implement Android/Chrome observers.
2. **PR #24** — TC-010 qualification-harness correction. Exact head `9c924cb3c4e847fcf08df4c61c9c5d89707eb9cf`; Core CI run #458 / `50114782001` SUCCESS. Open, draft, unmerged. It delegates the qualification parser to PR #20's production-core parser and tests the fake-port state/effect boundary plus migration exception handling. It remains a qualification-only harness, not a promoted or started app-shell implementation.
3. **PR #17** — earlier TC-010 qualification branch, based on PR #16, which carries excluded workflow changes and stale assumptions. It is not a suitable integration base. Its later self-review explicitly says the newer PR #20 parser correction is the production-core reference.

## Source and task status

The SHOUTER-T-002 task record states that T-002 was promoted and STARTED after its recorded task-start gate. Its bounded objective is a platform-independent normalized-event processing core and local durable state layer, with adapter contracts/test fakes and typed local requests. Its exclusions include live GPT Web/ChatGPT Android interaction and finish-signal producer implementation, privileged Accessibility changes, external notification delivery, composer insertion/submission, CI/workflow configuration, credentials/security changes, merge/release/deployment.

The same task record says PR #20 is only a parser/typed-request increment and does not complete the entire task. The current PR #20 metadata confirms:
- base `hei-pilot-002/observation-adapter-contracts` at `1e2895c354856dfa6abe69d6bf71834cc6ba5b0c`;
- branch `hei-pilot-002/owner-command-parser`;
- exact head `fea2a0a79f4931d3b22389fb3929095111e86fe4`;
- OPEN / DRAFT / UNMERGED;
- seven changed files.

PR #20's parser requires the exact standalone column-zero `> //Shouter-` syntax; supports commands anywhere in supplied conversation text; excludes nested blockquotes and fenced code; rejects multiple active commands and malformed payloads; extracts the parenthesized notification body; and maps commands to typed local requests. Its processor does not deliver notifications, persist master state or mutate a composer.

The current exact-head CI evidence is a Core/JVM unit-test and debug APK build pass. It is not Android instrumentation or end-to-end app acceptance. The PR body records AI A self-review as SELF-REVIEW — NOT INDEPENDENT REVIEW. Historical AI B review/acceptance on earlier PR #20 heads is preserved but must not be silently promoted to an independent review of the final SHA.

## Current Owner contract as recorded in the Shouter qualification register

The retrieved append-only register contains the later controlling corrections:
- no response-completion or generation-finality prerequisite;
- the Owner later required Shouter to inspect the conversation-content snapshot it receives and apply parser syntax directly, with no separate author classification layer;
- command syntax is the reserved standalone column-zero `> //Shouter-` form; plain `//Shouter-`, inline and indented forms are inactive;
- nested blockquotes and fenced-code examples are excluded;
- multiple active command lines are rejected as ambiguous;
- fresh-install Master state is OFF;
- Auto Follow is independent and requires explicit initialization;
- legacy pause migration is one-time/idempotent: absent, paused and corrupt/unreadable -> OFF; active/not-paused and cleared/resumed -> ON; persist/read-back verification required;
- NotifyOwner attempts the exact payload, then Master OFF after POSTED, DENIED, FAILED or thrown exception; local post result is not proof of receipt;
- NotifyButContinue notifies and leaves Master ON;
- ImDeactivating requests exact `Wake up and read`; no automatic Send is inferred.

These later Owner decisions supersede older conflicting descriptions. The register itself is marked unverified; this report treats it as documentary Owner-decision evidence, not proof that runtime enforcement exists.

## TC-010 / PR #24 status

The TC-010 candidate record states:
- Candidate: SHOUTER-TC-010 — Android Control-Shell Integration.
- PR #24 corrects the qualification harness only, based on PR #20's parser branch.
- PR #24 exact head `9c924cb3c4e847fcf08df4c61c9c5d89707eb9cf`, six qualification-only files, no workflow changes.
- Exact-head Core run #458 / `50114782001` succeeded for JVM tests and debug APK assembly.
- PR #24 remains OPEN / DRAFT / UNMERGED.
- Its technical self-review says READY FOR FORMAL QUALIFICATION / OWNER GATE REVIEW, but this is explicitly SELF-REVIEW — NOT INDEPENDENT REVIEW.
- Formal HEI status remains blocked: no second agent's current qualification and independent ranking are available after Owner-directed role consolidation. The candidate remains QUALIFICATION ONLY / NOT PROMOTED / NOT ASSIGNED / NOT STARTED.
- Durable Android Master/Auto Follow persistence, migration read-back and process-death recovery remain future acceptance obligations. Fake/in-memory harness evidence does not establish them.
- No live observer, Accessibility service/permission, real notification delivery, live composer mutation, physical-device acceptance, merge, release or deployment is established.

## Branch hygiene and stale artifacts

- PR #16 and PR #17 are historical qualification branches and inherit CI/workflow changes excluded from TC-010. The TC-010 record explicitly says they are unsuitable integration bases.
- PR #20 is the clean parser/typed-request branch.
- PR #24 is based on PR #20 and changes only qualification harness source/tests/documentation.
- PR #46 and the `shouter-contract-v1.2` branch were previously found to encode superseded finality, placement and pause semantics; they are not controlling current policy.
- PR #20 and #24 are both open/draft/unmerged. Do not equate mergeability with approval or integration.

## Decision

**Reusable today:** the PR #20 parser and typed-request contract can serve as the parser boundary for further authorized local work. PR #24 demonstrates reuse by delegating its qualification parser to that core.

**Not established:** a reusable, production-ready state/persistence core; durable Android Master/Auto Follow state; live Chrome/Android adapters; actual notification delivery; composer insertion; Android background/split-screen behavior; end-to-end dual-app acceptance.

**Recommended next work inside this project:** treat PR #20 as the parser/typed-request reference and PR #24 as qualification-only evidence. Build a precise gap matrix from the active T-002 task record to its remaining deliverables (normalized event validation, durable state/ledger only to the extent still required by the latest controlling task amendment, atomicity/idempotency/recovery, adapter contracts, local request handling, Android persistence/instrumentation). Before proposing an implementation step, reconcile later Owner amendments against the task's original ledger scope; the historical T-002 record contains multiple superseded designs. Do not assume the initial ledger plan remains current merely because it appears in the original task record.

## Actions and limitations

This report was created only in SEI-perposal. Shouter, Odin and canonical SEI were read-only. No tests/builds/devices/platform actions or outbound comments were performed. The two CI results above are retrieved historical exact-head records, not newly executed runs. No new Memory Gate pass, task promotion/start, R2 authorization, or independent Wilbur review is claimed.


## Addendum — no-ledger Owner correction and scope caution

A deeper read of the T-002 task record exposed an important qualification to the initial task summary above. The append-only record contains an explicit Owner correction dated 2026-12-16 stating Shouter does **not** require a retained response/identity ledger, tombstones, ledger migrations, ledger-based deduplication, a 10,000-entry retention requirement, a 256-active-request limit, or an equivalent request-queue ceiling. Later T-002 reconciliation also lists those ledger/reservation/reconciliation mechanisms as outside the retained product requirements. Older task-candidate text and historical acceptance vectors mentioning them are superseded.

Therefore:
- Do not interpret “local durable state layer” in the original task objective as authorization to revive the rejected general response ledger.
- Do not carry the historical ledger, tombstone, request-ceiling or generic event-reconciliation design into a new implementation.
- Distinguish product state persistence (for example, current Master ON/OFF preference where the active task requires it) from a general response-identity/event ledger.
- The current TC-010 candidate's persistence obligation is specifically durable Master/Auto Follow state, migration read-back and process-death recovery; it remains a separate candidate not promoted/assigned/started.
- PR #20's parser/typed-request increment does not implement that persistence, but its omission is not a defect in the narrow parser increment.
- Before any future T-002 gap matrix, reconcile the original task objective, later Owner no-ledger correction, and subsequent Master OFF / Auto Follow decisions. Treat the latest Owner correction as controlling over the older ledger-bearing task prose.

This addendum narrows the interpretation of the earlier “durable state/ledger” wording; no ledger requirement is being recommended.
