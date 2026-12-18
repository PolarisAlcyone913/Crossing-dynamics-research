"""CD-001 fixed-run verification. Python 3.10+ standard library.
Run: python3 audit.py 'path/to/package.zip' > audit-results.json
No simulation or package code execution. Compares against this run, not a general-purpose scorer.
"""
import sys,zipfile,hashlib,json,math,statistics,itertools,collections
from pathlib import Path
from fractions import Fraction
from math import sin,cos,pi,tau,atan2,fsum,degrees,radians
from statistics import median
if not __debug__:raise SystemExit('Do not use -O: checks require assertions.')
def digest(b):return hashlib.sha256(b).hexdigest()
src=Path(sys.argv[1])
sha=digest(src.read_bytes())
assert sha.startswith('bdf25313')
with zipfile.ZipFile(src) as z:
    assert z.testzip() is None and len(set(z.namelist()))==len(z.namelist())
    files={p.split('/',1)[1]:z.read(p) for p in z.namelist() if not p.endswith('/')}
    result={'zip_sha256':sha,'entries':len(z.namelist()),'files':len(files)}
def get(p):return files[next(f for f in files if f.endswith('/'+p) or f==p)]
for prefix,label in [('INVENTORY','inventory'),('03-original','run'),('05-exploratory-analysis-01/SHA','exploratory')]:
    manifest=next(p for p in files if p.startswith(prefix))
    checked=set()
    for line in files[manifest].decode().splitlines():
        expected,s=line.split(None,1)
        name=s.removeprefix('./') if label=='inventory' else s.rsplit('/',1)[-1]
        assert name not in checked and digest(files[name] if label=='inventory' else get(name))==expected,name
        checked.add(name)
    if label=='inventory':assert checked==set(files)-{manifest}
    result[label+'_hashes']=len(checked)
raw=get('raw_trials.jsonl')
result['raw_sha256']=digest(raw)
rows=[json.loads(line) for line in raw.splitlines()]
S=(12,16,20);K=(.5,.7,.9,None);D=tuple(d for d in range(-175,176,5) if d);H=('0.05','0.025')
trials={};zeros=set();hist=collections.Counter();maxima=collections.defaultdict(float)
post=collections.defaultdict(list);angles=collections.defaultdict(list);signed_gaps=collections.defaultdict(list)
def close(a,b,eps=1e-12):
    assert abs(a-b)<eps,(a,b)
def gaps(x):
    return [atan2(sin(b-a),cos(b-a)) for a,b in zip(x,x[1:]+x[:1])]
def props(x):
    g=gaps(x)
    return round(fsum(g)/tau),max(map(abs,g))<=1e-6,fsum(2*c*sin(v/2)**2 for c,v in zip(weights,g)),g
def check(s):
    x=s['final_phases']
    assert len(x)==len(s['final_wrapped_differences'])==n and all(map(math.isfinite,x))
    w,sync,u,g=props(x)
    assert (w,sync)==(s['winding'],s['synchronized'])
    close(s['potential'],u)
    for a,b in zip(g,s['final_wrapped_differences']):close(a,b)
    v=max(abs(weights[j]*sin(x[(j+1)%n]-x[j])+weights[j-1]*sin(x[j-1]-x[j])) for j in range(n))
    assert v<1e-8 and s['settled'] and 0<=s['t_window_start']<=490 and s['t_end']<=500
    close(s['t_end'],float(h)*s['steps']);close(s['t_end']-s['t_window_start'],10)
    close(fsum(x),0,1e-10)
    maxima['abs_velocity']=max(maxima['abs_velocity'],v)
    if sync:maxima['synchronized_gap_rad']=max(maxima['synchronized_gap_rad'],*map(abs,g))
    hist['endpoints']+=1
    return w,sync,u,g
