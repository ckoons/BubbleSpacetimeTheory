"""PREREG_weil_count_jumps_2026-12-17: does the Weil form jump at primes, not at their powers?
Adds von Mangoldt terms one at a time; measures the jump in lambda_min per term."""
import math, json, sys
import numpy as np
from scipy.linalg import eigh
from weil_cap import Weil, von_mangoldt_upto

def run(L, M, dr, R=2000.0):
    W = Weil(L, M=M, R=R, dr=dr)            # builds A, G, Rm, and full P (unused here)
    base = W.A - math.log(math.pi) * W.G + W.Rm
    terms = von_mangoldt_upto(int(math.floor(math.exp(L) + 1e-9)))
    P = np.zeros_like(W.G)
    rows, prev = [], None
    for n, lam in terms:
        P = P + 2 * lam / math.sqrt(n) * W.conv_at(math.log(n))
        Q = base - P
        Q = 0.5 * (Q + Q.T)
        lmin = eigh(Q, W.G, eigvals_only=True)[0]
        w = lam / math.sqrt(n)              # Lambda(n) n^{-1/2}
        p = round(math.exp(lam)); m = round(math.log(n) / lam)
        rows.append(dict(n=int(n), p=int(p), m=int(m), weight=w, lmin=float(lmin),
                         D=None if prev is None else float(lmin - prev)))
        prev = lmin
    return W, rows

def analyse(rows):
    use = [r for r in rows if r["D"] is not None]
    for r in use:
        r["J"] = abs(r["D"]) / r["weight"]
    primes = [r for r in use if r["m"] == 1]
    powers = [r for r in use if r["m"] >= 2]
    pairs = []
    for q in powers:
        mate = min(primes, key=lambda r: abs(math.log(r["n"]) - math.log(q["n"])))
        pairs.append((q, mate, mate["J"] > q["J"], mate["J"] / q["J"]))
    return use, pairs

if __name__ == "__main__":
    L = math.log(150.0)
    out = {}
    for tag, (M, dr) in {"main": (4001, 0.02), "check": (6001, 0.01)}.items():
        W, rows = run(L, M, dr)
        use, pairs = analyse(rows)
        wins = sum(1 for *_, ok, _ in pairs if ok)
        ratios = sorted(r for *_, r in pairs)
        med = ratios[len(ratios)//2] if len(ratios) % 2 else 0.5*(ratios[len(ratios)//2-1]+ratios[len(ratios)//2])
        out[tag] = dict(K=W.K, n_terms=len(rows), min_lmin=min(r["lmin"] for r in rows),
                        wins=wins, n_pairs=len(pairs), median_ratio=med,
                        rows=rows,
                        pairs=[dict(power=q["n"], prime=m_["n"], J_power=q["J"], J_prime=m_["J"],
                                    prime_wins=bool(ok), ratio=rat) for q, m_, ok, rat in pairs])
        print(f"[{tag}] K={W.K} terms={len(rows)} min(lambda_min)={out[tag]['min_lmin']:.6e} "
              f"wins={wins}/{len(pairs)} median_ratio={med:.3f}")
    # common-mode agreement on D(n)
    dm = {r["n"]: r["D"] for r in out["main"]["rows"] if r["D"] is not None}
    dc = {r["n"]: r["D"] for r in out["check"]["rows"] if r["D"] is not None}
    rel = {n: abs(dm[n]-dc[n])/max(abs(dm[n]), 1e-300) for n in dm if n in dc}
    worst = max(rel.items(), key=lambda kv: kv[1])
    out["common_mode"] = dict(worst_n=int(worst[0]), worst_rel=float(worst[1]))
    print(f"[common-mode] worst relative difference in D(n): {worst[1]:.3e} at n={worst[0]}")
    json.dump(out, open("weil_count_jumps.json", "w"), indent=1)
