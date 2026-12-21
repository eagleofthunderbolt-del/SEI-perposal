# HEI-to-SEI Repository Provenance Reconciliation

**Record:** SEIP-REPO-PROVENANCE-HEI-SEI-001  
**Date:** 2026-12-21  
**Workspace:** `eagleofthunderbolt-del/SEI-perposal`  
**Status:** Strong repository-continuity evidence found; final main-branch adoption state still requires verification  
**Scope:** Read-only inspection of current SEI repository metadata, commit history, and PR #5. No canonical SEI writes.

## 1. Executive conclusion

The prior hypothesis that a separate, missing `eagleofthunderbolt-del/HEI` repository might be the historical implementation repository is no longer the best-supported explanation.

The connected repository `eagleofthunderbolt-del/SEI` has repository ID `1498025742`, default branch `main`, and private visibility. Its commit history includes `368daa235fbd997ce9c68482fbfc3f48cf478c46`, titled **“Initialize dedicated HEI repository.”** The exact commit adds a root README stating that the private repository is the dedicated home for HEI and explaining that replacement PRs were used because GitHub cannot move existing PRs between repositories.

The same current SEI repository has open draft PR #5, **“Clarify SEI as the workflow and preserve HEI as history.”** Its explicit Owner-direction body and diff state:

- Current name: SEI; former name: HEI.
- Historical HEI decisions, branch names, commit history and legacy `hei_core` namespace are retained for provenance/compatibility.
- SEI is the workflow, not software, an app, runtime, scheduler, transport or repository.
- The GitHub repository is a supporting workspace for documentation and experimental/reference code, not SEI itself.
- The PR does not claim code, workflow authority, pilot status or operational conformance changed.
- PR #4 and its source history are not modified or merged by PR #5.

**Conclusion:** the historical HEI implementation lineage and current SEI repository are strongly linked by direct repository commit history and an explicit naming/provenance clarification proposal. We should stop treating HEI as an independently missing repository unless new contradictory evidence appears.

## 2. Exact evidence

### 2.1 Repository metadata

- Repository: `eagleofthunderbolt-del/SEI`
- Repository ID: `1498025742`
- Default branch: `main`
- Visibility: private
- Owner: `eagleofthunderbolt-del`
- Current main commit search returned latest commit `e8d858dba2fa399dd68f009e06d682d034995aa0` (2026-12-19), “docs: define owner-facing Shouter command protocol.”
- Commit search also returned initial commit `368daa235fbd997ce9c68482fbfc3f48cf478c46` (2026-12-15), “Initialize dedicated HEI repository.”

### 2.2 Initial repository commit

Commit `368daa235fbd997ce9c68482fbfc3f48cf478c46` adds a root README headed “HEI repository” and says: “This private repository is the dedicated home for the Engineering Intelligence Framework (HEI). Shouter is a separate project.” It further explains that replacement pull requests were used because GitHub cannot move an existing PR between repositories, with original Shouter PRs retained as closed provenance records after replacement verification.

This is direct evidence that the present repository was initialized as the dedicated HEI repository. It is not merely a repository-name similarity inference.

### 2.3 PR #5 identity clarification

- URL: `https://github.com/eagleofthunderbolt-del/SEI/pull/5`
- Title: “Clarify SEI as the workflow and preserve HEI as history”
- State: OPEN, DRAFT, UNMERGED
- Base branch: `reconciliation/workflow-v0.3`
- Base SHA: `3fef0d93d0438209a50f014eb65cf5cddd349c1c`
- Head branch: `reconciliation/sei-workflow-identity`
- Head SHA: `a8389bd5270b3be5ebd6ef3b68c534a2a2612f5e`
- GitHub mergeability at inspection: true

The PR body says it records SEI-D-0009 as the dated Owner naming/nature clarification, while preserving earlier HEI decisions and identifiers. It also says the former MVP document and implementation contract are reframed as supporting reference/prototype documentation, not SEI itself. It explicitly preserves PR #4 and its source history.

The PR diff adds `PROJECT-IDENTITY.md`, rewrites the README, changes current-facing workflow instructions, and reframes the MVP document. These are PR-head contents, not proof they are on `main`: PR #5 is still draft/unmerged.

### 2.4 Historical replacement PR lineage

Current SEI repository PR search shows:

- PR #1 “HEI MVP: memory gate and evidence contracts” — open, non-draft; body says it replaced Shouter PR #1 by copying exact source branch contents. It explicitly says the migration was content-preserving but **not Git-history-preserving** because mirror/import/push access was unavailable.
- PR #2 “HEI technical foundation: shared state, Memory Gate, review packets and diagnostics” — open, draft; likewise a content-preserving snapshot replacement for Shouter PR #2, not Git-history-preserving.
- PR #3 “Test: two-agent HEI operational smoke path” — closed; explicitly says callbacks are host integration seams, not actual platform ACL/identity-escrow/context retrieval; no actual AI application runtime integration or real two-agent trial claimed.
- PR #4 “HEI reconciliation candidate v0.3: workflow, two-stage review and recovery” — open, draft, unmerged; its body describes two-parent reconciliation of the integration and operational-smoke branches, and records the exact candidate head.
- PR #5 — open, draft, unmerged; current naming/identity clarification.
- PR #6 “Migrate SEI knowledge records from Notion to GitHub” — open, draft, unmerged; source-preserving migration snapshot with explicit incomplete verification and cutover limitations.

This PR lineage demonstrates substantial repository continuity and migration history. It also warns against assuming every copied PR preserved the original Git commit graph.

## 3. Corrected interpretation of Notion evidence

The historical Notion Operational Architecture calls the implementation repository `eagleofthunderbolt-del/HEI`. The current GitHub repository's own initial commit establishes that the same repository was initialized as the dedicated HEI home. The current repository name and PR #5 clarify the later SEI naming.

Therefore, the earlier statement that the historical HEI repository is absent from the connected repository inventory was technically true only as a literal repository-name search. It was misleading as a lineage conclusion. The current `SEI` repository is the strongest identified continuation of that HEI repository.

## 4. What this does NOT resolve

This naming/provenance reconciliation does not identify or authenticate:

- the two actual AI application runtimes or their response/action integration points;
- an independent Orville or Wilbur application identity;
- a trusted task/role authority or active task assignment;
- a production host gateway mediating EventStore access;
- an immutable artifact resolver and exact Reviewer retrieval path;
- deployed environment, service ownership, runtime telemetry or complete-mediation evidence.

PR #5's proposed workflow clarification is still unmerged. PR #4 remains a draft technical candidate. PR #6's knowledge migration is also draft and explicitly incomplete. Repository continuity is not runtime integration.

## 5. Governance and safety disposition

- Canonical SEI was inspected read-only; no files, branches, issues or PRs were modified.
- Only SEI-perposal may be written under the Owner's explicit authorization.
- Memory Gate/C6 and protected engineering authorization remain separate unresolved prerequisites; this provenance discovery does not unblock engineering.
- No implementation or tests were run.
- No external collaboration messages were posted.
- No independent Wilbur authentication or review is claimed.

## 6. Next bounded investigation

The next useful step is to reconcile the *current main branch* against PR #5's identity proposal and determine whether/when the Owner's SEI-D-0009 clarification became adopted in the authoritative decision ledger. Separately, inspect the current SEI main tree for exact integration evidence, but do not infer runtime deployment from reference modules, CI or historical PR descriptions.

**Disposition:** HEI-to-SEI repository continuity is established to a high degree by direct commit and PR evidence. The two-application runtime/host discovery remains open.
