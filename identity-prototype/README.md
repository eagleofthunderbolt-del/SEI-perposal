# Trusted Context Verifier Prototype

**Classification: TEST-ONLY / SYNTHETIC / NOT A TRUST PROVIDER**

This small prototype exercises signature and claim validation for the proposed trusted-context envelope. It is deliberately isolated from canonical SEI and does not invoke the Memory Gate or authorize repository actions.

## Run

```sh
python -m pip install -r requirements-test.txt
python -m unittest -v
```

## What it tests

- Ed25519 signature verification with a fixed synthetic fixture key.
- Trusted issuer and key-ID allowlisting.
- Audience, agent, task, role, action, and immutable snapshot binding.
- Expiry, not-before, future-issued, maximum lifetime, and revocation checks.
- Duplicate JSON member rejection and payload tampering.

## What it does not establish

- The fixture private key is embedded in the test source and is intentionally public. It is not suitable for any real deployment.
- The fixture identity strings are synthetic and do not authenticate Orville, Wilbur, GitHub Actions, or any ChatGPT runtime.
- The trusted issuer map and all expected values are supplied by the caller. This code does not authenticate that caller or retrieve assignments.
- There is no key rotation service, online revocation, atomic one-time token consumption, durable audit log, host attestation, or canonical Memory Gate invocation.
- A passing test means only that this isolated verifier behaves as expected against its synthetic fixtures. It is not a positive SEI Gate result.

A production integration must replace fixture keys with a real trust root, obtain expectations from an independently authenticated host/broker, enforce replay prevention atomically, and undergo separate security review.

## Atomic replay-consumption prototype

`replay_store.py` adds a single-host SQLite reference primitive. After the caller has fully verified an assertion, it atomically consumes the pair `(issuer, jti)` using `BEGIN IMMEDIATE` and a database uniqueness constraint. Concurrent attempts are serialized; only one can win. Storage/locking errors raise and must be treated as denial.

`test_replay_store.py` covers first-use success, duplicate rejection, issuer scoping, expiration-grace cleanup, eight concurrent consumers, invalid storage path fail-closed behavior, and rejection of an in-memory database. The combined test suite currently contains 27 tests.

### Limits and integration semantics

- This is a single-host local SQLite prototype, not a distributed replay service. Do not share the database across hosts or assume network-filesystem locking semantics.
- The database path, filesystem permissions, backups, restore behavior, disk-full behavior, and host compromise remain deployment trust concerns.
- Consumption is an at-most-once authorization gate, not exactly-once action execution. If the process crashes after consuming the assertion but before performing the protected action, the assertion remains spent; recovery requires a newly issued assertion or a separately designed durable operation protocol.
- Call only after all signature, issuer, audience, assignment, action, and snapshot checks pass, and immediately before the protected action. Never consume before validation, and never continue if consumption fails.
- Expired rows are pruned only after the verifier's expiration grace. This is bounded cleanup, not a revocation service.
- No production key, identity, host attestation, distributed consensus, or canonical SEI Gate is supplied.


## Verify-then-consume adapter

`authorization_gate.py` adds a small test-only adapter that calls the signed-context verifier first, then consumes the returned verified `(issuer, jti)` in the replay store. It never accepts a caller-supplied issuer or token ID separately from the verified context. It uses one effective timestamp for both checks, and it returns a context only after successful consumption. A duplicate is denied; replay-store errors propagate as denial conditions.

`test_authorization_gate.py` covers valid verify-then-consume, duplicate assertion denial, invalid claims not consuming a token, and replay-store unavailability. This adapter does not authenticate its caller or source the verifier's expected values. Those remain explicit trusted-control-plane inputs, which the prototype does not provide.

## Protected operation journal prototype

`operation_journal.py` and `test_operation_journal.py` provide a single-host SQLite reference for atomically binding an immutable operation record and consuming its assertion JTI in one transaction. It has no external dispatch capability. The suite tests same-operation retries, immutable binding conflicts, same-JTI cross-operation rejection, compare-and-set dispatch-intent transition, concurrent duplicate requests, storage failure, and injected rollback after the JTI insert.

The combined synthetic suite now contains 40 tests. See the trusted-context bootstrap proposal for CI run IDs and limitations. This prototype does not authenticate its caller or prove any external action occurred.
