# RESULT R2: the clock rate, and which one-function rule completes it
(2027-01-01 13:2x by the clock, Tally. Prereg frozen in commit e77a9dfa. Script R2.py;
outputs R2_output.txt and R2_first_run_failed_output.txt.)

## Departure after the freeze (disclosed)
The first run gave nonsense for Mercury (13246 arcsec) and then stopped: my routine had
the algebra for the orbit's angular momentum wrong. Fixed (one line, marked in the
script), working precision raised from 30 to 40 digits, more panels in the orbit
integral. The frozen rules, inputs, predictions and decision rule were not touched.
Rule (b) shows a stray imaginary part of 6e-16 from rounding at an end point.

## Outcome: all eight frozen numbers held
| rule | bending at the Sun (arcsec) | Mercury (arcsec/century) | survives |
|---|---|---|---|
| (a) clock only | 0.8756 (half) | 28.65 (two thirds) | no |
| (b) clock + equal stretch in all directions | 1.7512 | 57.31 (four thirds) | no |
| (c) clock + radial stretch only | 1.7512 | 42.981 | YES |
| (d) exponential | 1.7512 | 42.981 | YES |
Measured: 1.751 and 42.98 +- 0.04.
For rule (c), clock part x radial part = 1 exactly.

## What this rebuilds
- The March clock formula, completed by ONE rule, "what the clock loses, the radial
  ruler gains" (their product is 1), gives the measured bending of light and the
  measured advance of Mercury. That completed rule is Schwarzschild's solution
  exactly. So one function is enough for a single non-spinning mass.
- The clock alone gives half the bending: the other half is the stretched ruler. That
  is Casey's sentence: light "stretch[es] into the curvature"; and the bending integral
  used here IS the path of least time through a medium (Fermat).
- Standard result, from memory (Plebanski 1960): Maxwell's equations in a static
  gravitational field are the same as Maxwell's equations in flat space filled with a
  medium whose electric and magnetic indices are equal. So "gravity is the boundary
  condition on EM" has an exact standard counterpart for static fields.
- Equal stretch in all directions (b) FAILS Mercury by a third. The stretch must be
  radial only, in the radius defined by circumference.

## What is still not derived (carried to R3)
- A-G1: (clock rate)^2 = share of places still free. Identification.
- A-G2 (new): clock x radial ruler = 1. Identification; in Einstein's theory it holds
  when matter carries no radial light-like flow (Jacobson 2007, from memory).
- The source law: why the loading falls as 1/r with coefficient 2GM/c^2. The March
  note obtained it by matching.
- (c) against (d): both pass here. They differ near the horizon ((d) has none). The
  March note has saturation = horizon, which is (c).
- Spin (frame dragging) and waves: not reachable with one function (13:11 correction).

## Reading (no weight)
clock x radial ruler = 1 says the area of a small patch in the time-radius plane is
unchanged by gravity. Compare Casey 12-29: the 2D commitment circle is permanent.
