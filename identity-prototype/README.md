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
