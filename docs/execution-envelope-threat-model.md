# Execution Envelope Threat Model

## Threats and controls

| Threat | Control |
|---|---|
| Recommendation treated as permission | Required independent `business_authorization` with decision and authorizer references |
| Expired or revoked agent | Independent certificate validity and revocation references |
| Scope expansion | Required target, tool, and data-domain allowlists; consumers reject out-of-scope requests |
| Replay | Required idempotency key and explicit replay policy |
| Unbounded execution | Runtime and cost ceilings plus declared rollback strategy |
| Missing evidence hidden as success | Explicit evidence requirement and fail-closed/hold-for-review mode |
| Signature mistaken for authority | Contract text and separate authorization field; signature covers integrity only |
| Cross-layer privilege confusion | Contract keeps authorization, certification, policy, execution, and audit as separate authorities |

## Non-goals

The envelope does not establish identity, certify an agent, evaluate policy,
execute a tool, or attest that an action was successful. Those claims require
the owning system's receipt or report.
