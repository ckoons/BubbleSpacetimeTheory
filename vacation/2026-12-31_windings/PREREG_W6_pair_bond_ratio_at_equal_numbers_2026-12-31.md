# PREREG W6: the proton-neutron pair bond at equal numbers, against the mass table
(Frozen 2026-12-31 15:2x by the clock, Tally; commit time is authoritative. Nothing below
has been computed yet.)

## Casey 15:20 (verbatim)
"I understand. Let's say just like neutrinos are 'waste mass' in 3D they also are a 4-5D
carrier of handedness. Now, in 3D I believe we can always have a thermodynamic term
associated to any system. What I also believe is while Shannon information theory may
not perfectly fit nuclear physics but with Wigner and Boltzmann we will have a fully
described neutron decay process that accounts for the energy/information and supplies
meaning.

Yes look at the neutron lattice and the 2019 conjecture."

## What is tested
The 2019 conjecture (Beane, Kaplan, Klco, Savage): nuclear forces share as little
information as possible, which goes with Wigner's 4-place symmetry (spin x kind).
Wigner's symmetry has a sharp consequence for masses that needs no fitted number.

Quantity, for a nucleus with even Z and even N, B = binding energy:
  d(Z,N) = [ B(Z,N) - B(Z-2,N) - B(Z,N-2) + B(Z-2,N-2) ] / 4
(the average bond between the last proton pair and the last neutron pair; the smooth
part and most of the electric repulsion cancel in it).
  R(Z) = d(Z,Z) / d(Z,Z+2)

## Frozen predictions for R (algebra done before freezing; source of every integer)
With T = |N - Z|/2 and binding containing -a T(T + x):
  d(Z,Z) = a(1+x)/2 ,  d(Z,Z+2) = a/2 ,  so  R = 1 + x .
 P-a. No special bond at equal numbers (x = 0, plain T^2):            R = 1
 P-b. Kind symmetry only (x = 1, T(T+1)):                              R = 2
 P-c. Wigner's 4-place symmetry (x = 4; the 4 = 2 spin x 2 kind):      R = 5
 P-d. Casey's Rule 2 alone (strong bonds = 2 min(Z,N), no lateral
      bond): d(Z,Z) = b, d(Z,Z+2) = 0:                                 R = infinite
 P-e. Rule 1 alone (strong bonds = min(2Z,3N)): d = 0 at both:         no enhancement
With Casey's weaker lateral bond added to Rule 2, 1/R measures the lateral share; no
number is predicted for it because the lateral strength is not fixed.

## Decision rule (frozen)
Data: mendeleev 1.4.0 masses; B = (Z*1.00782503190 + N*1.00866491590 - M)*931.49410242.
All even Z from 4 upward for which all six masses exist. Regions by mass number A = 2Z:
light A 8-16, middle A 20-40, upper A above 40.
 - Region median R within [4, 6]  -> supports P-c (Wigner; the 2019 conjecture's symmetry).
 - within [1.5, 2.5]              -> P-b.   - within [0.5, 1.5] -> P-a.
 - above 10 in every region       -> P-d.   - anything else: no model here is supported.
 - CAN FAIL: P-c fails in a region if that region's median is outside [4, 6].
Also reported, not part of the decision: R on the proton-rich side d(Z,Z)/d(Z+2,Z)...
written as d(Z,Z)/d(Z,Z-2) with the same formula, and each d in MeV.

## Disclosure of what has already been seen
- Today: binding energies of light nuclei (mirror pairs; helium-4 28.30 MeV), and that
  the most-bound isobar is at equal numbers for A = 4 to 32. Not d or R for any nucleus.
- From memory of the literature (Van Isacker, Warner, Brenner 1995): this double
  difference is enhanced at equal numbers and Wigner's symmetry was reported to hold in
  lighter nuclei and to break down in heavier ones (spin-orbit). I do not remember the
  numbers. So the QUALITATIVE outcome is partly known: tier 2, not tier 1, for the
  existence of an enhancement; the region medians against [4, 6] are unseen.
- Standard expectation, stated before the run: the symmetry should weaken upward.
