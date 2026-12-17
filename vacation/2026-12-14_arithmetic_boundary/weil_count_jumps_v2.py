"""PREREG_weil_count_jumps_v2_2026-12-17 (frozen 8280e3c4). Regression form, L = log 2000."""
import math, json
import numpy as np
from scipy import stats
from weil_count_jumps import run

def regress(rows, nmin=0):
    d = [r for r in rows if r["D"] is not None and r["n"] >= nmin and r["D"] != 0.0]
    y = np.log([abs(r["D"]) / r["weight"] for r in d])
    X = np.column_stack([np.ones(len(d)), np.log([r["n"] for r in d]),
                         [1.0 if r["m"] >= 2 else 0.0 for r in d]])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    dof = len(d) - X.shape[1]
    s2 = resid @ resid / dof
    cov = s2 * np.linalg.inv(X.T @ X)
    se = math.sqrt(cov[2, 2])
    t = beta[2] / se
    return dict(n_obs=len(d), n_pow=int(sum(X[:, 2])), b1=float(beta[1]), b2=float(beta[2]),
                se_b2=se, t=float(t), p_one_sided=float(stats.t.cdf(t, dof)),
                effect_ratio=float(math.exp(beta[2])))

if __name__ == "__main__":
    L = math.log(2000.0)
    W, rows = run(L, 4001, 0.02)
    lmins = [r["lmin"] for r in rows]
    out = dict(L=L, K=W.K, n_terms=len(rows), lmin_final=lmins[-1], lmin_first=lmins[0],
               full=regress(rows), restricted=regress(rows, nmin=100), rows=rows)
    print(f"K={W.K} terms={len(rows)}  lambda_min: {lmins[0]:+.4e} -> {lmins[-1]:+.4e}")
    for tag in ("full", "restricted"):
        r = out[tag]
        print(f"[{tag:10s}] n={r['n_obs']:4d} (powers {r['n_pow']:2d})  b2={r['b2']:+.4f} "
              f"se={r['se_b2']:.4f}  t={r['t']:+.3f}  p(one-sided)={r['p_one_sided']:.5f}  "
              f"J_power/J_prime={r['effect_ratio']:.3f}")
    # common-mode: vary ONLY dr, M fixed
    _, rows2 = run(L, 4001, 0.01)
    a = {r["n"]: r["D"] for r in rows if r["D"] is not None}
    b = {r["n"]: r["D"] for r in rows2 if r["D"] is not None}
    rel = {n: abs(a[n] - b[n]) / max(abs(a[n]), 1e-300) for n in a if n in b}
    wn, wv = max(rel.items(), key=lambda kv: kv[1])
    out["common_mode"] = dict(worst_n=int(wn), worst_rel=float(wv))
    print(f"[common-mode] worst relative difference in D(n) = {wv:.3e} at n={wn}")
    json.dump(out, open("weil_count_jumps_v2.json", "w"), indent=1)
