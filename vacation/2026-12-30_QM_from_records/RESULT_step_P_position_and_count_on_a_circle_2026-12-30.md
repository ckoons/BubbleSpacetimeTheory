# RESULT step P: position and count on a circle of N points; the Gauss sum as the bridge
(2026-12-30 21:27 by the clock, Tally. Prereg a1ae7553 frozen and pushed first. Output:
step_P_output.txt. No script change after the freeze.)

## Outcome: P1-P6 PASS
| | frozen | found |
|---|---|---|
| P1 | clock x shift = w x shift x clock; N = 2 is S2 | true for N = 2, 5, 7, 137; at N = 2 the clock and shift ARE two of step A's axes |
| P2 | the transform swaps clock and shift; a definite count is flat over places | true; odds exactly 1/N |
| P3 | entropy of position + entropy of count >= log2 N | least excess over 2000 random states: 0.0000 (never below); equality for a definite place |
| P4 | prime p: no square block of F has zero determinant; 4 and 6: some do | p = 3, 5, 7: none of 19, 251, 3431; N = 4: 4 of 69; N = 6: 120 of 923 |
| P5 | trace of F = 1 or i by p mod 4; trace ratio = square-or-not; reciprocity | all 34 odd primes below 150; every a; all 561 pairs. p = 137: trace 1 |
| P6 | F four times = identity; eigenvalues 1, -1, i, -i | true for 5, 7, 137 |

## What this gives the build
- POSITION AND MOMENTUM (gap of Section 6): with position a place on a circle of N places
  and momentum the written count, the two are exchanged by one transform; a definite
  count is completely open in position and the reverse; the uncertainty relation holds in
  entropy form with no continuum. The reordering rule S2 is the same rule at N = 2.
- For a PRIME number of places the relation is sharper: places occupied + counts used
  >= p + 1 (P4). It fails for 4 and 6.
- THE BRIDGE (Casey 21:20, "whole numbers and waves"): the transform's trace reads off
  p mod 4, and trace ratios read off which numbers are squares mod p. Quadratic
  reciprocity, the first reciprocity law, comes out of the operator that exchanges
  position and count.
## Found, not aimed at (T2; one reading; true of every N = 4m + 1)
At N = 137 the transform's eigenvalues 1, -1, i, -i occur 35, 34, 34, 34 times:
137 = 4 x 34 + 1. Casey's "137 = 136 modes + 1 port" has this form: 136 split evenly over
the four quarter-turn phases, and one left over, with eigenvalue 1 (it is the trace).
Weight: any N of the form 4m + 1 does this (5: 2,1,1,1). It singles out 137 only in
that 137 = 1 mod 4.
## Not given
- N. The cell of position x count is one N-th of a turn; no value for the unit of action.
- Three dimensions; the tie to the three axes beyond N = 2.
- Known mathematics; no new evidence from measurement.
