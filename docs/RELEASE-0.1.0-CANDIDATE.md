# `.resp 0.1.0` Candidate

**Candidate label:** `0.1.0-draft`  
**Lifecycle:** candidate pending steward and reference-implementation review  
**Compatibility status:** candidate compatibility only; not a final wire-compatibility commitment

This candidate consolidates the completed Cadence, Execution Envelope, Agent
Cert, 5V, ZeroClaw, 6W, and cross-repository compatibility work. Native
repositories remain authoritative. `.resp` describes their records and
provenance; it does not authorize, certify, execute, audit, or mutate them.

## Normative primitive evidence

| Primitive | Candidate evidence | Implementation feedback |
|---|---|---|
| Core accountable record and provenance boundary | `schemas/core-envelope.schema.json`; `examples/core-envelope.valid.json`; `conformance/hard-cases.json` | Cadence record map preserves native Decisions, Work Items, admissions, outcomes, and source references |
| Acquisition and negative provenance | `schemas/acquisition-profile.schema.json`; acquisition valid/invalid/no-result fixtures | Cadence PREP packets preserve source hashes, freshness, purpose, authority, and evidence gaps |
| Reliance and correction | `schemas/reliance-event.schema.json`; `schemas/dispute-case.schema.json`; reliance fixtures | Cadence reliance planner creates review tasks without automatic reversal |
| Retention and durable meaning | `schemas/retention-record.schema.json`; retention fixtures | Cadence retention review separates raw expiration from durable meaning and honors legal holds |
| Bounded execution | `schemas/execution-envelope.schema.json`; valid and no-authorization fixtures | Agent Cert, 5V, and ZeroClaw remain separate authority boundaries; non-granted authorization cannot validate |
| Outcome and audit provenance | 6W `schemas/outcome_envelope.schema.json` and `tools/export_outcome_envelope.py` | Outcome mapping is transform-only and references execution, trace, integrity, and evidence records |
| Cross-repository compatibility | Platform catalog `compatibility/contract_matrix.json` and golden chain scenarios | Happy, authorization-blocked, partial-failure, and rollback semantics are checked without runtime coupling |

The conformance harness currently registers **13** hard cases and validates
the candidate schema fixtures with `python3 -m conformance.run`.

## Rejected or changed primitives

- A recommendation, signature, Agent Cert, 5V result, PZD signal, or audit
  result cannot substitute for independent business authorization.
- Council output, PREP packets, and Associate responses do not automatically
  become institutional memory.
- Corrections create review and reliance impact records; they do not
  automatically reverse native decisions or executions.
- Role continuity retains explicit role participation and event references,
  not personality, reputation, or suitability inference.
- PZD is optional domain evidence and never a generic approval or ship gate.
- Pending, revoked, or expired authorization states are rejection/review
  states, not accepted executable envelopes.

## Known limitations

- The candidate does not define a universal transport, storage engine, signing
  authority, or execution receipt persistence service.
- Cross-repository compatibility checks validate contract invariants and
  declared artifacts; deployment integration remains repository-owned.
- Final `0.1.0` publication still requires steward review, implementation-owner
  sign-off, and confirmation of any schema or vocabulary changes discovered by
  adopters.
