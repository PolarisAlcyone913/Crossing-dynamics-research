"""Read-only checks of post-experiment claims. Arithmetic on saved records and linear algebra only; integrates nothing."""
import json, math, sys, collections
import numpy as np
CD1, CD2 = sys.argv[1], sys.argv[2]
TAU = 2 * math.pi
def wrap(x): return (x + math.pi) % TAU - math.pi
def winding(th):
    n = len(th); return round(sum(wrap(th[(i + 1) % n] - th[i]) for i in range(n)) / TAU)
def sync(th, tol=1e-6):
    n = len(th); return max(abs(wrap(th[(i + 1) % n] - th[i])) for i in range(n)) <= tol
def potential(th, K):
    n = len(th); return sum(K[i] * (1 - math.cos(th[(i + 1) % n] - th[i])) for i in range(n))
out = {}

# ---------- CD-001 ----------
r1 = [json.loads(l) for l in open(CD1)]
tr = [r for r in r1 if r["kind"] == "trial"]
prim = [r for r in tr if r["k_weak"] is not None]
big = [r for r in prim if abs(r["d_deg"]) > 90]
imm = collections.Counter()
for r in big:
    th = [0.0] * r["N"]; d = math.radians(r["d_deg"]); p = r["pair"]
    th[p[0]] -= d; th[p[1]] += d
    imm[winding(th) != 0] += 1
out["cd001_big_kicks"] = {"n": len(big), "immediate_nonzero": imm[True], "retained": sum(r["success"] for r in big)}
small_imm = collections.Counter()
for r in prim:
    if abs(r["d_deg"]) <= 90:
        th = [0.0] * r["N"]; d = math.radians(r["d_deg"]); p = r["pair"]; th[p[0]] -= d; th[p[1]] += d
        small_imm[winding(th)] += 1
out["cd001_small_kicks_immediate_winding"] = dict(small_imm)
rev = {"n": 0, "w0": 0, "sync": 0, "raise": 0, "dU_min": 9, "dU_max": -9, "flank_n": 0, "flank_gt90": 0, "flank_min": (999, None), "U_check_err": 0}
for r in prim:
    if not r["success"]: continue
    for h in ("0.05", "0.025"):
        I = r["integrations"][h]; th = list(I["outbound"]["final_phases"]); p = r["pair"]; d = math.radians(r["d_deg"]); N = r["N"]
        th[p[0]] += d; th[p[1]] -= d
        rev["n"] += 1; rev["w0"] += winding(th) == 0; rev["sync"] += sync(th)
        U = potential(th, r["couplings"]); rev["U_check_err"] = max(rev["U_check_err"], abs(U - I["potential_after_reverse_intervention"]))
        dU = U - I["outbound"]["potential"]; rev["raise"] += dU > 0; rev["dU_min"] = min(rev["dU_min"], dU); rev["dU_max"] = max(rev["dU_max"], dU)
        for (a, b) in (((p[0] - 1) % N, p[0]), (p[1], (p[1] + 1) % N)):
            ang = abs(math.degrees(wrap(th[b] - th[a]))); rev["flank_n"] += 1; rev["flank_gt90"] += ang > 90
            if ang < rev["flank_min"][0]: rev["flank_min"] = (ang, (N, r["k_weak"], r["location"], r["d_deg"], h))
out["cd001_reverse"] = rev
T1 = {(r["N"], r["k_weak"], r["location"], r["d_deg"]): r for r in tr}
tim = {}
for N in (12, 16, 20):
    for d in (150, -150):
        a = T1[(N, 0.7, "A", d)]; b = T1[(N, 0.7, "B", d)]
        tim[f"N={N} d={d}"] = {h: round(a["integrations"][h]["outbound"]["t_end"] - b["integrations"][h]["outbound"]["t_end"], 6) for h in ("0.05", "0.025")}
out["cd001_A_minus_B_outbound_0.7"] = tim
dist = []
for N in (12, 16, 20):
    for d in range(150, 180, 5):
        for s in (1, -1):
            a = T1[(N, 0.7, "A", s * d)]; b = T1[(N, 0.7, "B", s * d)]
            dist.append(round(a["integrations"]["0.05"]["outbound"]["t_end"] - b["integrations"]["0.05"]["outbound"]["t_end"], 4))
out["cd001_A_minus_B_0.7_all_matched_range"] = (min(dist), max(dist))

