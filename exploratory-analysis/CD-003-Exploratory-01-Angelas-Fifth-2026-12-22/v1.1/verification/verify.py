# Exact known-answer checks over Q(zeta_36)[k]. No floating point.
# Standard rows: PASS N edge base m a_deg b_deg order status. None denotes U.
# 100-degree rows: PASS 100 degrees edge order (source-only then slope-only).
# "nonzero" assumes k != 1. "zero through n" makes no higher-order claim.
if not __debug__:
    raise RuntimeError("Run Python without -O so checks execute.")
from sympy import QQ
from math import comb
K=QQ.cyclotomic_field(36); z=K.unit
R=K.poly_ring("k"); k=R.gens[0]
def sn(n):return (z**(n%36)-z**(-n%36))/(2*z**9)
def cs(n):return (z**(n%36)+z**(-n%36))/K(2)
def run(N,e,a,l,M,b):
 t=[-a,b]+[0]*(N-2)
 g=[t[(i+1)%N]-t[i] for i in range(N)]
 S=[[R(sn(x))] for x in g];C=[[R(cs(x))] for x in g];V=[]
 for n in range(M):
  w=[R.zero]*N
  for i in range(N):
   L=k if e is not None and i==e%N else R.one
   d=R(l)*(int(n==0)-C[i][n])
   w[i]+=L*(d+S[i][n]);w[(i+1)%N]+=L*(d-S[i][n])
  V.append([w[(i+1)%N]-w[i] for i in range(N)])
  if n+1==M:break
  for i in range(N):
   if not any(V[j][i] for j in range(n+1)):S[i].append(R.zero);C[i].append(R.zero);continue
   def prod(A):return sum(comb(n,j)*A[i][j]*V[n-j][i] for j in range(n+1))
   S[i].append(prod(C));C[i].append(-prod(S))
 return [v[0] for v in V]
r=2*cs(3); l=K.one/r
def f(x):return sn(x)+l*(1-cs(x))
def fp(x):return cs(x)+l*sn(x)
def verify(N,e,base,m,a,b,L,n,value):
 A=run(N,e,a,L,n,b); B=run(N,base,a,L,n,b)
 D=[x-y for x,y in zip(A,B)]
 assert not any(D[:-1]) and D[-1]==R(value)*(1-k),(N,e,b,n,D)
 print('PASS',N,e,base,m,10*a,10*b,n,'nonzero' if value else 'zero through n')
if __name__ == "__main__":
    for m in (1,2,4):
     for b in (0,6,10,12,-12):
      v=f(12)+f(b+12); c=4*(m+1)*v/r; q=fp(-b)*f(b)
      for N,base,val in [(2*m+4,None,c*v),(2*m+4,m+2,c*v-q),(2*m+3,None,(v+f(b))*(c+fp(-b)))]:
       verify(N,-m-1,base,m,12,b,l,2*m+3,val)
      verify(2*m+4,m+2,None,m,12,b,l,2*m+3,q)
    for e in (-2,2):
     verify(12,e,6,1,12,12,K.zero,3,-r/4)
     for L in [cs(5)/sn(5),-cs(10)/sn(10)]:
      A=run(12,e,10,L,4,10);B=run(12,6,10,L,4,10)
      n=next(i for i,(x,y) in enumerate(zip(A,B),1) if x!=y)
      assert n==(4 if e<0 else 3)
      print('PASS 100 degrees',e,n)
