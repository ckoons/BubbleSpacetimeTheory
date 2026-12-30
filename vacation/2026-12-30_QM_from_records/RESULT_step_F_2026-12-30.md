# RESULT: QM from records, step F (2026-12-30, Tally)

Frozen first: PREREG_step_F_2026-12-30.md (commit c5684b51), then computed. Script
step_F.py, output step_F_output.txt. One script bug fixed after the freeze (the solver
returns each wave's two-part vector with an arbitrary phase; the packet builder now fixes
it). No frozen statement changed. Score: F1a, F1b, F1c, F1d, F3a, F3b, F3c, F3d PASS;
F1e FAIL at its 2% line. Two follow-ups were run after the fact and are labelled.

## Rule 1 (one line; right-moving and left-moving halves; mixing angle e with the unit V)
 F1a  PASS. The total stays 1 to fourteen decimals over 200 ticks.
 F1b  PASS. After 200 ticks nothing lies beyond 200 cells: exactly zero. A strict light
      cone.
 F1c  PASS. Frequency against wave number follows (frequency)^2 = (wave number)^2 + e^2 to
      0.04% or better: the relativistic energy-momentum relation, with the mixing angle as
      the mass.
 F1d  PASS. Packet speed 0.9694 against the relativistic 0.9701 (0.08%).
 F1e  FAIL as frozen. Width after 4000 ticks 483.1 cells against Schrodinger's 500.4: a
      3.5% miss; the line was 2%. Cause: my chosen packet was not slow (speed spread 12% of
      light) and e = 0.2 is not small.
      AFTER THE FACT (step_F1e_posthoc.py): the miss falls to 0.90%, 0.15%, 0.10% as the
      packet is made slower and e smaller. Schrodinger's equation is the slow limit.
Reading: mass is the rate at which the two handed halves are tied (Casey: the Higgs sphere
on both sides, 12-29). With no mixing the halves move at exactly one cell per tick. This
rule is Feynman's checkerboard (1965); its limit is Dirac's equation (1928) in one
dimension, whose slow limit is Schrodinger's.

## Rule 3 (three axes in the fixed order 1, 2, 3; the record on each axis decides a step
## forward or back; no mass)
 F3a  PASS. Keeps the total exactly.
 F3b  PASS. Frequency = |wave vector| in the limit (the light-like relation); the relative
      miss is 0.19 x |wave vector| at most and shrinks in proportion.
 F3c  PASS. The forward solution has its spin along its direction of travel with one sign,
      +1, for every direction; choosing the other record value to step forward gives -1 for
      every direction. One handedness, fixed by a convention made once.
 F3d  PASS (confirmed as derived by hand): the first correction is exactly
      -k1 k2 k3 / |k|.
Reading: Casey's sentence of 12-29 14:06 ("motion is the cumulative changes of position
... along three axes", one bit per axis) is, as a tick rule, the equation of a massless
particle of one handedness (Weyl 1929). The neutrino of the picture has one handedness
(Casey 12-25) and leaves on the light cone (12-29 section 10). The rule is
Bialynicki-Birula's (1994).
COST (F3d): with the fixed order the wave's speed depends on its direction relative to the
axes, by up to 0.19 x (wave vector x cell), and it differs for a wave and its mirror image.
If the cell is the Planck length the effect on a neutrino of a million times the proton's
rest energy is about 2e-14 of the speed of light: far below what has been measured. If the
cell were comparable to the wavelength the rule would be ruled out at once. So the cell
must be far smaller than any wavelength in use. Flag for Keeper: the corpus tick "hbar/E"
(K1920) has to be the PERIOD (many cells), not the cell.
AFTER THE FACT (step_F3_posthoc.py): doing the three axis steps out and back within one
tick (1, 2, 3, 3, 2, 1 in half steps; Casey 12-26 and 12-28: "one out and one back")
removes the first-order cost: the miss becomes 0.056 x |wave vector|^2 and the handedness
is unchanged. Not frozen; no weight as a test.

## What step F shows and does not show
Shows: Casey's tick rules give the standard equations of motion in the many-tick limit:
strict light cone, the relativistic energy-momentum relation, mass as the tie between the
two handed halves, one handedness for the massless case, Schrodinger's equation when slow.
Does not show: any force or potential; the value of any mass; more than one particle; why
the mixing term carries the unit V (it was put in, following step A).
Label: demonstration with known mathematics; the content is that the rules are Casey's
sentences. One real failure (F1e, my parameters) and one real cost (F3d).

## State of the build after A to F
Recovered from records: complex amplitudes (A); repeatable two-valued records that cannot
all be sharp (A); squared odds (C); cosine correlations and 2 sqrt 2 (B, D); a sufficient
outcome mechanism with one log (E); equations of motion (F).
Carried assumptions: A-i, A-ii (step A); non-contextuality of odds (C); thresholds set to
the squared overlap (E); the mixing angle and the unit on it (F).
Failed checks kept: E4 (timing), F1e (spreading at my parameters).
Remaining: G, the row-by-row comparison with Spine Lecture 3.
