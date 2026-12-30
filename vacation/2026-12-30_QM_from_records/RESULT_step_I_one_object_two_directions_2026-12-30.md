# RESULT step I: one object in two directions
(2026-12-30 19:20, Tally. Prereg 020cb4f7 frozen first. Output: step_I_output.txt. No
script change after the freeze. Casey 19:01: "the question you pose is of one object in
two directions.")

## Outcome: I1-I4 PASS
| | frozen | found |
|---|---|---|
| I1 | invariant = 4 x product of the four coefficients; 4 words shared-label class, 3 one-mark class, 2 one bit between two axes, 1 nothing | exact (0 miss in 1000); leg ranks 2,2,2 / 2,2,2 / 1,2,2 / 1,1,1 |
| I2 | each single word is a fully shared bit between the sites | each site alone 0.5, 0.5 for all four words |
| I3 | unshared between sites, spins a and b: null-word weight (1 - a.b)/4 | miss 7e-16 |
| I4 | same state at both sites along m: no null word; word with odd axis k has weight (1 - m_k^2)/2 | null 0; miss 9e-16; axis: 0.5, 0.5, 0; diagonal: 1/3 each |

## What it says
- The pair's four states can be read by site (two legs) or by axis (three legs). The two
  readings are complementary: a state with nothing shared among the axes (one word) is a
  fully shared bit between the sites. Nothing is unshared both ways.
- The null word (opposite on all three axes) is present in proportion to how far the two
  sites point apart: (1 - a.b)/4. It vanishes exactly when they point the same way.
- Two sites pointed the SAME way give Casey's pattern: three written words, null absent
  (the one-mark class of 12-19), unless they point along an axis (then two words). Equal
  thirds happen only along a diagonal of the three axes: the direction from which the
  axes look like the triangle.
## Reading (tier 2; one reading tried)
"Three written, null unwritten" (Casey 12-30) = an aligned pair. "The four-word shared
label" (12-19 unit) = a generic unshared pair seen by axis. One object, two directions.
## Not shown
- That ATG's cost is equal in the two directions. It is not: cost depends on state and
  direction (the null word costs nothing by axis and distance x 1 bit by site).
- Any link to a measured number. Standard algebra once step H is granted.
