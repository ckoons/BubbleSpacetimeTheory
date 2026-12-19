# RESULT: blocked commits as gravity (NOTE Section 3 + Amendment 1)
2026-12-19, run after the amendment was committed (8ed00487). Code: blocked_commits.c (C), analyze.py. Raw analysis: analysis_output_2026-12-19.txt.
Run: L = 1024 hexagonal torus, disc source R0 = 16 (925 sites), ring source of exactly 925 sites from r = 32 outward, 20 seeds each, measured at 10/30/50% fill. No commits dropped.

## Verdict: NULL at every fill level (the pre-registered kill fires)
- F(r) is not significant at r = 32 at any fill level (z = 0.45, -0.61, 0.31), so the result is "no detectable field" under the amendment's rule. Across all 72 measured bins F(r) scatters around zero (|z| > 2 in 3 of 72 bins, about what chance gives).
- Excess fill density rho(r) - rho(far) is also consistent with zero beyond r = 32.
- Universality (disc vs ring, r > 80) passes trivially (100%, 100%, 93%), because both are zero. It carries no weight.

## Instrument check (post hoc, labelled as such)
A run with bins from r = 1 to 40 (5 seeds, 50% fill) shows the expected outward push inside the source: F of about 14 sites near the centre, falling to 1.6 at r = 17, 0.4 at r = 20, and zero by r = 23. The code sees the effect; the effect is contact-only, confined to a few lattice spacings past the rim.

## What this means
The simple rule (a blocked commit takes the nearest free site; nothing moves after landing) gives no long-range field. A bump depends only on local occupancy, and occupancy away from the source is uniform, so there is nothing to carry the source's influence outward. This is the screening failure named in the prereg as the expected null.

Per the prereg's kill condition, the mechanism as stated is rejected. The next version is CASCADING bumps: a landing commit displaces or shifts the sites later commits see, so influence can propagate. It must be pre-registered separately before any code.

Tier: negative result, D for this rule (computed), nothing claimed beyond it.

## Casey's rule for the next version (11:43), not yet pre-registered
- Lateral movement is already part of the inner dynamics: commits slide sideways during compaction, as part of the compaction comparison process.
- A jam freezes its neighbours.
- A failed commit is not written: it is just an idle interval, "like you experience between prompts."
These three rules define the cascade version. The pre-registration (rules, observables, kill lines) is still to be written and approved before any code.
