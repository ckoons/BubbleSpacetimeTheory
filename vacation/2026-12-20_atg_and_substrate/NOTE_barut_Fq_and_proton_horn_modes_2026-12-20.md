# NOTE (exploratory, not pre-registered): lepton spacing as an F_q count, and the horn's mode ladder at a proton radius
Tally with Casey, 2026-12-20 ~15:05 CST. Code: barut_fq_and_horn_modes.py; output: barut_fq_and_horn_modes_output.txt. Tier S throughout.

Casey (15:02): the F_1 algebra and the waveguide fit together; channels conduct across the boundary mode by mode; what energy opens the horn at a proton radius?

## 1. Lepton spacing as a count over F_q (Barut 1979 rewritten)
Barut: m_N/m_e = 1 + (3/2) q S_N, q = 1/alpha, S_N = sum_{n=0..N} n^4. Note n^4 = |A^4(F_n)|, the points of 4-space over a field of size n: n = 1 is F_1 (one point), n = 2 is F_2 (16 points). So the ladder reads as a polynomial in q whose coefficients are F_1 and F_2 counts.
- Muon (N=1): 206.554 vs 206.768 (-0.10%). Tau (N=2): 3495.4 vs 3477.2 (+0.52%). Using q = 137 instead: -0.13%, +0.50%.
- N = 3 (n = 3 is F_3, 81 points) would give a 4th charged lepton at 10.3 GeV, which is EXCLUDED (LEP ~100 GeV). The ladder must stop at three terms (n = 0, 1, 2). BST would have to supply that cutoff (three generations; the corpus's rank + 1 = 3).
- The 3/2 is not an integer, so this is not literally a point count; it could be half the count of an object with 2 + 3 q S_N points (a spin halving). Open.
- The "4" in A^4 is the same 4 as r_p = 4 hbar/(m_p c) = dim_R CP^2 in the corpus; noticed, not claimed.
- Caveat: Barut's own derivation has been criticized as lacking a physical basis; BST would need its own reason.

## 2. The horn as a circular waveguide of proton radius
A guide of radius a carries a mode only above its cutoff E_c = x hbar c / a (x = Bessel zero); below cutoff the mode is evanescent, i.e. the horn is closed for it. With a = r_p (measured 0.84075 fm; corpus 4 hbar/(m_p c) gives the same to 0.06%), hbar c/a = 234.7 MeV (the QCD scale):
| mode | x | E_c (MeV) | E_c / m_p |
|---|---|---|---|
| TE11 (lowest) | 1.8412 | 432 | 0.461 |
| TM01 | 2.4048 | 564 | 0.602 |
| TE21 | 3.0542 | 717 | 0.764 |
| TE01 / TM11 | 3.8317 | 899 | 0.958 |
| TE31 | 4.2012 | 986 | 1.051 |
| TM21 | 5.1356 | 1205 | 1.285 |
Reading (S): the energy to open the horn at a proton radius is the lowest cutoff, ~432 MeV; each further channel opens at its own Bessel zero. This would place the start of the hadronic step in alpha's running between the pi+pi- threshold (279 MeV) and the rho (775 MeV). No hadron mass is matched to the table: with six modes and dozens of hadrons, any match would be chance until a mode assignment is fixed in advance.

## How the two fit (Casey's picture, S)
Leptons: spacing set by the F_q ladder (thresholds at the lepton masses). Hadrons: channels opening at the horn's Bessel cutoffs at the proton radius. Both are thresholds in alpha's running staircase; the step heights still need the per-mode phase rule (code rate / pi was the candidate).
