"""Synthetic tests for verify-before-consume ordering and one-time authorization."""
import tempfile
import unittest
from pathlib import Path

from authorization_gate import ReplayDenied, authorize_once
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
        return authorize_once(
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

    def test_unavailable_replay_store_never_returns_context(self):
        bad_store = SQLiteReplayStore(str(Path(self.tempdir.name) / "ok.sqlite3"))
        bad_store.path = str(Path(self.tempdir.name) / "missing" / "bad.sqlite3")
        with self.assertRaises(Exception):
            authorize_once(
                token_for(), replay_store=bad_store,
                verifier_kwargs=self.kwargs, now=NOW
            )


if __name__ == "__main__":
    unittest.main()
