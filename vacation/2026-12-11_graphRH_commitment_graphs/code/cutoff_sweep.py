import json, numpy as np, scipy.sparse as sp
import final29 as F
from covers_p import build
for p, n in ((13, 8), (29, 2)):
    nv, wb, Ub = F.base_spec(p)
    N, E, *_ = build(p, n, 100, 0)
    r = [a for a, b in E] + [b for a, b in E]; c = [b for a, b in E] + [a for a, b in E]
    Asp = sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(N, N))
    badb = np.where((np.abs(wb) > F.TH + 1e-9) & (np.abs(wb - 7) > 1e-8))[0]
    for cut in (1.5, 2.0, 2.3, 6 ** .5, 2.58, 2.7, 3.0, 3.5, 4.0):
        sel = np.where(wb > cut)[0]
        Ms = []
        for c_ in sel:
            M = np.zeros((N, n))
            for v in range(nv): M[v * n:(v + 1) * n, :] = np.eye(n) * Ub[v, c_]
            Ms.append(M)
        for c_ in badb: Ms.append((np.repeat(Ub[:, c_], n) / np.sqrt(n))[:, None])
        Q, _ = np.linalg.qr(np.hstack(Ms))
        m = F.complement_max(Asp, Q)
        print(json.dumps(dict(p=p, cutoff=round(cut, 3), removed_frac=round(Q.shape[1] / N, 3), complement_max=round(m, 3), passes=bool(m <= F.TH + 1e-9))), flush=True)
