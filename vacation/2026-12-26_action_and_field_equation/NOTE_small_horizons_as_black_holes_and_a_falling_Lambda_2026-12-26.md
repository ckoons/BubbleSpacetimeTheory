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
