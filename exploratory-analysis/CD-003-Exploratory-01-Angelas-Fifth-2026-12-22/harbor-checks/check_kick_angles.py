import sys
import pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from jet import *
import sympy as sp
r=sp.sqrt(3); kk=sp.symbols('k'); h=1-kk
def J(N,e,lag,M,ang): return [to_sym(x) for x in jet(N,e,R(K3.from_sympy(lag)),M,*ang)]
def first(lst):
    for i,x in enumerate(lst):
        if sp.simplify(x)!=0: return i+1, sp.factor(x)
    return None, 0
angles={'pi/6':sp.pi/6,'pi/3':sp.pi/3,'pi/2':sp.pi/2,'2pi/3':2*sp.pi/3,'5pi/6':5*sp.pi/6}
bad=0
for name,a in angles.items():
    sa,ca,s2a,c2a=[sp.nsimplify(sp.simplify(v)) for v in (sp.sin(a),sp.cos(a),sp.sin(2*a),sp.cos(2*a))]
    ang=(sa,ca,s2a,c2a)
    cases=[('neither',sp.Integer(2)),('source',sp.nsimplify(sp.simplify((1+ca)/sa))),('slope',sp.nsimplify(sp.simplify(-ca/sa)))]
    for case,lag in cases:
        U=sp.simplify(-sa+lag*(1-ca)); W=sp.simplify(ca+lag*sa)
        for m in (1,2,3):
            for N in (2*m+6,2*m+8):
                d=2*m+1
                if U==0 and W==0: o,v=2*m+3,4*(m+1)*r*h; case2='both'
                elif U==0: o,v=d+1,4*h*sa*(1+ca)*W; case2='source'
                elif W==0: o,v=d+1,-2*d*h*U; case2='slope'
                else: o,v=d,-h*U*W; case2='neither'
                L=J(N,-(m+1),lag,o+1,ang); B=J(N,N//2,lag,o+1,ang)
                oo,vv=first([x-y for x,y in zip(L,B)])
                ok = oo==o and sp.simplify(vv-v)==0
                bad+= not ok
                print(f"a={name} lam={lag} {case2} m={m} N={N}: got order {oo} {vv}; predicted {o} {sp.factor(v)} [{ok}]",flush=True)
print("failures",bad)
