"""Offline, single-component inventory identifier comparison; not authentication."""
from collections.abc import Mapping

FIELDS = ("PID", "VID", "SN")

def compare_identifiers(label, inventory):
    """Compare separately supplied identifiers. Blank values are missing."""
    if not isinstance(label, Mapping) or not isinstance(inventory, Mapping):
        raise ValueError("Both inputs must be mappings")
    fields = {}
    for key in FIELDS:
        values = [record.get(key, "") for record in (label, inventory)]
        if any(not isinstance(value, str) for value in values):
            raise ValueError("Identifiers must be strings")
        a, b = (value.strip().upper() for value in values)
        fields[key] = "missing" if not a or not b else ("match" if a == b else "mismatch")
    status = ("discrepancy" if "mismatch" in fields.values() else
              "incomplete" if "missing" in fields.values() else "identifier_match")
    return {"status": status, "fields": fields, "authenticity": "not_determined"}

if __name__ == "__main__":
    label = {"PID": "DEMO-SW", "VID": "V01", "SN": "DEMO0001"}
    print(compare_identifiers(label, dict(label)))
    print(compare_identifiers(label, dict(label, VID="V02")))
