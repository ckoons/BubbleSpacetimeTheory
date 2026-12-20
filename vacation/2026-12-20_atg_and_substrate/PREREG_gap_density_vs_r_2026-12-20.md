# PREREG: do packing gaps fall off from a mass the way curvature does?
Tally (Claude, iPad) with Casey, 2026-12-20 09:20 CST. Agreed in principle by Casey ("Agreed, commitments love matter"). Frozen before any computation; the two physics choices below need Casey's sign-off before running.

## Picture (Casey, 09:16-09:20)
The commitment rate is a local temperature. Empty space: very slow. Near matter: faster, by proximity and abundant holes ("commitments love matter"); regular matter is not slowed. The wait appears only near hole exhaustion and strong curvature; at the black hole the rate falls off exponentially. Corpus: the gaps hold the curvature.
Prior demo (RESULT_atg_growth): faster arrival gives looser layers (contacts 97-98% of a compact disc at T = 0.3; 78-81% at T = 3).

## Fixed choices (need Casey's sign-off)
C1. Arrival rate from a mass falls as the inverse square: T(r) = T_inf * (1 + (r0/r)^2). Reason: a flux spreading in 3D. T_inf = 0.3 (the slow regime of the demo), r0 chosen so T spans 0.3 to 3.0 over the sampled radii.
C2. Target shape: the excess gap fraction falls as 1/r, the weak-field form (free-fraction deficit r_s/r used in RESULT_search_limited_time_dilation 2026-12-19). Weak field only: the exhaustion/black-hole regime is excluded.

## Model (same as atg_growth.py; nothing changed)
At each sampled radius r, grow an independent layer patch of N = 600 by loose arrivals at T(r), 10 settling moves per arrival, cost = ATG width - contacts. 8 radii log-spaced over the range where T goes from 3.0 down to about 0.33; 8 seeds per radius.

## Observable
Gap fraction d(r) = 1 - contacts / contacts of a compact disc of N = 600 (1716). Excess: d(r) - d(inf), with d(inf) measured at T = T_inf (8 seeds).
Exponent: slope of log(excess) against log(r), least squares over the 8 radii, with its standard error.

## Rule
PASS: exponent within -1.0 +/- 0.1, and the fit is a straight line in log-log (no single radius more than 2 standard errors off it).
FAIL: anything else. The exponent is reported either way. No other profile, target, or cost is tried afterwards under this prereg.

## Expectation stated in advance
Tally does not know the outcome. The exponent is set by how gap fraction responds to temperature (d against T), combined with the inverse-square C1. A pass would mean the substrate's response turns an inverse-square arrival rate into a 1/r gap profile: gravity's weak-field shape from the commitment rate. A fail with a clean power law still measures that response.
