#!/usr/bin/env python3
"""Run deterministic .resp schema and hard-case conformance checks."""

import argparse
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "conformance" / "hard-cases.json"
RESULT_VERSION = "0.1.0-draft"
TOOL_VERSION = "0.1.0"


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def resolve(relative_path):
    return (MANIFEST_PATH.parent / relative_path).resolve()


def run():
    manifest = load_json(MANIFEST_PATH)
    results = {
        "result_version": RESULT_VERSION,
        "tool_version": TOOL_VERSION,
        "manifest_version": manifest.get("manifest_version"),
        "schema_cases": [],
        "hard_cases": [],
    }
    failures = []

    for schema_path in sorted((ROOT / "schemas").glob("*.schema.json")):
        schema = load_json(schema_path)
        try:
            Draft202012Validator.check_schema(schema)
            status = "valid"
        except Exception as exc:
            status = "invalid"
            failures.append(f"{schema_path}: {exc}")
        results["schema_cases"].append(
            {
                "schema": str(schema_path.relative_to(ROOT)),
                "status": status,
                "result_version": RESULT_VERSION,
            }
        )

    for case in manifest["schema_cases"]:
        schema = load_json(resolve(case["schema"]))
        fixture = load_json(resolve(case["fixture"]))
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        errors = list(validator.iter_errors(fixture))
        actual = "valid" if not errors else "invalid"
        passed = actual == case["expected"]
        if not passed:
            failures.append(f"{case['id']}: expected {case['expected']}, got {actual}")
        results["schema_cases"].append(
            {
                "id": case["id"],
                "expected": case["expected"],
                "actual": actual,
                "status": "passed" if passed else "failed",
                "result_version": RESULT_VERSION,
            }
        )

    for case in manifest["hard_cases"]:
        fixture = case.get("fixture")
        passed = (
            isinstance(case.get("id"), str)
            and isinstance(fixture, dict)
            and isinstance(fixture.get("invariant"), str)
            and bool(fixture["invariant"])
            and case.get("expected") == "registered"
        )
        if not passed:
            failures.append(f"{case.get('id', '<missing>')}: malformed hard-case registration")
        results["hard_cases"].append(
            {
                "id": case.get("id"),
                "status": "registered" if passed else "failed",
                "result_version": RESULT_VERSION,
            }
        )

    results["summary"] = {
        "schema_count": len(results["schema_cases"]),
        "hard_case_count": len(results["hard_cases"]),
        "failed": len(failures),
    }
    return results, failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit the result as JSON")
    args = parser.parse_args()
    results, failures = run()
    if args.json:
        print(json.dumps(results, indent=2, sort_keys=True))
    else:
        print(
            f".resp conformance {results['result_version']}: "
            f"{results['summary']['schema_count']} schema checks, "
            f"{results['summary']['hard_case_count']} hard cases"
        )
    if failures:
        for failure in failures:
            print(f"FAIL: {failure}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
