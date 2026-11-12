import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_valid_acquisition_profiles():
    schema = load_json(ROOT / "schemas/acquisition-profile.schema.json")
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    for name in ("acquisition-profile.valid.json", "acquisition-profile.no-result.json"):
        validator.validate(load_json(ROOT / "examples" / name))


def test_overbroad_acquisition_profile_is_rejected():
    schema = load_json(ROOT / "schemas/acquisition-profile.schema.json")
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    instance = load_json(ROOT / "examples/acquisition-profile.invalid-overbroad.json")
    assert list(validator.iter_errors(instance))


def test_packet_revision_records_material_change():
    v1 = load_json(ROOT / "examples/acquisition-packet-v1.json")
    v2 = load_json(ROOT / "examples/acquisition-packet-v2.json")
    assert v2["packet_version"] == 2
    assert v2["supersedes_packet_id"].endswith(f"@{v1['packet_version']}")
    assert v2["fields"] != v1["fields"]
    assert v2["stale_action"] == "require_review"
