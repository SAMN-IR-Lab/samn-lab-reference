"""SAMN Lab independent mathematical reference, version 0.1.0."""
from math import ceil, isfinite
def number(x, name, low=0, high=None, strict=False):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not isfinite(x):
        raise ValueError(name)
    if x < low or (strict and x == low) or (high is not None and x > high):
        raise ValueError(name)
    return x
def count(x, name, minimum=0):
    if isinstance(x, bool) or not isinstance(x, int) or x < minimum:
        raise ValueError(name)
    return x
def free_fraction(f):
    number(f, "free fraction", 0)
    if f >= 1: raise ValueError("free fraction")
    return f

def optical(tx_min,tx_max,sensitivity,overload,loss_min,loss_max,reserve=0):
    for v in (tx_min,tx_max,sensitivity,overload):
        if isinstance(v,bool) or not isinstance(v,(int,float)) or not isfinite(v): raise ValueError("dBm")
    number(loss_min,"loss min"); number(loss_max,"loss max"); number(reserve,"reserve")
    if tx_min>tx_max or sensitivity>overload or loss_min>loss_max: raise ValueError("reversed bound")
    low=tx_min-loss_max-sensitivity-reserve; high=overload-(tx_max-loss_min)
    return {"margin_dB":low,"overload_headroom_dB":high,"pass":low>=0 and high>=0,
            "extra_loss_window":(max(0,-high),low) if low>=max(0,-high) else None}

if __name__ == "__main__":
    print(optical(-3,0,-20,-1,3,5.7,3))
