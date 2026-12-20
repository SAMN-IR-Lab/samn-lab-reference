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

def check(hosts, cpu, ram, free=0):
    hosts=list(hosts)
    if len(hosts)<2: raise ValueError("need 2 hosts")
    for c,r in hosts: number(c,"CPU",0,strict=True); number(r,"GiB",0,strict=True)
    number(cpu,"CPU demand"); number(ram,"RAM demand"); free_fraction(free)
    tc=sum(c for c,r in hosts); tr=sum(r for c,r in hosts)
    margins=[((tc-c)*(1-free)-cpu,(tr-r)*(1-free)-ram) for c,r in hosts]
    return {"margins":margins,"pass":all(c>=0 and r>=0 for c,r in margins)}

if __name__ == "__main__":
    print(check([(40,256),(40,256),(80,512)],60,450,.2))
