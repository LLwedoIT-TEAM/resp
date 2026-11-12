# Governance

## Stewardship

The `.resp` repository is stewarded by the Spec steward. Cadence/Council is
the first reference implementation and may propose changes based on operating
evidence. Domain repositories may propose adapters and conformance cases but
may not silently redefine the core vocabulary.

## Versioning

The draft uses semantic versioning once the first compatible release is
published:

- breaking normative or schema changes increment the major version
- additive compatible fields or concepts increment the minor version
- clarifications, examples, and non-semantic corrections increment the patch
  version

Before `.resp 0.1.0`, version labels are draft identifiers and do not promise
wire compatibility.

## Change process

Every normative change must include:

1. the problem and affected users or systems
2. the authority and privacy implications
3. valid and invalid examples
4. compatibility and migration impact
5. conformance cases or a reason they are deferred
6. a recorded decision and any dissent

Changes are accepted only after review by the Spec steward and the owner of
each affected reference implementation. A rejected proposal remains visible
with its rationale.

## Authority boundary

`.resp` can describe authorization, certification, policy evaluation,
execution, audit, and outcome records. It cannot perform any of those
functions or make one layer authoritative over another.

## Release policy

An accepted release must publish:

- normative text and vocabulary
- machine-readable schemas
- valid and invalid examples
- conformance results
- compatibility notes
- known limitations and rejected proposals
