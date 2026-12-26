# NOTE — small horizons as black holes; a falling Λ (2026-12-26 10:40-11:00)

Tally with Casey. Not corpus.

Casey 10:37 (verbatim): "Lambda varies over time, as space (spacetime) relaxes and becomes
flatter the quantity falls. You should be able to show all small horizons can be
modeled/approximate to high degree black holes because the entropy counting/physics is
identical."

## 1. Small horizons are black-hole patches (shown)
```
Black hole (Schwarzschild) written in distance rho from its horizon:
  time part   -g_tt = rho**2/(4*r_s**2) x [1 + -1/(4*r_s**2) rho^2 + ...]
  radial part  g_rr = 1 + rho**2/(4*r_s**2)
  sphere part  r^2  = r_s**2 + rho**2/2 + rho**4/(16*r_s**2)
Flat-space horizon of an accelerated observer (Rindler): -g_tt = kappa^2 rho^2, g_rr = 1, flat transverse plane
  => same form with kappa = 1/(2 r_s); every correction is of relative size (rho/r_s)^2 or (L/r_s)^2

Size of the corrections for a patch of size L seen from distance rho = L:
  L = 1 m, r_s = 6.37e+06 m (black hole the size of the Earth): (L/r_s)^2 = 2.5e-14
  L = 1 m, r_s = 9.46e+15 m (black hole one light-year across): (L/r_s)^2 = 1.1e-32
  L = 1e-15 m, r_s = 1 m (proton-sized patch, 1 m black hole): (L/r_s)^2 = 1.0e-30
```
- Written in distance from its horizon, a black hole's geometry IS the flat-space horizon of
  an accelerated observer, with every correction of relative size (distance / hole radius)²
  or (patch size / hole radius)². The hole's radius is free, so for any patch a hole can be
  chosen that matches it as closely as wanted.
- This is kinematics only: it uses the shape of a horizon, not Einstein's equation. So using
  it on the way to Einstein's equation is **not circular**.
