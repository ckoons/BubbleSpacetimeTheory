# RESULT step K: the squares rule from the pair's symmetry and the log
(2026-12-30 20:05, Tally. Prereg 92dc759c frozen first. Output: step_K_output.txt. No
script change after the freeze.)

## Outcome: K1-K4 PASS; K5 as frozen
| | frozen | found |
|---|---|---|
| K1 | 3 and 4 sites: 8 and 16 complex dimensions; 128 and 512 independent elements | 8, 128; 16, 512 |
| K2 | half turn reverses the record; both half turns return the state; joint record sharp | misses 5e-16, 7e-16, 3e-16 (2000 random axis pairs) |
| K3 | splitting is the identity on site 1; N equal pieces; every exchange undone | (1,3) (1,4) (1,5) (2,5) (3,7): N equal weights 1/N; worst miss 1e-16 |
| K4 | best undoing with unequal amplitudes = 2 a0 a1 | 1.0000, 0.9798, 0.8000, 0.4359, 0.0000: equal to 2 a0 a1 |
| K5 | square 1/3; plain size 0.414; fourth power 0.200 | as frozen |

## What this changes in FINAL
- A1 and A2 are replaced. The squares rule now rests on Z1 (records have definite odds
  fixed by the state), Z4 (exclusive odds add), Z5 (no jumps), with Z2, Z3, Z6 already in
  the build (log, repeatability, several sites).
- Rule 7 is now checked for three and four sites, not only two.
- The reason for the SQUARE in particular: the allowed operations are rotations, which
  keep the sum of squares; so N equal exclusive pieces carry amplitude 1/sqrt(N) each,
  and counting pieces gives the square. (Casey 19:50: "We square to turn two units into
  one real value." That, plus Pythagoras for the pieces.)
- K4: equal odds are forced only where a record is shared with equal weight. Sharing is
  what does the work.

## Standing
This is Zurek's theorem with its ingredients located in the build. It is a TRADE of
assumptions, not a removal of all of them. The critics' objection (the weight sits in Z1)
is recorded. Whether Z1 is lighter than A1 is Casey's call.
Still not derived: which outcome occurs.
