"""Tests for the single-host atomic replay-store reference implementation."""
import multiprocessing
import sqlite3
import tempfile
import threading
import unittest
from pathlib import Path

from replay_store import ReplayStoreError, SQLiteReplayStore



def _consume_in_process(database_path, barrier, queue):
    try:
        barrier.wait(timeout=10)
        result = SQLiteReplayStore(database_path, timeout_seconds=2).consume_once(
            issuer="issuer-process", token_id="process-race", expires_at=500, now=100
        )
        queue.put(("ok", result))
    except Exception as exc:
        queue.put(("error", type(exc).__name__ + ": " + str(exc)))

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

    def test_independent_processes_have_exactly_one_consumer(self):
        context = multiprocessing.get_context("fork")
        barrier = context.Barrier(6)
        queue = context.Queue()
        processes = [
            context.Process(target=_consume_in_process, args=(self.db, barrier, queue))
            for _ in range(6)
        ]
        for process in processes:
            process.start()
        for process in processes:
            process.join(timeout=15)
        self.assertTrue(all(not process.is_alive() for process in processes))
        self.assertTrue(all(process.exitcode == 0 for process in processes))
        outcomes = [queue.get(timeout=2) for _ in processes]
        self.assertFalse([item for item in outcomes if item[0] == "error"], outcomes)
        self.assertEqual(sum(item == ("ok", True) for item in outcomes), 1)
        self.assertEqual(sum(item == ("ok", False) for item in outcomes), 5)

    def test_sqlite_busy_lock_fails_closed_with_configured_timeout(self):
        holder = sqlite3.connect(self.db, isolation_level=None)
        holder.execute("BEGIN IMMEDIATE")
        busy_store = SQLiteReplayStore(self.db, timeout_seconds=0.01)
        try:
            with self.assertRaises(ReplayStoreError):
                busy_store.consume_once(
                    issuer="issuer-A", token_id="busy-token", expires_at=200, now=100
                )
        finally:
            holder.rollback()
            holder.close()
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
