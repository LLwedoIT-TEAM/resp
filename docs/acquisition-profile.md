# Acquisition Profile

An acquisition profile is a bounded declaration of what evidence may be
retrieved for one purpose. It is not a search query, crawler permission,
authorization grant, or guarantee that a source is accurate.

## Required controls

- **Purpose:** state why the acquisition is needed.
- **Minimum scope:** name subject kinds, fields, record limit, and time window
  where applicable.
- **Source class and maps:** identify the kind of source and the fields that
  may be taken from each source.
- **Freshness:** set a maximum age and define whether stale evidence is
  rejected, flagged, or sent for review.
- **Evidence gaps:** declare whether missing evidence is allowed and what
  escalation applies.
- **Negative provenance:** record what was searched, when, the bounded scope,
  the result, and limitations.
- **Retrieval constraints:** use an explicit source allowlist, denylist, and
  purpose binding.

## Overbroad retrieval

An acquisition profile is overbroad when it permits an unbounded subject set,
unbounded fields, wildcard sources, or an unlimited record count. Consumers
must reject such profiles rather than silently narrowing them.

## Stale evidence

Freshness is evaluated at consumption time against the profile's
`max_age_seconds`. A stale record must follow the declared `stale_action`.
Marking a record “current” does not override an acquisition profile's
freshness boundary.

## No-result searches

`negative_provenance.result: not_found` means only that the declared scope was
searched and no matching result was found. It is not proof that the subject,
event, or fact does not exist. Limitations are required and must be shown to
downstream consumers.

## Packet revisions

An acquisition packet is versioned whenever its purpose, scope, source map,
freshness rule, or evidence changes. A v2 packet must identify the prior packet
and describe the material change. Consumers must not silently merge v1 and v2
results as if they were captured under one profile.
