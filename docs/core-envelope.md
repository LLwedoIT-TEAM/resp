# Core Envelope

The core envelope is the minimum portable record shape for `.resp
0.1.0-draft`. It carries the proposition and its accountability context; it
does not decide whether a consumer may act.

## Required fields

| Field | Rule |
|---|---|
| `spec_version` | Must be `0.1.0-draft` for this draft schema |
| `record_id` | Stable, unique identifier within the producing authority |
| `record_type` | Observation, assertion, inference, decision, commitment, outcome, correction, or supersession |
| `status` | Current accountability state; it is not an authorization result |
| `purpose` | Declared reason and scope for creating or using the record |
| `subject` | The entity, matter, or object the proposition concerns |
| `proposition` | Human-readable text plus epistemic state |
| `authority` | Who or what is authoritative, and within what scope; authority does not prove truth |
| `temporal` | At minimum, when the record was captured |
| `provenance` | Creator, creation time, and derivation relationship |
| `permitted_use` | Explicit uses for which the record may be consumed |

## Evidence and derivation

Evidence is optional in the core envelope because a record can explicitly
represent an unsupported assertion or a negative result. When evidence exists,
each item states whether it supports, limits, contradicts, or contextualizes
the proposition.

Derived, synthesized, corrected, and superseded records must identify their
source record IDs. A direct record may omit source record IDs, but its source
or creator must still be represented in provenance and authority.

## Type-specific rules

- An `inference` must use `proposition.epistemic_state: inferred`.
- A `correction` must identify the record it corrects and explain why.
- A `supersession` must identify at least one record it supersedes.
- `status` describes record history and challenge state; it must not be used as
  a hidden approval or trust score.

## Temporal semantics

`captured_at` records when the producer captured the record. `valid_from` and
`valid_until` describe the proposition's subject-matter interval.
`fresh_until` is a consumer-facing freshness boundary. None of these fields
creates a universal truth guarantee.

## Compatibility

Unknown fields are rejected by the draft schema. Additive fields require a
versioned schema change and compatibility review rather than silent consumer
fallbacks.
