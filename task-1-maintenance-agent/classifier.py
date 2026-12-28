from models import validate_classification


CATEGORY_RULES = (
    ("Electrical", (
        "motor", "wire", "wiring", "circuit", "electrical", "power",
        "overheat", "burning smell", "spark", "voltage",
    )),
    ("Mechanical", (
        "belt", "conveyor", "bearing", "gear", "pump", "shaft",
        "vibration", "noise", "leak", "mechanical", "valve",
    )),
    ("Sensor", (
        "sensor", "temperature", "reading", "display", "calibration",
        "gauge", "probe", "thermometer",
    )),
)


def classify_complaint(complaint: str) -> str:
    text = complaint.lower()
    matches = []
    for category, keywords in CATEGORY_RULES:
        if any(keyword in text for keyword in keywords):
            matches.append(category)

    if len(matches) == 1:
        return matches[0]
    if len(matches) > 1:
        if "stopped" in text or "smoke" in text or "burning" in text:
            if "Electrical" in matches:
                return "Electrical"
        return "Unknown"
    return "Unknown"


def assign_priority(complaint: str) -> str:
    text = complaint.lower()
    high_terms = (
        "stopped", "not working", "down", "smoke", "burning",
        "fire", "sparking", "electric shock", "overheat",
        "danger", "safety", "emergency", "damaged", "failure",
    )
    medium_terms = (
        "noise", "vibration", "slow", "reduced", "intermittent",
        "not responding", "unusual", "incorrect",
    )
    if any(term in text for term in high_terms):
        return "High"
    if any(term in text for term in medium_terms):
        return "Medium"
    return "Low"


def classify_and_prioritize(complaint: str):
    category = classify_complaint(complaint)
    priority = assign_priority(complaint)
    validate_classification(category, priority)
    return category, priority
