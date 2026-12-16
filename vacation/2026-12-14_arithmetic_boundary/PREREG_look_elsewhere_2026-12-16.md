# PREREG — Look-elsewhere (Fermi) count for headline BST formulas (2026-12-16 17:15, before computing)
Plan item D4. Question: how often do expressions of equal or lower complexity, built from the same BST atoms, match the measured value as well as or better than the BST formula?

## Grammar (frozen)
- Leaves: 1, 2 (rank), 3 (N_c), 5 (n_C), 6 (C₂), 7 (g), 137 (N_max), π.  Size = number of leaves.
- Binary ops: +, −, ×, ÷ (any two sub-expressions); power a^e with e a single leaf from {2,3,5,6,7} (the exponent leaf counts toward size).
- Distinct VALUES counted (relative rounding 1e-12); only positive values kept.
- Full enumeration to size 4; size-5 hits counted exactly by window search over size splits (1,4),(2,3),(3,2),(4,1) and powers of size-4 values.

## Targets (BST formula, its size, measured value, tolerance = BST's own |relative miss|)
| target | BST formula | size | measured | tol |
|---|---|---|---|---|
| m_p/m_e | 6π⁵ | 3 | 1836.15267343 | 18.8 ppm |
| sin²θ_W (MS-bar) | 3/(3+2·5) | 4 | 0.23129 | 0.19% |
| m_H/m_W | (π/2)(1−1/137) | 4 | 125.20/80.3692 | own miss (computed) |
| m_s/m_d | (3+1)(3+2) | 4 | 19.944 | 0.28% |
Leptons μ/e = 207 (size 6), τ/e = 3479 (size 7) are NOT enumerated (beyond budget); instead report the integer-window argument: how many integers lie in the tolerance window (if ≥1 always, an integer match carries no look-elsewhere weight).

## Statistic
N_hit(≤L) = number of distinct values, other than the BST formula's own value, from expressions of size ≤ L (L = BST size, and L+1) within tol of the measured value. Also N_window = distinct values of size ≤ L within a factor 2 of the target (density), and expected chance hits E = N_window · (2·tol)/ln 4.
## Reading (frozen)
- N_hit(≤L) = 0 and E ≪ 1: the BST match is special at its complexity (counts as evidence).
- N_hit(≤L) ≥ 1 or E ≳ 1: no look-elsewhere weight; the match is what chance gives.
- Size L+1 counts are reported to show how fast alternatives appear.
