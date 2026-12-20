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

def rating(load_w,pf,loading):
    number(load_w,"W",0,strict=True); number(pf,"PF",0,1,True); number(loading,"loading",0,1,True)
    return ceil(load_w/loading),ceil(load_w/(loading*pf))
def meets(load_w,pf,loading,rated_w,rated_va):
    number(rated_w,"rated W"); number(rated_va,"rated VA")
    w,va=rating(load_w,pf,loading)
    return rated_w>=w and rated_va>=va

if __name__ == "__main__":
    print(rating(1000,.9,.8))
