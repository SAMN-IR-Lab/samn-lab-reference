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

def capacity(disks, tb, level, spare=0, groups=1, free=0):
    count(disks,"disks",1); count(spare,"spare"); count(groups,"groups",1); number(tb,"TB",0,strict=True); free_fraction(free)
    count(level,"RAID level")
    n=disks-spare
    if n<1 or (level not in (50,60) and groups!=1): raise ValueError("layout")
    if level==0: data=n
    elif level==1 and n==2: data=1
    elif level==5 and n>=3: data=n-1
    elif level==6 and n>=4: data=n-2
    elif level==10 and n>=4 and n%2==0: data=n//2
    elif level in (50,60) and groups>=2 and n%groups==0 and n//groups >= (3 if level==50 else 4): data=n-groups*(1 if level==50 else 2)
    else: raise ValueError("layout")
    usable=data*tb
    return {"raw_TB":disks*tb,"data_TB":usable,"data_TiB":usable*10**12/2**40,"planned_TB":usable*(1-free)}

if __name__ == "__main__":
    print(capacity(12,7.68,6,1,free=.2))
