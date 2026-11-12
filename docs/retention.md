# Retention, Expiration, and Destruction

Retention records make the lifecycle of evidence explicit without requiring
raw material to remain indefinitely.

## Required distinctions

- **Expiration** states when the material is no longer current for its stated
  purpose.
- **Destruction** records whether material was actually removed, what scope was
  removed, and where the destruction receipt is recorded.
- **Legal hold** prevents destruction while active and records who placed the
  hold, why, and when.
- **Durable meaning** identifies the minimum decision, commitment, outcome,
  correction, or audit meaning that remains after raw material expires.
- **Privacy class** limits handling and informs access and retention review.

## Raw material and durable meaning

A decision may remain as a compact, accountable record after raw conversation
or temporary evidence expires. Retaining durable meaning does not authorize
retaining the raw material, and a destruction receipt must not imply that all
derived meaning is erased.

## Destruction evidence

`destruction.status: complete` requires:

- completion timestamp
- receipt reference
- explicit destruction scope
- verifier reference

If destruction is impossible, the record must say so and preserve the reason
and next review path in the applicable operational record.

## Legal hold

An active legal hold requires a hold reference, reason, and placement time.
The retention record cannot report completed destruction while the hold is
active.