- **Conditions under which the claim holds (Casey's rule):** (i) the patch is small compared
  with the local curvature radius of the actual spacetime; (ii) the count is local on the
  horizon surface (a fixed number per area, additive over patches); (iii) the state is close
  to vacuum on the patch. (i) and (iii) are Jacobson's "local equilibrium". (ii) is what
  "the counting is identical" asserts.
- So condition (a) of this morning's table reduces to: **a fixed, local count per area.**
  The transport question I raised is answered by locality.

## 2. What is still missing in (a), found on reading the corpus rows
T1054 (toy 1056) and T2114 (toy 2687) do not derive the count per area from the substrate.
They take the standard area law and **read** its 4 as rank². That is an identification.
So the remaining gap is sharper than I wrote this morning: not "transport the area law" but
**"derive the bits per area from the substrate"**: commitments per unit area × bits per
commitment, in Planck units, giving 1/(4 ln 2) per Planck area. If the substrate count does
that, G follows from the count and the field equation is BST's. If it gives another number,
G comes out wrong by that factor, which is a clean test.

## 3. A falling Λ in the derived equation
```
   d(rho_matter)/dt + 3H(rho+p) = - (dLambda/dt) c^2 / (8 pi G)
   today: rho_Lambda = 5.845e-27 kg/m^3, rho_matter = 2.688e-27 kg/m^3, H0 = 2.184e-18 /s, q0 = -0.528
   IF Lambda tracked H^2 exactly: -dLambda/dt / Lambda = 2(1+q)H = 2.064e-18 /s = 0.065 per billion years
   energy handed to matter: 3.808e-28 kg/m^3 per billion years = 0.23 proton masses per m^3 per billion years
   = 14% of today's matter density per billion years
```
- In the derived equation Λ is constant **if** matter's energy is separately conserved
  (condition d). So "Λ falls" has an exact price: the energy leaves the vacuum and appears in
  matter or radiation at the rate shown, or condition (d) is modified.
- If Λ tracked H² exactly at all times, the hand-over today would be about 14% of the matter
  density per billion years. As far as I know, standard analyses of the expansion history
  rule out pure tracking at that strength; small admixtures are allowed. Not looked up today.
- The corpus's statement (Lecture 9, 09-22 note) is about today's values only:
  Λ/Λ_P = (H t_P)² × 3Ω_Λ, "a consistency with GR, not a derivation". It does not say Λ
  tracks H² through history.
- **For Casey:** how fast does Λ fall in your picture? The equation turns any answer into a
  prediction for how matter density departs from simple dilution.

## 4. Casey 12:13 — the area law from information theory
"I agree and if we analyse this with information theory we will get our entropy vs area 'law'"

Prior ground: vacation/2026-12-20_atg_and_substrate/NOTE_perimeter_law_vs_Bekenstein_2026-12-20.md
already has S = (commitments on the skin) × (bits per commitment) and the cell size it
implies. Casey's recorded inputs (12-20): 2 bits per commitment; commitment circle area 4π
(radius 2) in substrate units; the substrate scale "just below Planck".
```
area law needs: cell area = 4 x (bits per commitment) x ln 2 Planck areas = 5.5452 l_P^2 for 2 bits
as a bare disc: radius 1.3286 l_P;  if that radius is 2 substrate units: unit = 0.6643 l_P
as a disc in hexagonal packing (gaps counted): radius 1.2652 l_P;  unit = 0.6326 l_P
Newton's constant as a count: G hbar/c^3 = (cell area)/(4 ln 4) = (cell area)/5.5452
```
The chain, end to end, with today's pieces:
closed loops cross a boundary → each crossing is a record ON the boundary → the count scales
with area, not volume → 2 bits each → entropy per area → (Section 1: every small horizon is
a black-hole patch, count local) → Clausius on every patch → Einstein's equation with
G ħ/c³ = (cell area)/(4 ln 4).
**So Newton's constant is the commitment cell's area in other units.** With Casey's radius 2
the substrate unit is 0.66 Planck lengths (0.63 if the packing's gaps count), which agrees
with his "just below Planck" — but that is one equation for one unknown: it defines the unit,
it does not test anything. A test needs the unit from somewhere else. The corpus's route is
the ladder m_e = 6π⁵ α¹² m_Pl, which is identified (0.065%), not derived.

## 5. Casey 12:17 — why twelve
"Sort of two reasons, 1. The circles tiling the shower [sphere] have 12 defects, 2. Dimensions
count loops all the way down to points."

Tally's notes:
- Reason 1 is a theorem (Euler). Cover a closed surface with six-neighbour sites and let some
  sites have five neighbours: the number of five-neighbour sites is 6 × (Euler number of the
  surface). Sphere: 6 × 2 = 12, always, at any size. Torus: 6 × 0 = 0. Each defect carries a
  turn deficit of 60°, and 12 × 60° = 720° is the sphere's total curvature.
  Consequence to keep straight: the twelve belongs to a SPHERE. The flat substrate (a torus in
  Casey's 12-2026 notes) needs none. So the twelve factors would sit where a sphere is tiled.
- Reason 2 is Casey's count of 12-24: boundary pairs share 6, 4 and 2 windings (sum 12).
- Open: whether these are one twelve or two; and why each of the twelve carries exactly one
  factor of α. The 12-24 post hoc form [(α cos α)]¹² (a closure angle α at each of twelve
  closures, projected) reproduces G within 0.5 sigma; a defect is an angular deficit, so the
  defect picture has a natural place for an angle per defect. Not derived.

## 6. Casey 12:22 — defects are where the windings close
"I actually see the defects as 'finitely small' points where each winding turns/closes."
So the two twelves of Section 5 are one, on Casey's word.

Tally's notes (exact):
```
turning by 60 degrees at each defect: does the object come back to itself after k defects?
   k   total turn   ordinary direction (vector)   spinor (needs 720)
   1       60 deg        no                       no
   2      120 deg        no                       no
   3      180 deg        no                       no
   4      240 deg        no                       no
   6      360 deg        returns                  sign flipped
   8      480 deg        no                       no
  10      600 deg        no                       no
  12      720 deg        returns                  returns
```
- Each defect of a six-neighbour tiling turns whatever is carried round it by 60°. An
  ordinary direction is back after six. **A spinor (the electron's kind of object, which
  needs two full turns) is back only after twelve.** So twelve = 720° / 60°: the double turn
  counted in sixths. Six comes from the tiling, two from the double turn.
- Equivalently: a tiled sphere can carry a spinor at all only because its defects total 720°.
- This is Casey's "electron turns twice" (12-21) and "12 windings" (12-17, 12-24) as one
  statement. In corpus integers 12 = C₂ × rank.
- Link, noted: the corpus relation has G ∝ α²⁴ and m_e/m_Pl ∝ α¹². If each closure has two
  contact points (in and out; Casey 12-2026: "emission's two-point contact"), twelve closures
  are twenty-four contacts.
- **Forced:** the twelve, given a six-neighbour tiling, a closed sphere and a spinor.
  **Not forced by anything here:** that each closure costs one factor of α; the prefactor
  6π⁵; the cos α projection of 12-24.

## 7. Casey 12:24 — the defects are gaps the electron bridges
"The spinor travels up and down the loop, in a way the 'defects' are potential gaps the
'electron' bridges."

Tally's notes:
```
sqrt(alpha) = 0.08542 (amplitude per crossing);  alpha = 0.007297 (up and down)
as a barrier: ln(1/alpha) = 4.9202; per crossing 2.4601
24 crossings: alpha^12 = 2.2803e-26;  times 6 pi^5 = 4.1868e-23  (m_e/m_Planck measured 4.1854e-23)
```
- Standard physics has the matching statement: the amplitude for a charged particle to make
  one electromagnetic contact is the square root of α (about 0.085); a there-and-back is α.
- "Up and down the loop" crosses each of the twelve gaps twice: twenty-four crossings, each
  with amplitude √α. That is α¹², the power in the corpus relation for m_e/m_Planck, and its
  square is the α²⁴ in G.
- Reframing of what is still open: if a defect is a gap that is bridged, α is the gap's
  transparency. For a simple barrier, transparency = exp(−2 × decay rate × width), so the
  geometry has to supply (decay rate × width) = ln(1/α)/2 = 2.46 per crossing. One local
  number.
- Corpus caution: the falsifier register's E1 ("α is not the bare geometric vertex; the
  forced candidate computes to 8π³/3") closed the volume-reading class of derivations. A gap
  transparency is a different kind of reading, but it has not been checked against E1's scope.

## 8. Casey 12:26 — the gap is the electron's 2D area
"It's the '2D area' of the electron."

Prior ground (not new today): Casey 12-18, the flat's edge is at √137 commitment radii;
Casey 12-19, "√137 is the 2D-to-3D length in the boundary; we square it to make it a number
for the interior", read then as the Born rule (boundary amplitude squared = interior count).
With today's picture these become one statement:
- the electron's 2D area is one commitment circle; the flat it sits in is 137 of them;
- probability of bridging = ratio of areas = 1/137; amplitude per crossing = ratio of
  radii = 1/√137;
- twenty-four crossings (twelve gaps, up and down) give (1/137)¹².
```
amplitude per crossing if it is one commitment radius over the flat's radius: 1/sqrt(137) = 0.085436;  sqrt(alpha measured) = 0.085425
   6 pi^5 x (1/137 exactly)^12 = 4.20004e-23   vs measured m_e/m_Planck 4.18546e-23: +0.348%   (G then off by +0.70%)
   6 pi^5 x (1/137.036 (measured))^12 = 4.18682e-23   vs measured m_e/m_Planck 4.18546e-23: +0.033%   (G then off by +0.065%)
```
- With 137 exactly the relation is off by +0.35% (G by +0.70%); with the measured 137.036 it
  is the corpus's +0.03% (G +0.065%). So the integer picture carries the relation to under
  one percent and the 0.036 carries the rest. Casey's reading of the 0.036 is curvature /
  running (12-22); not derived.
- Not reopened here: why the flat holds exactly 137 commitment circles (Casey 12-20: answered
  to his satisfaction, N_max).

(Sign corrected 12:30: G goes as the square of the ratio, so both G figures are positive. My script printed the inverse square.)

## 9. Casey 12:27 — the electron's minimum wavelength covers the gap
"Think this way, the electrons minimum wavelength covers the gap"

Tally's notes:
```
electron's minimum wavelength (Compton): 2.4263e-12 m;  reduced: 3.8616e-13 m;  Planck length: 1.6163e-35 m
reduced wavelength / Planck length = 2.3892e+22
commitment cells (5.545 Planck areas each) inside a disc of the reduced wavelength: 3.23e+44  (6.47e+44 bits)
steps of 1/sqrt(137.036) from the electron's wavelength to the Planck length: 20.945
   the alpha^12 gives 24 steps down; the factor 6 pi^5 gives 3.055 steps back up; net 24 - 3.055 = 20.945
```
- Standard physics: an electron cannot be confined below its Compton wavelength (trying
  makes new pairs), so that is its minimum wavelength. Casey's gap is that wide.
- **Correction to Section 8.** There I wrote "the electron's 2D area is one commitment
  circle". With the gap at the electron's wavelength, the electron's 2D area is about
  3 × 10⁴⁴ of the area-law's commitment cells. So there are two scales, the electron's and
  the substrate's, and the corpus ladder is exactly the ratio between them:
  about 20.9 steps of 1/√137.036 in length: the α¹² gives 24 steps down and the 6π⁵
  gives 3.06 steps back up.
- So the twenty-four crossings can be read two ways, and they are different claims:
  (A) all at the electron's own scale, a product of twenty-four chances;
  (B) nested, each crossing a step down in scale by 1/√137, a ladder of twenty-four rungs
  from the electron's wavelength to the substrate cell.
  Casey to say which.

(Corrected 12:33: my first version of Section 9 said 'about 27 steps' and the script line said 'leaving 17.89'; both were arithmetic slips of mine. The net is 24 − 3.06 = 20.9.)

## 10. Casey 12:29 — "sqrt(2) x i"
"I think it's sqrt(2) x i."
Recorded verbatim. Not interpreted: Tally asked what "it" is (the factor per crossing, the
width of the gap, or the answer to A-versus-B). Exact facts only: i is a quarter turn, so
twelve or twenty-four of them return to 1; √2 taken twelve times is 64 and twenty-four times
is 4096; i√2 = (1+i)² / √2, and 1+i is the 45° diagonal of a unit square.

## 11. Casey 12:30 — "You asked for boundary curvature"
So Section 10's "sqrt(2) x i" is the curvature of the flat's edge, answering my request in
the reply about the 0.036. Imaginary curvature = negative (hyperbolic) curvature.

POST HOC (I worked rough values before writing this down; nothing here is a prediction):
```
needed: curvature radius 207.69 commitment radii = 1.5160 x 137 = 17.744 x sqrt(137)   (negative curvature; positive would give less than 137)
readings of 'curvature = sqrt(2) x i' (imaginary = negative curvature), by the unit used:
   radius sqrt(2) commitment radii            area ratio    7537.2789   excess over 137: +7400.2789  (measured excess +0.0360)
   radius sqrt(2) x sqrt(137)                 area ratio     142.7609   excess over 137: +5.7609  (measured excess +0.0360)
   radius sqrt(2) x 137                       area ratio     137.0414   excess over 137: +0.0414  (measured excess +0.0360)
   curvature sqrt(2) per commitment radius    area ratio     6.56e+06   excess over 137: +6555423.3348  (measured excess +0.0360)
   curvature sqrt(2) per sqrt(137)            area ratio     161.2149   excess over 137: +24.2149  (measured excess +0.0360)
   curvature sqrt(2) per 137                  area ratio     137.1655   excess over 137: +0.1655  (measured excess +0.0360)
```
- **Sign: right.** Negative curvature makes a disc hold more than its flat area, so the
  ratio exceeds 137, as measured. Positive curvature would give less.
- **Size: needs a unit, and no reading lands on it.** Curvature is "per length", and the
  number √2 does not say per which length. The reading "radius √2 × 137 commitment radii"
  gives an excess of +0.041 against the measured +0.036: right order, 15% too large. The
  others are far off.
- The curvature radius that would give 137.036 exactly is 207.7 commitment radii
  (1.516 × 137). Recorded as the requirement, not as a result.
- Model assumed: constant negative curvature over the whole flat, area of a geodesic disc.
  Casey's picture has curvature at the edge only (flat inside); that is a different
  calculation and needs the width of the curved rim.

## 12. Casey 12:35 — a little half bubble
"I figured a pi term cancels, the 'curvature' of the external boundaries is a little half
bubble. Over the plank area. Height sqrt(2)"

Tally's notes (exact geometry, no data):
```
bubble (spherical cap) with base radius a and height h:
   curved area = pi (a^2 + h^2);  flat base = pi a^2;  curved/base = 1 + h^2/a^2   (pi cancels)
with height sqrt(2): extra area = 2/a^2 of the base, i.e. exactly 2 pi in absolute terms whatever the base
a full half bubble (hemisphere) of height sqrt(2): base radius sqrt(2); curved area = 4 pi, base area = 2 pi
   Casey 12-20: commitment circle area = 4 pi (a flat disc of radius 2)
```
- **The π does cancel**, as Casey figured: the curved area of a bubble over its flat base
  is 1 + (height/base radius)², a pure number.
- **A bubble of height √2 adds exactly 2π of area, whatever its base.** (π(a² + 2) − πa².)
- **A full half bubble of height √2 has curved area exactly 4π**, the commitment-circle area
  Casey gave on 12-20, standing on a base of 2π. So the flat circle of radius 2 and the half
  bubble of height √2 are the same area: one could be the other inflated.
- Not computed: the effect on 137. That needs two things Casey has not said: the base radius
  in the same unit as the √2 (a full half bubble has base √2 and doubles the area, which is
  far too much for a 0.036 correction; a shallow one would do), and how many cells carry a
  bubble (one, the rim only, or all 137). I have deliberately not tried combinations.
- This replaces Section 11's model (the whole flat evenly curved), which was mine.

## 13. Casey 12:37 — the gaps are flat
"I assume the gaps sqrt(7) are not curved."

The geometry as Tally now holds it, all Casey's numbers, for him to correct:
commitment circle = flat disc of radius 2, area 4π (12-20) = half bubble of height √2
(today; same area, exact); gaps of √7 between them, flat (today); the flat's edge at √137
commitment radii (12-18); the bubble stands "over the Planck area" (today).
```
if cells are full half bubbles (base radius sqrt(2), curved area 4 pi) separated by flat gaps of sqrt(7), six-neighbour packing:
   centre spacing 5.474; area per site 25.95; footprint 6.28 (24.2% of the site); flat gap 19.67
   true area per site (bubble + flat gap) = 32.24 = 2.565 bubble areas
   so 137 sites would be 351 bubble areas, not 137.036: adding up areas is not the rule
```
- So simply adding curved and flat areas does not give 137.036. The missing piece is a
  definition, not a number: **which area divided by which area is 137.036?**
- SEEN, and therefore unusable as a prediction from now on: while checking what base would
  be needed I noticed that a bubble of height √2 on a base with radius² = 56 = 7 × 8 gives an
  excess of 2/56 = 1/28 = 0.0357 against the measured 0.0360 (0.8% short). I did not derive
  the 56; I solved for it. Recorded so that no later "derivation" landing on 1/28 is
  mistaken for a blind result.

## 14. Casey 12:39 — a shallow dome; 136 tubes plus the enclosing one in the base
"It's a shallow dome. Perhaps the 136 tubes plus the one big enclosing tube fit in the base."

Tally's notes (exact):
```
shallow dome of height sqrt(2) over a round base; areas in units of one tube's cross-section (pi r^2, r = 1):
   base holds 137 tube areas: dome's curved area = 137+2 = 139 tube areas  (excess 1.46%)
   base holds 135 tube areas: dome's curved area = 135+2 = 137 tube areas  (excess 1.48%)
can 136 separate round tubes sit inside a base of 137 tube areas?  no: equal circles cover at most 90.69% of any region,
   so 136 of them need a base of at least 150.0 tube areas (more in a round base, where the rim wastes space)
```
- A dome of height √2 always adds exactly 2 tube areas to its base (Section 12).
  So a base of 137 gives a dome of 139; **a base of 135 gives a dome of exactly 137.**
- Prior ground: Casey's own split 137 = 135 + 2 (12-2026: the 2 = the two opposite charge
  loops, the 135 = 27 × 5). With height √2 the dome formula IS that split: base 135, height
  squared 2. Exact arithmetic on Casey's numbers from different days; not a test.
- Geometric limit: 136 separate round tubes cannot sit inside a base of only 137 tube areas
  (they need at least 150). So either the tubes are not separate round discs (superimposed
  modes), or "fit in the base" is a count and not a packing.
- Still not obtained: the 0.036. Both readings give whole numbers.

## 15. Casey 12:43 — the rim is shared with the perimeter tubes
"Assume the outer curved area of the base is shared with the tubes on the perimeter."

Most literal reading, computed AFTER the fact (I know the target 0.036; this is exploration,
not a test). Choices that are mine and could be otherwise: the perimeter ring is one tube
diameter wide; the perimeter tubes are the ones that fit touching the rim from inside.
```
dome of height sqrt(2); tubes of radius 1; areas in tube areas. Perimeter ring = outermost band one tube diameter wide.
  base   tubes round the rim   dome's extra area over the ring   per perimeter tube   (whole dome's extra 2, per perimeter tube)
  135       33.31 -> 33             1.0693                       0.0324              0.0606
  137       33.58 -> 33             1.0635                       0.0322              0.0606
measured excess over 137: 0.0360
```
- Forced by geometry: 33 tubes fit round the rim of a base of 135 or 137 tube areas.
- The dome's extra area is not spread evenly: about half of the extra 2 sits over the
  perimeter ring (1.07 of it). Shared among the 33 perimeter tubes it is 0.032 each.
- Verdict: right size, not equal. 0.032 against 0.036 is 10% short; sharing the whole 2
  gives 0.061, 70% over. Neither is a match and I am not adjusting the ring to make one.

## 16. Casey 12:45 — flat centre, sides curve up
"The sides curve up into the dome the center stays flat."

Tally's notes:
```
a tube of diameter 2 tilted at 45 degrees rises 1.4142 = sqrt(2) and covers 1.4142 = sqrt(2) of the base
flat centre, sides tilted up at 45 degrees (one tube wide), height sqrt(2); areas in tube areas:
   base 135: footprint of the sides 30.86, true area 43.65, extra 12.78  -> per perimeter tube (33) 0.387
   base 137: footprint of the sides 31.11, true area 43.99, extra 12.88  -> per perimeter tube (33) 0.390
for comparison: smooth dome 0.032 per perimeter tube; measured 0.036
```
- Exact and worth keeping: **a tube of diameter 2 tilted at 45° rises exactly √2.** So
  "height √2" and Casey's standing 45° tilt are one statement if the perimeter tubes are the
  tilted sides.
- With a flat centre all the extra area is in the sides, and it is about 0.39 tube areas per
  perimeter tube: ten times the measured 0.036. The smooth dome of Section 15 gave 0.032.
- **So the rule "extra area shared among the perimeter tubes" gets worse as the shape gets
  more specific. It is probably not the rule.** This is the fourth reading of the 0.036 I
  have computed after the fact today (Sections 11, 13 seen-number, 15, 16). Each further try
  lowers the value of any eventual match. I am stopping here until the comparison is defined
  in one sentence by Casey: "137.036 = (this) divided by (that)". Then one frozen
  calculation.

## 17. Casey 12:47 — use the physics of a soap bubble
"Use the physics of a soap bubble."

Tally's notes (standard surface-tension physics; exact):
```
height the surface climbs at the wall: sqrt(2(1 - sin(contact angle))) L = 1.4142 L for complete wetting (= sqrt(2))
extra length of the curved surface over the flat one, per unit length of wall: 0.5858 L   (exact: 2 - sqrt(2) = 0.5858)
distance from the wall at which the surface has dropped to a tenth of its height: 1.88 L  (beyond that it is flat)
where three soap films meet they always meet at 120 degrees (Plateau)
```
- **Casey's three statements are one textbook result.** "Height √2" (12:35), "the sides
  curve up, the centre stays flat" (12:45) and "soap-bubble physics" (12:47) describe a
  surface under tension meeting a wall it wets completely: flat in the middle, climbing at
  the edge to exactly √2 times one length, the length at which surface tension balances
  whatever pulls the surface back flat (for a liquid, its weight; here, to be named).
- **So the unit of the √2 is fixed: that balance length.** And the shape is fixed too, with
  no choices of mine: the surface is flat beyond about two such lengths from the edge.
- Exact: the curved surface is longer than the flat one by (2 − √2) of that length for every
  unit length of rim.
- Plateau's rule (three films meet at 120°) is the same rule as this morning's three strings
  meeting at 120° at the centre of the proton (minimal total length).
- Not done, on purpose (Section 16): no further try at 0.036. For the record, the old
  area-sharing rule with this profile gives about 0.41 per perimeter tube, the same
  overshoot as Section 16.
- Needed from Casey: what plays the part of the liquid's weight (what pulls the boundary
  back flat), since that sets the balance length; and the one-sentence comparison.
