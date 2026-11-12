# Conformance Harness

Run the deterministic harness from the repository root:

```sh
python3 -m conformance.run
python3 -m conformance.run --json
```

The harness:

1. validates every JSON Schema with the Draft 2020-12 meta-schema
2. validates the schema-backed golden fixtures and expected valid/invalid result
3. checks that all 12 `.resp` hard cases are registered with an explicit invariant
4. reports `result_version` on the overall result and every case result

The harness has no network or service dependency. Hard cases whose normative
fields belong to later work items are registered now and become executable
conformance checks as those schemas are accepted. Registration does not claim
that a future capability is already implemented.
