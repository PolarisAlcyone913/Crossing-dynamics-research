"""Supplemental known-answer checks. Same exact polynomial arithmetic as verify.py.
These test v3.1 boundary extensions, not new distances or independent replications.
"""
from verify import run, verify, f, fp, l, K
# Right placement on tight odd rings. Coincident placement vs uniform at the floor.
# Each call checks all lower derivatives and the signed polynomial at order 2m+1.
# L=R=B follows at all orders from edge equality, not finite Taylor truncation.
for m in (1,2,4,5):
    N=2*m+2
    assert (-m-1)%N == (m+1)%N == N//2
    for b in (0,6,10,12,-12):
        q=fp(-b)*f(b)
        verify(2*m+3, m+1,None,m,12,b,l,2*m+1,q)
        verify(N,-m-1,None,m,12,b,l,2*m+1,q)
# 90 degree mirror control in Section 6, still relative to B.
for e in (-2,2):
    verify(12,e,6,1,9,9,K.zero,4,K(6))
