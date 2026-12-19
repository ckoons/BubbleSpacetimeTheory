# PREREG (FROZEN): search-limited clock rate versus fill (2026-12-19 16:50, before any code)
Casey: "Please do" (16:47) = approval of PREREG_DRAFT_cascade_commits rules R1-R4 as written; NOTE Sec. 15/15a model confirmed (16:46).

## Hole generation (cascade rules, no gravitational source; uniform substrate)
Hexagonal torus L = 1024 (1,048,576 sites), 5 seeds.
- R1: aim at a uniform random site; free -> land; occupied -> FAIL (idle tick, nothing written).
- R2: after each landing, each non-frozen occupied site within distance 2 of the landing may slide one step into an adjacent free site if that strictly raises its occupied-neighbour count (sites visited in random order, one sweep).
- R3: a site with all 6 neighbours occupied freezes its 6 neighbours (they never slide).
## Measurement
At free fractions f in a geometric grid of 12 values from 0.05 down to 0.001: draw 20,000 random query sites; the search distance is the Euclidean distance (lattice units) to the nearest free site that passes ALIGNMENT, where each free site found passes independently with probability p = 0.5 (Casey: alignment needs > 1/2 of the contact area; modelled as a constant acceptance). Sites are examined in order of distance; ties are examined in random order.
Clock rate(f) = 1 / mean search distance.
## Control (instrument)
The same number of free sites placed uniformly at random (no cascade), same queries. Expected slope 1/2 (2D nearest-neighbour scaling).
## Prediction and rule
Fit log(clock rate) against log(f) over the grid (all 12 points).
- PASS (gravity-like): cascade slope = 0.50 +/- 0.05 for the seed-averaged fit, AND the control slope = 0.50 +/- 0.05 (instrument OK).
- FAIL: cascade slope outside 0.45-0.55: record the slope. If the control fails, the instrument is wrong and nothing is concluded.
- Expected risk, stated now: R2 compaction clusters the holes into voids, which raises search distances at a given f and can change the slope.
Mapping (fixed, NOTE 15a): fill rho = 1 - f = r_s/r; GR predicts clock rate proportional to sqrt(f).
