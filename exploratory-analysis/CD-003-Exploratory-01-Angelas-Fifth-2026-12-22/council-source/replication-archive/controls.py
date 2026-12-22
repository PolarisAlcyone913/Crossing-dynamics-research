"""Post-replication controls. Adapt the initial vector in a private copy of the
ordinary derivative routine in memory. The archived blind.py stays unchanged."""
import sympy as s
from pathlib import Path
import inspect
import blind
import textwrap, math
packet=Path(__file__).with_name("Angelas-Fifth-Audit.txt").read_text()
ns={"s":s,"k":blind.k,"E":s.expand,"F":math.factorial}
piece=packet[packet.index('def node('):packet.index('def sub(')]
exec(piece.replace('[-2*s.pi/3,2*s.pi/3]','[-kick,kick]'),ns)

src = textwrap.dedent(inspect.getsource(blind.delta_jet))
old = '[-2 * sp.pi / 3, 2 * sp.pi / 3]'
if src.count(old)!=1:
    raise RuntimeError("Unexpected initial conditions in blind.py")
env=dict(vars(blind))
exec(src.replace(old, '[-kick, kick]'),env)
jet=env['delta_jet']
h=1-blind.k
r=s.sqrt(3)
def check(z, context):
    if s.simplify(z)!=0:
        raise ValueError((context,z))

print('Exploratory controls. All entries use symbolic k. Values are ordinary derivatives at zero.')
for m in (1,2,3):
    N=12
    for a in (s.pi/3,s.pi/2,2*s.pi/3):
        env['kick']=ns['kick']=a
        c=s.cos(a)
        u=s.sin(a)
        for case,lag in [('neither',s.Integer(2)),('source', (1+c)/u),('slope',-c/u)]:
            U=s.simplify(-u+lag*(1-c))
            W=s.simplify(c+lag*u)
            if U==W==0:
                if case=='slope':
                    continue
                case='both'
                order=2*m+3
                value=4*(m+1)*r*h
            elif U==0:
                order=2*m+2
                value=4*h*u*(1+c)*W
            elif W==0:
                order=2*m+2
                value=-2*(2*m+1)*h*U
            else:
                order=2*m+1
                value=-h*U*W
            L=jet(N,-(m+1),lag,order)
            B=jet(N,N//2,lag,order)
            for edge,values in ((-m-1,L),(N//2,B)):
                direct=ns['node'](N,edge,lag,order)
                for j in range(order):
                    check(values[j]-direct[j],('alternate',m,a,lag,j))
            for j in range(order):
                check(L[j]-B[j]-(value if j+1==order else 0),(m,a,lag,j))
            print(f'PASS m={m} N={N} a={a} lambda={lag} {case} L-B order {order} value {s.factor(value)}')
