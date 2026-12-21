# RESULT — item 1: delta = Q/3 PASSES (+0.89 sigma), but the data cannot yet tell it from delta = 2/9

Prereg: `PREREG_koide_phase_equals_Q_over_3_2026-12-21.md` (committed before the run).
Output: `koide_phase_Q_over_3_output.txt`.

| fitted from the three measured lepton masses | value |
|---|---|
| amplitude A | 1.4142005 (sqrt 2 = 1.4142136) |
| Koide Q = (1 + A^2/2)/3 | 0.6666605 |
| phase delta | 0.2222296 +/- 0.0000083 (tau error) |
| Q/3 | 0.2222202 |
| D = delta - Q/3 | +9.5e-6 +/- 1.1e-5 (+0.89 sigma) — PASS |
| control: delta - 2/9 | +0.89 sigma |

Honest reading:
- The relation delta = Q/3 (the phase is the twist's share per position, tied to the amplitude) is
  consistent with the leptons.
- It does not discriminate. Q/3 and 2/9 differ by 2e-6, a quarter of the tau-driven uncertainty, so the
  data pass both equally. The tau mass would have to be measured about ten times better (to about
  0.01 MeV) to separate them.
- The exact point (A = sqrt 2, delta = 2/9) still puts the muon 10 ppm off (earlier addendum); the fitted
  A sits slightly below sqrt 2. delta = Q/3 lets the phase follow the fitted amplitude, which is the
  direction that point needs; whether it closes the 10 ppm has not been computed. If a later fit at better
  tau precision gives delta = Q/3 but not delta = 2/9, that would favour the twist reading over the bare
  number.
- Status: PASS, weak (non-discriminating). Tier S.
