"""TEST-ONLY verify-then-consume adapter; not a production authorization gateway."""
from __future__ import annotations

import hashlib
import time
from typing import Any

from context_verifier import VerifiedContext, verify_context
from operation_journal import SQLiteOperationJournal
from replay_store import SQLiteReplayStore


class ReplayDenied(PermissionError):
    """The verified assertion was already consumed or could not be consumed."""


def consume_verified_assertion(
    token: str,
    *,
    replay_store: SQLiteReplayStore,
    verifier_kwargs: dict[str, Any],
    now: int | None = None,
) -> VerifiedContext:
    """Verify all claims first, then atomically consume the verified issuer/JTI.

    All verifier expectations and trusted keys must come from an independently
    authenticated control plane. This helper deliberately accepts them as explicit
    inputs and does not authenticate the caller or resolve assignments.

    Any replay-store exception propagates as a denial condition. Callers MUST NOT
    continue with the protected action if this function raises.
    """
    effective_now = now if now is not None else verifier_kwargs.get("now")
    effective_kwargs = dict(verifier_kwargs)
    if now is not None:
        effective_kwargs["now"] = now
    context = verify_context(token, **effective_kwargs)
    consumed = replay_store.consume_once(
        issuer=context.issuer,
        token_id=context.token_id,
        expires_at=context.expires_at,
        now=effective_now,
        clock_skew_seconds=effective_kwargs.get("clock_skew_seconds", 30),
    )
    if not consumed:
        raise ReplayDenied("assertion already consumed or no longer consumable")

    return context


def authorize_protected_operation(
    token: str,
    *,
    journal: SQLiteOperationJournal,
    operation_id: str,
    task_version: str,
    policy_version: str,
    resource: str,
    payload_digest: str,
    verifier_kwargs: dict[str, Any],
    now: int | None = None,
) -> tuple[VerifiedContext, str]:
    """Verify context and atomically journal the operation + JTI.

    This is the end-to-end TEST-ONLY adapter. All verifier expectations,
    operation_id, task_version, policy_version, resource and payload_digest
    must come from an independently authenticated control plane. The verified
    immutable claims and caller-supplied authority binding are committed by
    one SQLiteOperationJournal transaction. No replay-only write occurs first.

    Returns (verified_context, "AUTHORIZED") for a new durable commit or
    (verified_context, "EXISTING") for an identical retry. EXISTING is not
    permission to dispatch again; callers must enter recovery/read state.
    This prototype performs no external action.
    """
    effective_now = now if now is not None else verifier_kwargs.get("now")
    if effective_now is None:
        effective_now = int(time.time())
    if type(effective_now) is not int:
        raise ValueError("now must be an integer")

    effective_kwargs = dict(verifier_kwargs)
    effective_kwargs["now"] = effective_now
    context = verify_context(token, **effective_kwargs)
    required_action = effective_kwargs.get("required_action")
    if not isinstance(required_action, str) or not required_action:
        raise ValueError("required_action must be supplied by trusted control plane")

    result = journal.authorize_verified(
        operation_id=operation_id,
        issuer=context.issuer,
        token_id=context.token_id,
        assertion_digest=hashlib.sha256(token.encode("utf-8")).hexdigest(),
        subject=context.subject,
        agent_id=context.agent_id,
        audience=effective_kwargs["expected_audience"],
        actions=context.actions,
        expires_at=context.expires_at,
        task_id=context.task_id,
        task_version=task_version,
        role=context.role,
        policy_version=policy_version,
        snapshot_commit=context.snapshot_commit,
        snapshot_tree=context.snapshot_tree,
        action=required_action,
        resource=resource,
        payload_digest=payload_digest,
        now=effective_now,
    )
    return context, result
