"""Opposite edge vs U. Exact known targets, same recurrence as verify.py.
Angles in calls use 10-degree units. The equal-kick test is a finite check only.
"""
from verify import verify, l, r, K
for m in range(1,6):
    N=2*m+2
    for b,value in [(0,2*r),(6,K(8*(N-1))/r),(-12,K.zero)]:
        verify(N,N//2,None,m,12,b,l,N,value)
