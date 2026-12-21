# RESULT — count mechanism (phase exactly 2/9): PASS, and the 45° holds to 0.2 ppm

Prereg: `PREREG_count_phase_fixed_2_9_2026-12-21.md` (committed before the run). Output: `count_phase_fixed_2_9_output.txt`.

With delta fixed at 2/9 and the amplitude solved from m_mu/m_e:
- A = 1.41421326, which is sqrt 2 to -0.21 ppm (Q = 0.66666652).
- Predicted m_tau = 1776.967 MeV against 1776.86 +/- 0.12: +0.89 sigma. PASS.

Correction to the earlier addendum's reading: the "muon 10 ppm off" at the exact pair (sqrt 2, 2/9) comes
from an amplitude change of only 0.21 ppm. The electron sits near the trough of the wave, so its mass is
extremely sensitive to A. The 45° (A = sqrt 2) holds to about 2 parts in 10 million once the phase is 2/9.

Status: the count mechanism (2 bits over 3 positions x 3 axes, one commit step = one radius, Casey) is
consistent with all three leptons. It is not yet discriminating against delta = Q/3: both predict the tau
within 1 sigma. Tier S; mechanism sentence stated before any sharper tau measurement.
