# RESULT: windings in 2D and 3D, checks W1 to W4
(2026-12-31 12:05 by the clock, Tally. Prereg 77e0945d frozen and pushed first. Outputs:
windings_W_output.txt, windings_W1_fixed_output.txt.)

## Changes after the freeze (data handling and a label; no frozen statement changed)
- The nuclide table spells its time units 'sec', 'year', ...; and its "radioactive" flag
  is False for entries with no half-life at all, which let unbound entries through on
  the first run (it reported lithium-12 at 3.000). Bound is now: half-life longer than
  1e-12 s, OR not radioactive AND a natural abundance listed. 3051 bound nuclei, 252 of
  them not radioactive. The first run's W1 lines are superseded and kept in the output.
- In the W2 print the labels were in the wrong order; the values are as listed below.

## Outcome
| | frozen | found |
|---|---|---|
| W4a | 2D count round a point is whole and unchanged by deformation | 1, 2, -3 exactly over 200 deformations each; 0 for a point outside |
| W4b | 3D linking: 0 apart, +-1 linked, adds; trefoil determinant 3 | 0.0000, -1.0000, -2.0000; 3 against 1 |
| W4c | a loop winds round a point (2D), a LOOP (3D), a sphere (4D), a three-sphere (5D) | stated from the standard rule, not computed |
| W1a | every bound nucleus has 1/3 to 3 neutrons per proton | least 0.500 (helium-3, carbon-9); most 3.000; none outside. PASS |
| W1b | the most is exactly 3, helium-8 | helium-8, 3.000; next boron-19 2.800. PASS |
| W1c | no bound nucleus of neutrons only or protons only | two neutrons: not bound; two protons: not bound. Four neutrons: CONTESTED (see below) |
| W2a | tensor operator = 2 J_r - J_a - J_b; values 0, -4, +2, +2 | identity to 9e-16; 0 on the null, -4 on the word whose odd axis is the line, +2 on the other two. PASS |
| W2b | deuteron's quadrupole moment positive | +0.0028578 barn = +0.28578 e fm^2, spin 1. PASS |
| W3b | four word-signs are a tetrahedron, 109.47 degrees | all six angles 109.4712. PASS |
| W3c | every simple hydride angle between 90 and 109.47 | CH4 109.5, NH3 107, H2O 104.5, PH3 93.5, H2S 92.1, AsH3 91.8, H2Se 91, H2Te 90 (quoted values, some rounded; H2Te sits at the edge). PASS |

## W1c in full (looked up after the freeze)
Two neutrons and two protons do not bind. For four neutrons most experiments and
calculations give an unbound, very short-lived state; one group has reported indications
of a BOUND state (2022) and it is not settled. A confirmed bound four-neutron nucleus
would count AGAINST the picture (a nucleus with no proton to link to). By Casey's
standard a single claim is a data point; logged as a live falsifier.

## W1d (reported, not pass/fail)
Not-radioactive nuclei run from exactly 1 neutron per proton (thirteen of them:
deuterium, helium-4, lithium-6, boron-10, carbon-12, nitrogen-14, oxygen-16, neon-20,
magnesium-24, silicon-28, sulfur-32, argon-36, calcium-40) up to 1.550 (mercury-204).
Fourteen of 252 exceed 1.5, all between 1.506 and 1.550, all with 74 to 82 protons.
If every proton uses its three windings, links used per neutron fall from 2.74 (up to
calcium) through 2.43 and 2.23 to 2.04 (61 to 83 protons).
READING (T2; one reading; the heavy end was disclosed from memory before the freeze):
stable matter lives between "each neutron linked three times" (1) and "each neutron
linked twice" (1.5), and it ENDS, at lead and bismuth, where the second figure is
reached. Bound-at-all extends to "each neutron linked once" (3), reached only by
helium-8.

## What the four checks say about Casey's proposal
- "More than one purpose": in 3D a loop is held by a knot, a link, or a tube; the three
  exist and are distinct (W4). Bond-by-link is possible in 3D and in no other dimension
  (W4c). That is "at least in 3D a winding may reach out laterally".
- Nuclear bond: a link along a line means the two agree on that line. That excludes the
  opposite pair and the word whose odd axis is the line, and leaves the two words the
  tensor operator favours. With Pauli's rule (borrowed) two like nucleons must be the
  opposite pair, which cannot link: only proton-neutron bonds. The deuteron is then
  stretched along its spin, as measured.
- Electron bond: the opposite pair (borrowed). Its geometry runs between the three axes
  (90 degrees, heavy hydrides) and the four words as a tetrahedron (109.47, carbon).
- The nuclear bond uses WRITTEN words; the chemical bond uses the NULL. They are
  different words of the same unit.
## Kept against it / open
- Hydrogen stops at two neutrons, not three. Unexplained.
- Helium-8 reaches 3 only if each of its six neutrons hangs on one link; it is usually
  described as a helium-4 core plus four outer neutrons. The count and that description
  do not obviously agree.
- Loose neutrons come in pairs (helium-5 and -7 do not bind, -6 and -8 do). The count
  does not give that.
- Bond energies are not additive and nothing here computes one.
- Pauli's rule and the pair bond are borrowed; the build has no identical particles.
- All of W2, W3 is known physics and chemistry restated; W1b and W1d are the parts that
  were Casey's to lose.
