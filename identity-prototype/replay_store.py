"""TEST-ONLY SQLite one-time assertion consumption primitive.

This is a single-host reference implementation, not a distributed replay service.
"""
from __future__ import annotations

import sqlite3
import time
from pathlib import Path


class ReplayStoreError(RuntimeError):
    """Replay state could not be safely checked or persisted."""


class SQLiteReplayStore:
    """Atomically consume (issuer, jti) once using a SQLite uniqueness constraint.

    Each operation opens its own connection and obtains a RESERVED write lock before
    pruning expired entries or inserting. Any storage/locking failure raises rather
    than granting access. Use a durable local path; do not use ':memory:' with this
    per-operation connection model.
    """

    def __init__(self, database_path: str, *, timeout_seconds: float = 5.0):
        if database_path == ":memory:":
            raise ValueError("use a durable database path")
        self.path = str(Path(database_path))
        self.timeout_seconds = timeout_seconds
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(
            self.path, timeout=self.timeout_seconds, isolation_level=None
        )
        connection.execute("PRAGMA busy_timeout = ?", (max(0, int(self.timeout_seconds * 1000)),))
        return connection

    def _initialize(self) -> None:
        connection = None
        try:
            connection = self._connect()
            connection.execute("""
                CREATE TABLE IF NOT EXISTS consumed_assertions (
                    issuer TEXT NOT NULL,
                    token_id TEXT NOT NULL,
                    expires_at INTEGER NOT NULL,
                    consumed_at INTEGER NOT NULL,
                    PRIMARY KEY (issuer, token_id)
                )
            """)
        except sqlite3.Error as exc:
            raise ReplayStoreError("could not initialize replay store") from exc
        finally:
            if connection is not None:
                connection.close()

    def consume_once(
        self,
        *,
        issuer: str,
        token_id: str,
        expires_at: int,
        now: int | None = None,
        clock_skew_seconds: int = 30,
    ) -> bool:
        """Return True only for the first durable consumption; otherwise False.

        Caller must first fully verify signature, issuer, audience, assignment,
        action scope, snapshot, and temporal claims. The cleanup threshold mirrors
        the verifier's expiration grace: rows are retained until exp <= now - skew.
        """
        if not issuer or not token_id:
            raise ValueError("issuer and token_id are required")
        if type(expires_at) is not int or type(clock_skew_seconds) is not int:
            raise ValueError("expiry and clock skew must be integers")
        if clock_skew_seconds < 0:
            raise ValueError("clock skew cannot be negative")
        current = int(time.time()) if now is None else now
        if type(current) is not int:
            raise ValueError("now must be an integer")
        if expires_at <= current - clock_skew_seconds:
            return False

        connection = None
        try:
            connection = self._connect()
            connection.execute("BEGIN IMMEDIATE")
            connection.execute(
                "DELETE FROM consumed_assertions WHERE expires_at <= ?",
                (current - clock_skew_seconds,),
            )
            connection.execute(
                """INSERT INTO consumed_assertions
                   (issuer, token_id, expires_at, consumed_at)
                   VALUES (?, ?, ?, ?)""",
                (issuer, token_id, expires_at, current),
            )
            connection.commit()
            return True
        except sqlite3.IntegrityError:
            if connection is not None:
                connection.rollback()
            return False
        except sqlite3.Error as exc:
            if connection is not None:
                connection.rollback()
            raise ReplayStoreError("replay check failed closed") from exc
        finally:
            if connection is not None:
                connection.close()
