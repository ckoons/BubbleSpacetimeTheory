# PREREG (frozen before any computation): QM from records, step F (2026-12-30, Tally)

Casey 15:51: "Please continue"
STEP F — the equation of motion as the many-tick limit.

Casey's elements used:
 - one tick per commitment (corpus T1922); nothing moves more than one cell per tick (the
   45 degree light cone, 12-24);
 - "motion seems to be the cumulative changes of position through momentum along three 3D
   axes", one bit per axis saying whether it shifted (12-29 14:06);
 - the two-valued record on each axis and the fixed order of the axes (step A);
 - mass is the tie between the two handed halves (12-29, section 11: the Higgs sphere on
   both sides); mass is a frequency (12-28).
Tick rules to be tested:
 Rule 1 (one line, two halves). A right-moving half steps one cell right each tick, a
   left-moving half one cell left; each tick the two halves are mixed through a small angle
   e, with the step A unit V (the imaginary unit) on the mixing term.
 Rule 3 (three axes, no mass). For each axis in turn (order 1, 2, 3): read the two-valued
   record on that axis; the "yes" part steps one cell forward along it, the "no" part one
   cell back.
Checks and pass lines:
 F1a  Rule 1 keeps the total exactly (to 1e-12) over 200 ticks: the ledger balances.
 F1b  nothing is found outside one cell per tick from a one-cell start (exactly zero).
 F1c  the rule's own frequency against wave number, compared with
      (frequency)^2 = (wave number)^2 + e^2, the relativistic energy-momentum relation with
      mass e: within 1% for e = 0.05 and wave numbers 0.01 to 0.3.
 F1d  a packet's speed (wave number 0.2, e = 0.05) within 1% of 0.2/sqrt(0.2^2+0.05^2).
 F1e  slow limit: a packet at rest (e = 0.2, width 20 cells) spreads as the Schrodinger
      equation with mass e says, sqrt(20^2 + (t/(2 e 20))^2), within 2% after 4000 ticks.
 F3a  Rule 3's one-tick operation keeps the total exactly.
 F3b  its frequency against |wave vector| (the massless, light-like relation): the
      relative miss shrinks in proportion to the wave vector's size (checked at 0.1, 0.01,
      0.001).
 F3c  the forward-in-time solution has its spin along the direction of travel with ONE
      fixed sign for every direction; exchanging which record value steps forward gives the
      other sign.
 F3d  worked out by hand while writing this file, before running anything: the first
      correction to F3b should be -k1 k2 k3 / |k|, i.e. it depends on direction and comes
      from the fixed order of the axes. To be confirmed numerically. If confirmed it is a
      COST of the rule: the speed of a wave would depend slightly on its direction relative
      to the axes, at relative size (wave vector x cell).
What step F cannot show, stated now: forces and potentials; the value of the mass (e is
put in); more than one particle. Borrowed results to be named: Dirac 1928; Feynman's
checkerboard (1965); Bialynicki-Birula 1994 (the three-axis rule); Weyl 1929.
Nothing in this file has been computed.
