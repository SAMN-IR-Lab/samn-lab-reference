"""Independent one-link indoor Wi-Fi path-loss estimate."""
from math import isfinite, log10, pi

VERSION = "0.1.0"
C_M_S = 299_792_458

def finite(value):
    if isinstance(value, bool):
        raise ValueError("Numeric value required")
    try:
        n = float(value)
    except (ValueError, TypeError, OverflowError) as exc:
        raise ValueError("Finite numeric value required") from exc
    if not isfinite(n):
        raise ValueError("Finite numeric value required")
    return n

def estimate(frequency_ghz, distance_m, eirp_dbm, receiver_gain_dbi=0,
             exponent=2, wall_loss_db=0, floor_loss_db=0,
             threshold_dbm=-67):
    """Log-distance model referenced to 1 m; reject distances below 1 m."""
    f, d, eirp, gain, n, wall, floor, threshold = map(finite, (
        frequency_ghz, distance_m, eirp_dbm, receiver_gain_dbi,
        exponent, wall_loss_db, floor_loss_db, threshold_dbm))
    if not 2.4 <= f <= 7.125 or d < 1 or n <= 0 or wall < 0 or floor < 0:
        raise ValueError("Out of model range")
    fspl = 20 * log10(4 * pi * f * 1e9 / C_M_S)
    path_loss = fspl + 10 * n * log10(d) + wall + floor
    rssi = eirp + gain - path_loss
    if not all(map(isfinite, (path_loss, rssi))):
        raise ValueError("Result out of numeric range")
    return {"path_loss_db": path_loss, "rssi_dbm": rssi,
            "margin_db": rssi - threshold, "meets_threshold": rssi >= threshold,
            "version": VERSION}

if __name__ == "__main__":
    print(estimate(5, 10, 20))

