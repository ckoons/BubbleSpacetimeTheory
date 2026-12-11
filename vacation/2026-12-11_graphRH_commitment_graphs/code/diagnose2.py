import json, numpy as np
import crystal as cr, klein_covers as kc
TH = 2 * 6 ** .5
X, vid, fid, faces, nv = kc.klein_darts(7)
Eb = sorted({(min(vid[d], vid[X[d]]), max(vid[d], vid[X[d]])) for d in range(len(X))})
Ab = np.zeros((nv, nv))
for a, b in Eb: Ab[a, b] = Ab[b, a] = 1
wb, Ub = np.linalg.eigh(Ab); order = np.argsort(-wb); wb, Ub = wb[order], Ub[:, order]
groups = []  # base eigenspaces
k = 0
while k < nv:
    j = k
    while j + 1 < nv and abs(wb[j + 1] - wb[k]) < 1e-6: j += 1
    groups.append((round(float(wb[k]), 4), list(range(k, j + 1)))); k = j + 1
print('Klein base eigenspaces (eigenvalue, multiplicity):', [(g[0], len(g[1])) for g in groups])
for n in (16, 64):
    for s in (0, 1):
        V = cr.voltages(n, np.random.default_rng(100 + s)); N, E = cr.graph(n, V, set())
        A = np.zeros((N, N))
        for a, b in E: A[a, b] = A[b, a] = 1
        w, U = np.linalg.eigh(A)
        viol = [k for k in range(N) if abs(w[k] - 7) > 1e-8 and abs(w[k]) > TH + 1e-9]
        res = []
        cum_cols = []
        for gi, (ev, idxs) in enumerate(groups[:4]):
            for c in idxs:
                phi = Ub[:, c]
                M = np.zeros((N, n))
                for v in range(nv):
                    for i in range(n): M[v * n + i, i] = phi[v]
                cum_cols.append(M)
            Q, _ = np.linalg.qr(np.hstack(cum_cols))
            ov = [float(np.sum((Q.T @ U[:, k]) ** 2)) for k in viol]
            res.append(dict(through_base_eig=ev, dim=Q.shape[1], mean=round(np.mean(ov), 3), min=round(min(ov), 3),
                            frac_above_0p9=round(np.mean(np.array(ov) > 0.9), 3), baseline=round(Q.shape[1] / N, 3)))
        print(json.dumps(dict(n=n, seed=s, n_viol=len(viol), cumulative=res)), flush=True)
