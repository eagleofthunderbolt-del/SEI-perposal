"""Tests for atomic local operation + JTI journal prototype."""
import tempfile
import threading
import unittest
from pathlib import Path

from operation_journal import OperationConflict, SQLiteOperationJournal


class OperationJournalTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = str(Path(self.tmp.name) / "operations.sqlite3")
        self.journal = SQLiteOperationJournal(self.path)
        self.args = dict(
            operation_id="op-1", issuer="issuer-A", token_id="jti-1",
            assertion_digest="sha256:assertion", subject="workload-1",
            agent_id="agent-1", audience="sei-fixture",
            actions=("proposal.write",), expires_at=200,
            task_id="task-1", task_version="7", role="proposal-author",
            policy_version="3",
            snapshot_commit="abc123", snapshot_tree="tree456",
            action="proposal.write", resource="repo/path",
            payload_digest="sha256:payload", now=100,
        )

    def tearDown(self):
        self.tmp.cleanup()

    def test_new_operation_and_jti_commit_together(self):
        self.assertEqual(self.journal.authorize_verified(**self.args), "AUTHORIZED")
        row = self.journal.get_operation("op-1")
        self.assertEqual(row["state"], "AUTHORIZED")
        self.assertEqual(row["version"], 1)

    def test_identical_retry_returns_existing_not_new_permission(self):
        self.journal.authorize_verified(**self.args)
        self.assertEqual(self.journal.authorize_verified(**self.args), "EXISTING")

    def test_same_operation_id_changed_binding_conflicts(self):
        self.journal.authorize_verified(**self.args)
        changed = dict(self.args, payload_digest="sha256:changed")
        with self.assertRaises(OperationConflict):
            self.journal.authorize_verified(**changed)

    def test_same_jti_cannot_authorize_second_operation(self):
        self.journal.authorize_verified(**self.args)
        changed = dict(self.args, operation_id="op-2")
        with self.assertRaises(OperationConflict):
            self.journal.authorize_verified(**changed)
        self.assertIsNone(self.journal.get_operation("op-2"))

    def test_dispatch_intent_is_compare_and_set(self):
        self.journal.authorize_verified(**self.args)
        self.assertEqual(self.journal.record_dispatch_intent(
            operation_id="op-1", expected_version=1, now=101
        ), 2)
        self.assertEqual(self.journal.get_operation("op-1")["state"], "DISPATCH_INTENT")

    def test_stale_version_cannot_transition(self):
        self.journal.authorize_verified(**self.args)
        with self.assertRaises(OperationConflict):
            self.journal.record_dispatch_intent(
                operation_id="op-1", expected_version=0, now=101
            )

    def test_concurrent_same_operation_has_one_authorized_commit(self):
        barrier = threading.Barrier(6)
        outcomes, errors = [], []
        lock = threading.Lock()

        def run():
            try:
                barrier.wait()
                result = SQLiteOperationJournal(self.path).authorize_verified(**self.args)
                with lock:
                    outcomes.append(result)
            except Exception as exc:
                with lock:
                    errors.append(exc)

        threads = [threading.Thread(target=run) for _ in range(6)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=10)
        self.assertFalse(errors, errors)
        self.assertTrue(all(not t.is_alive() for t in threads))
        self.assertEqual(outcomes.count("AUTHORIZED"), 1)
        self.assertEqual(outcomes.count("EXISTING"), 5)

    def test_failure_after_jti_insert_rolls_back_both_records(self):
        import sqlite3
        connection = sqlite3.connect(self.path)
        connection.execute("""
            CREATE TRIGGER fail_operation_insert
            BEFORE INSERT ON protected_operations
            BEGIN SELECT RAISE(ABORT, 'injected transaction failure'); END;
        """)
        connection.commit()
        connection.close()

        with self.assertRaises(OperationConflict):
            self.journal.authorize_verified(**self.args)
        self.assertIsNone(self.journal.get_operation("op-1"))

        connection = sqlite3.connect(self.path)
        connection.execute("DROP TRIGGER fail_operation_insert")
        connection.commit()
        connection.close()

        # If the first JTI insert had survived, this retry would conflict.
        self.assertEqual(self.journal.authorize_verified(**self.args), "AUTHORIZED")

    def test_invalid_path_fails_closed(self):
        bad = SQLiteOperationJournal(self.path)
        bad.path = str(Path(self.tmp.name) / "missing" / "db.sqlite")
        with self.assertRaises(Exception):
            bad.authorize_verified(**self.args)


if __name__ == "__main__":
    unittest.main()
