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

def rate(nominal,efficiency=1,source=None,destination=None):
    number(nominal,"bit/s",0,strict=True); number(efficiency,"efficiency",0,1,True)
    caps=[nominal*efficiency]
    for v in (source,destination):
        if v is not None: caps.append(number(v,"storage bit/s",0,strict=True))
    return min(caps)
def seconds(volume_bytes, nominal, efficiency=1, source=None, destination=None):
    return number(volume_bytes,"bytes")*8/rate(nominal,efficiency,source,destination)
def required_rate(volume_bytes, duration_s, efficiency=1):
    return number(volume_bytes,"bytes")*8/(number(duration_s,"seconds",0,strict=True)*number(efficiency,"efficiency",0,1,True))
def volume(duration_s, nominal, efficiency=1):
    return number(duration_s,"seconds")*rate(nominal,efficiency)/8

if __name__ == "__main__":
    print(seconds(10**12,10**9,.8))
