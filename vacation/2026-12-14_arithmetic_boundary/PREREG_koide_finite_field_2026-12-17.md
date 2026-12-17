# PREREG — Koide Q = 2/3 from finite-field objects (2026-12-17 11:40, before computing)
Casey 11:38: "Try it. If Koide applies to the circle on the boundary, 137 is natural. If not in contact, try 136 for fun." Context: K1830 closed Koide's source at floor; reopen needs a NEW object class (not an overlap norm at forced addresses). Candidates here are finite-field objects (contact magnitudes / Frobenius iterates). Target Q = 2/3 (measured 0.6666605 ± 0.0000068).
- K1 (channels): √m ∝ (|g(χ₀)|, |g(χ)|, |g(χ̄)|) = (1, √p, √p).
- K2 (ladder of lifts = Frobenius iterates, |α| = √p per step): √m ∝ (1, √p, p).
Each with p = 137 (contact) and 136 (no contact). PASS = |Q − 2/3| < 1e-4.
Also reported (algebra, no data): for a geometric ladder (1, s, s²) the exact Q = 2/3 condition.
## RESULT (koide_ff_output.txt): FAIL, all four
- K1: Q = 0.4615 (137), 0.4616 (136). K2: Q = 0.8436 (137), 0.8431 (136). None near 2/3; 137 vs 136 makes no difference at this level.
- Algebra: a geometric ladder (1, s, s²) gives Q = 2/3 exactly iff s² − 5s + 1 = 0, i.e. s = (5+√21)/2 = 4.791, a per-step MASS ratio s² = 22.95 — this reproduces K1830's banked wall ("R = 3/2 demands a 22.96 amplitude ratio"), an independent check of the corpus. With Frobenius iterates the step is fixed at p = 137 (or 136), far from 22.95, so a pure lift ladder over F₁₃₇ cannot give Koide.
- The real leptons are not a geometric ladder (√m steps 14.4 then 4.1): Koide's balance needs the dying-ladder shape (Lyra, Aug 16), which neither construction has.
