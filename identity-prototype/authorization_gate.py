"""TEST-ONLY verify-then-consume adapter; not a production authorization gateway."""
from __future__ import annotations

from typing import Any

from context_verifier import VerifiedContext, verify_context
from replay_store import SQLiteReplayStore


class ReplayDenied(PermissionError):
    """The verified assertion was already consumed or could not be consumed."""


def authorize_once(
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
