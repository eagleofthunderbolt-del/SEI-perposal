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
- Audience, independently authenticated workload subject, agent, task, role, action, and immutable snapshot binding.
- Expiry, not-before, future-issued, maximum lifetime, and revocation checks.
- Duplicate JSON member rejection and payload tampering.

## What it does not establish

- The fixture private key is embedded in the test source and is intentionally public. It is not suitable for any real deployment.
- The fixture identity strings are synthetic and do not authenticate Orville, Wilbur, GitHub Actions, or any ChatGPT runtime.
- The trusted issuer map and all expected values (including the workload subject resolved by the host) are supplied by the caller. The verifier compares the signed `sub` claim with that expected subject, but does not authenticate the caller or retrieve assignments.
- There is no key rotation service, online revocation service, production audit authority, host attestation, or canonical Memory Gate invocation. Local single-host SQLite replay consumption and operation/JTI atomic persistence are implemented only as synthetic reference primitives; they do not establish distributed or production replay safety.
- A passing test means only that this isolated verifier behaves as expected against its synthetic fixtures. It is not a positive SEI Gate result.

A production integration must replace fixture keys with a real trust root, obtain expectations from an independently authenticated host/broker, enforce replay prevention atomically, and undergo separate security review.

## Atomic replay-consumption prototype

`replay_store.py` adds a single-host SQLite reference primitive. After the caller has fully verified an assertion, it atomically consumes the pair `(issuer, jti)` using `BEGIN IMMEDIATE` and a database uniqueness constraint. Concurrent attempts are serialized; only one can win. Storage/locking errors raise and must be treated as denial.

`test_replay_store.py` covers first-use success, duplicate rejection, issuer scoping, expiration-grace cleanup, eight concurrent consumers, invalid storage path fail-closed behavior, and rejection of an in-memory database. The combined suite's current test count and runtime evidence are recorded in the final CI evidence paragraph below; do not infer a test count from this earlier section.

### Limits and integration semantics

- This is a single-host local SQLite prototype, not a distributed replay service. Do not share the database across hosts or assume network-filesystem locking semantics.
- The database path, filesystem permissions, backups, restore behavior, disk-full behavior, and host compromise remain deployment trust concerns.
- Consumption is an at-most-once authorization gate, not exactly-once action execution. If the process crashes after consuming the assertion but before performing the protected action, the assertion remains spent; recovery requires a newly issued assertion or a separately designed durable operation protocol.
- Call only after all signature, issuer, audience, assignment, action, and snapshot checks pass, and immediately before the protected action. Never consume before validation, and never continue if consumption fails.
- Expired rows are pruned only after the verifier's expiration grace. This is bounded cleanup, not a revocation service.
- No production key, identity, host attestation, distributed consensus, or canonical SEI Gate is supplied.


## Verify-then-consume adapter

`authorization_gate.py` exposes two deliberately distinct TEST-ONLY paths. `consume_verified_assertion()` is replay-only: it verifies the signed context and consumes `(issuer, jti)`, but it is not sufficient evidence that a protected operation was durably journaled. It must not be treated as the full protected-operation authorization path.

`authorize_protected_operation()` is the composed path. It verifies the token, derives the assertion digest and immutable identity/task/role/snapshot/action claims from the verifier result, then passes that result and trusted-control-plane operation bindings to `SQLiteOperationJournal.authorize_verified()`. The journal commits the operation record, JTI consumption and initial event in one SQLite transaction. It performs no separate replay-store write first. `AUTHORIZED` means a new local transaction committed; `EXISTING` means an identical retry and is not permission to dispatch again. Neither result authorizes external dispatch or establishes a real caller identity; all verifier expectations and operation/policy/resource/payload bindings remain explicit trusted-control-plane inputs.

`test_authorization_gate.py` covers the replay-only helper and the composed path, including invalid context, idempotent retry and injected journal failure proving the operation and JTI roll back together. The replay-only helper is explicitly not a substitute for the composed path.

## Protected operation journal prototype

`operation_journal.py` and `test_operation_journal.py` provide a single-host SQLite reference for atomically binding an immutable operation record and consuming its assertion JTI in one transaction. It has no external dispatch capability. The suite tests same-operation retries, immutable binding conflicts, same-JTI cross-operation rejection, compare-and-set dispatch-intent transition, concurrent duplicate requests, storage failure, and injected rollback after the JTI insert.

The combined synthetic suite contains 50 tests, including process-level replay/journal races, configured SQLite busy-lock denial, injected operation/JTI rollback and close/reopen persistence checks. CI run `51299546165` (run #66) tested this README-correction head `a5514741641e0a7b7013af03182fd56f1246d857` and passed all 49 tests with Python 3.12.16 and SQLite 3.46.1. This prototype does not authenticate its caller or prove any external action occurred. The subject-binding change was tested at exact head `7cc9bd774700a870fbeb61e2cf025ecb5d29e3fd` by CI run #73 (`51357360333`), which passed all 50 tests with Python 3.12.16 and SQLite 3.46.1.
