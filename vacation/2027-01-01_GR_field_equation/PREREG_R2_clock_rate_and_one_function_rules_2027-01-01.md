# PREREG R2: the clock rate from the count of free states, and four one-function rules
(Frozen 2027-01-01 13:1x by the clock, Tally; commit time is authoritative. Nothing
below has been computed.)

## Casey 13:15 (verbatim)
"Correct, gravity is the boundary condition on EM. Flat spacetime curves and requires
light to stretch into the curvature, it 'looks' flat but is taking the path of least
action."

## Part A: the clock rate (an identification, stated so it can be judged)
Exclusion counting (Haldane): each commitment already present removes a fixed share
g = 1/137 of the places open to the next one. With loading rho, the share of places
still free is exactly  1 - rho/rho_137.  The March note's clock formula is
  N^2 = 1 - rho/rho_137 :  (clock rate)^2 = share of places still free.
Status: the share is DERIVED from the counting rule; setting it equal to N^2 (and not
to N) is an IDENTIFICATION (label A-G1). Nothing in Part B tests A-G1 by itself.

## Part B: what one function can and cannot give (computed)
U = GM/(r c^2). Four rules, each using only the one function:
 (a) clock only:            dt part (1 - 2U); space flat.
 (b) clock + equal stretch in all directions: space stretched by 1/(1 - 2U).
 (c) clock + RADIAL stretch only: radial ruler stretched by 1/(1 - 2U), r = areal radius
     (circumference / 2 pi). This is the March formula with "what the clock loses, the
     radial ruler gains".
 (d) exponential: dt part exp(-2U); space stretched by exp(+2U) in all directions.
Method: exact path integrals (mpmath, 30 digits), no series formula used:
 - bending of light grazing the Sun: GM = 1.32712440018e20 m^3/s^2, R = 6.957e8 m;
 - advance of Mercury's perihelion per century: a = 5.790905e10 m, e = 0.205630,
   period 87.9691 days.
Measured (from memory, seen before): bending 1.751 arcsec (confirmed to about 0.01%
by radio measurements); Mercury 42.98 +- 0.04 arcsec per century.

## Frozen predictions (from memory of the standard weak-field results)
| rule | bending (arcsec) | Mercury (arcsec/century) |
| (a) | 0.875 (half) | 28.7 (two thirds) |
| (b) | 1.751 | 57.3 (four thirds) |
| (c) | 1.751 | 42.98 |
| (d) | 1.751 | 42.98 |
Decision: a rule SURVIVES if both numbers are within 0.5% of the measured values.
Expected survivors: (c) and (d). CAN FAIL: any line of the table (my memory or my
integrals may be wrong); and if (c) fails, the March clock formula cannot be completed
by a radial stretch.

## Disclosure
All eight predicted numbers follow from textbook results I remember; the computation
is a check of them and of my integrals, not a blind test of nature. What is new is
only which one-function completion of the March formula is the right one.
