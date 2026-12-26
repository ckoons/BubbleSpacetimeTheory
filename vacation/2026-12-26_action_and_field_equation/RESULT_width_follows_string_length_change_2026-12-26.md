# RESULT — width follows string-length change (2026-12-26 11:50)

Prereg frozen and pushed first: commit e548ae57. NOT BLIND (disclosed there).

## Deviation from the prereg, stated first
The prereg named the Particle Data Group's quark-model review as the source for which states
are breathing-type. That page failed to load. I used instead the assignment quoted in
arXiv hep-ph/0605336: the nucleon near 1440 is the second-band, no-angular-momentum,
symmetric-pattern state, with the Δ near 1600 as its partner. This is the list I said I
expected, so the substitution changes nothing in the outcome, but it is a deviation.

## Widths (Particle Data Group 2024 summary tables, central Breit-Wigner estimates, MeV)
| State | Width | Role |
|---|---|---|
| N(1440) 1/2+ | 350 (250-450) | breathing-type |
| N(1520) 3/2− | 110 | neighbour (within 150 MeV) |
| N(1535) 1/2− | 150 | neighbour |
| Δ(1600) 3/2+ | 250 (200-300) | breathing-type |
| Δ(1620) 1/2− | 130 | neighbour |
| Δ(1700) 3/2− | 300 (220-380) | neighbour |
Sources: ccwww.kek.jp/pdg/2024/tables/rpp2024-tab-baryons-N.pdf, -sum-baryons.pdf,
-tab-baryons-Delta.pdf, as returned by search; not opened page by page.

## Verdict by the frozen terms
- Nucleon: 350 against 110 and 150. **PASS**, by more than a factor of two.
- Δ: 250 against 130 and 300. **FAIL**: the negative-parity Δ near 1700 is broader.
- **Overall: MIXED**, which is what I said I expected. Not support.

## What it does and does not show
- The rule is not wrong in direction for either case (the breathing-type state is broad in
  both), but as a strict rule it fails once in two.
- The failing neighbour's range (220-380) overlaps the breathing state's (200-300), so the
  failure is within the listings' own uncertainty; equally the pass on the nucleon side is
  the only clear signal.
- Two cases is too few to carry a rule. The same test can be run on the strange baryons
  (the states near 1600 and 1660 named as partners in the literature) with nothing changed.
  Those have not been looked at.

## Recorded, Casey 11:35
"Your choices are fine. I assume that the 7.1 factor is 'beyond 5D precession allowed' and I
think quarks are 'flat on the boundary'. I sort of think the 'strong force is an EM-ish
'charge' of some kind that creates a string."
Tally's notes:
- 7.1: both inputs are soft (the tension is quoted between about 0.9 and 1.0 GeV/fm; the
  breaking distance comes from one calculation with heavier-than-real quarks), so 7.1 could
  be 6.5 or 8. Casey's reading recorded; not testable at this precision.
- "Flat": three quarks and the balance point of a three-leg string always lie in one plane
  (three points define a plane and the balance point lies in it). So a three-quark
  configuration is automatically flat. Geometry, not a result.
- "EM-ish charge that creates a string" is the standard picture: at short distance the force
  between quarks is the inverse-square kind (the lattice fit has exactly that term); at long
  distance the field lines are squeezed into a tube instead of spreading, usually explained
  by the vacuum acting on them as a superconductor acts on magnetic field.

## Recorded, Casey 11:50
"Correct on 'strong force' I think it's an EM boundary 'condition' . Imagine this every
particle is an endpoint of a tube . I. 3D the boundary exerts a limit on the 'speed of
causality/light' the end of the tube confines due to this limit, and force held in the
standing wave is limited. The 'string' strong force is the binding of quarks to the flat
boundary. The windings pass though the flux tube in every dimension."

Tally's notes (standard physics named; nothing derived):
```
largest force the field equation allows, c^4/(4G) = c^4/(rank^2 G): 3.026e+43 N
coupling in the field equation 8 pi G/c^4 = 2 pi / (that force): 2.0766e-43 = 2.0766e-43
string tension of the strong force: 1.426e+05 N;  ratio to the largest force: 4.71e-39
(proton mass / Planck mass)^2 = 5.91e-39;  ratio of the two ratios = 0.80
```
- **A limit on speed gives a limit on force.** The field equation of this morning has a
  largest force, c⁴/4G, and its coupling is exactly 2π divided by that force. The 4 is the
  same rank² as in the area law. So "the boundary limits the speed, and the force a standing
  wave can hold is limited" is already inside the equation.
- **Endpoints on a boundary, body of the string in the higher dimensions** is the
  holographic picture of confinement (Maldacena 1998 and after): quarks sit on the boundary,
  the string between them dips into the extra dimension; where the bulk is scale-free the
  pull is inverse-square, and where the bulk has a floor the string runs along it and the
  pull becomes constant. The lattice fit has exactly those two terms. Depth in the bulk acts
  as a position-dependent speed of light seen from the boundary, which is Casey's "limit on
  the speed of causality". The group of that bulk, SO(4,2), sits inside SO(5,2) (T1947).
  BST does not derive this; the corpus says the geometry gives no dynamics.
- The strong string is weaker than the largest force by about (proton mass / Planck mass)²,
  i.e. the same hierarchy as the corpus's G-m_e relation. Expected, since the tension is set
  by the proton's scale; noted, not a result.

## Recorded, Casey 11:56
"Every dimension has an analog description. A standing wave limited by boundary conditions
one 5D flux tube connects all through dimensions. The 'scale' of 3D. I think is the boundary
curvature compared to 'flat' and the 'cost' of lifting into a new dimension is paid through
passing the 'surface tension'."

Tally's note — the exact counterpart on the chain of spheres (12-25 ladders):
```
standing wave with k nodes on each sphere of the chain (wave-equation value, sphere of unit radius)
   k   circle S1   S2 (3D)   S3 (4D)   S4 (5D)   cost of each lift
   1         1         2         3         4      1, 1, 1
   2         4         6         8        10      2, 2, 2
   3         9        12        15        18      3, 3, 3
   4        16        20        24        28      4, 4, 4
   5        25        30        35        40      5, 5, 5
general: value on the d-sphere = k^2 + (d-1) k ;  flat part k^2, curvature part (d-1) k ;  each lift costs exactly k
```
- "Every dimension has an analog description": the standing waves at each level are the same
  family of polynomials with the index shifted by one (12-25).
- "One tube through all dimensions": one state carries one label per level, each limited by
  the one above (p ≥ n ≥ ℓ ≥ |μ|). The limits are the boundary conditions.
- "Curvature compared to flat": the value splits exactly into a flat part k² and a curvature
  part (d−1)k.
- "The cost of lifting is paid at the surface": lifting a k-node wave by one dimension costs
  exactly k, the same at every step. A constant price per node per crossing is what a
  surface tension is.
Not shown: which k belongs to which particle, and that the spheres share one radius as a
physical scale (they do as mathematics, being nested in one object).