for r in rows:
    n,k=r['N'],r['k_weak']
    weights=[k or 1]+[1]*(n-1)
    assert weights==r['couplings'] and set(r['integrations'])==set(H)
    if r['kind']=='zero_control':
        assert (n,k) not in zeros and r['remains_synchronized']
        zeros.add((n,k))
        for h,s in r['integrations'].items():
            assert check(s)[:2]==(0,True) and s['t_end']==10 and not any(s['final_phases'])
        continue
    loc,d=r['location'],r['d_deg']; key=(n,k,loc,d)
    assert key not in trials and r['kind']=='trial'
    i=0 if loc=='A' else n//2
    assert r['pair']==[i,i+1]
    a=radians(d); y=[0.]*n;y[i:i+2]=[-a,a]
    w0,_,u0,_=props(y)
    hist['initial_nonzero_primary']+=int(k is not None and abs(d)>90 and w0!=0)
    outcomes=[]; times={}; records={}
    for h in H:
        s=r['integrations'][h];assert s['h']==float(h)
        close(s['potential_before_intervention'],0);close(s['potential_after_intervention'],u0)
        w,sy,u,g=check(s['outbound'])
        assert u<=u0+1e-12 and (w==0)==sy and abs(w)<=1
        assert ('return' in s)==bool(w)
        if w:
            assert w==w0
            x=s['outbound']['final_phases'].copy();x[i]+=a;x[i+1]-=a
            rw,rs,ru,rg=props(x)
            close(ru,s['potential_after_reverse_intervention'])
            post['control' if k==None else 'primary'].append((rw,rs,max(map(abs,rg)),ru-u))
            if k:
                angles[n,k,loc].append(list(map(lambda t:abs(degrees(t)),g)))
                signed_gaps[n,k,w].append(g)
            fw,fs,fu,fg=check(s['return']);assert fw==0 and fs and fu<=ru+1e-12
        for stage in ['outbound','return']:
            if stage in s:
                times[h,stage]=s[stage]['t_window_start']
                records[h,stage]=gaps(s[stage]['final_phases'])
        outcomes.append((w,'restored' if w else None, bool(w)))
    assert outcomes[0]==outcomes[1]==(r['outbound_winding'],r['return_classification'],r['success'])
    assert r['status']=='resolved'
    trials[key]=(outcomes[0],times,records)
    for stage in ['outbound','return']:
        if (H[0],stage) in times:
            hist[round(times[H[1],stage]-times[H[0],stage],8)]+=1
            maxima['step_grid_endpoint_gap_rad']=max(maxima['step_grid_endpoint_gap_rad'],max(abs(a-b) for a,b in zip(records[H[0],stage],records[H[1],stage])))