# ---------- CD-002 ----------
r2 = [json.loads(l) for l in open(CD2)]
t2 = [r for r in r2 if r["kind"] == "trial"]
out["cd002_counts"] = {"records": len(r2), "trials": len(t2), "controls": len(r2) - len(t2)}
cls = collections.Counter()
mism = 0
for r in t2:
    per = []
    for h in ("0.05", "0.025"):
        th = r["integrations"][h]["final_phases"]; w = winding(th)
        c = "sync" if sync(th) else (f"w{w}" if w else "other")
        per.append(c)
    if per[0] != per[1]: mism += 1
    cls[(r["family"], per[0])] += 1
out["cd002_reconstructed"] = {str(k): v for k, v in sorted(cls.items())}
out["cd002_grid_disagreements"] = mism
# U = 20(1-R) identity just after the kick
idt = collections.defaultdict(float)
for r in t2:
    th = np.zeros(10); d = math.radians(r["d_deg"]); k = r["pair"][1]; th[0] -= d; th[k] += d
    Rm = abs(np.exp(1j * th).mean()); U = r["initial_potential"]
    idt[r["family"]] = max(idt[r["family"]], abs(U - 20 * (1 - Rm)))
out["cd002_identity_max_abs_error_U_minus_20(1-R)"] = dict(idt)
# settlement ordering
T2 = {(r["family"], r["d_deg"]): r for r in t2}
order_ok = {"0.05": 0, "0.025": 0}; signsym = 0; gaps = {}
for m in range(1, 180):
    for h in ("0.05", "0.025"):
        ts = [T2[(f, m)]["integrations"][h]["t_end"] for f in ("B2", "B3", "B4", "C")]
        order_ok[h] += all(ts[i] < ts[i + 1] for i in range(3))
        for f in ("A", "B2", "B3", "B4", "C"):
            signsym += T2[(f, m)]["integrations"][h]["t_end"] != T2[(f, -m)]["integrations"][h]["t_end"]
    if m in (1, 90, 178, 179):
        gaps[m] = {h: [round(T2[(f, m)]["integrations"][h]["t_end"], 4) for f in ("B2", "B3", "B4", "C")] for h in ("0.05", "0.025")}
out["cd002_strict_order_B2<B3<B4<C_count_of_179"] = order_ok
out["cd002_plus_minus_time_differences"] = signsym
out["cd002_times_at"] = gaps
out["cd002_178_to_179_increase_h0.025"] = {f: round(T2[(f, 179)]["integrations"]["0.025"]["t_end"] - T2[(f, 178)]["integrations"]["0.025"]["t_end"], 4) for f in ("B2", "B3", "B4", "C")}
out["cd002_177_to_178_increase_h0.025"] = {f: round(T2[(f, 178)]["integrations"]["0.025"]["t_end"] - T2[(f, 177)]["integrations"]["0.025"]["t_end"], 4) for f in ("B2", "B3", "B4", "C")}
out["cd002_A_smallest_success"] = min(abs(r["d_deg"]) for r in t2 if r["family"] == "A" and r["winding"] != 0)
# near-180 linearization: Jacobian at theta0=-pi, thetak=+pi, others 0 (linear algebra only)
lin = {}
for f, k in (("B2", 2), ("B3", 3), ("B4", 4), ("C", 5)):
    th = np.zeros(10); th[0] = -math.pi; th[k] = math.pi
    J = np.zeros((10, 10))
    for i in range(10):
        for j in ((i + 1) % 10, (i - 1) % 10):
            c = math.cos(th[j] - th[i]); J[i, j] += c; J[i, i] -= c
    w, V = np.linalg.eigh(J)
    v = np.zeros(10); v[0] = -1; v[k] = 1; v /= np.linalg.norm(v)      # registered opposite-sign kick direction
    u = np.zeros(10); u[0] = 1; u[k] = 1; u /= np.linalg.norm(u)       # matching-sign alternative
    pos = [(round(float(w[i]), 4), round(float(abs(V[:, i] @ v)), 6), round(float(abs(V[:, i] @ u)), 6)) for i in range(10) if w[i] > 1e-9]
    exc = max(e for e, pv, pu in pos if pv > 1e-9); exc_u = max(e for e, pv, pu in pos if pu > 1e-9)
    lin[f] = {"positive_eigs_(mu,|proj_opposite|,|proj_matching|)": pos, "fastest_excited_opposite": exc,
              "ln2/mu": round(math.log(2) / exc, 5), "fastest_excited_matching": exc_u}
out["cd002_near180_linear_algebra"] = lin
out["cd002_saddle_w2"] = 10 - 8 * math.cos(math.radians(67.5))
out["cd002_U_target"] = 10 * (1 - math.cos(math.radians(72)))
out["cd002_d_where_U_exceeds_saddle_deg"] = math.degrees(math.acos(1 - (10 - 8 * math.cos(math.radians(67.5))) / 4))
print(json.dumps(out, indent=1, default=str))
