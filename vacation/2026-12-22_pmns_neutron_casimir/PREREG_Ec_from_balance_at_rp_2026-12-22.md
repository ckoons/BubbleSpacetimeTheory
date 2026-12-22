# PREREG — extract the commitment energy E_c from equilibrium at the proton radius

Frozen 2026-12-22 19:05 CST. Casey's GO ("Yes please"). Written before computing.

## Why this direction

BST already has the proton radius: r_p = 4 hbar / (m_p c) = 0.84124 fm, against the measured charge radius
0.8414(19) fm (0.1 sigma), with m_p = 6 pi^5 m_e. So the radius is an INPUT, not a target. We impose
equilibrium and solve for the one quantity that blocked Omega, omega_1 and the horn cutoff all day: the
commitment energy E_c.

## Fixed inputs (not re-choosable)

1. Outward term: the finite-sum boundary residue, +N/4 = +34 E_c, N = 136 modes (today's RESULT).
2. The ring: the commitment ring has circumference 2 pi R, so its fundamental is omega_1 = c / R and
   E_c(R) = hbar c / R. (Harmonics n omega_1, as fixed 2026-12-21.)
3. Equilibrium radius: R = r_p = 4 hbar / (m_p c).
4. The proton's energy budget: m_p c^2.

## What is computed (one line each, no choices)

- A: E_c at r_p, i.e. hbar c / r_p = m_p c^2 / 4. Exact by input 3, so this is a definition check, not a test.
- B: the residue in mass units, 34 E_c = 34 m_p c^2 / 4 = 8.5 m_p c^2. Compare with m_p c^2.
- C: if instead the ring's fundamental is set by the CIRCUMFERENCE, omega_1 = c / (2 pi R), then
  E_c = hbar c / (2 pi r_p) and the residue is 34 E_c = (34 / (8 pi)) m_p c^2. Compare with m_p c^2.
- D: whichever of B or C is closer, report the discrepancy factor and state plainly whether it is
  explained or merely noted.

## Scoring (fixed now)

- PASS if one of B or C gives the residue within 10% of m_p c^2 with NO extra factor.
- Otherwise FAIL, and E_c is reported as whatever the balance gives, with the discrepancy stated.
- No correction factor may be introduced after seeing the numbers.
