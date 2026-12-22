"""Exact derivative check for every point in Figs 2–3 and the full curves in Fig 1."""
import sympy as s
from math import comb
k,l=s.symbols('k lambda')
r=s.sqrt(3)
def gap(N,e,a,L,n):
    x=[-a,a]+[0]*(N-2)
    g=[x[(i+1)%N]-x[i] for i in range(N)]
    S=[[s.sin(t)] for t in g]
    C=[[s.cos(t)] for t in g]
    V=[]
    for j in range(n):
        w=[0]*N
        for i in range(N):
            c=k if i==e%N else 1
            d=L*(int(j==0)-C[i][j])
            w[i]+=c*(S[i][j]+d)
            w[(i+1)%N]+=c*(-S[i][j]+d)
        V.append([s.expand(w[(i+1)%N]-w[i]) for i in range(N)])
        if j==n-1: break
        for i in range(N):
            def prod(A):
                return s.expand(sum(comb(j,p)*A[i][p]*V[j-p][i] for p in range(j+1)))
            S[i].append(prod(C))
            C[i].append(-prod(S))
    return [v[0] for v in V]
def check(N,e,angle,L,n,value):
    a=angle*s.pi/180
    D=[s.expand(x-y) for x,y in zip(gap(N,e,a,L,n),gap(N,N//2,a,L,n))]
    assert D[:-1]==[0]*(n-1) and s.expand(D[-1]-(1-k)*value)==0,D
    print('PASS',N,e,angle,L,n,s.factor(D[-1]),flush=True)
for sign in [-1,1]:
    check(12,2*sign,120,l,3,-r*(r*l+sign)**2/4)
for angle,L,n,val in [(90,2,3,-2),(90,1,4,4),(90,0,4,6),(120,1/r,5,8*r)]:
    check(12,-2,angle,L,n,val)
for m in (1,2,3):
    for N in (12,16,20):
        check(N,-m-1,120,1/r,2*m+3,4*(m+1)*r)
        check(N,m+1,120,1/r,2*m+1,-r)
