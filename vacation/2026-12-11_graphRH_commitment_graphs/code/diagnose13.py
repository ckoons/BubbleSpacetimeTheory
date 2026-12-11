import json, numpy as np
import klein_covers as kc
from covers_p import build
TH = 2 * 6 ** .5; p = 13
X, vid, fid, faces, nv = kc.klein_darts(p)
Eb = sorted({(min(vid[d], vid[X[d]]), max(vid[d], vid[X[d]])) for d in range(len(X))})
Ab = np.zeros((nv, nv))
for a, b in Eb: Ab[a, b] = Ab[b, a] = 1
wb, Ub = np.linalg.eigh(Ab); o = np.argsort(-wb); wb, Ub = wb[o], Ub[:, o]
blocks = []; k = 0
while k < nv:
    j = k
    while j + 1 < nv and abs(wb[j + 1] - wb[k]) < 1e-6: j += 1
    blocks.append((round(float(wb[k]), 4), list(range(k, j + 1)))); k = j + 1
for n in (8, 16):
    for seed in (0, 1):
        for root in (0, 77):
            N, E, nvb, ngood, ng = build(p, n, 100 + seed, root)
            A = np.zeros((N, N))
            for a, b in E: A[a, b] = A[b, a] = 1
            w = np.linalg.eigvalsh(A)
            nviol = int(np.sum((np.abs(w) > TH + 1e-9) & (np.abs(w - 7) > 1e-8)))
            res = []
            for kk in (1, 2, 3):
                Ms = []
                for ev, idxs in blocks[:kk]:
                    for c in idxs:
                        M = np.zeros((N, n))
                        for v in range(nv):
                            for i in range(n): M[v * n + i, i] = Ub[v, c]
                        Ms.append(M)
                # base lift of the violating 5.30 space (fiber-constant)
                for c in blocks[1][1]:
                    Ms.append((np.repeat(Ub[:, c], n) / np.sqrt(n))[:, None])
                Q, _ = np.linalg.qr(np.hstack(Ms)); P = np.eye(N) - Q @ Q.T
                Wc, Uc = np.linalg.eigh(P @ A @ P)
                keep = np.linalg.norm(Q.T @ Uc, axis=0) < 1e-6
                mu = Wc[keep]
                res.append(dict(k=kk, through=blocks[kk - 1][0], removed_frac=round(Q.shape[1] / N, 3),
                                max_abs=round(float(np.abs(mu).max()), 3), viol=int(np.sum(np.abs(mu) > TH + 1e-9))))
            print(json.dumps(dict(n=n, seed=seed, gauge_root=root, N=N, unlinked_gens=ngood, of=ng, total_viol=nviol, res=res)), flush=True)
