"""Analysis for the blocked-commit gravity test (NOTE Section 3 + Amendment 1).
Usage: python3 analyze.py <rundir>   (expects disc_<seed>.txt and ring_<seed>.txt, seeds 1..20)
"""
import sys, glob, math
import numpy as np

def load(path):
    out = {}
    fill = None
    for line in open(path):
        p = line.split()
        if p[0] == "FILL":
            fill = float(p[1]); out[fill] = {"far": float(p[7]), "bins": []}
        elif p[0] == "BIN":
            k, rc, sF, cF, sD, oc, tot = int(p[1]), float(p[2]), float(p[3]), int(p[4]), float(p[5]), int(p[6]), int(p[7])
            out[fill]["bins"].append((rc, sF / cF if cF else np.nan, sD / cF if cF else np.nan, oc / tot - 0))
    return out

def gather(rundir, shape):
    runs = [load(f) for f in sorted(glob.glob(f"{rundir}/{shape}_*.txt"))]
    res = {}
    for fill in (0.1, 0.3, 0.5):
        r = np.array([b[0] for b in runs[0][fill]["bins"]])
        F = np.array([[b[1] for b in run[fill]["bins"]] for run in runs])
        D = np.array([[b[2] for b in run[fill]["bins"]] for run in runs])
        rho = np.array([[b[3] - run[fill]["far"] for b in run[fill]["bins"]] for run in runs])
        n = len(runs)
        res[fill] = dict(r=r, F=F.mean(0), Fse=F.std(0, ddof=1) / math.sqrt(n),
                         D=D.mean(0), rho=rho.mean(0), rhose=rho.std(0, ddof=1) / math.sqrt(n), n=n)
    return res

def wls(x, y, w):
    A = np.vstack([np.ones_like(x), x]).T
    W = np.diag(w)
    beta = np.linalg.solve(A.T @ W @ A, A.T @ W @ y)
    chi2 = float(((y - A @ beta) ** 2 * w).sum())
    return beta, chi2

def verdict(d):
    r, F, se = d["r"], d["F"], d["Fse"]
    sig = 0
    while sig < len(r) and F[sig] > 2 * se[sig]:
        sig += 1
    if sig == 0:
        return "NULL: no detectable field (F not > 2 SE at r = 32)", None
    if sig < 3:
        return f"NULL: significant over only {sig} bin(s), r <= {r[sig-1]:.1f}; too short to fit", None
    rr, FF, ss = r[:sig], F[:sig], se[:sig]
    y = np.log(FF); w = (FF / ss) ** 2
    (a1, p), chi_pow = wls(np.log(rr), y, w)
    (a2, lam), chi_exp = wls(rr, y, w)
    aic_pow, aic_exp = chi_pow + 4, chi_exp + 4
    span = rr[-1] / rr[0]
    better = "power" if aic_exp - aic_pow >= 10 else ("exponential" if aic_pow - aic_exp >= 10 else "undecided")
    grav = (sig == len(r)) and better == "power" and abs(p + 1) <= 0.1
    msg = (f"significant {sig}/{len(r)} bins (r {rr[0]:.0f}-{rr[-1]:.0f}, span x{span:.1f}); "
           f"power exponent {p:.3f}; exp length {-1/lam if lam < 0 else float('inf'):.2f}; "
           f"AIC pow {aic_pow:.1f} exp {aic_exp:.1f} -> {better}; GRAVITY-LIKE: {'YES' if grav else 'NO'}")
    return msg, p

def main(rundir):
    disc, ring = gather(rundir, "disc"), gather(rundir, "ring")
    for fill in (0.1, 0.3, 0.5):
        d = disc[fill]
        print(f"\n=== fill {fill:.0%}, disc source, {d['n']} seeds ===")
        print(" r_centre      F(r)        SE       z    mean bump   rho-rho_far    SE")
        for k in range(len(d["r"])):
            print(f"{d['r'][k]:8.1f} {d['F'][k]: .3e} {d['Fse'][k]:.2e} {d['F'][k]/d['Fse'][k]: 6.2f}"
                  f"   {d['D'][k]:.4f}   {d['rho'][k]: .2e} {d['rhose'][k]:.1e}")
        print("VERDICT (disc):", verdict(d)[0])
        g = ring[fill]
        m = d["r"] > 80
        z = np.abs(d["F"][m] - g["F"][m]) / np.sqrt(d["Fse"][m] ** 2 + g["Fse"][m] ** 2)
        frac = float((z <= 2).mean())
        print(f"UNIVERSALITY r>80: disc vs ring agree within 2 sigma in {frac:.0%} of bins "
              f"-> {'PASS' if frac >= 0.9 else 'FAIL'} (meaningful only if a field exists)")

if __name__ == "__main__":
    main(sys.argv[1])
