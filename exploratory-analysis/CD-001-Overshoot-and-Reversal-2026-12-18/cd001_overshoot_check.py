#!/usr/bin/env python3
"""CD-001 exploratory endpoint audit and rational comparison certificate.

Python 3.9+. No dependencies, network, simulation, or file writes.
Without arguments, verify the inequalities alone. To include the endpoint audit,
pass the original CD-001 raw_trials.jsonl path as the only argument.
Do not use python -O. Assertions are part of this check.
"""
import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
import json
from math import asin, copysign, degrees, pi, radians, sin
from pathlib import Path

if not __debug__:
    raise RuntimeError("Checks require assertions. Run Python without -O.")

RAW_SHA256 = "66626956293ccfe651584abbffecea6c5165991967e92d2b0ad2f76135cca4ee"


def equilibrium(n, k):
    """Principal one-turn branch. This solves a scalar static balance."""
    lo, hi = 0.0, k
    assert (n-1)*asin(k)+pi/2 > 2*pi
    for _ in range(80):
        q = (lo+hi)/2
        if (n-1)*asin(q)+asin(q/k) < 2*pi:
            lo = q
        else:
            hi = q
    alpha, beta = asin(q/k), asin(q)
    assert 0 < beta < alpha < pi/2 and abs(alpha+(n-1)*beta-2*pi)<1e-12
    return alpha, beta


