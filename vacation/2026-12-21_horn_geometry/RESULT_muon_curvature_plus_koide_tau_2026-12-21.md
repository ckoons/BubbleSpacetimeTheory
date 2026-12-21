# RESULT — muon curvature rule + Koide 45°: tau FAIL (-7.7 sigma)

Prereg: `PREREG_muon_curvature_plus_koide_tau_2026-12-21.md` (committed before the run).
Output: `muon_curvature_koide_tau_output.txt`.

| quantity | value | against measurement |
|---|---|---|
| muon from 3 pi^4/sqrt 2 | 105.5907 MeV | -0.064% (measured 105.6584) |
| TEST: tau from rule + Koide | 1775.931 MeV | -7.7 sigma (1776.86 +/- 0.12) — FAIL |
| control: tau from measured muon + Koide | 1776.969 MeV | +0.9 sigma (Koide's own prediction holds) |
| reverse: muon Koide needs, given measured tau | 105.6513 MeV | the rule is 0.057% short of this |

What it says:
- The 45° (Koide) holds with the measured muon: +0.9 sigma. Casey's twist has a real measured target, and
  it is passed by the data, not by our rule.
- The curvature rule 3 pi^4/sqrt 2 is too small by 0.06%, and the tau amplifies that miss to 7.7 sigma.
  The muon form is closed as a mass formula. It may still be the leading term (like 6 pi^5 for the
  proton, which also sat 19 ppm low): a positive correction of +0.064% (640 ppm) would be needed to reach the
  measured muon. NOT pursued here, to avoid a second post-hoc fit. Recorded only.
- Part 2 (the 45° as the twist) stays a structural reading (S): in Koide's form, sqrt m_k is proportional to
  1 + sqrt 2 cos(delta + 2 pi k/3), and the sqrt 2 = 1/cos 45° is the twist. Deriving the phase delta (about
  2/9) would be the real test.

## Addendum (16:20) — the phase 2/9 is already in the corpus (Casey: "I believe we found 2/9")

- K1690 (2026-08-18, Approaches Register, LIVE/OPEN): do not bank the theta = 2/9 match as a discovery;
  bank the falsifiable prediction A^2 = rank (= 2) and theta = 2/9 fixing m_mu and m_tau from m_e alone.
- 2026-12-11 (`vacation/2026-12-11_graphRH_commitment_graphs/NOTE_Tensor_Map_Generations_and_Koide_as_Null_Vector_2026-12-11.md`):
  sqrt m placed on the R/G/B substrate axes 120 deg apart (Casey); measured lepton phase 12.73 deg = 2/9 rad.
- Today's link: A^2 = 2 is the corpus's rank; the same sqrt 2 = 1/cos 45 deg is Casey's twist. Two readings
  of one number.

Computed now from m_e alone (A^2 = 2, delta = 2/9 exactly; not blind — Brannen 2006 and K1690 knew the form):
| | predicted | measured | gap |
|---|---|---|---|
| muon | 105.6594 MeV | 105.6583755 | +9.8 ppm (far outside the muon's 0.02 ppm error) |
| tau | 1776.985 MeV | 1776.86 +/- 0.12 | +1.0 sigma |

So 2/9 is close but not exact: the muon sits 10 ppm off, as 6 pi^5 sat 19 ppm off for the proton. A small
correction to the phase would be the next term; not fitted here.

## Provenance of the 45° (for referees)

Casey stated the 45° tilt of the commitment circles on 2026-12-14, for geometric reasons only (the
sawtooth: n minus the previous prime rises at 45°; all circles lean the same way; part of the twist in the
Frobenius functional, "2 twists of 1/4"), before it was linked to the light cone, the alpha^2 echo
coefficient, or Koide. Sources: `vacation/2026-12-14_membrane_sampling/SESSION_SUMMARY_2026-12-14_evening.md`,
`vacation/2026-12-14_arithmetic_boundary/`. Status: a dated prior structural commitment that later accounts
for known numbers (a retrodiction from prior structure), not a prediction of a new number.
