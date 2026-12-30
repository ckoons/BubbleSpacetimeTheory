# RESULT step H: two sites combine without assuming the product rule
(2026-12-30 18:55, Tally. Prereg aa8953b9 frozen first. Output: step_H_output.txt. No
script change after the freeze.)

## Outcome: H1-H5 PASS, K1-K2 PASS
| | frozen | found |
|---|---|---|
| H1 | 64 independent elements | 64 |
| H2 | V1, V2 central, square -1; Z = V1V2 squares +1, splits in two | all true; halves 8 + 8 real |
| H3 | same-handed half: 4 complex dimensions | 4 (32 independent elements = 4x4 complex) |
| H4 | joint records commute, product = Z; patterns (-,-,-),(-,+,+),(+,-,+),(+,+,-), one state each | exactly those four, one state each |
| H5 | all-opposite: one state; average = -cos; one-site averages 0; sum 2.8284 | 1 state; miss 9e-16; 6e-17; 2.8284 |
| K1 | opposite-handed half: all-same unique, all-opposite impossible, +cos | as frozen |
| K2 | cross-site anticommuting: no central triple product; writes do not commute | as frozen |

## What this replaces
Lecture 3 rule 7 (composites are products) was ASSUMED in steps C4, D, E. It now follows,
for two sites, from H-2 (log entries at different sites can go in either order) and H-3
(one handedness). Complex numbers were not put in: the imaginary unit of the pair is the
shared triple product.

## What each input does (from the controls)
- Drop H-2: no imaginary unit at all, and the order of log entries matters.
- Drop H-3: the pair space is still 4, but the perfect correlation flips from "opposite on
  every axis" to "same on every axis". So one handedness is what makes the unique pair
  state the opposite one. (Tier 2; one reading tried.)

## The four pair states are the commitment unit's four words (tier 2; one reading)
The three joint records multiply to the handedness, so their signs are tied: with bit 1 =
"same", the allowed words are 000, 011, 101, 110. That is the tensor c = a XOR b (12-19).
000 = opposite on all three = the unique pair state = step C's unwritten word. The three
written words each name ONE axis as the odd one out: a written pair record is a choice of
one axis among three (ln 3).
CAUTION: on 12-19 the unit's three legs were three touching commitments. Here they are the
three axes of one pair. Same words, different assignment of legs. Whether they are the same
thing is Casey's to say.

## Still carried
- The squares rule for averages (used in H5, as in A5 and D).
- A-i, A-ii at each site. Non-contextuality (step C).
- More than two sites: not checked (each added site adds a factor of 2 if H-2, H-3 hold;
  to be frozen before running).
- This is known algebra; it adds no evidence from measurement.

## Addendum 19:05 (post hoc, not frozen): are the two leg assignments isomorphic? (Casey 18:58)
Output: step_H_isomorphism_posthoc_output.txt.
SAME: (1) the word set 000, 011, 101, 110; (2) its symmetry group, 24 elements = 6 leg
permutations x 4 even flips, with the same split on both sides: permutations are geometric
(the triangle's symmetries; permutations of the three axes), flips are local (flip two
commitments; a half turn at ONE site about axis k flips the other two joint records);
(3) the shape: three perpendicular axes seen down their diagonal are three directions 120
degrees apart with tips on an equilateral triangle.
DIFFERENT: (a) the unit is ONE tensor (the sum of the four words); the pair is the whole
four-state space they span; (b) "local" means per leg (three places) for the unit and per
site (two places) for the pair, so ATG's class and cost statements, which depend on what
is local, do not carry over automatically; (c) the pair has the full rotation group (the
three written words are the components of a vector); the unit has only the discrete group;
(d) metric: 60 degree triangle in a plane against 90 degree axes; equal only as a projection.
VERDICT: isomorphic as a code with its symmetry group and as a projected shape. Not shown
isomorphic as placed tensors. The test would be to place the pair's three joint records on
the triangle and ask whether ATG's cost is the same; to be frozen first if wanted.
