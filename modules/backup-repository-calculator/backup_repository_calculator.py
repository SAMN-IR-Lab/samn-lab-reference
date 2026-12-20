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

def repository(logical_tb,points,change,reduction,free=0,full_interval=None,extra_full=0):
    number(logical_tb,"TB",0,strict=True); count(points,"points",1); number(change,"change",0,1)
    number(reduction,"reduction",1); free_fraction(free); count(extra_full,"extra full")
    if full_interval is not None: count(full_interval,"interval",1)
    fulls=1 if full_interval is None else (points+full_interval-1)//full_interval
    full=logical_tb/reduction; steady=full*(fulls+(points-fulls)*change); peak=steady+extra_full*full
    return {"steady_TB":steady,"peak_TB":peak,"required_TB":peak/(1-free)}

if __name__ == "__main__":
    print(repository(10,14,.05,2,.2))
