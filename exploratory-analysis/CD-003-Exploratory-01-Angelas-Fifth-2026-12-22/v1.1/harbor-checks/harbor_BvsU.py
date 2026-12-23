import sys
sys.argv=['x','1']
exec(open('harbor_grok26.py').read().split('cases=')[0])
def jetsU(N,lam,M):
    return jets(N,10**9+1,lam,M) if (10**9+1)%N not in range(N) else None
for N,M in ((12,13),(16,17),(20,21)):
    # use a weak index that maps to an edge we then neutralise: weight list trick -> run with k-poly, compare B vs U by setting U as weak edge with k=1 substitution
    A=jets(N,N//2,lam3,M)
    # U: evaluate B's polys at k=1 equals U
    for n in range(1,M+1):
        d=ptrim(A[n]); 
        # D_B-D_U = A(k) - A(1)
        at1=Q3()
        for c in A[n]: at1=at1+c
        diff=ptrim([ (A[n][0]-at1) ]+A[n][1:]) if A[n] else []
        if diff:
            print(N,"B first differs from U at order",n,"value/(sqrt3(1-k)):",ratio(psc(diff,factorial(n)))); break
