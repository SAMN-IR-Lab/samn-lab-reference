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

def compare(a,b):
    keys=("protocol","rate","medium","connector","pmd","tx","rx")
    for x in (a,b):
        if not all(k in x for k in keys) or any(x[k] is None or x[k]=="" for k in keys): raise ValueError("incomplete profile")
        for k in ("rate","tx","rx"): number(x[k],k,0,strict=True)
    issues=[k for k in keys[:5] if a[k]!=b[k]]
    if a["tx"]!=b["rx"] or b["tx"]!=a["rx"]: issues.append("wavelength")
    return {"conflicts":issues,"status":"incompatible" if issues else "conditional only"}
a={"protocol":"Ethernet","rate":10,"medium":"SMF","connector":"LC/UPC","pmd":"synthetic BiDi","tx":1270,"rx":1330}
b={**a,"tx":1330,"rx":1270}

if __name__ == "__main__":
    print(compare(a,b))
