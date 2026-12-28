import json
import sys
import importlib.util
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "task-1-maintenance-agent"))
sys.path.insert(0, str(ROOT / "task-4-rag-assistant"))

from classifier import classify_and_prioritize


def load_process_complaint():
    spec = importlib.util.spec_from_file_location(
        "maintenance_main",
        ROOT / "task-1-maintenance-agent" / "main.py",
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.process_complaint


def test_maintenance_cases():
    cases = [
        ("Motor wiring is damaged", "Electrical", "High"),
        ("Conveyor belt is making noise", "Mechanical", "Medium"),
        ("Temperature sensor is not responding", "Sensor", "Medium"),
        ("Machine has stopped due to overheating", "Electrical", "High"),
        ("Something is wrong with the machine", "Unknown", "Low"),
    ]
    for complaint, category, priority in cases:
        actual_category, actual_priority = classify_and_prioritize(complaint)
        assert actual_category == category
        assert actual_priority == priority


def test_result_is_structured():
    process_complaint = load_process_complaint()
    result = process_complaint("Motor wiring is damaged")
    payload = json.loads(result.to_json())
    assert payload["category"] == "Electrical"
    assert payload["priority"] == "High"
    assert payload["complaint"]