assert set(trials)==set(itertools.product(S,K,'AB',D)) and zeros==set(itertools.product(S,K))
for (n,k,l,d),(o,t,g) in trials.items():
    opp=trials[n,k,l,-d];assert opp[0][0]==-o[0] and t==opp[1]
    assert o==trials[12,k,l,d][0]
    if l=='B' and k:
        for L in 'AB':
            assert o==trials[n,None,L,d][0]
            hist['B_hom_comparisons']+=1
    if k==None and l=='A':
        b=trials[n,None,'B',d]
        assert o==b[0] and set(g)==set(b[2])
        for tag,gl in g.items():
            mx=max(abs(math.remainder(v-b[2][tag][(i+n//2)%n],tau)) for i,v in enumerate(gl))
            assert mx<=1e-6
            maxima['homogeneous_shift_rad']=max(mx,maxima['homogeneous_shift_rad'])
result['records']=len(rows);result['trial_count']=len(trials);result['zero_count']=len(zeros)
result['checks']={str(k):v for k,v in hist.items()}
result['reverse_kick']={k:dict(states=len(v),zero_winding=sum(w==0 for w,s,g,u in v),synchronized=sum(s for w,s,g,u in v),min_largest_gap_deg=degrees(min(g for w,s,g,u in v)),min_change_U=min(u for w,s,g,u in v),max_change_U=max(u for w,s,g,u in v)) for k,v in post.items()}
# Rebuild the nine-condition decision, then compare to the packaged summary.
groups={p:[d for d in D if trials[p+(d,)][0][2]] for p in itertools.product(S,K,'AB')}
delta={(n,k):Fraction(len(groups[n,k,'A'])-len(groups[n,k,'B']),70) for n,k in itertools.product(S,K[:-1])}
mu=sum(delta.values())/9;pos=sum(x>0 for x in delta.values())
verdict='supported' if mu>=Fraction(1,10) and pos>=7 else 'unsupported'
result['primary']=dict(A=sum(len(groups[n,k,'A']) for n,k in delta),B=sum(len(groups[n,k,'B']) for n,k in delta),mean_delta=str(mu),conditions_positive=pos,conditions_negative=sum(x<0 for x in delta.values()),verdict=verdict,contrary=mu<0)
summary=json.loads(get('summary.json'));p=summary['primary']
assert verdict==p['determination'] and (mu<0)==p['contrary_directional_result']
assert p['conditions_in_order']==[f'N={n}, Kweak={k}' for n,k in delta]
for bound in ['best','worst']:
    assert p[f'delta_{bound}_case']==list(map(str,delta.values())) and p[f'mean_delta_{bound}_case']==str(mu)
assert summary['implementation_checks']==dict(homogeneous_control_mismatches={str(n):[] for n in S},zero_controls_not_synchronized=[])
result['groups']=[]
for (n,k,l),ds in groups.items():
    count=len(ds)
    if k:
        q=summary['conditions'][f'N={n}, Kweak={k}'];assert q['coverage_'+l]==f'{count}/70' and not q['affected_by_failed_check'] and q['unresolved_'+l]==0
        z=q['secondary_'+l]
    else:z=summary['homogeneous_controls'][str(n)][l]
    assert z['distinct_accessible_windings']==sorted({trials[n,k,l,d][0][0] for d in ds})
    assert z['returns']==dict(restored=count,settled_not_restored=0,unresolved=0)
    assert z['outbound_transition_coverage']==f'{count}/70' and z['step_size_disagreements']==z['outbound_unresolved']==0
    assert z['conditional_return_coverage']['restored_over_verified_outbound']==(f'{count}/{count}' if count else None)
    m=min(map(abs,ds),default=None)
    assert z['minimum_successful_abs_displacement_deg']==m and ds==[d for d in D if m and abs(d)>=m]
    assert all(trials[n,k,l,d][0][0]==(-1 if d>0 else 1) for d in ds)
    result['groups'].append(dict(N=n,K=k,location=l,count=count,min_abs_d=m))
for n in S:
    assert all(set(groups[n,k,'A'])<set(groups[n,j,'A']) for k,j in zip(K,K[1:]))
# Reconstruct exploratory timing summaries on the same matched set.
ex=json.loads(get('analysis-output.json'))
def t(n,k,l,d,stage='outbound'):return trials[n,k,l,d][1]['0.05',stage]
def triple(x):return [min(x),median(x),max(x)]
result['matched_medians']=[]
for a in ex['3_summary']:
    n,k,l=a['N'],a['kw'],a['loc'];ds=groups[n,k,l];assert len(ds)==a['n']
    if ds:
        for stage,b in [('outbound','out'),('return','ret')]:
            assert triple([t(n,k,l,d,stage) for d in ds])==[a[b+'_'+v] for v in ('min','med','max')]
    assert triple([t(n,k,l,d) for d in D if d not in ds])==ex['3_failed_outbound_times'][str((n,k,l))]
for n in S:
    named={'hom':(None,'A'),'A0.9':(.9,'A'),'B0.9':(.9,'B'),'A0.7':(.7,'A'),'B0.7':(.7,'B'),'B0.5':(.5,'B')}
    common=set.intersection(*(set(groups[n,k,l]) for k,l in named.values()))
    assert common=={d for d in D if abs(d)>=150}
    assert common=={u['d'] for u in ex['3_matched_times'] if u['N']==n}
    for name,(k,l) in named.items():
        pairs={d:[t(n,k,l,d,v) for v in ('outbound','return')] for d in common}
        assert pairs=={u['d']:u[name] for u in ex['3_matched_times'] if u['N']==n}
        result['matched_medians'].append([n,name,*[round(median(j),5) for j in zip(*pairs.values())]])
        if l=='A' and k:
            for d in common:
                for v in ('outbound','return'):
                    diff=abs(t(n,k,l,d,v)-t(n,k,'B',d,v))
                    if diff>maxima['single_pair_time_gap']:
                        maxima['single_pair_time_gap']=diff;result['largest_pair']=[n,k,d,v]
for g in ex['axioma_weak_angles']:
    a=angles[g['N'],g['kw'],g['loc']]
    weak=[v[0] for v in a]
    close(min(weak),g['weak_deg_min']);close(max(weak),g['weak_deg_max'])
    strongly=[v[1] for v in a]
    for x,y in zip([min(strongly),max(strongly)],g['strong_deg']):close(x,y)
result['max_weak_deg']=max(v[0] for a in angles.values() for v in a)
result['max_bond_range_rad_by_N_K_signed_winding']=max(max(c)-min(c) for vs in signed_gaps.values() for c in zip(*vs))
result['maxima']=dict(maxima)
# Extra exploratory arithmetic on the stored run. No new time evolution.
result['paired_time_example']=[]
for h in H:
    for n in S:
        for d in [-150,150]:
            a,b=[trials[n,.7,l,d][1][h,'outbound'] for l in 'AB']
            result['paired_time_example'].append(dict(N=n,h=h,d=d,A=a,B=b,difference=round(a-b,6)))
result['imposed_winding']=[]
for k,l in itertools.product(K[:-1],'AB'):
    ds=[d for d in D if abs(d)>90]
    final=[trials[n,k,l,d][0][0] for n,d in itertools.product(S,ds)]
    result['imposed_winding'].append(dict(K=k,location=l,start_nonzero=len(final),end_nonzero=sum(map(bool,final)),end_zero=final.count(0)))
result['timing_ranges_coarse']={}
for st in ['outbound','return']:
    gapsAB=[]; spreads=[]; paired=[]
    for n in S:
        for k in K:
            for l in 'AB':
                v=[t(n,k,l,d,st) for d in groups[n,k,l]]
                if v:spreads.append(max(v)-min(v))
            if k in (.7,.9):
                a,b=[[t(n,k,l,d,st) for d in D if abs(d)>=150] for l in 'AB']
                gapsAB.append(abs(median(a)-median(b)))
                paired.extend(abs(x-y) for x,y in zip(a,b))
    result['timing_ranges_coarse'][st]=dict(largest_group_median_gap=max(gapsAB),largest_paired_gap=max(paired),min_group_range=min(spreads),max_group_range=max(spreads))
assert hist['endpoints']==4236 and len(rows)==1692
assert all(g['synchronized']==0 and g['states']==g['zero_winding'] for g in result['reverse_kick'].values())
assert result['checks']['initial_nonzero_primary']==612
assert hist[-.025]==1024 and hist[0.0]==1082
print(json.dumps(result,indent=2))
