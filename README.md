# .resp

`.resp` is a small, versioned standard for accountable records: what is
claimed, why it is believed, who may rely on it, what authority applies, what
changed, and how correction or challenge works.

The standard is designed for governed systems where evidence, decisions,
execution, outcomes, and corrections must remain understandable over time.
It is a record and vocabulary standard, not an authorization service, runtime,
identity provider, audit engine, or product database.

## Status

**Version:** `0.1.0-draft`
**Lifecycle:** candidate
**Owner:** Spec steward
**Normative status:** candidate compatibility only; see `docs/RELEASE-0.1.0-CANDIDATE.md`

The draft is intentionally incomplete. RESP-001 establishes scope and
governance. Envelope fields, schemas, acquisition profiles, conformance
fixtures, and implementation adapters are separate work items.

## Scope

`.resp` defines shared concepts and record boundaries for:

- claims, assertions, inferences, and observations
- source, evidence, authority, purpose, and permitted use
- epistemic and temporal state
- derivation, supersession, correction, and challenge
- provenance and negative provenance
- reliance and downstream impact
- retention, expiration, legal hold, and destruction evidence
- decisions, commitments, outcomes, and lessons

The standard must preserve uncertainty and dissent rather than flattening them
into an apparently certain answer.

## Non-goals

`.resp` does not:

- grant business authorization or permission
- certify agents, users, providers, or devices
- execute tools, workflows, or transactions
- replace domain models or product databases
- mint identity, trust, reputation, or suitability scores
- require raw conversation retention
- prescribe a single storage engine, transport, cloud, or vendor
- make a deployment, compliance, or legal claim

## Planned structure

- `COMPACT.md` — short normative orientation and vocabulary
- `GOVERNANCE.md` — stewardship, versioning, change, and compatibility rules
- `SECURITY.md` — threat and abuse boundaries
- `docs/` — rationale, examples, and implementation guidance
- `schemas/` — machine-readable schemas (RESP-002 onward)
- `conformance/` — fixtures and validation cases (RESP-006 onward)
- `adapters/` — reference mappings, not authority implementations
- `docs/execution-envelope.md` — EXEC-001 bounded execution contract
- `docs/RELEASE-0.1.0-CANDIDATE.md` — candidate evidence, changes, and limitations

## Relationship to the portfolio

Cadence/Council is the first reference implementation. The PathAnchor
platform catalog indexes this standard but does not implement it. Execution,
Agent Cert, 5V, ZeroClaw, and 6W retain their separate authority boundaries.

## Development

This repository currently contains documentation only. Do not add secrets,
personal data, production configuration, or operational credentials.
