import json, numpy as np
import crystal as cr, klein_covers as kc
TH = 2 * 6 ** .5
X, vid, fid, faces, nv = kc.klein_darts(7)
Eb = sorted({(min(vid[d], vid[X[d]]), max(vid[d], vid[X[d]])) for d in range(len(X))})
Ab = np.zeros((nv, nv))
for a, b in Eb: Ab[a, b] = Ab[b, a] = 1
wb, Ub = np.linalg.eigh(Ab); o = np.argsort(-wb); wb, Ub = wb[o], Ub[:, o]
for n in (16, 64):
    for s in (0, 1):
        V = cr.voltages(n, np.random.default_rng(100 + s)); N, E = cr.graph(n, V, set())
        A = np.zeros((N, N))
        for a, b in E: A[a, b] = A[b, a] = 1
        for tag, cols in (('sheet_only', [0]), ('sheet_x_{7,sqrt7}', list(range(9)))):
            Ms = []
            for c in cols:
                M = np.zeros((N, n))
                for v in range(nv):
                    for i in range(n): M[v * n + i, i] = Ub[v, c]
                Ms.append(M)
            Q, _ = np.linalg.qr(np.hstack(Ms))
            P = np.eye(N) - Q @ Q.T
            Wc, Uc = np.linalg.eigh(P @ A @ P)
            # discard the null directions created by projection (eigvecs inside span(Q))
            keep = [k for k in range(N) if np.linalg.norm(Q.T @ Uc[:, k]) < 1e-6]
            mu = Wc[keep]
            print(json.dumps(dict(n=n, seed=s, removed=tag, removed_dim=Q.shape[1], remaining=len(keep),
                  max_abs_mu=round(float(np.max(np.abs(mu))), 4), bound=round(TH, 4),
                  violators=int(np.sum(np.abs(mu) > TH + 1e-9)))), flush=True)
