"""Reproduce from this folder with python verify.py (SymPy 1.14.0)."""
import contextlib, hashlib, io, json, runpy, sys
from pathlib import Path
import sympy as S
import blind

here = Path(__file__).resolve().parent
original = here / 'Angelas-Fifth-Audit.txt'
source_hash = '4ab70a3ea1101036bbeafe30c1533495f9b9b9fe8c975c7e54475018511fc93c'
target = '1355aa64e3104c10a59b8e0efd6931320090a2d33a800882a23d7b85ba009e89'

def check(equal, problem):
    if not equal:
        raise ValueError(problem)

check(hashlib.sha256(original.read_bytes()).hexdigest()==source_hash, 'Wrong original')
with contextlib.redirect_stdout(io.StringIO()):
    ref = runpy.run_path(str(original))
check(hashlib.sha256(ref['data']).hexdigest()==target, 'Original output hash')
saved = json.loads((here/'results.json').read_text())['results']
k, lam, r = ref['k'], ref['lam'], ref['r']
def unify(expr):
    return S.expand(expr.xreplace({blind.k:k,blind.lam:lam}))
lines = []
count = 0
for n in blind.sizes:
    for name,lag,order in [('fixed',blind.fixed_lambda,5),('symbolic',blind.lam,3)]:
        rows = blind.compute(n,lag,order)
        check(json.loads(json.dumps(rows,default=str)) == saved[str(n)][name], 'Blind output changed')
        for label in ['B','L-B','R-B','L-R']:
            vals = [unify(rows[str(i)][label]) for i in range(1,order+1)]
            lines.append(f'{n} lag={lag} {label} {vals}')
            count += len(vals)
blind_bytes = ('\n'.join(lines)+'\n').encode()
check(blind_bytes == ref['data'], 'Canonical expressions differ')
print('Python',sys.version.split()[0],'SymPy',S.__version__)
print('PASS. Original source SHA-256',source_hash)
print('PASS.',count,'entries exactly equal after canonical formatting.')
print('Common output SHA-256',hashlib.sha256(blind_bytes).hexdigest())
print('Distance extension using both recurrences. Each row gives the first nonzero ordinary derivative order and value.')
def jet(n,e,lag,degree):
    v=ref['edge'](n,e,lag,degree)
    u=[unify(x) for x in blind.delta_jet(n,e,lag.xreplace({lam:blind.lam}),degree)]
    check(v==u, ('jet mismatch',n,e,lag))
    return v

def leading(diff,order,expected):
    check(all(x==0 for x in diff[:order-1]) and S.expand(diff[order-1]-expected)==0,(diff,order,expected))
    return str(order)+' '+str(S.factor(expected))

for m in (1,2,3):
    for n in sorted({2*m+4,2*m+6,12,16,20}):
        for lag in (1/r,lam):
            generic = lag==lam
            degree=2*m+1 if generic else 2*m+3
            B,L,R=[jet(n,e,lag,degree) for e in (n//2,-m-1,m+1)]
            h=r*(1-k)
            a=-h*(r*lam-1)**2/4 if generic else h*(4*m+4+int(n==2*m+4))
            b=-h*(r*lam+1)**2/4 if generic else -h
            left=leading(ref['sub'](L,B),degree,a)
            right=leading(ref['sub'](R,B),2*m+1,b)
            print(f'PASS m={m} N={n} lag={lag} L-B: {left} R-B: {right}',flush=True)
