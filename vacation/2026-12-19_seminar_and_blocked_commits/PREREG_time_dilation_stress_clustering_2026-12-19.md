# PREREG (FROZEN): stress test, does the 1/2 survive clustered holes? (2026-12-19 16:52, before code changes)
Casey: "Ok, continue" (16:50). Context: RESULT_search_limited_time_dilation PASSED, but R3 froze 95% of sites early, so compaction was inactive and the holes were nearly random.
These are STRESS variants that deliberately depart from Casey's R3; they are NOT the BST model.
- V1: R1 + R2, NO freezing (R3 off). Compaction is active at every fill.
- V2: R1 + R2 with the sweep radius raised from 2 to 3, NO freezing. Stronger compaction.
Everything else identical to PREREG_search_limited_time_dilation (L = 1024, 5 seeds, same 12 fill points, 20,000 queries, p = 0.5, same random-hole control, same fit).
Measures: slope of log(clock rate) vs log(free fraction); clustering = cascade/control mean search distance at each fill.
Rule:
- If clustering stays weak (ratio < 1.1 at every point), the variant did not stress anything: report it as uninformative.
- If clustering is real (ratio >= 1.1 at some point): ROBUST if the slope stays within 0.45-0.55; NOT ROBUST otherwise (record the slope). Not robust would mean the 1/2 requires the freezing rule (or uncorrelated holes), which is then a condition the BST mechanism must meet.
