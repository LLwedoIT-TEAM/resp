# .resp Compact

`.resp` records should let a reader answer:

1. What is being claimed or decided?
2. Is it an observation, assertion, inference, commitment, or outcome?
3. Who or what supplied it, and under what authority?
4. What evidence supports it, and what evidence is missing?
5. For what purpose may it be used?
6. When was it true, captured, verified, superseded, or expired?
7. Who or what relied on it?
8. How can it be challenged, corrected, or revoked?

## Core commitments

- **Evidence is not authority.** A source can support a claim without granting
  permission to act.
- **Inference is labeled.** Inference must not silently become fact.
- **Purpose is explicit.** A record may not be reused outside its permitted
  purpose merely because it is available.
- **Time matters.** Freshness, validity, expiry, and supersession are distinct.
- **Corrections preserve accountability.** Correcting a record does not erase
  the fact that it was relied upon.
- **Dissent survives synthesis.** Material disagreement and conditions remain
  discoverable.
- **Absence is evidence only when bounded.** A no-result or missing-source
  result must identify the search scope and limits.
- **Authority remains external.** `.resp` describes authority and evidence; it
  does not mint authorization, identity, trust, or execution.

## Draft vocabulary

| Term | Meaning |
|---|---|
| Record | A versioned `.resp` object with declared purpose and provenance |
| Claim | A proposition represented as true, probable, uncertain, or disputed |
| Evidence | Material that supports, limits, or contradicts a claim |
| Authority | The source or actor permitted to speak or decide in a scope |
| Inference | A conclusion derived from records or reasoning rather than directly observed |
| Reliance | A downstream decision, action, or expectation that used a record |
| Correction | A record that identifies and repairs a material error or omission |
| Supersession | A later record that replaces a prior record for a stated scope |
| Negative provenance | A bounded account of what was searched, not found, or unavailable |

These terms are draft vocabulary until the corresponding schema and normative
text are accepted.
