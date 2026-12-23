"""Independent LTO cartridge sizing and idealized backup time reference."""
from fractions import Fraction
from math import ceil

def _number(value, name):
    if isinstance(value, bool):
        raise ValueError(f"{name} must be a finite number")
    try:
        return Fraction(str(value))
    except (ValueError, TypeError, ZeroDivisionError) as exc:
        raise ValueError(f"{name} must be a finite number") from exc

def _positive_int(value, name):
    if type(value) is not int or value < 1:
        raise ValueError(f"{name} must be a positive integer")
    return value

def plan_cartridges(data_tb, native_tb, compression=1, reserve=0, copies=1):
    """Decimal TB; reserve is a fraction of physical capacity; independent sets."""
    data, native, ratio, free = (_number(v, n) for v, n in (
        (data_tb, "data_tb"), (native_tb, "native_tb"),
        (compression, "compression"), (reserve, "reserve")))
    copies = _positive_int(copies, "copies")
    if data < 0 or native <= 0 or ratio < 1 or not 0 <= free < 1:
        raise ValueError("Require data >= 0, native > 0, compression >= 1, 0 <= reserve < 1")
    usable = native * (1 - free) * ratio
    per_copy = ceil(data / usable)
    return {"usable_logical_tb_per_cartridge": usable,
            "cartridges_per_copy": per_copy,
            "total_cartridges": per_copy * copies,
            "total_native_tb": per_copy * copies * native}

def estimate_copy_seconds(data_tb, source_mb_s, drive_native_mb_s,
                          drives=1, compression=1, efficiency=1, overhead_seconds=0):
    """One copy; decimal MB/s; ideal load-balanced drives; explicit fixed overhead."""
    data, source, drive, ratio, eff, overhead = (_number(v, n) for v, n in (
        (data_tb, "data_tb"), (source_mb_s, "source_mb_s"),
        (drive_native_mb_s, "drive_native_mb_s"), (compression, "compression"),
        (efficiency, "efficiency"), (overhead_seconds, "overhead_seconds")))
    drives = _positive_int(drives, "drives")
    if data < 0 or source <= 0 or drive <= 0 or ratio < 1 or not 0 < eff <= 1 or overhead < 0:
        raise ValueError("Invalid data, rates, compression, efficiency or overhead")
    effective = min(source, drive * drives * ratio) * eff
    return data * 1_000_000 / effective + overhead

if __name__ == "__main__":
    print(plan_cartridges(100, 18, reserve="0.10", copies=2))
    print("Seconds:", float(estimate_copy_seconds(1, 500, 400, efficiency="0.8")))
