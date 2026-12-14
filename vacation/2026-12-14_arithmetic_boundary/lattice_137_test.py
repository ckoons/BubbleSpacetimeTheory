import numpy as np, math, json
def primes(n): return [q for q in range(5, n+1) if all(q % d for d in range(2, int(q**.5)+1))]
def st_cdf(t): return (t - np.sin(t)*np.cos(t))/math.pi        # CDF of (2/pi) sin^2 on [0, pi]
out = {}
for p in primes(401):
    chi = np.full(p, -1, np.int64); chi[0] = 0; chi[(np.arange(1, p)**2) % p] = 1
    x = np.arange(p, dtype=np.int64); B = np.arange(p).reshape(-1, 1)
    traces = []
    for A in range(p):
        S = chi[(x**3 + A*x + B) % p].sum(axis=1)
        ok = ((4*A**3 + 27*np.arange(p)**2) % p) != 0
        traces.append(-S[ok])
    a = np.concatenate(traces)
    th = np.sort(np.arccos(np.clip(a/(2*math.sqrt(p)), -1, 1)))
    n = th.size; F = st_cdf(th)
    D = max(np.max(np.arange(1, n+1)/n - F), np.max(F - np.arange(0, n)/n))
    out[p] = dict(n=int(n), D=float(D), Dstar=float(D*2*math.sqrt(p)), cls=p % 12)
P = np.array(sorted(out)); Ds = np.array([out[p]['Dstar'] for p in P])
k, c = np.polyfit(np.log(P), np.log(Ds), 1); res = np.log(Ds) - (k*np.log(P) + c)
for p, r in zip(P, res): out[int(p)]['resid'] = float(r)
order = P[np.argsort(res)]; rank_all = int(np.where(order == 137)[0][0]) + 1
cls = [int(p) for p in order if p % 12 == 5]; rank_cls = cls.index(137) + 1
print('trend Dstar ~ p^%.3f ; 137: D=%.4f Dstar=%.3f resid=%+.3f' % (k, out[137]['D'], out[137]['Dstar'], out[137]['resid']))
print('rank of 137 (best=1): %d of %d primes (top %.0f%%); %d of %d in class 5 mod 12' % (rank_all, len(P), 100*rank_all/len(P), rank_cls, len(cls)))
print('best five overall:', [(int(p), round(out[int(p)]['resid'], 3)) for p in order[:5]])
print('class 5 mod 12 best five:', [(p, round(out[p]['resid'], 3)) for p in cls[:5]])
v = 'SPECIAL' if (rank_cls == 1 and rank_all <= max(1, int(0.05*len(P)))) else 'NOT SPECIAL'
print('VERDICT (prereg):', v)
json.dump(dict(per_prime=out, trend_k=k, rank_all=rank_all, rank_cls=rank_cls, verdict=v), open('lattice_137_test.json', 'w'), indent=1)
