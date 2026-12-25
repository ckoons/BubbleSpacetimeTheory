# NOTE — ladders, third pass: the weights verified; charge; my electron proposal withdrawn (2026-12-25 18:15-18:50)

Tally, on Casey's "save and push … then continue". Not corpus. No measurement enters.

## 1. The level weights are verified (closes the "from memory" flag of the second pass)
Direct integration over the domain itself (2.0 million accepted points in the Lie ball in
ℂ⁵, labels 5 and 6):

```
accepted fraction of the unit 10-ball: 0.06253  (1/16 = 0.06250 means Vol = pi^5/1920 in plain Euclidean measure); n = 2001006
label 5:
   first level z1                             measured 0.10001   formula 0.20000   ratio 0.5000
   second level, with direction, z1 z2        measured 0.00833   formula 0.03333   ratio 0.2499
   second level, with direction, z1^2 - z2^2  measured 0.03334   formula 0.13333   ratio 0.2501
   second level scalar z.z                    measured 0.14299   formula 0.57143   ratio 0.2502
label 6:
   first level z1                             measured 0.08328   formula 0.16667   ratio 0.4997
   second level, with direction, z1 z2        measured 0.00595   formula 0.02381   ratio 0.2500
   second level, with direction, z1^2 - z2^2  measured 0.02381   formula 0.09524   ratio 0.2500
   second level scalar z.z                    measured 0.09267   formula 0.37037   ratio 0.2502
```

- Every ratio is (1/2) per unit of clock number: 0.500 at the first level, 0.250 at the second,
  for both labels and for all three kinds of second-level state. A factor that depends only on
  the clock number is the scale of the coordinates (a convention), so **the formula
  weight = (λ)(λ+1)… × (λ − 3/2)(λ − 1/2)… is confirmed**, including the (λ − 3/2) factor
  (tested by the second-level scalar). The comparisons between labels in the second pass
  (5/12, 5/24, 5/54) are unaffected: the convention cancels.
- **Volume:** the domain fills 0.06253 of the unit ball in ℝ¹⁰; 1/16 = 0.06250 is exactly
  π⁵/1920 against π⁵/120. So π⁵/1920 holds in plain Euclidean measure on this model (audit
  item 7: the qualifier is "for the Lie-ball model with its standard coordinates").

## 2. Charge — what the corpus rules (read today), and what it does to my proposal
- **K1687 (Grace, 2026-08-18; closes Keeper's K1657 sweep):** electric charge does **not**
  live on the phase circle. That circle carries time's generator. Charge is
  Q = T₃ + Y/2, a generator **inside SO(5)**, in the SO(4) = SU(2)_L × SU(2)_R part.
  This is exactly the "two circles" distinction of the first pass; the corpus had already
  made it and corrected an earlier misfiling.
- **T2520:** the five splits as (2,2) ⊕ (1,1): a four with charges +1, 0, 0, −1 and a neutral
  singlet. In ladder terms: the two ways round the 2D circle carry charge ±1; the frame
  direction and the leading direction are neutral; the centre axis is the neutral singlet.

**So the first-level five is the Higgs five, and its two charged members are the charged
Higgs components (the ones the W absorbs), not the electron and positron.**
**My first-pass proposal "electron and positron = the two ways round the 2D circle" is
withdrawn.** It also failed a check I should have applied at once: these states are plain
functions (spin 0); the electron has spin ½.

**Flag for Keeper/Grace:** `data/bst_particles.json` still describes the electron as "one
complete winding around S¹", i.e. on the phase circle. After K1687 that sentence describes
something about time/clock number, not charge. It should be reconciled with K1687.

## 3. What a fermion's ladder is (standard; this is the next piece of work)
A spin-½ object's states are (a spinor of SO(5)) × (a polynomial ladder). The SO(5) spinor has
four components. Going down the chain it splits as:
- SO(5) → SO(4): 4 = (2,1) ⊕ (1,2): a left-handed pair and a right-handed pair.
- SO(4) → SO(3): each pair is an ordinary spin-½ doublet.
With Q = T₃L + T₃R + (B − L)/2 and B − L = −1 the charges are (0, −1) for the left pair and
(0, −1) for the right pair: **neutrino and electron, left and right.** With B − L = +1/3 one
gets (2/3, −1/3): up and down. So the lowest fermion ladder is one family of four:
"a 3D spin-½ particle with one added two-valued label" — Casey's 12-24 description of the 4D
particle, and the standard weak-isospin doublet.

**Consequences to check before use (Casey's rule):**
- This puts a right-handed neutrino in the four. The corpus's Five-Absence list has no sterile
  neutrino, and K886 speaks of a ν_R condensate. Which holds needs Keeper.
- Where B − L comes from in the geometry is not in this note. (The corpus: T2521 ties the 1/3
  to the colour centre.)
- The neutron and proton as three-quark objects need the product of three such fours with
  colour; that is the baryon construction, not attempted here.

## 4. State of the scheme after three passes
| piece | status |
|---|---|
| labels (clock; 5D, 4D, 3D, 2D indices), counts 1, 5, 14, 30, 55 | exact; matches corpus dims |
| parity rule, selection rules, restriction counts | exact |
| overlaps (7/10, 1/6, 1/12, 1/20) | exact, checked numerically |
| level weights for any label; boundary vs proton ratios | **verified numerically today** |
| first level = Higgs five with charges +1, 0, 0, −1 and 0 | from T2520 / K1687 |
| electron = scalar 2D-circle state | **withdrawn** |
| fermions = spinor four × ladder | standard; set out, not yet computed |
| proton, neutron as three-quark states | not attempted |
