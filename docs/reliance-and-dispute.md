# Reliance, Dispute, and Repair

`.resp` separates a record from the consequences of using it. A relying party
may act within a declared purpose, but that reliance does not make the record
true or authorize a later action.

## Reliance events

A reliance event records:

- which record was used
- who or what relied on it
- the purpose and type of use
- impact and scope
- whether the consequence can be reversed
- how the relying party must be notified if the record is disputed or corrected

High and critical impact reliance requires notification or review on both
dispute and correction. Unknown notification behavior is not an acceptable
default for consequential reliance.

## Dispute lifecycle

The normal lifecycle is:

`disputed → investigating → corrected → superseded → closed`

Other valid outcomes include `rejected` or `closed` without correction when
the review is complete and the reason is recorded. A lifecycle transition
must preserve:

- the original disputed record ID
- the challenge reason
- reviewer and evidence references
- findings and resolution record
- notification attempts and outcomes
- downstream repair actions and outcomes

## Correction and supersession

Correction creates a new record or resolution; it does not rewrite the
disputed record's history. Supersession identifies the record that replaces
the prior one and states the scope of replacement. Consumers must be able to
find both the old record and the record relied upon for the correction.

## Repair boundaries

Repair is explicit and bounded. A repair action may notify, reopen a decision,
reverse a reversible action, or create a review task. `.resp` does not promise
that every harm is reversible and must record `not_possible` where repair
cannot be completed.
