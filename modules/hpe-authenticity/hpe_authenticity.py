"""Offline evidence-completeness screening, not vendor authentication."""
from collections.abc import Mapping

CHECKS = ("catalog", "warranty", "physical")
OBSERVATIONS = frozenset(("match", "discrepancy", "unavailable", "not_checked"))

def screen_evidence(observations):
    """Summarize manually recorded evidence; absence or outage is not counterfeit."""
    if not isinstance(observations, Mapping) or set(observations) - set(CHECKS):
        raise ValueError("Provide only catalog, warranty and physical observations")
    checks = {key: observations.get(key, "not_checked") for key in CHECKS}
    if any(not isinstance(value, str) or value not in OBSERVATIONS for value in checks.values()):
        raise ValueError("Unknown observation")
    discrepancies = [key for key, value in checks.items() if value == "discrepancy"]
    pending = [key for key, value in checks.items() if value in ("unavailable", "not_checked")]
    status = ("requires_review" if discrepancies else
              "incomplete" if pending else "initial_consistency")
    return {"status": status, "observations": checks, "pending": pending,
            "discrepancies": discrepancies, "authenticity": "not_determined"}

if __name__ == "__main__":
    print(screen_evidence({"catalog": "match", "warranty": "unavailable"}))
    print(screen_evidence({key: "match" for key in CHECKS}))
