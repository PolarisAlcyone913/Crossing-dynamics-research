import sys, time
import pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from jet import *
import sympy as sp
r=sp.sqrt(3)
sa,ca,s2a,c2a = r/2, -sp.Rational(1,2), -r/2, -sp.Rational(1,2)
lagT = R(K3.from_sympy(1/r))
def run(N,m,lag,M):
    B=jet(N,N//2,lag,M,sa,ca,s2a,c2a)
    L=jet(N,-(m+1),lag,M,sa,ca,s2a,c2a)
    Rr=jet(N,m+1,lag,M,sa,ca,s2a,c2a)
    f=lambda a,b:[sp.factor(to_sym(x-y)) for x,y in zip(a,b)]
    return [sp.factor(to_sym(x)) for x in B], f(L,B), f(Rr,B), f(L,Rr)
t0=time.time()
B,LB,RB,LR = run(12,1,lagT,5)
print('B',B); print('L-B',LB); print('R-B',RB); print('L-R',LR); print(time.time()-t0)
B,LB,RB,LR = run(12,1,lam,3)
print('generic L-B',LB); print('R-B',RB); print('L-R',LR)
