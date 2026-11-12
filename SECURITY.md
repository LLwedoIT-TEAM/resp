# Security and Abuse Boundaries

`.resp` is an accountability format, not a security control. Implementations
must enforce their own authentication, authorization, privacy, retention, and
execution boundaries.

## Threats in scope

- provenance or source attribution being forged or misrepresented
- inference being presented as observation or authority
- stale, expired, or superseded records being used as current
- purpose restrictions being ignored during reuse
- corrections being hidden after downstream reliance
- dissent, uncertainty, or missing evidence being dropped during synthesis
- negative provenance being overstated as proof of absence
- records being correlated to infer sensitive personal information
- an adapter accidentally becoming a second authority or source of truth

## Required defensive posture

- Authenticate and authorize record creation and mutation outside the format.
- Preserve immutable history or equivalent tamper-evident evidence for material
  records.
- Limit access by purpose, role, tenant, and data classification.
- Minimize raw content; retain durable meaning only when justified.
- Treat all imported records as untrusted until their source and scope are
  verified.
- Reject expired, revoked, or out-of-purpose records at the consuming boundary.
- Record correction and reliance relationships without exposing unnecessary
  personal data.

## Abuse cases

`.resp` must not be used to:

- create hidden reputation, eligibility, or suitability scores
- launder a recommendation into authorization
- justify surveillance or indefinite conversation retention
- conceal a failed action by rewriting its input history
- imply legal, regulatory, security, or compliance certification
- bypass domain-specific consent, dispute, or human review

Detailed threat models belong with each implementation and must not be replaced
by the presence of a `.resp` record.
