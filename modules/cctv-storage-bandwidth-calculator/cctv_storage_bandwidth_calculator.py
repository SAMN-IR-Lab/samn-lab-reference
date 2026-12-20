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

def storage(groups,days,free=0):
    number(days,"days",0,strict=True); free_fraction(free)
    groups=list(groups)
    for n,b,h in groups: count(n,"cameras"); number(b,"Mbps",0,strict=True); number(h,"hours",0,24)
    daily=sum(n*b*1e6*h*3600/8 for n,b,h in groups)
    return {"ingress_Mbps":sum(n*b for n,b,h in groups),"daily_TB":daily/1e12,"payload_TB":daily*days/1e12,"required_TB":daily*days/1e12/(1-free)}
def retention(groups,capacity_TB,free=0):
    number(capacity_TB,"usable TB"); free_fraction(free)
    daily=storage(groups,1)["daily_TB"]
    if not daily: raise ValueError("no recording data")
    return capacity_TB*(1-free)/daily

if __name__ == "__main__":
    print(storage([(32,4,24)],30,.2))
