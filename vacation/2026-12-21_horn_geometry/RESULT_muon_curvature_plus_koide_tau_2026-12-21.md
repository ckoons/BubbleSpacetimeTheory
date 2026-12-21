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
