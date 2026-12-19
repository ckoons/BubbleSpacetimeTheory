# RESULT: search-limited clock rate versus fill (per PREREG e94dd251)
Code: search_time_dilation.c (C). Analysis: search_time_dilation_analysis.txt. L = 1024, 5 seeds, 20,000 queries per point, 12 fill points (free fraction 0.05 -> 0.001). No search capped.

- Cascade holes: slope of log(clock rate) vs log(free fraction) = 0.4957 +/- 0.0004.
- Control (random holes): 0.5024 +/- 0.0004 (instrument OK).
- VERDICT: PASS by the frozen rule (both within 0.45-0.55). Under the fixed mapping free fraction = 1 - r_s/r, the clock rate goes as sqrt(1 - r_s/r): GR's time-dilation form.

## What the pass does and does not mean (read before citing)
1. The cascade barely mattered. R3 froze 95% of sites already at free fraction 0.05 (99.9% at 0.001), so R2 compaction was inactive over the measured range and the holes came out nearly uncorrelated: cascade/control search distance ratio 0.998-1.026. The feared clustering did not occur under these rules, and this test did not probe a strongly clustered regime.
2. So the content is the mechanism: if each commit's wait is the search distance to the nearest aligned free hole on a 2D substrate, the clock slows exactly as sqrt(free fraction), the 1/2 coming from d = 2 (no tuning). Constant alignment acceptance (p = 0.5) does not change it.
3. Disclosed (NOTE 15a): the search-limited model was proposed AFTER knowing the target. The mapping (fill = r_s/r as capacity utilisation) was fixed by a physics argument before the run.
4. Scope: only the clock-rate exponent. Not light bending (needs the spatial part, the factor 2), not Mercury, not the absolute scale.
Tier: D for the computed exponent under the stated model; S for the identification with gravity.
