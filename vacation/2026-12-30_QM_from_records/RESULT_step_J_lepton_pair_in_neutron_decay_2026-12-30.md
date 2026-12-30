# RESULT step J: the pair of step I as the electron and antineutrino of neutron decay
(2026-12-30 19:35, Tally. Prereg 7a4c7dd5 frozen first, before computing and before the
lookup. Output: step_J_output.txt. No script change after the freeze.)

## Outcome: J1 PASS, J2 PASS, J3 NOT CLEANLY DECIDED (edge with measured l; miss on the
## plain error with the 12-28 frozen l; pass on the widened error for both)
| | frozen | found |
|---|---|---|
| J1 | null route 1 + (v/c)cos; written routes 1 - (v/c)cos/3 | miss 2e-16 at all angles, three speeds |
| J2 | a = (1 - l^2)/(1 + 3 l^2) | fitted from the pair calculation: -0.10657 (l = 1.2754), -0.10681 (l = 1.27620) |
| J3 | within 2 standard errors of the world average | see below |

## J3 in full
Measured (looked up after the freeze): aSPECT 2020 a = -0.10430 +- 0.00084; aCORN, with
its 2024 corrections, -0.10859 +- 0.00183 (0.00125 stat, 0.00133 sys).
DEPARTURE FROM THE PREREG: I did not find a published world average, so I formed the
weighted mean of these two: -0.10505 +- 0.00076. The two disagree with each other by 2.1
standard errors; the usual widening gives +- 0.00163.
| l | a | vs aSPECT | vs aCORN | vs mean, plain | vs mean, widened |
|---|---|---|---|---|---|
| 1.2754 (measured) | -0.10657 | 2.7 | 1.1 | 2.0 | 0.9 |
| 1.27620 (frozen 12-28) | -0.10681 | 3.0 | 1.0 | 2.3 | 1.1 |
Both sit between the two experiments, nearer aCORN. By the frozen line and the plain
error the 12-28 formula is a MISS (2.3) and the measured l is on the line. Kept.
This is the textbook's own tension (aSPECT's a implies l = 1.2677, against 1.2754 from the
electron-spin correlation), not something special to this build. Nab (Oak Ridge, aimed at
one part in a thousand) should decide it.

## What is gained
- The flagged link is real at the level of structure: with one handedness, step I's
  null-word weight (1 - s1.s2)/4 IS the textbook angular pattern of the no-axis route.
- In words: the no-axis route (17.0% of decays; proton appears, no axis written) sends the
  electron and antineutrino out together. Back to back at v = c it cannot happen: there
  every decay writes an axis. Out together, 38% are no-axis.
- So "pointed the same way removes the null" (step I4) has a physical form: spins the same
  way = motions opposite (the two have opposite handedness).
## Not gained
- l is still an input. Nothing here separates the build from the textbook.
- Why one handedness has the measured form (J-b) is not derived.
