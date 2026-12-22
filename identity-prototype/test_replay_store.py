"""Tests for the single-host atomic replay-store reference implementation."""
import tempfile
import threading
import unittest
from pathlib import Path

from replay_store import ReplayStoreError, SQLiteReplayStore


class ReplayStoreTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.db = str(Path(self.tempdir.name) / "replay.sqlite3")
        self.store = SQLiteReplayStore(self.db)

    def tearDown(self):
        self.tempdir.cleanup()

    def test_first_consumption_succeeds(self):
        self.assertTrue(self.store.consume_once(
            issuer="issuer-A", token_id="token-1", expires_at=200, now=100
        ))

    def test_second_consumption_is_rejected(self):
        args = dict(issuer="issuer-A", token_id="token-1", expires_at=200, now=100)
        self.assertTrue(self.store.consume_once(**args))
        self.assertFalse(self.store.consume_once(**args))

    def test_same_jti_from_different_issuer_is_distinct(self):
        self.assertTrue(self.store.consume_once(
            issuer="issuer-A", token_id="same-jti", expires_at=200, now=100
        ))
        self.assertTrue(self.store.consume_once(
            issuer="issuer-B", token_id="same-jti", expires_at=200, now=100
        ))

    def test_expired_token_cannot_be_consumed(self):
        self.assertFalse(self.store.consume_once(
            issuer="issuer-A", token_id="expired", expires_at=69,
            now=100, clock_skew_seconds=30
        ))

    def test_expired_rows_are_pruned_after_verifier_grace(self):
        args = dict(issuer="issuer-A", token_id="token-1", expires_at=200, now=100)
        self.assertTrue(self.store.consume_once(**args))
        # At now=231, exp=200 is beyond the 30-second acceptance grace.
        self.assertTrue(self.store.consume_once(
            issuer="issuer-A", token_id="token-2", expires_at=400, now=231
        ))
        self.assertTrue(self.store.consume_once(
            issuer="issuer-A", token_id="token-1", expires_at=400, now=231
        ))

    def test_concurrent_consumers_have_exactly_one_winner(self):
        barrier = threading.Barrier(8)
        results = []
        errors = []
        lock = threading.Lock()

        def consume():
            try:
                barrier.wait()
                result = SQLiteReplayStore(self.db).consume_once(
                    issuer="issuer-A", token_id="racing-token",
                    expires_at=500, now=100
                )
                with lock:
                    results.append(result)
            except Exception as exc:
                with lock:
                    errors.append(exc)

        threads = [threading.Thread(target=consume) for _ in range(8)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=10)

        self.assertFalse(errors, errors)
        self.assertTrue(all(not thread.is_alive() for thread in threads))
        self.assertEqual(results.count(True), 1)
        self.assertEqual(results.count(False), 7)

    def test_storage_failure_raises_not_grants(self):
        bad_store = SQLiteReplayStore(self.db)
        bad_store.path = str(Path(self.tempdir.name) / "missing" / "db.sqlite")
        with self.assertRaises(ReplayStoreError):
            bad_store.consume_once(
                issuer="issuer-A", token_id="fail-closed",
                expires_at=200, now=100
            )

    def test_memory_database_is_rejected(self):
        with self.assertRaises(ValueError):
            SQLiteReplayStore(":memory:")


if __name__ == "__main__":
    unittest.main()
