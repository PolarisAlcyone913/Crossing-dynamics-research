# Pharos attack on Proof v3.2. Own Taylor recursion, 80 digits, all nodes returned. Known-answer check.
from mpmath import mp, mpf, sin, cos, sqrt, pi, factorial, nstr
import random
mp.dps=80; L=1/sqrt(mpf(3)); s3=sqrt(mpf(3)); A=2*pi/3; EPS=mpf(10)**-40
def run(N,w,k,b,O,a=A,lam=L):
    K=[mpf(1)]*N
    if w is not None: K[w%N]=k
    th=[[mpf(0)] for _ in range(N)]; th[0]=[-a]; th[1]=[mpf(b)]
    S=[];C=[]
    for e in range(N):
        g=th[(e+1)%N][0]-th[e][0]; S.append([sin(g)]);C.append([cos(g)])
    for n in range(O):
        if n:
            for e in range(N):
                u=[None]+[th[(e+1)%N][j]-th[e][j] for j in range(1,n+1)]
                s=sum(j*u[j]*C[e][n-j] for j in range(1,n+1))/n; c=-sum(j*u[j]*S[e][n-j] for j in range(1,n+1))/n
                S[e].append(s);C[e].append(c)
        r=[mpf(0)]*N
        for e in range(N):
            q=(e+1)%N; ev=lam*(int(n==0)-C[e][n]); r[e]+=K[e]*(ev+S[e][n]); r[q]+=K[e]*(ev-S[e][n])
        for i in range(N): th[i].append(r[i]/(n+1))
    return [[x*factorial(n) for n,x in enumerate(t)] for t in th]
def lead(X,Y):
    for n in range(len(X[0])):
        d=(X[1][n]-X[0][n])-(Y[1][n]-Y[0][n])
        if abs(d)>EPS: return n,d
    return None,mpf(0)
f=lambda x: sin(x)+L*(1-cos(x)); fp=lambda x: cos(x)+L*sin(x)
bad=0;cnt=0
def chk(tag,got,n,val):
    global bad,cnt; cnt+=1
    ok=got[0]==n and (n is None or abs(got[1]-val)<EPS*10**6)
    if not ok: bad+=1; print("FAIL",tag,got[0],nstr(got[1],10),"expected",n,nstr(val,10))
ks=[mpf(x) for x in ("0.5","0","-0.7","1.9")]
# 5.1
for N in (4,6,8,10,12,14):
    for k in ks:
        h=1-k
        for name,b,n,val in (("0",0,N,2*s3*h),("60",pi/3,N,8*(N-1)*h/s3),("-120",-A,None,mpf(0))):
            chk(("5.1",N,name,nstr(k,3)),lead(run(N,N//2,k,b,N+4),run(N,None,k,b,N+4)),n,val)
# main theorem and boundaries, random b
random.seed(7)
for m in (1,2,3,4):
    for b in [A]+[mpf(random.uniform(-3.1,3.1)) for _ in range(3)]:
        for k in ks[:3]:
            h=1-k; v=(4+2*cos(b))/s3; C=4*(m+1)*v/s3; P=fp(-b);F=f(b); O=2*m+4
            for N in (2*m+3,2*m+4,2*m+6):
                U=run(N,None,k,b,O); l=run(N,-m-1,k,b,O); r=run(N,m+1,k,b,O)
                chk(("L|U",m,N),lead(l,U),2*m+3,h*(v+F)*(C+P) if N==2*m+3 else h*C*v)
                chk(("R|U",m,N),lead(r,U),2*m+1,h*P*F)
                if N%2==0:
                    B=run(N,N//2,k,b,O)
                    chk(("L|B",m,N),lead(l,B),2*m+3,h*(C*v-(P*F if N==2*m+4 else 0)))
                    chk(("R|B",m,N),lead(r,B),2*m+1,h*P*F)
print("checks",cnt,"failures",bad)
print("-- equal kicks -120/-120: largest derivative difference over EVERY node, orders 0..18")
for N in (4,8,12):
    for k in (mpf(0),mpf("0.5")):
        X=run(N,N//2,k,-A,18);Y=run(N,None,k,-A,18)
        print(N,nstr(k,2),nstr(max(abs(p-q) for x,y in zip(X,Y) for p,q in zip(x,y)),3)," largest gap derivative across opposite edge:",nstr(max(abs(p-q) for p,q in zip(X[N//2],X[N//2+1])),3))
print("-- same start, distinct placements N=12: first order at which gap Delta differs from U")
for m in (1,2,3): print(m,[ (lead(run(12,w,mpf('0.5'),-A,12),run(12,None,1,-A,12))[0], nstr(lead(run(12,w,mpf('0.5'),-A,12),run(12,None,1,-A,12))[1],8)) for w in (-m-1,m+1)])
