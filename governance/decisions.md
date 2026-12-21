# SEI-perposal Workspace Decisions

This ledger records Owner instructions and workspace-local operating decisions. It does not amend canonical SEI decisions.

## SEIP-D-001 — Proposal-only workspace boundary
**Status:** Owner-confirmed in conversation, 2026-12-21

**Decision:** Engineering implementation, prototypes, tests and proposal artifacts may be created in `eagleofthunderbolt-del/SEI-perposal`. Canonical `eagleofthunderbolt-del/SEI` remains read-only. No other repository is in scope for writes under this authorization.

## SEIP-D-002 — Delegated task-role organization
**Status:** Owner-confirmed delegation; local assignment recorded for SEIP-RESTART-001

**Decision:** Orville and Wilbur may reorganize task responsibilities and roles. For the restart task, Orville is locally assigned IMPLEMENTER and Wilbur is provisionally designated REVIEWER. This is a workspace task assignment, not evidence that a separate Wilbur session or trusted HEI identity provider has authenticated either agent. The Owner may change roles.

## SEIP-D-003 — Memory Gate must fail closed
**Status:** Adopted as a workspace operating rule, consistent with the retrieved SEI draft workflow instructions

**Decision:** Never substitute a self-asserted agent label for trusted authentication. If trusted agent identity or task/role context cannot be independently supplied, record the Gate as BLOCKED and do not claim a VALID header. A CI pass for a negative test is not a Gate pass.

## SEIP-D-004 — No implied adoption
**Status:** Adopted

**Decision:** Work in SEI-perposal is a proposal/prototype only. No artifact is automatically adopted into canonical SEI, merged, deployed, or treated as production enforcement.
