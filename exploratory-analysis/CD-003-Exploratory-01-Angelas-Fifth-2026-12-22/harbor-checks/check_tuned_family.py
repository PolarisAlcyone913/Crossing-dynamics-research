import sys, time
import pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from jet import *
import sympy as sp
r=sp.sqrt(3); kk,ll=sp.symbols('k lam'); h=1-kk
sa,ca,s2a,c2a = r/2, -sp.Rational(1,2), -r/2, -sp.Rational(1,2)
lagT = R(K3.from_sympy(1/r))
def J(N,e,lag,M): return [to_sym(x) for x in jet(N,e,lag,M,sa,ca,s2a,c2a)]
def first(lst):
    for i,x in enumerate(lst):
        if sp.simplify(x)!=0: return i+1, sp.factor(x)
    return None, 0
for m in range(1,7):
    for N in (2*m+4, 2*m+6, 2*m+8):
        t0=time.time()
        M=2*m+4
        B=J(N,N//2,lagT,M); L=J(N,-(m+1),lagT,M); Rr=J(N,m+1,lagT,M)
        oL,vL=first([a-b for a,b in zip(L,B)]); oR,vR=first([a-b for a,b in zip(Rr,B)]); oD,vD=first([a-b for a,b in zip(L,Rr)])
        expL = (4*m+5 if N==2*m+4 else 4*(m+1))*r*h
        okL = (oL==2*m+3 and sp.simplify(vL-expL)==0)
        okR = (oR==2*m+1 and sp.simplify(vR+r*h)==0)
        okD = (oD==2*m+1 and sp.simplify(vD-r*h)==0)
        print(f"m={m} N={N} tuned: L-B order {oL} val {vL} [{okL}]  R-B order {oR} val {vR} [{okR}]  L-R order {oD} val {vD} [{okD}]  {time.time()-t0:.1f}s", flush=True)
