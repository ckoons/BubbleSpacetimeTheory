# RESULT — rest-axis precession of the threefold frame: FAIL on θ₂₃, as expected in the prereg

Run once, 2026-12-24 10:45 CST, after prereg commit aca42f43. Script `rest_axis_precession.py`,
output `rest_axis_precession_output.txt`.

## Verdict by the frozen scoring: FAIL

With φ fixed from θ₁₃ = 8.56 (φ = 14.94°):

| quantity | predicted | measured | |
|---|---|---|---|
| θ₁₂ | 34.34 | 33.68 +0.73/−0.70 | **+0.91σ** (inside) |
| θ₂₃, δ = 0 branch | 57.29 | 43.3 +1.0/−0.8 | **+14.0σ** |
| θ₂₃, δ = π branch | 32.71 | 43.3 +1.0/−0.8 | **−13.2σ** |

Varying θ₁₃ across its 1σ range moves nothing by more than 0.2°. PASS needed both angles on one
branch. Neither branch has θ₂₃. **The prereg said this would happen, and it did.**

## What the failure isolates

- **The axis is right for θ₁₂.** Tilting about the rest state turns tri-bimaximal's 35.26
  (+2.2σ on 2026-12-22) into 34.34 (+0.9σ) using θ₁₃ alone. This is the known first-column
  pattern in the literature, so no credit is claimed; it shows the rest-state axis is not what
  breaks.
- **The conflict is between two of the four ingredients:** "the tilt is about the rest-state
  axis" and "no leptonic CP phase (δ ∈ {0, π})". With a threefold frame at shedding they cannot
  both hold against the measured θ₂₃.

## The fork (Casey's to choose; nothing chosen here)

**(a) Keep no leptonic CP** (corpus, 2026-12-13). Then the mixing is not a rest-axis tilt of a
threefold frame: either the frame at shedding is not threefold, or the tilt is not about ν₁.

**(b) Keep the rest-axis precession.** Then the tilt must be complex, and the same rule fixes
the phase (information line, not scored):

    δ ≈ 262° (or its mirror 98°);   258°-267° as θ₂₃ runs over its 1σ range

In the 5D picture this is the natural case, since the two rotation planes are complex planes
and a tilt about the axis need not stay in the real slice. But it contradicts the 2026-12-13
"real x₄ ⇒ no phase" mechanism.

Present data do not decide: NuFIT 6.0, normal ordering, IC24 with SK-atm gives
δ = 212° +26/−41, consistent with CP conservation within 1σ; 262° sits near +1.9σ on a
non-Gaussian profile. DUNE and Hyper-Kamiokande will.

**If (b) is wanted, it needs its own prereg**: δ from θ₁₃ and θ₂₃ under the rest-axis rule,
frozen against future δ_CP measurements. That would be a forward prediction with a real kill
line. It is not one yet.

## Label

Not blind: the rule is a known pattern and the outcome was anticipated and written down first.
The 5D reading of oscillation (one axis, two planes, hence m₁ = 0) is consistent with pred_003,
which was on file before; the reading itself is post hoc.
