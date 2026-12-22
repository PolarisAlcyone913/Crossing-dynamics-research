import sys; import pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sympy as sp
from jet2 import jet, c, R, k, lam
r=sp.sqrt(3); kk=sp.Symbol('k'); h=1-kk; A=2*sp.pi/3; T=c(1/r)
def first(v):
    for j,x in enumerate(v,1):
        if sp.simplify(x)!=0: return j, sp.factor(x)
    return None
def contrast(N,e,ph,lag,M,cut=False):
    W={}
    if cut: W[frozenset({N//2,(N//2+1)%N})]=R(0)
    Wd=dict(W); Wd[frozenset({e%N,(e+1)%N})]=k
    a=jet(N,ph,Wd,lag,M); b=jet(N,ph,W,lag,M)
    return first([x-y for x,y in zip(a,b)])
pair={0:-A,1:A}
print("== paired kick vs uniform, rings and paths")
for N in (12,13,15,16,20):
    for cut in (False,True):
        print(N,'path' if cut else 'ring','L',contrast(N,-2,pair,T,6,cut),'R',contrast(N,2,pair,T,6,cut),flush=True)
print("== reversed pair, single kick (N=12 ring)")
print('reversed L',contrast(12,-2,{0:A,1:-A},T,6),'R',contrast(12,2,{0:A,1:-A},T,6))
print('single  L',contrast(12,-2,{0:-A},T,6),'R',contrast(12,2,{0:-A},T,6))
print("== theta1=b variation, left 8 h v^2 / r with v=r+f(b+A)")
for b in (0,-A,sp.pi/3,sp.pi,-sp.pi/2):
    ph={0:-A,1:b} if b!=0 else {0:-A}
    got=contrast(12,-2,ph,T,6)
    v=r+sp.sin(b+A)+(1-sp.cos(b+A))/r
    print('b=',b,'L',got,'pred 5,',sp.factor(sp.simplify(8*h*v**2/r)),' R',contrast(12,2,ph,T,6),flush=True)
print("== lag controls, paired, N=12")
for lg in (0,1/(2*r),2/r):
    print('lam=',lg,'L',contrast(12,-2,pair,c(lg),4),'R',contrast(12,2,pair,c(lg),4))
print("== placement sweep N=12 and 16 ring, through order 6")
for N in (12,16):
    print(N,{e:contrast(N,e,pair,T,6) for e in range(-N//2+1,N//2+1)},flush=True)
