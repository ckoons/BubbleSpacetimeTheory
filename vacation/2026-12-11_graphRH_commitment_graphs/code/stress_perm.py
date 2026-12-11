import json, numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
import crystal as cr
from ihara_torus import rh_test

def soft_mode(N, E):
    r = [a for a, b in E] + [b for a, b in E]; c = [b for a, b in E] + [a for a, b in E]
    A = sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(N, N))
    w, v = eigsh(A, k=3, which='LA')
    o = np.argsort(-w)
    return v[:, o[1]], w[o[1]]

def neg_part(N, E):
    r = [a for a, b in E] + [b for a, b in E]; c = [b for a, b in E] + [a for a, b in E]
    A = sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(N, N))
    return eigsh(A, k=1, which='SA')[0][0]

def run(n, seed, checkpoints=(0, .005, .01, .02, .03, .05, .1, .2, .3)):
    V = cr.voltages(n, np.random.default_rng(100 + seed))
    N, E = cr.graph(n, V, set()); E = list(E)
    m = len(E); swaps_done = 0; out = []; frozen = set()
    nxt = list(checkpoints)
    def record():
        r = rh_test(N, E); mu_top = soft_mode(N, E)[1]; mu_neg = neg_part(N, E)
        row = dict(n=n, seed=seed, f=round(2 * swaps_done / m, 4), max_ratio=round(r['max_ratio'], 4),
                   viol=round(r['frac_violators'], 4), mu2=round(mu_top, 3), mu_min=round(mu_neg, 3), ramanujan_2sqrt6=round(2 * 6 ** .5, 3))
        print(json.dumps(row), flush=True); out.append(row)
    batch = max(1, int(0.0025 * m / 2))
    while nxt:
        f = 2 * swaps_done / m
        if f >= nxt[0] - 1e-9: record(); nxt.pop(0); continue
        phi, _ = soft_mode(N, E)
        S = set(E)
        groups = {}
        for i, (a, b) in enumerate(E): groups.setdefault((a // n, b // n), []).append(i)
        strain = np.array([(phi[a] - phi[b]) ** 2 for a, b in E])
        used = set(); k = 0
        for i in np.argsort(-strain):
            if k >= batch: break
            if i in used or i in frozen: continue
            a, b = E[i]; g = groups[(a // n, b // n)]
            best, bj = -1, None
            for j in g:
                if j == i or j in used or j in frozen: continue
                c, d = E[j]
                e1, e2 = (min(a, d), max(a, d)), (min(c, b), max(c, b))
                if e1 in S or e2 in S or a == d or c == b: continue
                score = abs(phi[a] - phi[c])
                if score > best: best, bj = score, j
            if bj is None: continue
            c, d = E[bj]
            e1, e2 = (min(a, d), max(a, d)), (min(c, b), max(c, b))
            S.discard(E[i]); S.discard(E[bj]); E[i], E[bj] = e1, e2; S.add(e1); S.add(e2)
            used |= {i, bj}; frozen |= {i, bj}; k += 1; swaps_done += 1
        if k == 0: print('no swaps possible'); break
    return out

if __name__ == '__main__':
    res = []
    for n in (16, 64):
        for s in (0, 1):
            res += run(n, s)
            json.dump(res, open('stress_permanent_results.json', 'w'), indent=1)
