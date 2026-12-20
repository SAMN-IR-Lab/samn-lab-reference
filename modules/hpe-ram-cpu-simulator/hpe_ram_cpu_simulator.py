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

def dimms(sockets,channels,slots_per_channel,installed,capacity_gib):
    for v,name in ((sockets,"populated CPU sockets"),(channels,"channels"),(slots_per_channel,"slots per channel"),(capacity_gib,"DIMM GiB")): count(v,name,1)
    count(installed,"DIMMs"); slots=sockets*channels*slots_per_channel
    if installed>slots: raise ValueError("too many DIMMs")
    return {"slots":slots,"free_slots":slots-installed,"capacity_GiB":installed*capacity_gib}

if __name__ == "__main__":
    print(dimms(2,8,2,16,64))
