"""Harbor Claude: checks of the generalized velocity formula and its boundary
conditions (Master Log Entry 002, consolidated milestone; attributed there to
Weifang Mohong, verified there by Axioma Gemini). Own code, exact arithmetic."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sympy as sp
from jet2 import jet, c, R, k
r=sp.sqrt(3); kk=sp.Symbol('k'); h=1-kk; A=2*sp.pi/3; T=c(1/r); lam=1/r
f=lambda x: sp.sin(x)+lam*(1-sp.cos(x)); fp=lambda x: sp.cos(x)+lam*sp.sin(x)
def first(v):
    for j,x in enumerate(v,1):
        if sp.simplify(x)!=0: return j, sp.nsimplify(sp.factor(sp.simplify(x)))
    return None, 0
def contrast(N,e,ph,M,ref):
    Wd={frozenset({e%N,(e+1)%N}):k}
    a=jet(N,ph,Wd,T,M)
    if ref=='U': b=jet(N,ph,{},T,M)
    else: b=jet(N,ph,{frozenset({N//2,(N//2+1)%N}):k},T,M)
    return first([x-y for x,y in zip(a,b)])
bad=0
def rep(label,got,o,val):
    global bad
    ok = got[0]==o and sp.simplify(got[1]-val)==0
    bad += not ok
    print(f"{label}: got {got}; predicted order {o} value {sp.nsimplify(sp.simplify(val))} [{ok}]",flush=True)
bs=[0,sp.pi/6,sp.pi/3,sp.pi/2,A,5*sp.pi/6,sp.pi,-sp.pi/2,-sp.pi/3,-A]
print("closed form v = f(120)+f(b+120) = (2/sqrt3)(2+cos b):",
      all(sp.simplify(f(A)+f(sp.Symbol('b')+A)-(2/r)*(2+sp.cos(sp.Symbol('b'))))==0 for _ in [0]))
print("== uniform baseline, N >= 2m+4 even and odd")
for m in (1,2):
    for N in (2*m+4,2*m+5,2*m+6):
        for b in bs:
            v=(2/r)*(2+sp.cos(b))
            rep(f"U m={m} N={N} b={b}",contrast(N,-(m+1),{0:-A,1:b},2*m+3,'U'),2*m+3,4*(m+1)/r*v**2*h)
print("== opposite-edge baseline B, even N")
for m in (1,2):
    for N in (2*m+4,2*m+6):
        for b in bs:
            v=(2/r)*(2+sp.cos(b))
            val=4*(m+1)/r*v**2*h - (fp(-b)*f(b)*h if N==2*m+4 else 0)
            rep(f"B m={m} N={N} b={b}",contrast(N,-(m+1),{0:-A,1:b},2*m+3,'B'),2*m+3,val)
print("== tight odd ring N = 2m+3, uniform baseline")
for m in (1,2,3):
    N=2*m+3
    for b in bs:
        v=(2/r)*(2+sp.cos(b))
        val=(v+f(b))*(4*(m+1)/r*v+fp(-b))*h
        rep(f"odd m={m} N={N} b={b}",contrast(N,-(m+1),{0:-A,1:b},2*m+3,'U'),2*m+3,val)
print("== m = 0 (edge -1), paired kick, N=12, uniform:",contrast(12,-1,{0:-A,1:A},3,'U'))
print("failures",bad)
