# RESULT R1: audit of the March derivation, and its curvature formulas
(2027-01-01 12:5x by the clock, Tally. Prereg frozen in commit 7d6b7fc9 before
computing. Script R1.py, output R1_output.txt. No change after the freeze. Corpus note
notes/BST_Field_Equation.md was read only; nothing in it was changed.)

## The symbolic check (all four frozen predictions held)
Total space: 2 base coordinates + 1 fibre, ds^2 = g_ab dx dx + r^2 (d theta + A)^2.
- P1 PASS. The note's formula (i) is not exact. The exact form is
    R_ab(total) = R_ab(base) - (r^2/2) F_ac F_b^c - (1/r) nabla_a nabla_b r
  The note has + nabla_a nabla_b ln r: wrong sign, and a term (grad ln r)(grad ln r)
  missing.
- P2 PASS. The note's formula (ii) is not exact. The exact form is
    R_theta-theta(total) = + (r^4/4) F_ab F^ab - r Box r
  The note has -(r^2/4) F^2: wrong sign and r^2 where r^4 belongs.
- P3 PASS. On a 2D base, F_ac F_b^c = (1/2) F^2 g_ab and R_ab(base) = (R/2) g_ab,
  exactly. The only part of R_ab(total) that is not a plain multiple of the base metric
  comes from the second derivatives of the fibre radius r.
- P4 PASS. F has one independent component.
(The expected forms came from my memory of the textbook result; the computation, not
the memory, is what decides. Both slips are of the kind a reader would fix without
changing the argument. The finding that matters is P3.)

## What P3 means
If the fibre radius r is fixed (the note ties r to alpha), then R_ab(total) is a single
number times g_ab at each point: it has size but no direction. Gravity needs direction:
tides stretch one way and squeeze another, and gravitational waves have two states.
Standard count: in 3 dimensions a metric has 6 components, less 3 for the choice of
coordinates, less 3 conditions = 0 free wave states; in 4 dimensions 10 - 4 - 4 = 2.
So the 2 + 1 substrate of Layer 2 cannot by itself "encode gravity". All of gravity's
directional content has to enter through the map Pi (Sec. 3.3).
This is the same conclusion as Lecture 9's wall ("no native l = 2 dynamics"), reached
here by a count instead of by the two theorems.

## Audit of the March chain, link by link
| # | Link in the March note | Status found |
|---|---|---|
| 1 | Substrate: contacts on S^2 with a phase on each (Sec. 2) | definition |
| 2 | Three-contact phase sum = discrete curvature (2.1) | standard (lattice U(1)) |
| 3 | Dense limit: phases -> connection A, F = dA (2.2) | standard; limit assumed to exist |
| 4 | Metric on S^2 x S^1 with fibre radius r (3.1) | standard form (Kaluza-Klein) |
| 5 | Ricci decomposition (3.2) | two slips (P1, P2); corrected forms verified |
| 6 | "(i) encodes gravity" | NOT supported: pure multiple of g_ab unless r varies (P3) |
| 7 | Map Pi to a 3+1 metric in lapse/shift/space form (3.3) | ASSERTED: named, output form given, no rule; must add a dimension and all directional content |
| 8 | Spatial metric = base + r^2 A A + kappa h (3.3) | ASSERTED: kappa and h not specified |
| 9 | Lapse N = N0 sqrt(1 - rho/rho_137) (Sec. 4) | stated; to be rebuilt in R2 (1 - rho/rho_137 is the share of states still free in exclusion counting) |
| 10 | rho/rho_137 = 2GM/(r c^2) (4.2) | MATCHED: set equal to Schwarzschild, not derived |
| 11 | No singularity; horizon = saturation (4.3) | follows from 9 and 10 if they hold |
| 12 | The boxed equation (5.1) | ASSERTED; written with Ricci, not Ricci minus half its trace: as written it would not conserve energy unless Pi supplies the trace term |
| 13 | Low-density limit "is Einstein's equation, recovered exactly" (5.2) | ASSERTED: rests on 7, 8, 12 |
| 14 | G from the Bergman kernel (Sec. 6) | Lecture 9: a relation to the electron mass (0.065%), not G from nothing |
| 15 | Lambda from free energy (Sec. 6) | Lecture 9: a form consistent with GR; value not derived |
So: links 1-4 are sound and standard; 5 needs two corrections; 6, 7, 8, 12, 13 are the
load-bearing gaps; 10 is a match. What the March note has that is its own and worth
rebuilding on: the exclusion count behind the lapse (9) and the no-singularity
statement (11).

## Flags (corpus read only)
- Lyra / Keeper: Sec. 3.2 of notes/BST_Field_Equation.md, two formula slips (above).
- Cal: the March note's Sec. 10 "BST derives it" against Lecture 9's "Not claimed: an
  Einstein equation on the object".

## CORRECTION 13:1x, after Casey's question (output: direction_from_one_number_output.txt)
Casey 13:11 (verbatim): "Why a direction for gravity? It's curvature"
My "What P3 means" above overstated. Corrected statement:
- ONE number per point is enough to produce direction, through how that number changes
  from place to place. Newton's potential is one number per point; its second
  derivatives give the tides: -2 along the line to the mass, +1 and +1 across it, sum
  zero outside the mass (checked). A spacetime built from ONE function N (the clock
  rate) has tidal curvature N x (second derivatives of N), exactly (checked). So the
  March note's single clock-rate formula CAN carry tides. P3 itself says the same:
  direction enters through the second derivatives of the one varying quantity.
- So "the 2+1 substrate cannot encode gravity" is WITHDRAWN as stated. What stands:
  (a) curvature is 1 number per point in 2 dimensions, 6 in 3, 20 in 4; in 4 dimensions
      10 are tied to the matter on the spot and 10 are free in empty space (counted).
      Outside a mass the first 10 are zero, so gravity there is entirely the second 10.
  (b) One function supplies SOME of those 10 (the tides). Three observed things need
      more than one function: the factor 2 in the bending of light (needs the spatial
      part as well), frame dragging (needs the shift), and gravitational waves with two
      states (one function gives one "breathing" state).
  (c) The gap in the March note is therefore narrower than I said: not "no gravity",
      but "the rule Pi that turns one number per point into the full 3+1 metric is not
      given". Audit rows 6-8 stand with that wording.
