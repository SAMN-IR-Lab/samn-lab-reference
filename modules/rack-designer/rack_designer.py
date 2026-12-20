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

def rack(total_u, placements):
    count(total_u,"rack U",1); used=set()
    for start,height in placements:
        count(start,"start U",1); count(height,"height U",1)
        if start+height-1>total_u: raise ValueError("out of rack")
        positions=set(range(start,start+height))
        if positions & used: raise ValueError("overlap")
        used |= positions
    return {"occupied_U":len(used),"free_U":total_u-len(used)}

if __name__ == "__main__":
    print(rack(42,[(1,2),(10,4)]))
