# Adversarial Review — Assurance State Registry and Transition Matrix 001

- **Reviewed artifact:** `proposals/SEI-ENG-ASSURANCE-STATE-REGISTRY-TRANSITION-MATRIX-001.md`
- **Source branch:** `main`
- **Source blob SHA:** `e26afcc49a0ecaee21ba89cf424c57a55127d5f3`
- **Schema proposal:** ASRTM 0.1
- **Review workspace:** `restart/memory-gate-preflight-001` in SEI-perposal
- **Review status:** Static design challenge; not adopted policy, executable conformance, or independently authenticated Wilbur review.
- **Method:** Document-level consistency review. No tests or implementation run.

## Executive disposition

ASRTM 0.1 has a sound central principle: assurance is a vector of separately owned state dimensions, and technical evaluation, claim disposition, incident closure, recovery, reliance authorization and enforcement must not be collapsed into one status. Its fail-closed treatment of unknown values, immutable event history, partial recovery and scope-bounded claims is directionally strong.

The current draft is **not yet a deterministic state-machine contract**. Several state vocabularies and transitions conflict internally, and some transitions collapse partial operational outcomes into complete states. A consumer could implement materially different behavior while still claiming conformance to the prose.

## Findings

### ASRTM-F01 — High: Evaluation state vocabulary is internally inconsistent

Section 3 lists evaluation values including CREATED, RUNNING, PASS, FAIL, BLOCKED, UNKNOWN, NOT_RUN and ABORTED. Section 4.1 adds DISPUTED and STALE while describing the same evaluation/claim-assessment result field. Section 6 E-01/E-02/E-03/E-04 uses only subsets of these values and does not define the complete transition relation, including whether NOT_RUN is an initial state or a result, whether DISPUTED is an evaluation result or claim disposition, and how a stale result is superseded.

**Required revision**
- Separate EvaluationExecutionState from EvaluationResult/Disposition.
- Define one authoritative enum for each owned object and identify whether values are terminal, retryable or derived.
- Provide a complete predecessor/successor table, including NOT_RUN, DISPUTED, STALE and ABORTED.
- State whether FAIL/BLOCKED/UNKNOWN can be re-evaluated only through a new immutable run.

**Acceptance cases**
- A consumer cannot accept DISPUTED or STALE as a valid evaluation PASS.
- NOT_RUN cannot be emitted as the result of a completed execution.
- Re-evaluation creates a new run/revision and preserves the previous result.

### ASRTM-F02 — High: Partial enforcement transition contains a logical contradiction

Section 6 X-05 says ENFORCED / PARTIALLY_ENFORCED requires every required enforcement point to be behavior-verified. A PARTIALLY_ENFORCED state necessarily means at least one required point is not verified, failed, unreachable or unknown. The same row therefore defines a partial state using a complete-population predicate.

**Required revision**
- Define the exact denominator for each enforcement order.
- ENFORCED requires all required points behavior-verified.
- PARTIALLY_ENFORCED requires at least one verified point and at least one unresolved/nonverified point, with explicit per-point dispositions.
- FAILED/UNKNOWN must preserve affected points and not erase successful partial enforcement.
- Define whether an order with zero required points is invalid or vacuously complete.

**Acceptance cases**
- One of three points verified yields PARTIALLY_ENFORCED, not ENFORCED.
- All three verified yields ENFORCED.
- One unreachable point prevents ENFORCED even if command acknowledgements exist for all points.
- Partial result remains visible after retry/reconciliation.

### ASRTM-F03 — High: Incident containment has no partial state despite explicit partial-enforcement model

The incident vocabulary in Section 3 includes CONTAINED but no PARTIALLY_CONTAINED or CONTAINMENT_UNKNOWN. Transition I-03 moves CONTAINMENT_PENDING to CONTAINED only when the required enforcement population is reconciled and behavior verified. Elsewhere, the registry explicitly permits PARTIALLY_ENFORCED and unknown/unreachable points. The incident lifecycle therefore lacks a lossless representation for a real partial containment outcome.

**Required revision**
- Add incident containment substates or keep containment exclusively in the restriction/enforcement object and define incident projection semantics.
- Do not let an incident become CONTAINED while any in-scope required point is unresolved unless an authorized bounded-scope decision explicitly narrows the incident perimeter.
- Distinguish containment of a bounded sub-scope from containment of the whole incident.

**Acceptance cases**
- Partial enforcement cannot project to whole-incident CONTAINED.
- A bounded containment decision preserves excluded/unreachable population and authority.
- Newly discovered in-scope point reopens or invalidates the relevant containment projection.

### ASRTM-F04 — High: Recovery transition graph omits blocked, unknown and retry/restart paths

The recovery state vocabulary includes many pending stages and terminal PARTIALLY_RECOVERED/ABORTED/COMPLETED. The transition matrix gives a linear R-01 through R-08 path but no explicit transitions when a stage is BLOCKED, UNKNOWN, DISPUTED, invalidated, or must be repeated after a dependency/policy change. There is also no clear route for a partial recovery that later continues, or for restarting from an earlier stage without mutating historical records.

**Required revision**
- Define recovery execution state separately from recovery disposition.
- Add explicit blocked/paused/aborted stage handling and resumption semantics.
- Define which upstream changes invalidate downstream stages and require a new recovery revision.
- Define continuation from PARTIALLY_RECOVERED without upgrading the old record in place.
- Specify whether ABORTED is terminal and how a new recovery attempt links to it.

