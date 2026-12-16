# RESULT — Semi-local Weil form and the 137 cap (double precision), 2026-12-16
Prereg: PREREG_semilocal_weil_137_2026-12-16.md. Code: semilocal_weil.py, weil_validate.py, weil_sweep.py. Outputs: weil_validate_output.txt, weil_sweep_output.txt, weil_sweep.json, weil_sweep_R.txt.

## Validation — PASS
- V1 explicit formula vs first 2,000 zeros: rel. diff 6e-16 (σ=0.1), 6e-12 (σ=0.3).
- V2 assembled matrix vs zero side (cos² bump, 2a = log 11): rel. diff 2.1e-6.
- V3 smallest eigenvector recovers the first 5 zeros (Connes–Consani behaviour reproduced).

## Verdicts
- **(a) Saturation: UNDETERMINED (precision floor).** E(p) is flat at ~1e-7 from p = 11 to p = 293 (median 9.9e-8; E(11) = 8.5e-8, E(293) = 5.0e-8). The zero-recovery error is set by the numerical floor of λ_min, not by the primes, so G(p) and R(q) are noise. Formal R(137) = +4.97 (not < 0.5; would be FAIL), but the statistic carries no information. One glitch at p = 131 (E = 2e-4, locator/eigenvector switch) dominates nearby R values.
- **(b) Eigenvalue feature: UNDETERMINED.** Every λ_min is NEGATIVE (−5e-11 to −7e-11), and positivity holds for these supports, so the true floor is ~7e-11, above the frozen 1e-12. Deviation recorded: the frozen floor was too optimistic; the measured floor governs.
- **(c) Descriptive:** at double precision primes ≤ 131, 137, 139, 149 are indistinguishable (E ≈ 1e-7, all at floor).

## What would decide it
The true smallest eigenvalues are known to be far smaller (Connes–Consani: "very small"). A decisive run needs high-precision arithmetic (mpmath, 50+ digits) with the archimedean term computed to that precision (analytic or high-order quadrature), not double-precision trapezoid to R = 5000. Same frozen criteria apply.
