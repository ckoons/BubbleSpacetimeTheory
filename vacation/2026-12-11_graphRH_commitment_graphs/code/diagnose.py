import json, numpy as np
import crystal as cr

TH = 2 * 6 ** .5
def analyze(n, s):
    V = cr.voltages(n, np.random.default_rng(100 + s))
    N, E = cr.graph(n, V, set())
    A = np.zeros((N, N))
    for a, b in E: A[a, b] = A[b, a] = 1
    w, U = np.linalg.eigh(A)
    nv = N // n
    # vertex id = v*n + i  (base vertex v, sheet i)
    Pb = np.zeros((N, nv)); Ps = np.zeros((N, n))
    for v in range(nv):
        for i in range(n):
            Pb[v * n + i, v] = 1 / np.sqrt(n); Ps[v * n + i, i] = 1 / np.sqrt(nv)
    W = np.zeros((n, n))
    for a, b in E: W[a % n, b % n] += 1; W[b % n, a % n] += 1 if a % n != b % n else 0
    sheet_ev = np.sort(np.linalg.eigvalsh(W / nv))[::-1]
    rows = []
    for k in range(N):
        mu = w[k]
        if abs(mu - 7) < 1e-8 or abs(mu) <= TH + 1e-9: continue
        psi = U[:, k]
        rows.append(dict(mu=round(float(mu), 4), base=round(float(np.sum((Pb.T @ psi) ** 2)), 4),
                         sheet=round(float(np.sum((Ps.T @ psi) ** 2)), 4)))
    return N, rows, sheet_ev

if __name__ == '__main__':
    out = {}
    for n in (16, 64):
        for s in (0, 1):
            N, rows, sev = analyze(n, s)
            b = np.array([r['base'] for r in rows]); sh = np.array([r['sheet'] for r in rows])
            mus = sorted([r['mu'] for r in rows], reverse=True)
            summ = dict(n=n, seed=s, N=N, n_viol_mu=len(rows), base_overlap_mean=round(float(b.mean()), 4),
                        sheet_overlap_mean=round(float(sh.mean()), 4), sheet_overlap_min=round(float(sh.min()), 4),
                        baseline=round(n / N, 4), top_violating_mu=mus[:6], neg_violating=[m for m in mus if m < 0][:6],
                        sheet_graph_top=[round(x, 3) for x in sev[:6]])
            print(json.dumps(summ), flush=True); out[f'{n}_{s}'] = dict(summary=summ, rows=rows)
    json.dump(out, open('diagnose_results.json', 'w'), indent=1)
