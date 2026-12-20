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

def budget(groups, ports, available_w, per_port_w, free=0):
    count(ports,"ports",1); number(available_w,"W",0); number(per_port_w,"per port",0,strict=True); free_fraction(free)
    groups=list(groups)
    for n,w in groups: count(n,"devices"); number(w,"PSE W",0,strict=True)
    n=sum(n for n,w in groups); load=sum(n*w for n,w in groups); required=load/(1-free)
    return {"ports":n,"W":load,"required_W":required,
            "pass": n<=ports and required<=available_w and all(w<=per_port_w or n==0 for n,w in groups)}

if __name__ == "__main__":
    print(budget([(30,7),(16,12),(6,25)],48,740,30,.2))
