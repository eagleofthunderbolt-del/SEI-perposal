"""Synthetic tests for verify-before-consume ordering and one-time authorization."""
import tempfile
import unittest
from pathlib import Path

from authorization_gate import (
    ReplayDenied, authorize_protected_operation, consume_verified_assertion,
)
from operation_journal import OperationConflict, SQLiteOperationJournal
from replay_store import SQLiteReplayStore
from test_context_verifier import (
    AGENT, AUDIENCE, COMMIT, ISSUER, NOW, PUBLIC, ROLE, TASK, TREE, TRUST, token_for
)


class AuthorizationGateTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.store = SQLiteReplayStore(str(Path(self.tempdir.name) / "gate.sqlite3"))
        self.kwargs = dict(
            trusted_issuers=TRUST,
            expected_audience=AUDIENCE,
            expected_subject="fixture-workload",
            expected_task_id=TASK,
            expected_role=ROLE,
            expected_agent_id=AGENT,
            expected_commit=COMMIT,
            expected_tree=TREE,
            required_action="proposal.write",
            now=NOW,
        )

    def tearDown(self):
        self.tempdir.cleanup()

    def authorize(self, token):
        return consume_verified_assertion(
            token, replay_store=self.store, verifier_kwargs=self.kwargs, now=NOW
        )

    def test_valid_assertion_is_verified_then_consumed(self):
        result = self.authorize(token_for())
        self.assertEqual(result.issuer, ISSUER)
        self.assertEqual(result.token_id, "fixture-token-001")

    def test_same_assertion_cannot_authorize_twice(self):
        token = token_for()
        self.authorize(token)
        with self.assertRaises(ReplayDenied):
            self.authorize(token)

    def test_invalid_signature_or_claims_do_not_consume(self):
        token = token_for(agent_id="other-agent")
        with self.assertRaises(ValueError):
            self.authorize(token)
        valid = token_for()
        self.assertEqual(self.authorize(valid).agent_id, AGENT)

    def authorize_operation(self, journal, token=None, operation_id="op-fixture-1"):
        return authorize_protected_operation(
            token or token_for(),
            journal=journal,
            operation_id=operation_id,
            task_version="7",
            policy_version="policy-3",
            resource="proposal/decision.md",
            payload_digest="sha256:payload-fixture",
            verifier_kwargs=self.kwargs,
            now=NOW,
        )

    def test_verified_context_and_jti_commit_in_one_operation_journal(self):
        journal = SQLiteOperationJournal(str(Path(self.tempdir.name) / "operations.sqlite3"))
        context, outcome = self.authorize_operation(journal)
        self.assertEqual(outcome, "AUTHORIZED")
        self.assertEqual(context.agent_id, AGENT)
        operation = journal.get_operation("op-fixture-1")
        self.assertEqual(operation["state"], "AUTHORIZED")
        self.assertEqual(operation["binding"]["agent_id"], AGENT)
        self.assertEqual(operation["binding"]["subject"], "fixture-workload")
        self.assertEqual(operation["binding"]["actions"], ["proposal.write", "proposal.test"])
        self.assertEqual(operation["binding"]["expires_at"], NOW + 120)

    def test_identical_integrated_retry_is_existing_not_new_authorization(self):
        journal = SQLiteOperationJournal(str(Path(self.tempdir.name) / "operations.sqlite3"))
        self.assertEqual(self.authorize_operation(journal)[1], "AUTHORIZED")
        self.assertEqual(self.authorize_operation(journal)[1], "EXISTING")

    def test_journal_failure_rolls_back_operation_and_jti_without_returning_context(self):
        import sqlite3
        path = str(Path(self.tempdir.name) / "operations.sqlite3")
        journal = SQLiteOperationJournal(path)
        connection = sqlite3.connect(path)
        connection.execute("""
            CREATE TRIGGER fail_protected_operation
            BEFORE INSERT ON protected_operations
            BEGIN SELECT RAISE(ABORT, 'injected operation commit failure'); END;
        """)
        connection.commit()
        connection.close()

        with self.assertRaises(OperationConflict):
            self.authorize_operation(journal)
        self.assertIsNone(journal.get_operation("op-fixture-1"))

        connection = sqlite3.connect(path)
        consumed = connection.execute(
            "SELECT COUNT(*) FROM operation_jti WHERE issuer=? AND token_id=?",
            (ISSUER, "fixture-token-001"),
        ).fetchone()[0]
        self.assertEqual(consumed, 0)
        connection.execute("DROP TRIGGER fail_protected_operation")
        connection.commit()
        connection.close()

        self.assertEqual(self.authorize_operation(journal)[1], "AUTHORIZED")

    def test_invalid_context_never_reaches_operation_journal(self):
        journal = SQLiteOperationJournal(str(Path(self.tempdir.name) / "operations.sqlite3"))
        with self.assertRaises(ValueError):
            self.authorize_operation(journal, token_for(agent_id="other-agent"))
        self.assertIsNone(journal.get_operation("op-fixture-1"))

    def test_unavailable_replay_store_never_returns_context(self):
        bad_store = SQLiteReplayStore(str(Path(self.tempdir.name) / "ok.sqlite3"))
        bad_store.path = str(Path(self.tempdir.name) / "missing" / "bad.sqlite3")
        with self.assertRaises(Exception):
            consume_verified_assertion(
                token_for(), replay_store=bad_store,
                verifier_kwargs=self.kwargs, now=NOW
            )


if __name__ == "__main__":
    unittest.main()
