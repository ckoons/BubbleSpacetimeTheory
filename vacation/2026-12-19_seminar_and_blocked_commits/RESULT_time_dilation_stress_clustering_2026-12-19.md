# RESULT: stress test of the time-dilation 1/2 (per PREREG 21857c95)
Code: search_time_dilation.c, modes 1-2 (mode 0 reproduced the original run exactly, a regression check). Analysis: search_time_dilation_stress_analysis.txt.
- V1 (no freezing): clustering ratio max 1.027; cascade slope 0.4945 +/- 0.0005 (control 0.5011).
- V2 (no freezing, sweep radius 3): clustering ratio max 1.034; cascade slope 0.4933 +/- 0.0004 (control 0.5018).
- VERDICT (both): UNINFORMATIVE by the frozen rule. Even unfrozen, one-step lateral compaction does not cluster the holes (ratio < 1.1 everywhere), so neither variant stressed the result.
Finding: under every local compaction rule tried, the holes stay effectively uncorrelated and the clock-rate exponent stays at 1/2 (0.493-0.496). The 1/2 is not fragile to these rules; it has not yet been tested against genuinely clustered holes.
Standard expectation (D): if holes cluster on a set of dimension D_f < 2, the search distance scales as f^(-1/D_f) and the exponent becomes 1/D_f. So the 1/2 requires holes spread with dimension 2 on the substrate. That is the condition BST's hole production must meet; it holds for every rule tested so far.
