"""CD-001 exploratory analysis 01. Read-only: reads the preserved raw_trials.jsonl, integrates nothing."""
import json, math, sys, collections, statistics as st
RAW = sys.argv[1]
rows = [json.loads(l) for l in open(RAW)]
tr = [r for r in rows if r["kind"] == "trial"]
H = ("0.05", "0.025")
SIZES = (12, 16, 20); KW = (0.5, 0.7, 0.9)
def key(r): return (r["N"], r["k_weak"], r["location"], r["d_deg"])
T = {key(r): r for r in tr}
amps = sorted({r["d_deg"] for r in tr})
out = {}

# 1. B vs homogeneous, amplitude by amplitude
cmp1 = []
for N in SIZES:
    for kw in KW:
        diffs = []
        for loc_h in ("A", "B"):
            for d in amps:
                b, h = T[(N, kw, "B", d)], T[(N, None, loc_h, d)]
                fields = ("success", "outbound_winding", "return_classification", "status")
                dd = {f: (b.get(f), h.get(f)) for f in fields if b.get(f) != h.get(f)}
                if dd: diffs.append((loc_h, d, dd))
        cmp1.append({"N": N, "k_weak": kw, "mismatches_vs_homogeneous_A_and_B": diffs})
out["1_B_vs_homogeneous"] = cmp1

def succ(N, kw, loc): return {d for d in amps if T[(N, kw, loc, d)]["success"]}
def signed(N, kw, loc): return {d: T[(N, kw, loc, d)].get("outbound_winding") for d in amps if T[(N, kw, loc, d)]["success"]}

# 2. nesting at A
nest = []
for N in SIZES:
    s5, s7, s9 = (succ(N, kw, "A") for kw in KW)
    sB = succ(N, None, "A")
    nest.append({"N": N, "sizes": [len(s5), len(s7), len(s9), len(sB)],
                 "0.5<=0.7": s5 <= s7, "0.7<=0.9": s7 <= s9, "0.9<=homogeneous": s9 <= sB,
                 "A0.7": sorted(s7), "A0.9": sorted(s9)})
out["2_nesting_A"] = nest

# 4. across sizes
across = {}
for kw in KW + (None,):
    for loc in ("A", "B"):
        sets = [signed(N, kw, loc) for N in SIZES]
        across[f"{kw}/{loc}"] = all(s == sets[0] for s in sets)
out["4_identical_across_sizes"] = across

# 3. settling times (t_window_start, i.e. start of the first 10-unit window of |velocity|<1e-8)
def tws(r, h, stage): return r["integrations"][h][stage]["t_window_start"]
times = []
for N in SIZES:
    groups = {"A0.7": (0.7, "A"), "A0.9": (0.9, "A"), "B0.5": (0.5, "B"), "B0.7": (0.7, "B"), "B0.9": (0.9, "B"), "hom": (None, "A")}
    matched = set.intersection(*[succ(N, kw, loc) for kw, loc in groups.values()])
    for d in sorted(matched):
        row = {"N": N, "d": d}
        for g, (kw, loc) in groups.items():
            r = T[(N, kw, loc, d)]
            row[g] = (tws(r, "0.05", "outbound"), tws(r, "0.05", "return"))
        times.append(row)
out["3_matched_times"] = times
# all-success summary per group
summ = []
for N in SIZES:
    for kw in KW + (None,):
        for loc in ("A", "B"):
            ss = [T[(N, kw, loc, d)] for d in amps if T[(N, kw, loc, d)]["success"]]
            if not ss: summ.append({"N": N, "kw": kw, "loc": loc, "n": 0}); continue
            o = [tws(r, "0.05", "outbound") for r in ss]; rr = [tws(r, "0.05", "return") for r in ss]
            summ.append({"N": N, "kw": kw, "loc": loc, "n": len(ss), "out_min": min(o), "out_med": st.median(o), "out_max": max(o),
                         "ret_min": min(rr), "ret_med": st.median(rr), "ret_max": max(rr)})
    # failures: time to resettle at sync
