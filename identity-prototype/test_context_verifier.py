"""Synthetic conformance tests. Keys and principals are fixtures, never production trust."""
import base64
import json
import unittest

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from context_verifier import ContextDenied, verify_context

NOW = 1_800_000_000
ISSUER = "https://fixture.invalid"
AUDIENCE = "sei-memory-gate-fixture"
AGENT = "orville-fixture"
TASK = "SEIP-RESTART-001"
ROLE = "implementer"
COMMIT = "a" * 40
TREE = "b" * 40
SEED = bytes.fromhex("9f" * 32)  # public test vector only; never deploy or reuse.


def b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def token_for(**changes) -> str:
    private = Ed25519PrivateKey.from_private_bytes(SEED)
    header = {"alg": "EdDSA", "kid": "fixture-key-1", "typ": "JWT"}
    claims = {
        "iss": ISSUER, "aud": AUDIENCE, "sub": "fixture-workload",
        "agent_id": AGENT, "task_id": TASK, "role": ROLE,
        "snapshot_commit": COMMIT, "snapshot_tree": TREE,
        "actions": ["proposal.write", "proposal.test"],
        "iat": NOW - 5, "nbf": NOW - 5, "exp": NOW + 120,
        "jti": "fixture-token-001",
    }
    claims.update(changes)
    signing_input = b64(json.dumps(header, separators=(",", ":")).encode()) + "." + b64(
        json.dumps(claims, separators=(",", ":")).encode()
    )
    signature = private.sign(signing_input.encode("ascii"))
    return signing_input + "." + b64(signature)


PUBLIC = Ed25519PrivateKey.from_private_bytes(SEED).public_key()
TRUST = {ISSUER: {"fixture-key-1": PUBLIC}}


def verify(token: str, **kwargs):
    args = dict(
        trusted_issuers=TRUST, expected_audience=AUDIENCE,
        expected_subject="fixture-workload", expected_task_id=TASK, expected_role=ROLE, expected_agent_id=AGENT,
        expected_commit=COMMIT, expected_tree=TREE,
        required_action="proposal.write", now=NOW,
    )
    args.update(kwargs)
    return verify_context(token, **args)


class ContextVerifierTests(unittest.TestCase):
    def test_valid_fixture_assertion(self):
        result = verify(token_for())
        self.assertEqual(result.agent_id, AGENT)
        self.assertEqual(result.task_id, TASK)
        self.assertIn("proposal.write", result.actions)

    def test_wrong_audience(self):
        with self.assertRaises(ContextDenied):
            verify(token_for(), expected_audience="other")

    def test_subject_must_match_independently_authenticated_workload(self):
        with self.assertRaises(ContextDenied):
            verify(token_for(), expected_subject="different-workload")

    def test_wrong_agent(self):
        with self.assertRaises(ContextDenied):
            verify(token_for(), expected_agent_id="wilbur-fixture")

    def test_wrong_task(self):
        with self.assertRaises(ContextDenied):
            verify(token_for(), expected_task_id="OTHER-TASK")

    def test_wrong_role(self):
        with self.assertRaises(ContextDenied):
            verify(token_for(), expected_role="reviewer")

    def test_wrong_snapshot_commit(self):
        with self.assertRaises(ContextDenied):
            verify(token_for(), expected_commit="c" * 40)

    def test_wrong_snapshot_tree(self):
        with self.assertRaises(ContextDenied):
            verify(token_for(), expected_tree="d" * 40)

    def test_action_not_authorized(self):
        with self.assertRaises(ContextDenied):
            verify(token_for(), required_action="canonical.write")

    def test_revoked_jti(self):
        with self.assertRaises(ContextDenied):
            verify(token_for(), revoked_token_ids=frozenset({"fixture-token-001"}))

    def test_expired(self):
        with self.assertRaises(ContextDenied):
            verify(token_for(exp=NOW - 100))

    def test_future_issued(self):
        with self.assertRaises(ContextDenied):
            verify(token_for(iat=NOW + 100, nbf=NOW + 100, exp=NOW + 200))

    def test_modified_payload_signature_fails(self):
        original = token_for()
        header, payload, signature = original.split(".")
        claims = json.loads(base64.urlsafe_b64decode(payload + "==="))
        claims["agent_id"] = "wilbur-fixture"
        changed = b64(json.dumps(claims, separators=(",", ":")).encode())
        with self.assertRaises(ContextDenied):
            verify(header + "." + changed + "." + signature)

    def test_untrusted_issuer(self):
        with self.assertRaises(ContextDenied):
            verify(token_for(iss="https://attacker.invalid"))

    def test_unknown_key(self):
        with self.assertRaises(ContextDenied):
            verify(token_for(), trusted_issuers={ISSUER: {}})

    def test_malformed_token(self):
        with self.assertRaises(ContextDenied):
            verify("not.a.valid.context.token")

    def test_duplicate_json_member(self):
        private = Ed25519PrivateKey.from_private_bytes(SEED)
        h = b64(b'{"alg":"EdDSA","kid":"fixture-key-1","typ":"JWT"}')
        p = b64(b'{"iss":"https://fixture.invalid","iss":"https://fixture.invalid"}')
        signed = h + "." + p
        malformed = signed + "." + b64(private.sign(signed.encode()))
        with self.assertRaises(ContextDenied):
            verify(malformed)

    def test_duplicate_action_scope_rejected(self):
        with self.assertRaises(ContextDenied):
            verify(token_for(actions=["proposal.write", "proposal.write"]))

    def test_excessive_lifetime_rejected(self):
        with self.assertRaises(ContextDenied):
            verify(token_for(exp=NOW + 3600))

    def test_not_before_after_expiry_rejected(self):
        with self.assertRaises(ContextDenied):
            verify(token_for(nbf=NOW + 20, exp=NOW + 10))
    

if __name__ == "__main__":
    unittest.main()
