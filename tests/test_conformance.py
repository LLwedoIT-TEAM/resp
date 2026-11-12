import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from conformance.run import run


def test_conformance_manifest_passes():
    results, failures = run()
    assert not failures
    assert results["summary"]["hard_case_count"] == 13
    assert all(
        case["result_version"] == "0.1.0-draft"
        for case in results["schema_cases"] + results["hard_cases"]
    )
