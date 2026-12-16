# RESULT — Semi-local Weil / 137 cap, quad precision (C, __float128), 2026-12-16
Same frozen criteria (PREREG_semilocal_weil_137_2026-12-16). Code weil_quad.c; output weil_quad_sweep_output.txt; statistic weil_quad_sweep_R.txt.
- Validation: at λ² = 11, nquad 200 vs 400 agree at the floor; zero 1 recovered to ~1e-31, zero 5 to ~1e-22, all exactly real.
- **Zero-recovery error E(p) falls steeply with primes, then hits the quad floor:** 8e-23 (p=11), 1.2e-25 (13), 3e-29 (17), 1e-30 (23), 1.4e-32 (29); from p ≈ 29 onward flat at ~1e-32 (median 7e-33) — machine floor.
- λ_min: at the floor everywhere (56 of 58 negative, |λ| ~1e-32).
## Verdicts
- (a) saturation: **UNDETERMINED (precision floor reached at p ≈ 29, far below the 101–251 window).** Formal values for the record: R(137) = +0.32 (< 0.5) but not the minimum (113: −2.24, 127: −2.92, 193: −2.55, 223: −3.27), so formally FAIL — on noise; not evidence either way.
- (b) eigenvalue feature: **UNDETERMINED** (λ_min at floor).
- (c) descriptive: primes ≤ 131, 137, 139, 149 indistinguishable at quad precision (all at floor).
## Real finding (standard behaviour, quantified)
The improvement from added primes is very fast: ~9 orders of magnitude in E between p = 11 and p = 29. Resolving the 101–251 window would need precision far beyond 34 digits (multi-precision, MPFR or similar; not installed here).
