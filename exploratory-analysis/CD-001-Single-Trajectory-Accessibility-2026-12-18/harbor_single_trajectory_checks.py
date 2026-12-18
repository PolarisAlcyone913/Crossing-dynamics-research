"""Harbor Claude: read-only checks of Casper's single-trajectory construction (CD-001, 2026-12-18).
Identities, static equilibria and linear algebra only. No time stepping; h0 is not estimated."""
import json, random
from mpmath import mp, mpf, pi, sin, cos, asin, findroot, matrix, eigsy
mp.dps = 40
P = pi/4
out = {}
# 1. Vector-field difference identity between p(T) and Q0 = p(T) - h e0
random.seed(7)
def f01(x, y, z):
    return (-sin(2*x) - sin(x-y), sin(x-y) - sin(y-z))
worst = mpf(0)
for _ in range(200):
    h = mpf(random.uniform(0.01, 0.78)); z = mpf(random.uniform(0, 0.3))
    a0, a1 = f01(3*P, P, z); q0, q1 = f01(3*P-h, P, z)
    worst = max(worst, abs((a0-q0) - (cos(h)-cos(2*h))), abs((a1-q1) - (1-cos(h))))
out['fdiff_identity_max_error'] = float(worst)
out['x_velocity_at_tip'] = float(f01(3*P, P, mpf('0.1'))[0])
out['min_cos_h_minus_cos_2h_on_(0,41deg]'] = float(min(cos(h)-cos(2*h) for h in [mpf(j)/100*pi/180 for j in range(1, 4101)]))
# 2. Upper bound 3P - J0 on h_c, and full-ring Hessians
rings = []
for N in (12, 16, 20):
    for k in (mpf('0.5'), mpf('0.7'), mpf('0.9')):
        m = N//2
        qE = findroot(lambda q: asin(q/k) + (N-1)*asin(q) - 2*pi, k*mpf('0.5'))
        qJ = findroot(lambda q: asin(q/k) + (N-3)*asin(q) - pi, k*mpf('0.3'))
        bE, aE, bJ, aJ = asin(qE), asin(qE/k), asin(qJ), asin(qJ/k)
        half = {'E': [pi-(i+mpf(1)/2)*bE for i in range(m)], 'J': [(m-1-i)*bJ + aJ/2 for i in range(m)], '0': [mpf(0)]*m}
        res = {'N': N, 'k': float(k), 'upper_bound_3P_minus_J0_deg': float((3*P - half['J'][0])*180/pi)}
        for name, p in half.items():
            # full ring: nodes 0..N-1, node m-1-i ... build theta with central pair (m-1, m) = (-x, x)
            theta = [mpf(0)]*N
            for i in range(m):
                theta[m+i] = p[i]; theta[m-1-i] = -p[i]
            H = matrix(N, N); neg_offdiag = 0
            for e in range(N):
                a_, b_ = e, (e+1) % N
                K = k if e == N-1 else mpf(1)
                c = K*cos(theta[b_]-theta[a_])
                H[a_,a_] += c; H[b_,b_] += c; H[a_,b_] -= c; H[b_,a_] -= c
                if c < 0: neg_offdiag += 1
            ev = sorted(float(v) for v in eigsy(H, eigvals_only=True))
            res[name] = {'hessian_negative': sum(1 for v in ev if v < -1e-20), 'hessian_zero': sum(1 for v in ev if abs(v) < 1e-20),
                         'smallest_two': ev[:2], 'bonds_with_negative_stiffness': neg_offdiag}
        rings.append(res)
out['rings'] = rings
print(json.dumps(out, indent=1))
