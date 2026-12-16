# RESULT — Weil form and the 137 cap (2026-12-16)
Pre-registered: PREREG_weil_cap_137_2026-12-16.md. Code: weil_cap.py, weil_cap_scan.py. Data: weil_cap_scan.json, weil_cap_stats.txt.

**Validation gate: PASS.** Prime side vs zero side (2000 zeros) at L = log 30: worst relative difference 1.6e−5 (tolerance 1e−3). Explicit formula, signs and normalisation correct.

| test | result | tier |
|---|---|---|
| (a) saturation at 137 (primary) | S(137) = +1.31, rank 36 of 38 (needed rank 1) | **FAIL** |
| (b) eigenvalue feature at 137 | λ_min below the numerical floor (~1e−5) at all 60 steps (negative values = error) | **UNRESOLVED** |
| (c) 10 zeros within 1% at 137 | yes (max error 2e−7), but already true from p = 17 | PASS as worded, **no 137 specificity** |

## Reading
- The low zeros are fixed to ~1e−7 by primes ≤ 17 already (consistent with Connes–Consani: "remarkably few terms of the Euler product"). Saturation exists, but it happens far below 137, so the zero-recovery measure cannot see a cap at 137. Δ(p) is noise at the 1e−8 level; S(q) ranks are noise ranks.
- Nothing in this test singles out 137. As standard theory predicts.
- (b) needs higher precision: λ_min is "very small" (Connes–Consani), below double-precision quadrature error here. A resolved (b) would need multiprecision quadrature (mpmath) and a finer convolution grid. The pre-registered guard (1e−12·‖Q‖) was set too optimistically; the actual floor is ~1e−5. Recorded, not adjusted.
- Honest scope: this tests one signature of the cap (the low-zero sector of the Weil form). It does not refute the 137 cap elsewhere.
