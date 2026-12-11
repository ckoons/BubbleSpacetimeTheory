import json, sys, numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh
import scipy.sparse as sp
import klein_covers as kc
from covers_p import build
TH = 2 * 6 ** .5; CUT = 6 ** .5

def base_spec(p):
    X, vid, fid, faces, nv = kc.klein_darts(p)
    Eb = sorted({(min(vid[d], vid[X[d]]), max(vid[d], vid[X[d]])) for d in range(len(X))})
    Ab = np.zeros((nv, nv))
    for a, b in Eb: Ab[a, b] = Ab[b, a] = 1
    wb, Ub = np.linalg.eigh(Ab)
    return nv, wb, Ub

def complement_max(Asp, Q):
    N = Asp.shape[0]
    def mv(x):
        x = x - Q @ (Q.T @ x); y = Asp @ x; return y - Q @ (Q.T @ y)
    op = LinearOperator((N, N), matvec=mv, dtype=float)
    vals = eigsh(op, k=6, which='LM', return_eigenvectors=False, tol=1e-9, maxiter=50000)
    return float(np.max(np.abs(vals)))

def run(p, n, seed, root, base):
    nv, wb, Ub = base
    N, E, _, ngood, ng = build(p, n, 100 + seed, root)
    r = [a for a, b in E] + [b for a, b in E]; c = [b for a, b in E] + [a for a, b in E]
    Asp = sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(N, N))
    w = np.linalg.eigvalsh(Asp.toarray())
    total = int(np.sum((np.abs(w) > TH + 1e-9) & (np.abs(w - 7) > 1e-8)))
    sel = np.where(wb > CUT)[0]; badb = np.where((np.abs(wb) > TH + 1e-9) & (np.abs(wb - 7) > 1e-8))[0]
    def sector(cols_vectors):
        Ms = []
        for phi in cols_vectors:
            M = np.zeros((N, n))
            for v in range(nv): M[v * n:(v + 1) * n, :] = np.eye(n) * phi[v]
            Ms.append(M)
        for c_ in badb: Ms.append((np.repeat(Ub[:, c_], n) / np.sqrt(n))[:, None])
        Q, _ = np.linalg.qr(np.hstack(Ms)); return Q
    Q = sector([Ub[:, c_] for c_ in sel])
    m_true = complement_max(Asp, Q)
    rng = np.random.default_rng(999 + seed)
    Qr = sector([rng.standard_normal(nv) for _ in sel])
    m_ctrl = complement_max(Asp, Qr)
    return dict(p=p, n=n, seed=seed, gauge_root=root, N=N, total_viol=total, sector_base_eigs=sorted(set(np.round(wb[sel], 3).tolist()), reverse=True),
                removed_frac=round(Q.shape[1] / N, 3), complement_max=round(m_true, 4), complement_pass=bool(m_true <= TH + 1e-9),
                control_max=round(m_ctrl, 4), control_pass=bool(m_ctrl <= TH + 1e-9), bound=round(TH, 4))

if __name__ == '__main__':
    out = []
    plan = [(13, 8), (29, 2), (29, 3)]
    for p, n in plan:
        base = base_spec(p)
        for seed in (0, 1):
            for root in (0, 77):
                r = run(p, n, seed, root, base); print(json.dumps(r), flush=True); out.append(r)
                json.dump(out, open('final29_results.json', 'w'), indent=1)
