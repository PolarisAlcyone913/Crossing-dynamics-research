"""Check CD-002 saved endpoints, integrity and determinations with Python 3.10+.
Use from anywhere: python3 review/verify.py
Writes the audit JSON to stdout. Pass --csv FILE to create a new endpoint table.
No simulation imports. No numerical integration. Stop on any inconsistency.
"""
import argparse, csv, hashlib, itertools, json, math, statistics
from pathlib import Path
from collections import Counter, defaultdict
from math import pi, tau, sin, cos, radians, atan2, fsum

if not __debug__:
    raise SystemExit('Assertions must be enabled.')
root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--csv')
args = parser.parse_args()
def read(p):
    return json.loads((root / p).read_text())
def sha(p):
    return hashlib.sha256((root / p).read_bytes()).hexdigest()
def close(x, y, epsilon=1e-12):
    assert abs(x-y) < epsilon, (x,y)
def principal(x):
    return atan2(sin(x), cos(x))
def ranges(xs):
    chunks = []
    for x in sorted(xs):
        if chunks and chunks[-1][-1]+1 == x:
            chunks[-1][-1] = x
        else:
            chunks.append([x,x])
    return chunks

for line in (root / 'ORIGINAL-SHA256SUMS.txt').read_text().splitlines():
    checksum, p = line.split('  ',1)
    assert sha(p) == checksum, p
for p, checksum in read('preflight.json')['sha256'].items():
    assert sha(p) == checksum, p

steps = ['0.05','0.025']
pairs = dict(A=1, B2=2, B3=3, B4=4, C=5)
bf = ('B2','B3','B4')
amps = [s*v for v in range(1,180) for s in (-1,1)]
data = [json.loads(line) for line in (root/'run/raw_trials.jsonl').read_text().splitlines()]
assert len(data)==1791
control, *rows = data
assert control['kind']=='zero_control' and set(control['integrations'])==set(steps)
for hs, c in control['integrations'].items():
    assert c['h']==float(hs) and c['completed_full_interval'] and c['monitored_through_t']==500
    assert c['first_nonfinite_t'] is None and c['first_violation_t'] is None
    assert c['max_abs_wrapped_difference']<=1e-6 and c['first_settlement_t_end']<=500
    close(c['first_settlement_t_end']-c['first_settlement_t_window_start'],10)
    assert c['passed'] and c['final_phases']==[0.]*10
assert control['passed']
assert Counter((t['family'],t['d_deg']) for t in rows) == Counter(itertools.product(pairs,amps))
sync='synchronization'
twist='verified_nonzero_uniform_winding'
other='settled_nonuniform_stationary'
unknown='unresolved'
target=20*sin(pi/5)**2
dest={}
uinit={}
times=defaultdict(list)
reflection=defaultdict(float)
checks=defaultdict(float)
record=[]
grid=Counter()
for r in rows:
    f,d=r['family'],r['d_deg']
    k=pairs[f]
    assert r['kind']=='trial' and r['pair']==[0,k] and not r['symmetry_enforced']
    assert set(r['integrations'])==set(steps)
    x=radians(d)
    u0=(4*sin(x/2)**2 + 2*sin(x)**2) if k==1 else 8*sin(x/2)**2
    close(u0,r['initial_potential'])
    uinit[f,d]=u0
    outcomes=[]
    states=[]
    for h in steps:
        e=r['integrations'][h]
        vec=e['final_phases']
        assert len(vec)==10 and all(map(math.isfinite,vec))
        close(fsum(vec),0,1e-10)
        gaps=[principal(b-a) for a,b in zip(vec,vec[1:]+vec[:1])]
        assert len(e['final_wrapped_differences'])==10
        for a,b in zip(gaps,e['final_wrapped_differences']):
            close(principal(a-b),0)
        w=round(fsum(gaps)/tau)
        close(fsum(gaps),tau*w)
        u=2*fsum(sin(g/2)**2 for g in gaps)
        close(u,e['potential'])
        assert u<=u0+1e-12
        speed=max(abs(sin(vec[(i+1)%10]-v)+sin(vec[i-1]-v)) for i,v in enumerate(vec))
        synced=max(map(abs,gaps))<=1e-6
        assert synced==e['synchronized']
        close(e['steps']*float(h),e['t_end'])
        assert 0<=e['t_end']<=500
        if e['settled']:
            assert speed<1e-8 and e['t_window_start']>=0
            close(e['t_end']-e['t_window_start'],10)
            residual=max(abs(principal(g-tau*w/10)) for g in gaps)
            label=sync if synced else twist if w!=0 and residual<=1e-6 else other
            assert w==e['winding']
            checks['largest_settled_speed']=max(checks['largest_settled_speed'],speed)
            checks['largest_uniform_bond_error_rad']=max(checks['largest_uniform_bond_error_rad'],residual)
            times[f,h].append(e['t_end'])
        else:
            label=unknown
            assert e['t_end']==500
        assert label==e['class']
        obs=e['max_symmetry_errors']
        actual={'addendum_signed_reflection': max(abs(principal(v+vec[(k-i)%10])) for i,v in enumerate(vec))}
        if f=='C':
            actual['restriction_B_reflection_through_0_and_5']=max(abs(principal(v-vec[-i])) for i,v in enumerate(vec))
        assert set(obs)==set(actual)
        for sym,err in obs.items():
            assert 0<=err<=pi and actual[sym]<=err+1e-12
            reflection[f,sym]=max(reflection[f,sym],err)
        outcomes.append((label,w))
        states.append(gaps)
    result=outcomes[0] if outcomes[0]==outcomes[1] and outcomes[0][0]!=unknown else (unknown,None)
    dest[f,d]=result
    assert result==(r['classification'],r.get('winding'))
    fail=any((f=='A' and abs(w)==2) or (f!='A' and lab!=sync) for lab,w in outcomes if lab!=unknown)
    assert fail==bool(r['failed_implementation_checks'])
    if fail:
        raise ValueError('Analytical check failed. Preserve and investigate before a verdict.')
    checks['largest_paired_grid_bond_difference_rad']=max(checks['largest_paired_grid_bond_difference_rad'],
        max(abs(principal(a-b)) for a,b in zip(*states)))
    c,fine=(r['integrations'][h] for h in steps)
    grid[round(fine['t_end']-c['t_end'],6)]+=1
    record.append([f,d,u0,result[0],result[1],c['t_end'],fine['t_end'],int(f in bf and u0>target)])

