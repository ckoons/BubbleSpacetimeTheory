# RESULT step M: the frame from 4D and handedness; rest energy; the v/c of step J
(2026-12-30 20:46 by the clock, Tally. Prereg cc72e220 frozen first. Output:
step_M_output.txt. No script change after the freeze.
CLOCK NOTE: the times written in the headers of the step K, L and M files were my
estimates and run a few minutes fast. The commit times are the authoritative ones.)

## Outcome: M1-M4 PASS
| | frozen | found |
|---|---|---|
| M1 | e4 = -V W; frame fixed, sign included, by handedness and 4D orientation | true; the other handedness with the same orientation gives -e4 |
| M2 | at rest: energy +-m; each state half in each handed half | energies -1, -1, 1, 1 (m = 1); weights 0.5 |
| M3 | moving: half weights (1 +- h v/c)/2 | miss 9e-16 over 2000 random momenta and masses |
| M4 | what one half takes has net spin of strength v/c, against the motion for the -i half | miss 2e-11 (set by the 1e-9 splitter used to separate the two spin states) |

## Casey's three sentences (20:43), each against a check
- "Mass appears ... Einstein famous equation": at rest the energy is the mass (M2), from
  (p.e + m e4)^2 = p.p + m^2 (L5).
- "2 halves squared to become one value": a state at rest is half in each handed half;
  the square is the single number m^2 (M2).
- "The frame comes from 4D and chosen by handedness": e4 = -V W. Given the orientation of
  the four space directions, the handedness picks the frame direction, sign included (M1).
  T2565 lists the frame as an input; M1 says how much input: one sign, the handedness.
  (Which three directions are the axes is still chosen with it.)
## What it closes
Step J's assumption A5 (electron's spin against its motion with strength v/c, from
measurement) now follows from: a write takes ONE handed half (S3). Slow particles are
half and half, so the bias is weak; fast ones sit almost wholly in one half. What
remains assumed: which half, and that a write takes one.
## Not done
The antineutrino side was not recomputed (massless: complete, step F3c). No new evidence
from measurement; Dirac theory restated.
