"""Harbor Claude: read-only checks of Casper's second-kick note (CD-001, 2026-12-18).
Arithmetic, static equilibria and linear algebra only. No time stepping."""
import json
from mpmath import mp, mpf, pi, sin, cos, asin, sqrt, log, tanh, findroot, matrix, eigsy
mp.dps = 40
P = pi/4
out = {}
# ---- Section 2 constants
a = 1 - 1/sqrt(2); b = (sqrt(2)-1)/P
I = P/b - (a/b**2)*log(1 + b*P/a)
C = mpf(18)/25
VT = 1 - sin(P - C*P**2)
disc = mpf('0.18432')**2 - 4*mpf('1.0368')*mpf('0.01808')
out['sec2'] = {
 'a': float(a), 'b': float(b), 'delay_integral_bound': float(I),
 'tanh_of_integral': float(tanh(I)), 'tanh_0.57': float(tanh(mpf('0.57'))),
 'VT_upper': float(VT), 'ceiling_start_2C_sin_dstar_lo': float(2*C*sin(mpf(129.97)*pi/180)),
 'ceiling_start_2C_sin_dstar_hi': float(2*C*sin(mpf(127.17)*pi/180)),
 'quad_discriminant': float(disc),
 'chord_cos_slope_exact': float((1-cos(P))/P),
 'case1_V_lower': float(a+mpf('0.2')*b), 'case1_ratio': float((a+mpf('0.2')*b)/mpf('0.67')),
 'case2_time': float(mpf('0.2')/a), 'ln2': float(log(2)),
 'case2_Zratio': float(mpf('0.52')/(1+mpf('0.26'))), 'case2_Vratio': float(a/mpf('0.67')),
}
# exact form of the quadratic from (1+2Cy)(1-Cy) < 2C(c0 + c1 y)
c0, c1 = mpf('0.707'), mpf('0.372')
out['sec2']['quad_coeffs_derived'] = [float(2*C*c0-1), float(2*C*c1 - C), float(2*C**2)]
# ---- Section 1 exact sign window and kappa=eps velocities
eps = mpf('0.01')
F = lambda xi, k: 2*(cos(2*xi+2*k) - cos(k))
out['sec1'] = {'pre_kick': [float(F(eps,0)), float(F(-eps,0)), float(-4*sin(eps)**2)],
  'kappa_eps_Pminus_over_eps2': float(F(-eps,eps)/eps**2), 'kappa_eps_Pplus_over_eps2': float(F(eps,eps)/eps**2),
  'zero_Pminus_at_2eps_over_3': float(F(-eps, 2*eps/3)), 'zero_Pminus_at_2eps': float(F(-eps,2*eps)),
  'F0_inward_max_over_h_in_(0,P]': float(max(F(0,-P*j/200) for j in range(1,201)))}
# ---- Section 3 equilibria for nine rings
rings = []
for N in (12,16,20):
  for k in (mpf('0.5'),mpf('0.7'),mpf('0.9')):
    m = N//2
    gE = lambda q: asin(q/k) + (N-1)*asin(q) - 2*pi
    gJ = lambda q: asin(q/k) + (N-3)*asin(q) - pi
    qE = findroot(gE, k*mpf('0.5')); qJ = findroot(gJ, k*mpf('0.3'))
    bE, aE, bJ, aJ = asin(qE), asin(qE/k), asin(qJ), asin(qJ/k)
    E = [pi - (i+mpf(1)/2)*bE for i in range(m)]
    J = [(m-1-i)*bJ + aJ/2 for i in range(m)]
    def jac(p):
      A = matrix(m,m)
      for i in range(m):
        if i == 0: A[0,0] += -2*cos(2*p[0])
        else:
          c = cos(p[i-1]-p[i]); A[i,i] -= c; A[i,i-1] += c; A[i-1,i] += c; A[i-1,i-1] -= c
      A[m-1,m-1] -= 2*k*cos(2*p[m-1])
      return A
    def eig(p):
      ev = eigsy(jac(p), eigvals_only=True); return sorted([float(v) for v in ev])
    def resid(p):
      bb = [-sin(2*p[0])] + [sin(p[i-1]-p[i]) for i in range(1,m)] + [k*sin(2*p[m-1])]
      return float(max(abs(bb[i]-bb[i+1]) for i in range(m)))
    eJ, eE, e0 = eig(J), eig(E), eig([mpf(0)]*m)
    vals, vecs = eigsy(jac(J))
    imax = max(range(m), key=lambda i: vals[i]); lvec = [float(vecs[i,imax]) for i in range(m)]
    sgn = 1 if lvec[0] > 0 else -1
    rings.append({'N':N,'k':float(k),'beta_E_deg':float(bE*180/pi),'beta_E_le_30':bool(bE<=pi/6),
      'J_deg':[float(v*180/pi) for v in J],'E_minus_J_min_deg':float(min(E[i]-J[i] for i in range(m))*180/pi),
      'J_min_deg':float(min(J)*180/pi),'resid_J':resid(J),'resid_E':resid(E),
      'J_first_diag_minus_cosbeta':float(jac(J)[0,0]-cos(bJ)),
      'eig_J':eJ,'n_positive_eig_J':sum(1 for v in eJ if v>0),'max_eig_E':eE[-1],'max_eig_0':e0[-1],
      'perron_vector_J_all_positive':all(sgn*v>0 for v in lvec),
      'tie120_xdd':None})
out['sec3_rings'] = rings
# ---- Section 6: 120 degree tie
x = 2*pi/3; y = 0
xd = -sin(2*x) - sin(x-y); yd = sin(x-y)
xdd = -2*cos(2*x)*xd - cos(x-y)*(xd - yd)
out['sec6_tie120'] = {'xdot0': float(xd), 'xddot0': float(xdd), 'minus_sqrt3_over_4': float(-sqrt(3)/4), 'Delta_ddot': float(2*xdd)}
# Section 6 peak correction from the exact event derivatives (Taylor minimisation, symbolic small-eps check)
bt = mpf('0.6')
for e in (mpf('1e-2'), mpf('1e-3')):
  S = 4*sin(e)**2; D2 = 8*sin(2*e)*sin(e)**2; D3 = 2*bt**2
  rel = (D2**2/(2*D3))/S
  out.setdefault('sec6_peak', []).append({'eps': float(e), 'rel_over_16eps4_div_b2': float(rel/(16*e**4/bt**2))})
print(json.dumps(out, indent=1))
