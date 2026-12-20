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

from ipaddress import IPv4Network
def plan(parent, demands):
    n=IPv4Network(parent,strict=True); seen=set(); rows=[]
    for vlan, hosts in demands:
        count(vlan,"VLAN",1); count(hosts,"hosts",1)
        if vlan>4094 or vlan in seen: raise ValueError("VLAN")
        seen.add(vlan)
        size=1 << (hosts+1).bit_length()
        rows.append((size,vlan))
    cursor=int(n.network_address); end=int(n.broadcast_address)+1; out={}
    for size,vlan in sorted(rows,key=lambda x:(-x[0],x[1])):
        if cursor+size>end: raise ValueError("insufficient space")
        out[vlan]=str(IPv4Network((cursor,32-(size.bit_length()-1))))
        cursor+=size
    return out, end-cursor

if __name__ == "__main__":
    print(plan("192.0.2.0/24",[(10,100),(20,50),(30,20)]))
