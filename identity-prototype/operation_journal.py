"""TEST-ONLY atomic operation + JTI journal using one local SQLite transaction.

This is a single-host reference prototype. It performs no external dispatch.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
from pathlib import Path


class OperationJournalError(RuntimeError):
    """Operation journal could not safely commit or validate a transition."""


class OperationConflict(OperationJournalError):
    """An operation ID or assertion is bound to conflicting data."""


class SQLiteOperationJournal:
    def __init__(self, database_path: str, *, timeout_seconds: float = 5.0):
        if database_path == ":memory:":
            raise ValueError("use a durable database path")
        self.path = str(Path(database_path))
        self.timeout_seconds = timeout_seconds
        self._initialize()

    def _connect(self):
        connection = sqlite3.connect(
            self.path, timeout=self.timeout_seconds, isolation_level=None
        )
        connection.execute(f"PRAGMA busy_timeout = {max(0, int(self.timeout_seconds * 1000))}")
        return connection

    def _initialize(self):
        connection = None
        try:
            connection = self._connect()
            connection.execute("""
                CREATE TABLE IF NOT EXISTS operation_jti (
                    issuer TEXT NOT NULL,
                    token_id TEXT NOT NULL,
                    operation_id TEXT NOT NULL UNIQUE,
                    assertion_digest TEXT NOT NULL,
                    consumed_at INTEGER NOT NULL,
                    PRIMARY KEY (issuer, token_id)
                )
            """)
            connection.execute("""
                CREATE TABLE IF NOT EXISTS protected_operations (
                    operation_id TEXT PRIMARY KEY,
                    binding_json TEXT NOT NULL,
                    binding_digest TEXT NOT NULL,
                    state TEXT NOT NULL,
                    version INTEGER NOT NULL,
                    created_at INTEGER NOT NULL,
                    updated_at INTEGER NOT NULL
                )
            """)
            connection.execute("""
                CREATE TABLE IF NOT EXISTS operation_events (
                    operation_id TEXT NOT NULL,
                    sequence INTEGER NOT NULL,
                    event_id TEXT NOT NULL UNIQUE,
                    from_state TEXT,
                    to_state TEXT NOT NULL,
                    event_digest TEXT NOT NULL,
                    created_at INTEGER NOT NULL,
                    PRIMARY KEY (operation_id, sequence)
                )
            """)
        except sqlite3.Error as exc:
            raise OperationJournalError("could not initialize operation journal") from exc
        finally:
            if connection is not None:
                connection.close()

    @staticmethod
    def _canonical(value: dict) -> tuple[str, str]:
        encoded = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
        return encoded, hashlib.sha256(encoded.encode("utf-8")).hexdigest()

    def authorize_verified(
        self, *, operation_id: str, issuer: str, token_id: str,
        assertion_digest: str, subject: str, agent_id: str, audience: str,
        actions: tuple[str, ...], expires_at: int, task_id: str,
        task_version: str, role: str, policy_version: str,
        snapshot_commit: str, snapshot_tree: str, action: str,
        resource: str, payload_digest: str, now: int,
    ) -> str:
        """Atomically bind operation and consume JTI after external verification.

        Caller MUST have independently authenticated the principal and fully
        verified all assertion claims before calling this method.
        Returns AUTHORIZED for a new commit, EXISTING for an identical retry.
        EXISTING is not permission to dispatch again; recover by reading state.
        """
        required = (operation_id, issuer, token_id, assertion_digest, subject,
                    agent_id, audience, task_id, task_version, role,
                    policy_version, snapshot_commit, snapshot_tree, action,
                    resource, payload_digest)
        if any(not isinstance(v, str) or not v for v in required):
            raise ValueError("all binding fields must be non-empty strings")
        if type(now) is not int or type(expires_at) is not int:
            raise ValueError("now and expiry must be integers")
        if not isinstance(actions, tuple) or not actions or any(
            not isinstance(item, str) or not item for item in actions
        ):
            raise ValueError("verified action scope must be a non-empty tuple")
        binding = {
            "operation_id": operation_id, "issuer": issuer, "token_id": token_id,
            "assertion_digest": assertion_digest, "subject": subject,
            "agent_id": agent_id, "audience": audience, "actions": list(actions),
            "expires_at": expires_at, "task_id": task_id,
            "task_version": task_version, "role": role,
            "policy_version": policy_version, "snapshot_commit": snapshot_commit,
            "snapshot_tree": snapshot_tree, "action": action, "resource": resource,
            "payload_digest": payload_digest,
        }
        binding_json, binding_digest = self._canonical(binding)
        connection = None
        try:
            connection = self._connect()
            connection.execute("BEGIN IMMEDIATE")
            existing = connection.execute(
                "SELECT binding_digest, state FROM protected_operations WHERE operation_id=?",
                (operation_id,),
            ).fetchone()
            if existing:
                if existing[0] != binding_digest:
                    raise OperationConflict("operation ID already has a different binding")
                connection.commit()
                return "EXISTING"

            connection.execute(
                """INSERT INTO operation_jti
                   (issuer, token_id, operation_id, assertion_digest, consumed_at)
                   VALUES (?, ?, ?, ?, ?)""",
                (issuer, token_id, operation_id, assertion_digest, now),
            )
            connection.execute(
                """INSERT INTO protected_operations
                   (operation_id, binding_json, binding_digest, state, version, created_at, updated_at)
                   VALUES (?, ?, ?, 'AUTHORIZED', 1, ?, ?)""",
                (operation_id, binding_json, binding_digest, now, now),
            )
            event_digest = hashlib.sha256(
                f"{operation_id}|1|AUTHORIZED|{binding_digest}".encode()
            ).hexdigest()
            connection.execute(
                """INSERT INTO operation_events
                   (operation_id, sequence, event_id, from_state, to_state, event_digest, created_at)
                   VALUES (?, 1, ?, NULL, 'AUTHORIZED', ?, ?)""",
                (operation_id, f"{operation_id}:1", event_digest, now),
            )
            connection.commit()
            return "AUTHORIZED"
        except OperationConflict:
            if connection is not None:
                connection.rollback()
            raise
        except sqlite3.IntegrityError as exc:
            if connection is not None:
                connection.rollback()
            raise OperationConflict("assertion or operation binding already exists") from exc
        except sqlite3.Error as exc:
            if connection is not None:
                connection.rollback()
            raise OperationJournalError("atomic authorization transaction failed") from exc
        finally:
            if connection is not None:
                connection.close()

    def record_dispatch_intent(self, *, operation_id: str, expected_version: int, now: int) -> int:
        """CAS AUTHORIZED -> DISPATCH_INTENT. This does not perform a dispatch."""
        connection = None
        try:
            connection = self._connect()
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT state, version, binding_digest FROM protected_operations WHERE operation_id=?",
                (operation_id,),
            ).fetchone()
            if row is None or row[0] != "AUTHORIZED" or row[1] != expected_version:
                raise OperationConflict("operation state/version does not permit dispatch intent")
            new_version = expected_version + 1
            cursor = connection.execute(
                """UPDATE protected_operations
                   SET state='DISPATCH_INTENT', version=?, updated_at=?
                   WHERE operation_id=? AND state='AUTHORIZED' AND version=?""",
                (new_version, now, operation_id, expected_version),
            )
            if cursor.rowcount != 1:
                raise OperationConflict("concurrent operation transition")
            event_digest = hashlib.sha256(
                f"{operation_id}|{new_version}|DISPATCH_INTENT|{row[2]}".encode()
            ).hexdigest()
            connection.execute(
                """INSERT INTO operation_events
                   (operation_id, sequence, event_id, from_state, to_state, event_digest, created_at)
                   VALUES (?, ?, ?, 'AUTHORIZED', 'DISPATCH_INTENT', ?, ?)""",
                (operation_id, new_version, f"{operation_id}:{new_version}",
                 event_digest, now),
            )
            connection.commit()
            return new_version
        except OperationConflict:
            if connection is not None:
                connection.rollback()
            raise
        except sqlite3.Error as exc:
            if connection is not None:
                connection.rollback()
            raise OperationJournalError("dispatch-intent transaction failed") from exc
        finally:
            if connection is not None:
                connection.close()

    def get_operation(self, operation_id: str) -> dict | None:
        connection = None
        try:
            connection = self._connect()
            row = connection.execute(
                """SELECT binding_json, state, version, created_at, updated_at
                   FROM protected_operations WHERE operation_id=?""",
                (operation_id,),
            ).fetchone()
            if row is None:
                return None
            return {
                "binding": json.loads(row[0]), "state": row[1], "version": row[2],
                "created_at": row[3], "updated_at": row[4],
            }
        except sqlite3.Error as exc:
            raise OperationJournalError("operation read failed") from exc
        finally:
            if connection is not None:
                connection.close()
