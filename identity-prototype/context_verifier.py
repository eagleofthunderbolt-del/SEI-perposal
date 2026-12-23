"""TEST-ONLY signed context verifier. Not a production identity provider."""
from __future__ import annotations

import base64
import json
import re
import time
from dataclasses import dataclass
from typing import Any, Mapping

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

_B64URL = re.compile(r"^[A-Za-z0-9_-]+$")
_SHA = re.compile(r"^[0-9a-f]{40}$")
_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$")
_REQUIRED = {
    "iss", "aud", "sub", "agent_id", "task_id", "role",
    "snapshot_commit", "snapshot_tree", "actions", "iat", "nbf", "exp", "jti",
}


class ContextDenied(ValueError):
    """Raised whenever a context assertion cannot be trusted."""


@dataclass(frozen=True)
class VerifiedContext:
    issuer: str
    subject: str
    agent_id: str
    task_id: str
    role: str
    snapshot_commit: str
    snapshot_tree: str
    actions: tuple[str, ...]
    token_id: str
    expires_at: int


def _decode_segment(segment: str) -> bytes:
    if not segment or not _B64URL.fullmatch(segment):
        raise ContextDenied("malformed base64url segment")
    try:
        return base64.urlsafe_b64decode(segment + "=" * (-len(segment) % 4))
    except Exception as exc:
        raise ContextDenied("invalid base64url segment") from exc


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ContextDenied("duplicate JSON member")
        result[key] = value
    return result


def _json_object(raw: bytes) -> dict[str, Any]:
    try:
        value = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_object)
    except ContextDenied:
        raise
    except Exception as exc:
        raise ContextDenied("invalid JSON") from exc
    if not isinstance(value, dict):
        raise ContextDenied("JWT component must be an object")
    return value


def verify_context(
    token: str,
    *,
    trusted_issuers: Mapping[str, Mapping[str, Ed25519PublicKey]],
    expected_audience: str,
    expected_subject: str,
    expected_task_id: str,
    expected_role: str,
    expected_agent_id: str,
    expected_commit: str,
    expected_tree: str,
    required_action: str,
    now: int | None = None,
    clock_skew_seconds: int = 30,
    max_lifetime_seconds: int = 600,
    revoked_token_ids: frozenset[str] = frozenset(),
) -> VerifiedContext:
    """Verify a compact EdDSA assertion against independently supplied expectations.

    This module deliberately does not discover trust roots, authenticate a workload,
    resolve assignments, or establish that a runtime is Orville/Wilbur. Callers must
    obtain every expected_* value (including the host-authenticated workload subject)
    and trusted_issuers from an independently trusted control plane. The bundled tests
    use synthetic keys and identities only.
    """
    if not isinstance(token, str) or len(token) > 16_384:
        raise ContextDenied("missing or oversized token")
    parts = token.split(".")
    if len(parts) != 3:
        raise ContextDenied("expected three compact-token segments")
    header = _json_object(_decode_segment(parts[0]))
    claims = _json_object(_decode_segment(parts[1]))
    if header != {"alg": "EdDSA", "kid": header.get("kid"), "typ": "JWT"}:
        raise ContextDenied("unsupported or malformed protected header")
    kid = header.get("kid")
    if not isinstance(kid, str) or not _ID.fullmatch(kid):
        raise ContextDenied("invalid key identifier")

    issuer = claims.get("iss")
    if not isinstance(issuer, str) or issuer not in trusted_issuers:
        raise ContextDenied("untrusted issuer")
    key = trusted_issuers[issuer].get(kid)
    if not isinstance(key, Ed25519PublicKey):
        raise ContextDenied("unknown signing key")
    try:
        key.verify(_decode_segment(parts[2]), (parts[0] + "." + parts[1]).encode("ascii"))
    except (InvalidSignature, UnicodeEncodeError, ValueError) as exc:
        raise ContextDenied("signature verification failed") from exc

    if not _REQUIRED.issubset(claims):
        raise ContextDenied("required claims missing")
    if claims["aud"] != expected_audience:
        raise ContextDenied("audience mismatch")
    if claims["sub"] != expected_subject:
        raise ContextDenied("subject mismatch")
    for field, expected in (
        ("agent_id", expected_agent_id),
        ("task_id", expected_task_id),
        ("role", expected_role),
        ("snapshot_commit", expected_commit),
        ("snapshot_tree", expected_tree),
    ):
        if claims[field] != expected:
            raise ContextDenied(field + " mismatch")
    for field in ("sub", "agent_id", "task_id", "role", "jti"):
        if not isinstance(claims[field], str) or not _ID.fullmatch(claims[field]):
            raise ContextDenied("invalid " + field)
    if not _SHA.fullmatch(str(claims["snapshot_commit"])) or not _SHA.fullmatch(str(claims["snapshot_tree"])):
        raise ContextDenied("invalid snapshot object id")
    actions = claims["actions"]
    if (
        not isinstance(actions, list)
        or not actions
        or any(not isinstance(a, str) or not _ID.fullmatch(a) for a in actions)
        or len(set(actions)) != len(actions)
    ):
        raise ContextDenied("invalid action scope")
    if required_action not in actions:
        raise ContextDenied("action outside assertion scope")
    if claims["jti"] in revoked_token_ids:
        raise ContextDenied("revoked token")

    for field in ("iat", "nbf", "exp"):
        if type(claims[field]) is not int:
            raise ContextDenied("invalid " + field)
    current = int(time.time()) if now is None else now
    if claims["iat"] > current + clock_skew_seconds:
        raise ContextDenied("issued in the future")
    if claims["nbf"] > current + clock_skew_seconds:
        raise ContextDenied("not yet valid")
    if claims["exp"] <= current - clock_skew_seconds:
        raise ContextDenied("expired")
    if claims["nbf"] > claims["exp"]:
        raise ContextDenied("not-before exceeds expiration")
    if claims["exp"] <= claims["iat"] or claims["exp"] - claims["iat"] > max_lifetime_seconds:
        raise ContextDenied("invalid assertion lifetime")

    return VerifiedContext(
        issuer=issuer,
        subject=claims["sub"],
        agent_id=claims["agent_id"],
        task_id=claims["task_id"],
        role=claims["role"],
        snapshot_commit=claims["snapshot_commit"],
        snapshot_tree=claims["snapshot_tree"],
        actions=tuple(actions),
        token_id=claims["jti"],
        expires_at=claims["exp"],
    )
