import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "core-envelope.schema.json"


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_valid_core_envelope():
    schema = load_json(SCHEMA_PATH)
    instance = load_json(ROOT / "examples" / "core-envelope.valid.json")
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(instance)


def test_invalid_core_envelope():
    schema = load_json(SCHEMA_PATH)
    instance = load_json(ROOT / "examples" / "core-envelope.invalid.json")
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = list(validator.iter_errors(instance))
    assert errors
