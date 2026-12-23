"""Harbor's own exact check of the 26 Grok comparisons (stdlib only, no packet code).
Arithmetic: exact over Q(sqrt3)[k] with Fractions. Taylor coefficients by the
standard sin/cos series recurrence. Prints first nonzero ordinary derivative of
Delta_X - Delta_B (Delta = theta_1 - theta_0) and its value / (sqrt3 (1-k)).
"""
from fractions import Fraction as F
from math import factorial
import sys

class Q3:  # a + b*sqrt3
    __slots__=("a","b")
    def __init__(s,a=0,b=0): s.a=F(a); s.b=F(b)
    def __add__(s,o): return Q3(s.a+o.a,s.b+o.b)
    def __sub__(s,o): return Q3(s.a-o.a,s.b-o.b)
    def __mul__(s,o): return Q3(s.a*o.a+3*s.b*o.b, s.a*o.b+s.b*o.a)
    def sc(s,r): return Q3(s.a*r,s.b*r)
    def iz(s): return s.a==0 and s.b==0
    def inv(s):
        d=s.a*s.a-3*s.b*s.b; return Q3(s.a/d,-s.b/d)
    def __repr__(s):
        return f"{s.a}" if s.b==0 else (f"{s.b}*sqrt3" if s.a==0 else f"({s.a}+{s.b}*sqrt3)")
Z=Q3(); ONE=Q3(1)
# polys in k: list of Q3
def padd(p,q):
    n=max(len(p),len(q)); return [ (p[i] if i<len(p) else Z)+(q[i] if i<len(q) else Z) for i in range(n)]
def psub(p,q): return padd(p,[c.sc(-1) for c in q])
def pmul(p,q):
    if not p or not q: return []
    r=[Z]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        if a.iz(): continue
        for j,b in enumerate(q):
            if not b.iz(): r[i+j]=r[i+j]+a*b
    return r
def psc(p,x): return [c.sc(x) for c in p]
def pq(p,x): return [c*x for c in p]
def piz(p): return all(c.iz() for c in p)
def ptrim(p):
    p=list(p)
    while p and p[-1].iz(): p.pop()
    return p

S3H=Q3(0,F(1,2))  # sqrt3/2
def trig(m6):  # sin, cos of m6*pi/3
    m6%=6
    return {0:(Z,ONE),1:(S3H,Q3(F(1,2))),2:(S3H,Q3(F(-1,2))),3:(Z,Q3(-1)),4:(S3H.sc(-1),Q3(F(-1,2))),5:(S3H.sc(-1),Q3(F(1,2)))}[m6]

def jets(N,weak,lam,M):
    """Return list D[n] (n=0..M) of Taylor coefficients of theta_1-theta_0 as k-polys."""
    th=[0]*N; th[0]=-2; th[1]=2   # units of pi/3
    a=[[[Q3(0)]] for _ in range(N)]  # a[i][n] poly; theta deviations from initial
    g0=[(th[(e+1)%N]-th[e]) for e in range(N)]
    S=[[ [trig(g0[e])[0]] ] for e in range(N)]
    C=[[ [trig(g0[e])[1]] ] for e in range(N)]
    w=[[Z,ONE] if e==weak%N else [ONE] for e in range(N)]  # weak edge weight k
    # g[e][n] for n>=1 are deviations of gaps
    g=[[[]] for e in range(N)]
    for n in range(M):
        # S,C known up to n; compute RHS[n]
        rhs=[[] for _ in range(N)]
        for e in range(N):
            one_minus_c = psub([ONE] if n==0 else [],C[e][n])
            lc = pq(one_minus_c,lam)
            fp = pmul(w[e],padd(S[e][n],lc))
            fm = pmul(w[e],padd(psc(S[e][n],-1),lc))
            rhs[e]=padd(rhs[e],fp); j=(e+1)%N; rhs[j]=padd(rhs[j],fm)
        for i in range(N): a[i].append(psc(rhs[i],F(1,n+1)))
        for e in range(N): g[e].append(psub(a[(e+1)%N][n+1],a[e][n+1]))
        nn=n+1
        for e in range(N):
            s=[];c=[]
            for j in range(1,nn+1):
                gj=g[e][j]
                if piz(gj): continue
                s=padd(s,psc(pmul(gj,C[e][nn-j]),F(j,nn)))
                c=padd(c,psc(pmul(gj,S[e][nn-j]),F(-j,nn)))
            S[e].append(s); C[e].append(c)
    return [psub(a[1][n],a[0][n]) for n in range(M+1)]

def first(N,X,lam,M):
    A=jets(N,X,lam,M); B=jets(N,N//2,lam,M)
    for n in range(1,M+1):
        d=ptrim(psub(A[n],B[n]))
        if d: return n, psc(d,factorial(n))
    return None,None

lam3=Q3(0,F(1,3))
unit=[Q3(0,1),Q3(0,-1)]  # sqrt3(1-k)
def ratio(d):
    # check d == c*sqrt3*(1-k), return c
    if len(d)!=2: return None
    c=d[0]*Q3(0,1).inv()
    return c if (d[1]+d[0]).iz() else None
cases=[(N,m,lam3,'1/sqrt3') for N in (16,20) for m in range(1,6)]+[(12,4,lam3,'1/sqrt3'),(12,5,lam3,'1/sqrt3'),(12,1,Z,'0')]
M=int(sys.argv[1]) if len(sys.argv)>1 else 16
print("N,m,lambda,side,edge,B,first_order,multiplier_of_sqrt3(1-k),searched_through")
for N,m,lam,ls in cases:
    for side in 'LR':
        e=(-(m+1) if side=='L' else m+1)%N
        if e==N//2:
            print(f"{N},{m},{ls},{side},{e},{N//2},identity (same edge as B),0,n/a"); continue
        n,d=first(N,e,lam,M)
        print(f"{N},{m},{ls},{side},{e},{N//2},{n},{ratio(d) if d else None},{M}", flush=True)
