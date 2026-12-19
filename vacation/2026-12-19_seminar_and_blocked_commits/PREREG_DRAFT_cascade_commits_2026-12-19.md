# PREREG DRAFT: cascade version of the blocked-commit gravity test (2026-12-19 14:40)
Status: DRAFT. Rules marked (proposed) need Casey's confirmation before any code. Follows RESULT_blocked_commit_gravity (simple rule: NULL, contact-only screening).

## Casey's three rules (11:43)
1. Lateral movement is part of the inner dynamics: commits slide sideways during the compaction comparison.
2. A jam freezes its neighbours.
3. A failed commit is not written: an idle interval.

## Concrete rules (proposed)
Substrate, source, fills and seeds as Amendment 1 (L = 1024 hexagonal torus, disc source R0 = 16, fills 10/30/50%, 20 seeds).
- R1 Aim: a commit aims at a uniform random site. Free: it lands. Occupied: it FAILS (rule 3): nothing is written, and the tick is idle. (This replaces the old bump-to-nearest-shell rule.)
- R2 Compaction (rule 1): after each landing, every non-frozen committed site within distance 2 of the landing may slide one step to an adjacent free site IF that raises its count of occupied neighbours; ties are broken at random; one sweep per landing.
- R3 Jam (rule 2): a site with all 6 neighbours occupied is jammed; its 6 neighbours become FROZEN (they never slide again).
- R4 The source is frozen from the start (it is the mass).
## Observables (as before, plus two)
- F(r): mean radial displacement of SLIDES, binned by distance from the source (the cascade's force-like quantity).
- rho(r) - rho(far): excess fill density.
- Frozen fraction versus r (how far the jam front reaches).
- 5- and 7-fold defect density versus r (NOTE Sec. 7 link).
## Predictions (fixed before code)
- Gravity-like: F(r) is a power law with exponent -1 +/- 0.1 over 32 < r < 320 at one or more fill levels, power law beating exponential by AIC >= 10 (Amendment 1 procedure).
- Universality: disc and ring sources agree for r > 80 (93% of bins within 2 sigma).
- Expected failure mode, stated now: the frozen front grows outward and F(r) becomes a front (a step), not a power law. That counts as a FAIL for gravity, but the front speed is recorded.
## Owed (Casey)
Confirm or change R1 to R4, especially R1 (a failed commit is idle, not bumped) and the compaction criterion in R2.
