# PREREG: horn mode ladder with a shaped (quadrature) flare (Casey option 2, simplest standard form)
Tally with Casey, 2026-12-20 15:19 CST. Frozen before running. Disclosure: Tally did rough mental arithmetic with this formula while answering Casey's question (15:17), so the outcome was partly glimpsed; the protocol below is option 1's, unchanged except for the formula.

Model: E^2 = (x hbar c / r_p)^2 + E_flare^2 (Webster horn: the flare's own cutoff adds in quadrature to each Bessel cutoff). r_p = 0.84075 fm. E_flare fixed by pinning TE01/TM11 to the proton (938.272 MeV). Free modes: TE11, TM01, TE21, TE31, TM21.
Comparison set S, +-2% hit rule, null (5 uniform energies in 400-1300 MeV, 200,000 draws, seed 20261220) and PASS rule (p < 0.01): IDENTICAL to PREREG_horn_modes_uniform_flare (commit f48d2483). Nothing else tried afterwards.
