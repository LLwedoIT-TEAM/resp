# Execution Envelope v0.1-draft

The Execution Envelope is a bounded request contract. It is not business
authorization, Agent Cert, policy evaluation, an executor, or an audit engine.
Each layer must independently accept the envelope before execution may occur.

## Required boundaries

| Field | Boundary |
|---|---|
| `business_authorization` | Human or domain authority grants the business action and scope. A recommendation alone is not authorization. |
| `agent_certification` | Agent Cert supplies certificate, realm, capability, validity, and revocation references. It does not grant business permission. |
| `scope` | Target, tools, data domains, runtime, and cost are bounded explicitly. |
| `validity` | The request has an expiry independent of certificate expiry. Consumers fail closed when expired. |
| `idempotency` | Replays are rejected, return a prior receipt, or require review; they never silently repeat an action. |
| `rollback` | The contract declares rollback or compensation expectations, including when none is possible. |
| `evidence_requirements` | Missing evidence fails closed or holds for review when authorization requires it. |
| `signature` | The envelope is authenticated over declared fields. A valid signature does not prove authorization or safety. |

`5V-AI` may validate provider, policy, and data boundaries; ZeroClaw may
execute only after its own checks; 6W may audit the resulting execution. None
of these layers may manufacture missing business authorization.

## Temporal and cross-field rules

The authorization and envelope expiry must be checked at consumption time.
Certificate validity and revocation are checked independently. The intended
target, tools, and data domains must remain within the authorized scope.
`evidence_requirements.failure_mode` may not be `allow_with_warning` for a
granted authorization; missing evidence must fail closed or hold for review.
Only `business_authorization.status: granted` validates as an executable
envelope. Pending, revoked, and expired states must be represented by a
rejection or review record instead.

## Evidence and receipt

The envelope specifies what evidence is required. The executor emits a
separate immutable execution receipt containing actual start/end times,
provider/tool decisions, partial failure, timeout, rollback or compensation
result, and evidence references. The receipt is not a substitute for this
request envelope.