out["3_summary"] = summ
fail = collections.defaultdict(list)
for r in tr:
    if not r["success"]:
        fail[(r["N"], r["k_weak"], r["location"])].append(tws(r, "0.05", "outbound"))
out["3_failed_outbound_times"] = {str(k): (min(v), st.median(v), max(v)) for k, v in fail.items()}
out["failed_outbound_windings"] = dict(collections.Counter(r["integrations"][h]["outbound"]["winding"] for r in tr if not r["success"] for h in H))
# sign symmetry of times
asym = 0
for (N, kw, loc, d), r in T.items():
    if d > 0:
        m = T[(N, kw, loc, -d)]
        for h in H:
            for s in ("outbound", "return"):
                if s in r["integrations"][h] and s in m["integrations"][h] and tws(r, h, s) != tws(m, h, s): asym += 1
out["sign_time_asymmetries"] = asym

# 5. step size differences
sd = []
for r in tr:
    for s in ("outbound", "return"):
        if s in r["integrations"]["0.05"] and s in r["integrations"]["0.025"]:
            a, b = tws(r, "0.05", s), tws(r, "0.025", s)
            if a is not None and b is not None: sd.append(b - a)
out["5_step_size"] = {"n": len(sd), "n_nonzero_beyond_1e-9": sum(abs(x) > 1e-9 for x in sd),
                      "max_abs": max(abs(x) for x in sd), "hist": dict(collections.Counter(round(x, 3) for x in sd))}
zc = [r for r in rows if r["kind"] == "zero_control"]
out["zero_control_keys"] = list(zc[0].keys())

# Axioma check 1: bands by sign
bands = {}
for N in SIZES:
    for kw in KW + (None,):
        for loc in ("A", "B"):
            s = succ(N, kw, loc)
            pos = sorted(d for d in s if d > 0); neg = sorted(-d for d in s if d < 0)
            bands[f"N={N} {kw}/{loc}"] = (pos[0] if pos else None, pos[-1] if pos else None, len(pos), neg[0] if neg else None, len(neg),
                                         pos == list(range(pos[0], 180, 5)) if pos else None, pos == neg)
out["axioma_bands"] = bands

# Axioma check 2: settled weak-bond angle in winding states
ang = []
for N in SIZES:
    for kw in KW:
        for loc in ("A", "B"):
            vals = []; strong = []
            for d in amps:
                r = T[(N, kw, loc, d)]
                if not r["success"]: continue
                for h in H:
                    wd = r["integrations"][h]["outbound"]["final_wrapped_differences"]
                    vals.append(abs(math.degrees(wd[0]))); strong.append(abs(math.degrees(wd[1])))
            if vals: ang.append({"N": N, "kw": kw, "loc": loc, "weak_deg_min": min(vals), "weak_deg_max": max(vals), "strong_deg": (min(strong), max(strong))})
out["axioma_weak_angles"] = ang

# Axioma section 4: winding right after the reverse kick (arithmetic on saved phases, no integration)
def wind(th):
    s = 0.0
    for i in range(len(th)):
        x = th[(i + 1) % len(th)] - th[i]
        x = (x + math.pi) % (2 * math.pi) - math.pi
        s += x
    return round(s / (2 * math.pi))
post = collections.Counter()
for r in tr:
    if r["success"]:
        for h in H:
            th = list(r["integrations"][h]["outbound"]["final_phases"]); p = r["pair"]; d = math.radians(r["d_deg"])
            th[p[0]] += d; th[p[1]] -= d
            post[(r["k_weak"] is None, wind(th))] += 1
out["winding_after_reverse_kick"] = {str(k): v for k, v in post.items()}

# Axioma potential formula at A: U0 = kw(1-cos2d)+2(1-cos d)
err = 0.0
for N in SIZES:
    for kw in KW:
        for d in amps:
            r = T[(N, kw, "A", d)]; x = math.radians(d)
            err = max(err, abs(r["integrations"]["0.05"]["potential_after_intervention"] - (kw * (1 - math.cos(2 * x)) + 2 * (1 - math.cos(x)))))
out["axioma_potential_formula_max_error"] = err
print(json.dumps(out, indent=1, default=str))
