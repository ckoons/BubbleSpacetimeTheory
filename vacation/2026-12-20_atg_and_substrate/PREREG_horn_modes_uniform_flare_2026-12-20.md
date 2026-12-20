# PREREG: horn mode ladder with one uniform flare factor (Casey 15:13: "try 1, but 2 is physics")
Tally with Casey, 2026-12-20 15:15 CST. FROZEN before any comparison is computed.

## Model
Circular waveguide of radius r_p = 0.84075 fm; cutoff E = x hbar c / r_p (x = Bessel zero). ONE uniform flare factor k, fixed by pinning the degenerate TE01/TM11 pair to the proton, 938.272 MeV. The other modes then have no free parameter: TE11, TM01, TE21, TE31, TM21 (the five next-lowest distinct cutoffs other than the pinned pair).

## Comparison set S (fixed now): PDG hadrons with mass 300-1300 MeV and full width < 100 MeV, nucleons excluded (pinned)
K+- 493.677; K0 497.611; eta 547.862; omega 782.66; K*(892)+- 891.67; K*(892)0 895.55; eta' 957.78; a0(980) 980; f0(980) 990; phi 1019.461; Lambda 1115.683; Sigma+ 1189.37; Sigma0 1192.642; Sigma- 1197.449; f1(1285) 1281.9; eta(1295) 1294.
(Excluded by the width cut: f0(500), rho(770), h1(1170), b1(1235), a1(1260), f2(1270).)

## Statistic and rule
A mode "hits" if some member of S lies within +-2% of its predicted energy. Observed hits H among the 5 free modes.
Null: 5 energies drawn uniformly in [400, 1300] MeV, same +-2% rule, 200,000 draws; p = P(hits >= H).
PASS (evidence for the ladder): p < 0.01. Otherwise: no evidence beyond chance. No other tolerance, set, flare factor or mode list is tried afterwards under this prereg.
