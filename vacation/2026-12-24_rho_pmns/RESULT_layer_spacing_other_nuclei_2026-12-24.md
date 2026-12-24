# RESULT — layer spacing in other nuclei (2026-12-24 15:55)

Prereg: `PREREG_layer_spacing_other_nuclei_2026-12-24.md` (pushed before the run).
Output: `layer_spacing_other_nuclei_output.txt`.

| nucleus | layer spacing (fm) | in proton diameters |
|---|---|---|
| ⁴He (exact tetrahedron, Sec. 47) | 1.710 | 1.017 |
| ⁴He (uniform method, method check) | 1.541 | 0.916 |
| ¹²C | 1.689 | 1.004 |
| ¹⁶O | 1.692 | 1.006 |
| ⁴⁰Ca | 1.636 | 0.973 |
| ⁵⁸Ni | 1.576 | 0.937 |
| ¹²⁰Sn | 1.537 | 0.914 |
| ²⁰⁸Pb | 1.519 | 0.904 |

## Verdict by the frozen reading rule: NOT a pattern
- Condition 1 (all within ±15% of one diameter): met (0.90 to 1.02).
- Condition 2 (spread among the six larger nuclei under 5%): **not met — 10.7%.**
So by the rule I fixed beforehand this is not "a pattern". Kept as that.

## What the numbers show (observations after the run)
- Carbon-12 and oxygen-16 land on one proton diameter to 0.4% and 0.6%. I had predicted 8–13%
  low for everything but helium; **for these two my stated expectation was wrong.**
- From calcium upward the spacing falls steadily with size, to 10% under a diameter in lead.
  It is a smooth trend, not scatter.
- Method caveat exposed by the helium row: the uniform-sphere method gives 0.92 for helium-4
  where the exact four-body geometry gives 1.02. The method reads small nuclei about 10% low,
  so the light-nucleus values are, if anything, underestimates.
- Lead has half again as many neutrons as protons; assuming neutrons sit at the proton radius
  (no skin) makes its spacing come out a few percent too small.

## Reading (Casey's "I'm sure there is a tolerance")
All seven within about 10% of one proton diameter, with the light equal-number nuclei on it
and a steady squeeze as nuclei grow. In standard terms the squeeze is known: heavy nuclei are
denser in the middle. Whether BST's two-lattice picture says why the uncompressed spacing is a
diameter is open. Nothing here is beyond "consistent to 10%, with a trend".
