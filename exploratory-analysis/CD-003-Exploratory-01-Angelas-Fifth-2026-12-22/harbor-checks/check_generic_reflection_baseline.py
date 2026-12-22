import sys, time
import pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from jet import *
import sympy as sp
r=sp.sqrt(3); kk,ll=sp.symbols('k lam'); h=1-kk
A23=(r/2, -sp.Rational(1,2), -r/2, -sp.Rational(1,2))
lagT = R(K3.from_sympy(1/r))
def J(N,e,lag,M,ang=A23): return [to_sym(x) for x in jet(N,e,lag,M,*ang)]
def first(lst):
    for i,x in enumerate(lst):
        if sp.simplify(x)!=0: return i+1, sp.factor(x)
    return None, 0
print("== generic lambda, order 2m+1 (also check lower orders vanish)")
for m in range(1,5):
    for N in (2*m+4, 2*m+6):
        M=2*m+1
        B=J(N,N//2,lam,M); L=J(N,-(m+1),lam,M); Rr=J(N,m+1,lam,M)
        dl=[sp.expand(a-b) for a,b in zip(L,B)]; dr=[sp.expand(a-b) for a,b in zip(Rr,B)]
        okl = all(x==0 for x in dl[:-1]) and sp.simplify(dl[-1]+r*h*(r*ll-1)**2/4)==0
        okr = all(x==0 for x in dr[:-1]) and sp.simplify(dr[-1]+r*h*(r*ll+1)**2/4)==0
        okd = sp.simplify(dl[-1]-dr[-1]-3*ll*h)==0
        print(f"m={m} N={N} L {okl} R {okr} L-R {okd}", flush=True)
print("== reflection Delta_L(lam) = Delta_R(-lam), full jets; and lam=0 mirror")
for m in (1,2):
    N=2*m+6; M=2*m+4
    L=J(N,-(m+1),lam,M); Rr=J(N,m+1,lam,M)
    ok=all(sp.expand(a-b.subs(ll,-ll))==0 for a,b in zip(L,Rr))
    B=J(N,N//2,lam,M); okB=all(sp.expand(b-b.subs(ll,-ll))==0 for b in B)
    ok0=all(sp.expand((a-b).subs(ll,0))==0 for a,b in zip(L,Rr))
    print(f"m={m} N={N} reflection {ok} B even {okB} lam0 mirror {ok0}", flush=True)
print("== B minus all-unit X")
for N in (6,8,10,12):
    for lag,name in ((lagT,'tuned'),(lam,'lam')):
        B=J(N,N//2,lag,N-1)
        d=[sp.expand(b-b.subs(kk,1)) for b in B]
        o,v=first(d)
        print(f"N={N} {name}: first order {o} value {v}  expected order {N-1} value -sqrt3*h", flush=True)
