import json, math, sys
import numpy as np
I = np.eye(10)
D = np.roll(I, -1, axis=0) - I
families = ("B2", "B3", "B4", "C")
T = {}
with open(sys.argv[1]) as f:
    for t in map(json.loads, f):
        if t.get("family") in families and not t["symmetry_enforced"]:
            for h, rec in t["integrations"].items():
                assert rec["settled"] and rec["synchronized"]
                T[t["family"], t["d_deg"], h] = rec["steps"]
for h in ("0.025", "0.05"):
    for d in range(1,180):
        a = [T[f,d,h] for f in families]
        assert a == [T[f,-d,h] for f in families]
        assert all(x < y for x,y in zip(a,a[1:]))
    for k, fam in enumerate(families, 2):
        s = np.ones(10)
        s[[0,k]] = -1
        J = -D.T @ np.diag(s*np.roll(s,-1)) @ D
        pairs = [(j,(k-j)%10) for j in range(10)]
        Q = np.column_stack([(I[j]-I[l])/math.sqrt(2)
                             for j,l in pairs if j < l])
        assert np.allclose(J@Q, Q@(Q.T@J@Q))
        eig, V = np.linalg.eigh(Q.T@J@Q)
        r = eig[-1]
        p = abs((I[0]-I[k]) @ Q @ V[:,-1])/math.sqrt(2)
        delta = [(T[fam,180-m,h]-T[fam,180-2*m,h])*float(h)
                 for m in (8,4,2,1)]
        print(h, fam, f"{r:.7f} {p:.5f} {math.log(2)/r:.5f}",
              " ".join(f"{x:.3f}" for x in delta))
