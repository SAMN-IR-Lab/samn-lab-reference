"""Bounded Cisco compatibility evidence screening and PoE planning."""
from fractions import Fraction

VERSION = "0.1.0"
SOURCE = "https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst3850/hardware/installation/guide/b_c3850_hig/m_prod_over.html"
# Two published model-specific facts, not a vendor database.
RELATIONS = {
    ("WS-C3850-48P", "C3850-NM-4-10G"): "supported",
    ("WS-C3850-24P", "C3850-NM-4-10G"): "not_supported",
}

def pid(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Nonempty PID required")
    return value.strip().upper()

def compatibility(device, part):
    key = (pid(device), pid(part))
    status = RELATIONS.get(key, "unknown")
    return {"device": key[0], "part": key[1], "status": status,
            "source": SOURCE if status != "unknown" else None,
            "version": VERSION}

def number(value):
    if isinstance(value, bool):
        raise ValueError("Numeric value required")
    try:
        return Fraction(str(value))
    except (ValueError, ZeroDivisionError, TypeError) as exc:
        raise ValueError("Finite numeric value required") from exc

def poe_budget(count, allocation_w, budget_w, reserve=0):
    """PSE allocations in W; reserve is a fraction of available budget."""
    if type(count) is not int or count < 0:
        raise ValueError("Nonnegative integer count required")
    allocation, budget, reserve = map(number, (allocation_w, budget_w, reserve))
    if allocation < 0 or budget < 0 or not 0 <= reserve < 1:
        raise ValueError("Invalid allocation, budget or reserve")
    demand = count * allocation
    available = budget * (1 - reserve)
    return {"demand_w": demand, "design_budget_w": available,
            "remaining_w": available - demand, "fits_total": demand <= available}

if __name__ == "__main__":
    print(compatibility("WS-C3850-48P", "C3850-NM-4-10G"))
    print(poe_budget(24, 30, 740, "0.1"))

