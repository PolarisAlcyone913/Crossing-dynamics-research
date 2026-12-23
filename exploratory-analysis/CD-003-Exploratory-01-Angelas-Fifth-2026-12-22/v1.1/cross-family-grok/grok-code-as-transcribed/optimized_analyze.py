import sympy as sp
from functools import lru_cache

# Precompute the expression for d^n / dtau^n f(g(tau)) |_{0} in terms of symbols for g0, gp1, gp2, ...
tau = sp.symbols('tau')
g_func = sp.Function('g')
lam_sym = sp.symbols('lam')

@lru_cache(maxsize=None)
def get_deriv_expression(order):
    if order == 0:
        return sp.sin(g_func(0)) + lam_sym * (1 - sp.cos(g_func(0)))
    h = sp.sin(g_func(tau)) + lam_sym * (1 - sp.cos(g_func(tau)))
    dh = sp.diff(h, tau, order)
    return dh.subs(tau, 0)

def get_nth_deriv_of_f_g(order, g0, g_derivs, lam):
    # g_derivs: list of length >= order, g_derivs[j] = g^{(j+1)}(0)
    expr = get_deriv_expression(order)
    # Now substitute
    subs_dict = {g_func(0): g0, lam_sym: lam}
    for m in range(1, order+1):
        # The Subs or Derivative at 0
        # From earlier, they appear as Subs(Derivative(g(tau), (tau, m)), tau, 0)
        deriv_term = sp.Subs(sp.Derivative(g_func(tau), tau, m), tau, 0)
        if m-1 < len(g_derivs):
            subs_dict[deriv_term] = g_derivs[m-1]
        else:
            subs_dict[deriv_term] = 0
    # Also pure g(0) already, but some may be without Subs
    result = expr.xreplace(subs_dict)
    # In case some not replaced, try subs
    result = result.subs(subs_dict)
    return sp.simplify(result)

def compute_delta_derivs(N, special_edge, max_order, lam, k):
    theta_derivs = [[sp.Integer(0) for _ in range(N)] for _ in range(max_order + 1)]
    theta_derivs[0][0] = -2 * sp.pi / 3
    theta_derivs[0][1] = 2 * sp.pi / 3
    weights = [sp.Integer(1) for _ in range(N)]
    weights[special_edge % N] = k
    for ord_ in range(1, max_order + 1):
        for i in range(N):
            left_idx = (i - 1) % N
            right_idx = (i + 1) % N
            # left
            diff_left_0 = theta_derivs[0][left_idx] - theta_derivs[0][i]
            diff_left_higher = [theta_derivs[m][left_idx] - theta_derivs[m][i] for m in range(1, ord_)]
            f_left = get_nth_deriv_of_f_g(ord_ - 1, diff_left_0, diff_left_higher, lam)
            # right
            diff_right_0 = theta_derivs[0][right_idx] - theta_derivs[0][i]
            diff_right_higher = [theta_derivs[m][right_idx] - theta_derivs[m][i] for m in range(1, ord_)]
            f_right = get_nth_deriv_of_f_g(ord_ - 1, diff_right_0, diff_right_higher, lam)
            rhs = weights[left_idx] * f_left + weights[i] * f_right
            theta_derivs[ord_][i] = rhs  # delay simplify
        # Simplify all at this order to keep size down
        for i in range(N):
            theta_derivs[ord_][i] = sp.simplify(theta_derivs[ord_][i])
    delta_derivs = [sp.simplify(theta_derivs[ord_][1] - theta_derivs[ord_][0]) for ord_ in range(max_order + 1)]
    return delta_derivs

def find_first_nonzero_diff(N, m, lam, max_order=15):
    k = sp.symbols('k', positive=True)
    L_edge = (-(m + 1)) % N
    R_edge = (m + 1) % N
    B_edge = (N // 2) % N
    print(f"N={N}, m={m}, L_edge={L_edge}, R_edge={R_edge}, B_edge={B_edge}, lam={lam}")
    deltas_L = compute_delta_derivs(N, L_edge, max_order, lam, k)
    deltas_R = compute_delta_derivs(N, R_edge, max_order, lam, k)
    deltas_B = compute_delta_derivs(N, B_edge, max_order, lam, k)
    results = {}
    for X, deltas_X in [('L', deltas_L), ('R', deltas_R)]:
        diffs = [sp.simplify(deltas_X[o] - deltas_B[o]) for o in range(max_order+1)]
        first = None
        val = None
        for o in range(1, max_order+1):
            if diffs[o] != 0:
                first = o
                val = diffs[o]
                break
        if first is None:
            results[X] = ("no nonzero up to " + str(max_order), None)
        else:
            results[X] = (first, val)
    return results

# Test speed
def main():
    import time
    start = time.time()
    lam = 1/sp.sqrt(3)
    res = find_first_nonzero_diff(16, 3, lam, max_order=12)
    print(res)
    print("Time:", time.time() - start)
def main():
    import time
    start = time.time()
    lam1 = 1/sp.sqrt(3)
    cases = []
    for N in [16,20]:
        for m in range(1,6):
            cases.append((N, m, lam1))
    for m in [4,5]:
        cases.append((12, m, lam1))
    cases.append((12, 1, 0))
    all_results = {}
    for N, m, lam in cases:
        t0 = time.time()
        res = find_first_nonzero_diff(N, m, lam, max_order=10)
        all_results[(N,m,str(lam))] = res
        print("  ->", res, " time:", time.time()-t0)
    print("Total time:", time.time()-start)
    return all_results

if __name__ == "__main__":
    main()
