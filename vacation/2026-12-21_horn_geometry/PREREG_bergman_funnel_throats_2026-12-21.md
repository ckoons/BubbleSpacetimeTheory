# PREREG — Bergman funnel: do particle throats sit at whole commitment steps?

Frozen 2026-12-21, before any computation. Casey's GO ("Yes please", 12:09 CST).
Tier on success: S (structural) until an independent rerun; on failure: CLOSED_NEGATIVE for this model.

## The model (Casey's triangle, 2026-12-21 chat)

1. Long leg (outer to inner boundary, "multiplication"): a hyperbolic funnel. In a hyperbolic plane of
   curvature radius R, a circle at geodesic depth rho has circumference 2*pi*R*sinh(rho/R), about
   pi*R*exp(rho/R). So two throats of radii r_i, r_j sit a geodesic distance
   Delta_rho = R * ln(r_i / r_j) apart.
2. Short leg (inner boundary to commitment circle, "addition"): Euclidean, straight. Its length is one
   commitment step d.
3. Hypothesis: the long leg is walked in whole commitment steps, so every throat sits a whole number of
   steps from every other: n_ij = R * ln(r_i/r_j) / d is an integer.
4. The commitment ring carries 136 linear (azimuthal) modes plus 1 port; the electron enters and leaves
   only at the port. In this test the ring enters only through the fit factor f (item 7).

## Frozen inputs

5. R = l_P. Corpus: "Bergman curvature radius = Planck length". (Secondary: R = sqrt(2) l_P, the
   rank-2 range of holomorphic sectional curvature.)
6. d = commitment-circle diameter = 2 * sqrt(8 ln2 / pi) l_P = 2.6573 l_P (yesterday's cell:
   8 ln2 Planck areas per 2 bits, RESULT/NOTE perimeter vs Bekenstein 2026-12-20).
   (Secondary: d * pi/2 = 4.1740 l_P, Casey's "curvature adds pi/2".)
7. Circle-to-tube fit f, multiplying d: exact 1; 137/136; 1/cos(pi/137). All three reported.
8. Throat radius of a particle = its reduced Compton length hbar/(m c). Anchor: the Planck throat r = l_P.

## Targets (four, fixed now)

| id | ratio | value used |
|---|---|---|
| T1 | m_Pl / m_e | 1.220890e19 GeV / 0.51099895 MeV |
| T2 | m_Pl / m_p | 1.220890e19 GeV / 938.27209 MeV |
| T3 | m_Pl / M_W | 1.220890e19 GeV / 80.3692 GeV |
| T4 | Koons tick / electron tick = 137 | 137 (corpus definition) |

## Scoring (fixed now)

- n = R ln(ratio) / (f d). HIT if |n - round(n)| <= 0.10. Chance of a HIT per target is 0.20.
- PRIMARY = R = l_P, d = 2.6573 l_P, f = 1. PASS if >= 3 of 4 hits (binomial p = 0.027 under the null).
- All 12 variants (2 R x 2 d x 3 f) reported; secondaries cannot rescue a failed primary.
- No change to inputs, targets, tolerance or threshold after the run.
