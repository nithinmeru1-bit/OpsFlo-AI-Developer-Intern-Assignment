from dataclasses import dataclass
from datetime import datetime, timezone
import json


@dataclass(frozen=True)
class MaintenanceResult:
    complaint: str
    category: str
    priority: str
    created_at: str

    def as_dict(self):
        return {
            "complaint": self.complaint,
            "category": self.category,
            "priority": self.priority,
            "created_at": self.created_at,
        }

    def to_json(self):
        return json.dumps(self.as_dict(), indent=2)


VALID_CATEGORIES = {"Electrical", "Mechanical", "Sensor", "Unknown"}
VALID_PRIORITIES = {"Low", "Medium", "High"}


def validate_classification(category: str, priority: str):
    if category not in VALID_CATEGORIES:
        raise ValueError(f"Invalid category: {category}")
    if priority not in VALID_PRIORITIES:
        raise ValueError(f"Invalid priority: {priority}")


def utc_now():
    return datetime.now(timezone.utc).isoformat()