**Acceptance cases**
- An unknown dependency prevents progression to evaluation/verification.
- A changed trust anchor invalidates affected completed stages and starts a new revision.
- A partial recovery can continue through a new linked recovery record without rewriting history.
- An aborted attempt cannot be silently resumed as if uninterrupted.

### ASRTM-F05 — Medium: Reliance expiry and suspension transitions are incomplete

The RA vocabulary includes PENDING, ACTIVE, SUSPENDED, REVOKED, EXPIRED and DENIED. A-04 defines ACTIVE -> EXPIRED, but does not state how a SUSPENDED authorization behaves when its validity interval ends. A-05 permits SUSPENDED/REVOKED/EXPIRED -> PENDING as a new RA revision, but without an explicit expiry transition, consumers may retain SUSPENDED indefinitely or infer expiry from wall-clock time without a recorded event.

**Required revision**
- Define whether expiry is a derived time predicate or an immutable lifecycle event.
- Define SUSPENDED -> EXPIRED and any DENIED terminal/reapplication path.
- Preserve the original suspension and expiry facts separately.
- Ensure expiry never releases a restriction or renews reliance.

### ASRTM-F06 — Medium: Unknown-enum compatibility rule is underspecified

Section 4.4 says preserve unknown raw values and project UNKNOWN/BLOCKED. Section 13 says a future schema must reject unknown mandatory enum values unless an explicit compatibility extension is adopted. The draft does not define who adopts an extension, how the extension is versioned, or how old consumers know whether a new value is safely ignorable versus mandatory.

**Required revision**
- Define schema evolution policy and extension authority.
- Require explicit criticality/requiredness metadata for every enum field.
- Define forward-compatible preservation versus rejection at the input boundary.
- Require old consumers to fail closed for unknown mandatory values while preserving raw records for later replay.
- Add compatibility test vectors across at least two schema versions.

### ASRTM-F07 — Medium: Event idempotency depends on an undefined canonical payload contract

The event envelope includes event IDs, schema IDs, payload digests and idempotency keys. Section 7 says identical canonical payloads are idempotent and the same ID with a different payload is a conflict, but no canonical serialization, digest domain separation, duplicate-key policy, normalization, or schema migration rule is specified here.

**Required revision**
- Bind the event digest to a versioned canonical serialization profile.
- Define UTF-8/normalization, field ordering, number representation, duplicate-key rejection and omitted/null semantics.
- Domain-separate event payload digests from evidence/artifact digests.
- Specify how schema-version upgrades preserve original bytes and compare semantically equivalent events.

### ASRTM-F08 — Medium: Source reconciliation is not revision-pinned

Section 2 lists many source proposals by title only. It does not record their exact revisions, blob hashes, status or authority level. Since the registry claims to map and not supersede them, an evolving source can silently change the meaning of the mapping.

**Required revision**
- Add a source manifest containing repository/page identity, exact commit/page revision, blob/content digest, retrieval time and source status.
- Distinguish Owner-adopted normative source from proposal-only source and unverified documentary source.
- Define impact review when any mapped source changes.
- Avoid implying that cross-proposal consistency has been established from titles alone.

### ASRTM-F09 — Medium: Composite display labels risk becoming accidental authority

The proposal says a headline status is a derived display label, not a replacement for the vector. It does not define the consumer contract that prevents downstream tools or dashboards from treating the label as authoritative, nor how the display label is derived when multiple blockers coexist.

**Required revision**
- Require machine-readable source dimension references and derivation version on every aggregate label.
- Preserve the complete blocker set and unresolved population in API output.
- Prohibit action authorization from a display label alone.
- Define deterministic precedence for display only, explicitly non-authoritative.

## Positive findings retained

1. The registry rejects the false implication from Evaluation PASS to claim approval or reliance.
2. It correctly separates claim lifecycle, incident lifecycle, recovery, governance decision, RA and enforcement.
3. It treats evidence validity as proposition-specific.
4. It preserves unknown states and prohibits silent coercion to PASS/ACTIVE/CLOSED.
5. It models partial recovery and enforcement population explicitly, although the transition matrix needs correction.
6. It recognizes that graph integrity does not prove graph population completeness.
7. It distinguishes historical then-view from current now-view.
8. It avoids claiming that a hash proves source authenticity, completeness or semantic sufficiency.

## Required revision order

1. Resolve F01–F04: make evaluation, enforcement, incident and recovery state graphs internally consistent and complete.
2. Resolve F05–F07: close RA expiry, enum compatibility and canonical event identity.
3. Resolve F08: pin source revisions and authority status.
4. Resolve F09: define non-authoritative aggregate projections and downstream restrictions.

## Status and limitations

- Reviewed exact SEI-perposal main-branch source blob SHA recorded above.
- Review artifact is recorded only in the Owner-authorized SEI-perposal restart branch.
- Static review only; no tests or implementation.
- No active jointly qualified engineering Task established by the latest task-state snapshot.
- Memory Gate C6 Owner decision remains unresolved; operational entry remains blocked.
- No independent Wilbur review or bilateral agreement is claimed.
- Canonical SEI, Shouter, Odin, Hooker and connected application repositories/runtimes remain untouched.
