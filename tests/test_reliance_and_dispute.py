import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate(schema_name, fixture_name):
    schema = load_json(ROOT / "schemas" / schema_name)
    instance = load_json(ROOT / "examples" / fixture_name)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    return validator, instance


def test_reliance_event_is_valid():
    validator, instance = validate(
        "reliance-event.schema.json", "reliance-event.valid.json"
    )
    validator.validate(instance)


def test_critical_reliance_requires_notification_or_review():
    validator, instance = validate(
        "reliance-event.schema.json", "reliance-event.invalid.json"
    )
    assert list(validator.iter_errors(instance))


def test_dispute_lifecycle_preserves_reliance_repair_path():
    case = load_json(ROOT / "examples/dispute-case.lifecycle.json")
    statuses = [transition["to"] for transition in case["transitions"]]
    assert statuses == [
        "disputed",
        "investigating",
        "corrected",
        "superseded",
        "closed",
    ]
    assert case["final_record"]["resolution"]["resolved_record_id"]
    assert case["final_record"]["notifications"][0]["status"] == "acknowledged"
    assert case["final_record"]["repair_actions"][0]["status"] == "completed"
