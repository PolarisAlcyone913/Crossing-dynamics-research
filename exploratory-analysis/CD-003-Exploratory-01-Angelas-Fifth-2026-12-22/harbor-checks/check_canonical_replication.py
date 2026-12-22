"""Reproduce the 24 canonical lines with Harbor's own jet code, then hash them."""
import sys, hashlib; import pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sympy as sp
from jet import jet, R, K3, lam
r=sp.sqrt(3)
A=(r/2, -sp.Rational(1,2), -r/2, -sp.Rational(1,2))
K, L = sp.Symbol('k'), sp.Symbol('lambda')
fix = lambda e: sp.expand(sp.sympify(e.as_expr()).subs({sp.Symbol('lam'): L, sp.Symbol('k'): K}))
lines=[]
for N in (12,16,20):
    for lag,label,order in ((R(K3.from_sympy(1/r)),'sqrt(3)/3',5),(lam,'lambda',3)):
        B,Lf,Rr=[[fix(x) for x in jet(N,e,lag,order,*A)] for e in (N//2,-2,2)]
        sub=lambda a,b:[sp.expand(x-y) for x,y in zip(a,b)]
        for name,v in (('B',B),('L-B',sub(Lf,B)),('R-B',sub(Rr,B)),('L-R',sub(Lf,Rr))):
            lines.append(f'{N} lag={label} {name} {v}')
data=('\n'.join(lines)+'\n').encode()
open(sys.argv[1],'wb').write(data)
print('SHA-256', hashlib.sha256(data).hexdigest())
