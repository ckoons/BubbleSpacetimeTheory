# PREREG (13:50, before computing): does p = 137 "arrange the lattice particularly well"? (Casey: "it probably arranges the lattice particularly well")
Look-elsewhere control: compare 137 against ALL primes 5 ≤ p ≤ 401, and separately against its own class p ≡ 5 (mod 12) (split in ℤ[i], inert in ℤ[ω]).

Metric M1 (equidistribution on the boundary circle):
- For every nonsingular y² = x³ + Ax + B over F_p (all A, B, equal weight), take the Frobenius angle θ = arccos(a/(2√p)) ∈ [0, π].
- Measure the Kolmogorov–Smirnov distance D_p to the Sato–Tate law (density (2/π)·sin²θ).
- Discreteness floor: traces are integers, so normalise D*_p = D_p·2√p.
- Then take the residual against a log-log trend fitted over all primes in range (removes the size effect).

Verdicts (fixed now):
- "137 special": its residual is the BEST (most negative) in its class AND in the top 5% of all primes.
- "Not special": otherwise. Report the rank either way.

Metric M2 (control only, expected to be uninformative): the number of Gaussian + Eisenstein lattice points on |z| = √p. Identical for all p ≡ 5 (mod 12) (8 + 0), so it cannot single 137 out. Stated to show it was considered.

## RESULT (13:52): NOT SPECIAL by the pre-registered bar, with one suggestive partial.
- 137: D = 0.0288, D* = 0.674, residual −0.148 (trend D* ~ p^0.158).
- Rank overall: 7 of 77 primes in [5, 401] (top 9%; the bar was top 5%).
  - Best overall: 199, 307, 73, 223, 7.
- Rank in its own class (p ≡ 5 mod 12): 1 of 21. BEST in class (next: 29, 101, 389, 257).
- Weight: best-of-21 by chance is ~5% (p ≈ 0.048), and this was one metric chosen after Casey's suggestion. Suggestive, not evidence.
- Pre-registered verdict stands: NOT SPECIAL.
- Possible follow-up (new prereg needed): a second independent equidistribution metric (e.g. low moments ⟨U_k(θ)⟩ against Sato–Tate) on the same class. If 137 is again best-in-class, the combined chance falls to ~0.2%.
Script: lattice_137_test.py / .json
