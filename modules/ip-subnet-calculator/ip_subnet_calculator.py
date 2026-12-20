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

from ipaddress import ip_network, collapse_addresses
from itertools import islice
def analyze(value):
    n=ip_network(value, strict=False)
    return {"network":str(n), "addresses":n.num_addresses,
            "hosts":max(n.num_addresses-2,0) if n.version==4 and n.prefixlen<=30 else (n.num_addresses if n.version==4 else None),
            "broadcast":str(n.broadcast_address) if n.version==4 and n.prefixlen<=30 else None,
            "wildcard":str(n.hostmask) if n.version==4 else None}
def split(value, prefix):
    n=ip_network(value, strict=True)
    count(prefix,"prefix")
    if not n.prefixlen<=prefix<=n.max_prefixlen: raise ValueError("prefix")
    return (2**(prefix-n.prefixlen), [str(s) for s in islice(n.subnets(new_prefix=prefix),32)])
def aggregate(values):
    inputs=[ip_network(v, strict=True) for v in values]
    if not inputs: raise ValueError("empty")
    if len({n.version for n in inputs}) != 1: raise ValueError("mixed IP versions")
    nets=list(collapse_addresses(inputs))
    first=int(nets[0].network_address); end=max(int(n.broadcast_address) for n in nets)
    bits=nets[0].max_prefixlen
    p=bits-(first^end).bit_length()
    cover=nets[0].supernet(new_prefix=p) if p<nets[0].prefixlen else nets[0]
    return ([str(n) for n in nets],str(cover),cover.num_addresses-sum(n.num_addresses for n in nets))

if __name__ == "__main__":
    print(analyze("192.0.2.70/26"))