def audit(path):
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest()==RAW_SHA256, "Unexpected archive bytes"
    lines = data.splitlines()
    assert len(lines)==1692
    sizes, weights = (12,16,20), (0.5,0.7,0.9)
    eq = {(n,k): equilibrium(n,k) for n in sizes for k in weights}
    counts, matches, outward, failures = Counter(), Counter(), Counter(), Counter()
    central_errors, bond_errors, margins, flanks = [], [], [], []
    seen = set()
    for t in map(json.loads, lines):
        if t.get("kind")!="trial" or t.get("k_weak") not in weights:
            continue
        n,k,loc,d = t["N"],t["k_weak"],t["location"],t["d_deg"]
        key = n,k,loc,d
        assert key not in seen and t["status"]=="resolved"
        seen.add(key)
        i,j = t["pair"]
        assert (i,j)==((0,1) if loc=="A" else (n//2,n//2+1))
        assert t["couplings"]==[k]+[1.0]*(n-1)
        assert set(t["integrations"])=={"0.05","0.025"}
        kc = t["couplings"][i]
        a = radians(abs(d))
        s = copysign(1,d)
        speed = -2*(sin(a)+kc*sin(2*a))
        # A buffer avoids floating-point misclassification of the 120 degree tie.
        push = speed > 1e-10
        assert push == (abs(d) >= (125 if loc=="B" else {0.5:180,0.7:140,0.9:125}[k]))
        if push:
            outward[loc]+=1
        w = t["outbound_winding"]
        assert t["success"]==bool(w)
        if not t["success"]:
            if push:
                failures[loc,k,abs(d)]+=1
            continue
        assert w==-s and push and t["return_classification"]=="restored"
        alpha,beta = eq[n,k]
        target = 2*pi-(alpha if loc=="A" else beta)
        overshoot = 2*a > target
        margins.append((abs(2*a-target),n,k,loc,abs(d)))
        marks = []
        for step,record in t["integrations"].items():
            out = record["outbound"]
            assert out["settled"] and out["winding"]==w
            p = out["final_phases"]
            gap = s*(p[j]-p[i])
            central_errors.append(abs(gap-target))
            assert 0<gap<2*pi and abs(p[i]+p[j])<1e-10
            marks.append(gap < 2*a)
            for e in range(n):
                want = -(alpha if e==0 else beta)+2*pi*(e==i)
                bond_errors.append(abs(s*(p[(e+1)%n]-p[e])-want))
            flanks.extend([s*(p[j]-p[(j+1)%n]), s*(p[(i-1)%n]-p[i])])
        assert marks[0]==marks[1]
        matches[overshoot,marks[0]]+=1
        counts[loc,k,overshoot]+=1
    assert seen=={(n,k,loc,d) for n in sizes for k in weights for loc in ("A","B")
                  for d in range(-175,176,5) if d!=0}
    assert matches=={(True,True):60, (False,False):234}
    assert len(central_errors)==588 and max(bond_errors)<4e-8
    assert min(margins)[0] > max(central_errors)
    assert outward=={"A":114,"B":198}
    assert failures=={("A",0.7,140):6,("A",0.7,145):6,("A",0.9,125):6}
    print("Original raw SHA-256 verified", RAW_SHA256)
    print("Raw records",len(lines),"primary trials",len(seen),"successful endpoints",len(central_errors))
    print("Overshoot vs smaller saved gap",dict(matches))
    print("Location  Kweak  Overshoot  Other successes")
    for loc in ("A","B"):
        for k in weights:
            print(loc,k,counts[loc,k,True],counts[loc,k,False])
    print("Central and all-edge max errors in radians",max(central_errors),max(bond_errors))
    margin,*condition = min(margins)
    print("Closest gap comparison in degrees",degrees(margin),condition)
    print("Flank range in degrees",degrees(min(flanks)),degrees(max(flanks)))
    print("Initially outward",dict(outward),"of which unsuccessful",dict(failures))


def check_bounds(n=256):
    """Enclose all v in [0, pi/4], using rational intervals, no time stepping."""
    lo, hi = Q(314159,400000), Q(314160,400000)
    C = Q(18,25)
    # Machin's identity, with alternating-series upper and lower bounds.
    def atan_bound(k, terms):
        return sum(Q((-1)**j, (2*j + 1)*k**(2*j+1)) for j in range(terms))
    assert lo < 4*atan_bound(5,6)-atan_bound(239,5)
    assert hi > 4*atan_bound(5,5)-atan_bound(239,6)
    # A line under cos(pi/4-y), then the positive box-boundary quadratic.
    assert 2*Q(707,1000)**2 < 1 and Q(707,1000)+hi*Q(372,1000) < 1
    p0 = 2*C*Q(707,1000)-1
    p1 = 2*C*Q(372,1000)-C
    p2 = 2*C**2
    assert p0 > 0 and p1**2 < 4*p0*p2
    assert hi < 1 and C*hi < 1
    for a,b,m in [(Q(49,200),Q(57,100),2), (Q(2,3),Q(5,4),1)]:
        def ratio(v):
            return a*v**2/(1+b*v**m)
        def deriv(v):  # derivative of barrier divided by v^2
            return a*(3+(3-m)*b*v**m)/(1+b*v**m)**2
        assert ratio(hi) < Q(1,3)
        if m==2:
            assert lo*ratio(lo)>hi/9
        else:
            assert hi*ratio(hi)<2*lo/9
        margins=[]
        for i in range(n):
            vl,vh = lo*i/n, hi*(i+1)/n
            yl,yh = lo*(n-i-1)/n, hi*(n-i)/n
            rl,rh = ratio(vl),ratio(vh)
            if m==2:  # lower barrier
                A = vh*(1+rh)/2
                B = vh*(1-3*rl)/2
                dmin = (1+rl)*(1-3*rh)*(1-A*A/6)*(1-B*B/6)/2
                z = vl*(1-rh)
                w = yl*(1-C*yh)
                denmax = 1-z*z/2+z**4/24-(w-w**3/6)
                margins.append(dmin-deriv(vl)*denmax)
            else:     # upper barrier
                dmax = (1+rh)*(1-3*rl)/2
                z = vh*(1-rl)
                denmin = 1-z*z/2-(yh-yh**3/6+yh**5/120)
                assert denmin>0
                margins.append(deriv(vh)*denmin-dmax)
        assert min(margins)>0
        print("Barrier", "L" if m==2 else "H", "minimum certified margin",
              float(min(margins)), "over", n, "intervals")
        print("Endpoint in radians", float(lo*ratio(lo)), float(hi*ratio(hi)))


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw",type=Path,nargs="?")
    args = parser.parse_args()
    check_bounds()
    if args.raw:
        audit(args.raw)