# Classify from the recomputed endpoints before consulting the summary file.
matches=[(dest[f,d][0],dest['C',d][0]) for f,d in itertools.product(bf,amps)]
eligible=[(f,d) for f,d in itertools.product(bf,amps) if uinit[f,d]>target]
assert len(matches)==1074 and len(eligible)==258
assert all((abs(d)>=137)==(uinit[f,d]>target) for f,d in itertools.product(bf,amps))
for d in amps:
    assert len({uinit[f,d] for f in (*bf,'C')})==1
hits=sum(a==twist and b==sync for a,b in matches)
possible=sum(a in (twist,unknown) and b in (sync,unknown) and unknown in (a,b) for a,b in matches)
secondary_hits=sum(dest[key] in ((twist,2),(twist,-2)) for key in eligible)
secondary_possible=sum(dest[key][0]==unknown for key in eligible)
def verdict(count,open_cases):
    if count: return 'supported'
    if open_cases: return 'inconclusive'
    return 'unsupported'
primary=verdict(hits,possible)
secondary=verdict(secondary_hits,secondary_possible)
summary=read('run/summary.json')
assert not summary['failed_implementation_checks']
assert summary['zero_control']['passed'] and summary['zero_control']['integrations']==control['integrations']
assert primary==summary['scoring']['primary']['verdict']
assert secondary==summary['scoring']['secondary']['verdict']
assert len(eligible)==summary['scoring']['secondary']['eligible_trials']
close(target,summary['scoring']['secondary']['U_target'])
families={}
for family in pairs:
    ref=summary['secondary_outcomes'][family]
    labels=defaultdict(list)
    for d in amps:
        lab,w=dest[family,d]
        labels[lab+':'+str(w)].append(d)
    missing=sum(dest[family,d][0]==unknown for d in amps)
    assert ref['resolved']==358-missing
    assert ref['unresolved_without_failed_check']==missing
    assert ref['pending_investigation']==[]
    assert ref['distinct_windings']==sorted({dest[family,d][1] for d in amps if dest[family,d][0]!=unknown})
    assert ref['fraction_changing_winding']==str(sum(bool(dest[family,d][1]) for d in amps))+'/358'
    assert set(ref['destinations'])=={key for key in labels if not key.startswith(unknown)}
    for key,info in ref['destinations'].items():
        arr=labels[key]
        assert len(arr)==info['count'] and min(map(abs,arr))==info['min_abs_d_deg']
        close(min(uinit[family,i] for i in arr),info['min_initial_potential'])
    assert ref['max_symmetry_errors']=={s:v for (f,s),v in reflection.items() if f==family}
    families[family]=dict(destinations={k:dict(count=len(v),signed_ranges_deg=ranges(v)) for k,v in labels.items()},
        reported_symmetry_max=ref['max_symmetry_errors'],step_disagreements=ref['step_size_disagreements'],
        t_end_by_grid={h:[min(times[family,h]),statistics.median(times[family,h]),max(times[family,h])] for h in steps if times[family,h]})
out=dict(raw_sha256=sha('run/raw_trials.jsonl'),records=len(data),trials=len(rows),trial_endpoints=2*len(rows),
    zero_control=control,endpoint_checks=checks,grid_end_time_difference_fine_minus_coarse={str(k):v for k,v in grid.items()},
    primary=dict(verdict=primary,matched_pairs=len(matches),qualifying=hits,open=possible),
    secondary=dict(verdict=secondary,eligible=len(eligible),qualifying=secondary_hits,open=secondary_possible,
        target=target,eligible_abs_displacement_deg=[min(abs(d) for f,d in eligible),max(abs(d) for f,d in eligible)]),
    families=families)
if args.csv:
    with open(args.csv,'x',newline='') as fp:
        wri=csv.writer(fp)
        wri.writerow(['family','signed_degrees','initial_U_recalculated','class','winding','t_end_h0.05','t_end_h0.025','eligible_secondary'])
        wri.writerows(record)
print(json.dumps(out,indent=2))
