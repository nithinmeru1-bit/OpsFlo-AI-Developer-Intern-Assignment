import argparse
import json
from pathlib import Path

from classifier import classify_and_prioritize
from database import insert_complaint, list_complaints
from models import MaintenanceResult, utc_now


SAMPLE_OUTPUT = Path(__file__).parent / "outputs" / "sample_output.json"


def process_complaint(complaint: str):
    complaint = complaint.strip()
    if not complaint:
        raise ValueError("Complaint cannot be empty.")
    category, priority = classify_and_prioritize(complaint)
    return MaintenanceResult(
        complaint=complaint,
        category=category,
        priority=priority,
        created_at=utc_now(),
    )


def main():
    parser = argparse.ArgumentParser(description="OpsFlo maintenance complaint agent")
    parser.add_argument("complaint", nargs="*", help="Maintenance complaint text")
    parser.add_argument("--list", action="store_true", help="List stored complaints")
    args = parser.parse_args()

    if args.list:
        print(json.dumps(list_complaints(), indent=2))
        return

    complaint = " ".join(args.complaint)
    if not complaint:
        complaint = input("Enter maintenance complaint: ").strip()

    try:
        result = process_complaint(complaint)
        record_id = insert_complaint(result)
        SAMPLE_OUTPUT.write_text(result.to_json(), encoding="utf-8")
        print(f"Stored as record #{record_id}")
        print(result.to_json())
    except ValueError as exc:
        print(f"Error: {exc}")
        raise SystemExit(2)


if __name__ == "__main__":
    main()
