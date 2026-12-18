"""Read the CD-002 first-run JSONL and export settlement data. No solver calls."""
import csv, hashlib, json, math, pathlib, sys

source = pathlib.Path(sys.argv[1]).read_bytes()
expected = '9d145f9ae4c7a84e7242c2528b44d9f7e4397446e3658dfa67e15ee420f064ec'
if hashlib.sha256(source).hexdigest() != expected:
    raise SystemExit("Input differs from the CD-002 first-run file")
if not __debug__:
    raise SystemExit("Run with Python assertions enabled")
families = ('A','B2','B3','B4','C')
grids = ('0.025','0.05')
T = {}
eligible = above_saddle = 0
target = 10*(1-math.cos(math.radians(72)))
saddle = 10-8*math.cos(math.radians(67.5))
for t in map(json.loads,source.splitlines()):
    if t['kind'] != 'trial':
        continue
    f, d = t['family'],t['d_deg']
    assert not t['symmetry_enforced']
    if f in ('B2','B3','B4'):
        eligible += t['initial_potential'] > target
        above_saddle += t['initial_potential'] > saddle
    a = math.radians(d)
    R = abs((8+complex(math.cos(a),-math.sin(a))+complex(math.cos(a),math.sin(a)))/10)
    if f != 'A':
        assert abs(20*(1-R)-t['initial_potential']) < 1e-12
    for h in grids:
        r = t['integrations'][h]
        assert r['settled'] and (f,d,h) not in T
        twist = f=='A' and abs(d)>=123
        assert r['synchronized'] == (not twist)
        assert r['winding'] == ((-1 if d>0 else 1) if twist else 0)
        T[f,d,h] = r['steps']
        assert abs(T[f,d,h]*float(h)-r['t_end'])<1e-10
assert len(T)==3580 and (eligible,above_saddle)==(258,252)
writer = csv.writer(sys.stdout, lineterminator='\n')
writer.writerow(['abs_d_deg']+[(f'{f}_h{h}' if f.startswith('C_minus') else f'{f}_t_end_h{h}') for h in grids for f in (*families,'C_minus_B2','C_minus_B4')])
for d in range(1,180):
    row = [d]
    for h in grids:
        ts = [T[f,d,h] for f in families]
        assert ts == [T[f,-d,h] for f in families]
        assert ts[1] < ts[2] < ts[3] < ts[4]
        row.extend(f'{n*float(h):.3f}' for n in ts+[ts[4]-ts[1],ts[4]-ts[3]])
    writer.writerow(row)
rate = 2-2*math.cos(math.pi/5)
def peak(k):
    return math.sin(math.pi*k/10)*(1 if k%2 else math.cos(math.pi/10))
h = '0.025'
for k, f in enumerate(families[1:],2):
    start = math.log(0.4*rate*math.radians(1)*peak(k)/1e-8)/rate
    assert math.floor(start/float(h))+1+400 == T[f,1,h]
spacing = math.log(peak(5)/peak(4))/rate
miss = [d for d in range(1,180) if abs(float(h)*(T['C',d,h]-T['B4',d,h])-spacing)>=float(h)]
assert miss == [179]
