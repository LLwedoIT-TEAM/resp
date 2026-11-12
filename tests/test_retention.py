import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_retention_record_preserves_durable_meaning_after_raw_expiry():
    schema = load_json(ROOT / "schemas/retention-record.schema.json")
    instance = load_json(ROOT / "examples/retention-record.valid.json")
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(instance)
    assert instance["destruction"]["status"] == "complete"
    assert instance["durable_meaning"]["retained"] is True


def test_completed_destruction_requires_receipt_and_verifier():
    schema = load_json(ROOT / "schemas/retention-record.schema.json")
    instance = load_json(ROOT / "examples/retention-record.invalid.json")
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    assert list(validator.iter_errors(instance))


def test_conformance_manifest_includes_retention_cases():
    manifest = load_json(ROOT / "conformance/hard-cases.json")
    ids = {case["id"] for case in manifest["schema_cases"]}
    assert {"retention-valid", "retention-destruction-receipt"} <= ids
