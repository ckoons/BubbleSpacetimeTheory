"""Show Weil, steps 1-2 (Casey + Claude, 2026-12-14). Calibration: standard mathematics, expected to PASS.
For every prime 5 <= p <= 137 and EVERY nonsingular curve E: y^2 = x^3 + A x + B over F_p:
 (1) count points directly -> a = p + 1 - #E
 (2) positivity: deg(m + n*pi) = m^2 + a m n + p n^2 is a COUNT (#kernel) -> must be >= 0 on the rank-2 lattice;
     #E(F_p) = deg(1 - pi) = 1 - a + p  (the point count IS a degree);
     positive-definite <=> a^2 < 4p (Hasse = RH for E) <=> Frobenius pair alpha, conj(alpha) lies ON |z| = sqrt(p)
     (inversion z -> p/z swaps inside/outside; RH <=> the inner/outer partners coincide on the circle).
 (2b) extension check for p <= 31: #E(F_{p^2}) by brute force == p^2 + 1 - (alpha^2 + conj^2) = p^2 + 1 - (a^2 - 2p)."""
import numpy as np, json, math, cmath
def primes(n): return [q for q in range(5, n+1) if all(q % d for d in range(2, int(q**.5)+1))]
def chi_table(p):
    t = np.full(p, -1, dtype=np.int64); t[0] = 0; t[(np.arange(1, p)**2) % p] = 1; return t
res = {}; worst = 0.0; total = 0; viol = 0
for p in primes(137):
    chi = chi_table(p); x = np.arange(p, dtype=np.int64)
    A = np.arange(p).reshape(-1,1,1); B = np.arange(p).reshape(1,-1,1)
    f = (x**3 + A*x + B) % p                                   # shape (p,p,p)
    S = chi[f].sum(axis=2)                                      # sum_x chi(f)
    a = -S                                                      # #E = p + 1 + S  => a = -S
    nonsing = ((4*A[...,0]**3 + 27*B[...,0]**2) % p) != 0
    av = a[nonsing]; total += av.size
    v = int((av**2 >= 4*p).sum()); viol += v
    # lattice positivity check on a box for the extreme curves
    amax = int(np.abs(av).max()); m, n = np.meshgrid(np.arange(-40,41), np.arange(-40,41))
    q = m**2 + amax*m*n + p*n**2; q[(m==0)&(n==0)] = 1
    alpha = complex(amax/2, math.sqrt(4*p - amax**2)/2) if amax**2 < 4*p else None
    ratio = amax/(2*math.sqrt(p)); worst = max(worst, ratio)
    res[p] = dict(curves=int(av.size), max_abs_a=amax, max_ratio_to_2sqrtp=round(ratio,4), hasse_violations=v,
                  lattice_min_nonzero=int(q.min()), alpha_abs_over_sqrtp=(round(abs(alpha)/math.sqrt(p),12) if alpha else None),
                  inversion_pair_coincides=(abs(p/alpha - alpha.conjugate()) < 1e-9 if alpha else None))
# (2b) F_{p^2} brute-force check, p <= 31, a few curves each
def count_fp2(p, Acoef, Bcoef):
    r = next(t for t in range(2, p) if pow(t, (p-1)//2, p) == p-1)  # non-residue; F_{p^2} = F_p(sqrt r)
    def mul(u, w): return ((u[0]*w[0] + r*u[1]*w[1]) % p, (u[0]*w[1] + u[1]*w[0]) % p)
    els = [(i, j) for i in range(p) for j in range(p)]
    sq = {}
    for e in els:
        s = mul(e, e); sq[s] = sq.get(s, 0) + 1
    cnt = 1
    for xx in els:
        x2 = mul(xx, xx); x3 = mul(x2, xx)
        y2 = ((x3[0] + Acoef*xx[0] + Bcoef) % p, (x3[1] + Acoef*xx[1]) % p)
        cnt += sq.get(y2, 0)
    return cnt
ext = []
for p in [q for q in primes(31)]:
    for (Ac, Bc) in [(1, 1), (2, 3), (p-1, 0), (0, 1)]:
        if (4*Ac**3 + 27*Bc**2) % p == 0: continue
        a = p + 1 - (1 + sum(1 + (0 if (xx**3+Ac*xx+Bc) % p == 0 else (1 if pow((xx**3+Ac*xx+Bc) % p, (p-1)//2, p) == 1 else -1)) for xx in range(p)))
        pred = p*p + 1 - (a*a - 2*p); got = count_fp2(p, Ac, Bc)
        ext.append((p, Ac, Bc, a, pred, got, pred == got))
print('curves checked: %d over %d primes; Hasse violations: %d; worst |a|/(2sqrt p) = %.4f' % (total, len(res), viol, worst))
print('lattice positive & |alpha|=sqrt p & inversion pairs coincide for all p:',
      all(r['lattice_min_nonzero'] > 0 and r['alpha_abs_over_sqrtp'] == 1.0 and r['inversion_pair_coincides'] for r in res.values()))
print('F_{p^2} predictions from the eigenvalue pair: %d/%d exact' % (sum(e[-1] for e in ext), len(ext)))
for p in (5, 7, 137): print(p, res[p])
json.dump(dict(per_prime=res, extension_checks=ext, total_curves=total, violations=viol, worst_ratio=worst), open('weil_step1_2.json','w'), indent=1)
