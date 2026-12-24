# PREREG — leptonic CP phase and θ₁₂ from a complex rest-axis precession

Casey + Tally (Claude), 2026-12-24 11:10 CST. A forward prediction against future data.

## 0. Label, first

**Not blind in the number, forward in the test.** The value δ ≈ 262° was computed at 10:45 as an
unscored information line of `RESULT_rest_axis_precession_PMNS_2026-12-24.md`, before this
file. What makes this a prediction is that the deciding measurements do not exist yet.

## 1. Casey's choice at the fork (11:05)

> "The tilt oscillations 'are' complex. That's how 'mass' is different, it's not simple 3D."

So branch (b): the precession about the rest-state axis is kept, and the tilt is complex. In
the 5D picture (one axis ν₁ with m₁ = 0, two complex planes for ν₂ and ν₃) the tilt is a
rotation of ℂ² and carries a phase.

**This supersedes the 2026-12-13 position "no leptonic CP, δ ∈ {0, π}" (real x₄ ⇒ no phase).**
The corpus also carries rows reading δ near 180° as agreeing with NuFIT. Those are now in
conflict with this prereg. **For Keeper: the two cannot both stand; this file does not edit
the corpus rows.**

## 2. The rule (unchanged from the 10:40 prereg, phase now allowed)

    U = U_TBM · U₂₃(φ, δ)       ν₁ column fixed; (ν₂, ν₃) mixed by angle φ with phase δ

Two inputs, θ₁₃ and θ₂₃. Two outputs:

**(P1) θ₁₂ from θ₁₃ alone:**  sin²θ₁₂ = (1 − 3 sin²θ₁₃) / (3 cos²θ₁₃)

    with sin²θ₁₃ = 0.02215:   sin²θ₁₂ = 0.3182   (θ₁₂ = 34.34°)

**(P2) δ from θ₁₃ and θ₂₃** (the function is what is frozen, evaluated numerically by
`rest_axis_precession.py`):

    with θ₂₃ = 43.3:   |cos δ| = 0.143,   δ = 262° or 98°
    θ₂₃ = 42.5 → 258° / 102°;   θ₂₃ = 44.3 → 267° / 93°;   θ₂₃ = 45 exactly → 270° / 90°

The rule fixes cos δ, not the sign of sin δ, so it gives a pair. **98° is already disfavoured
for normal ordering by current fits (NuFIT 6.0 NO, IC24 with SK-atm: 212° +26/−41), so the
live value is 262°.** Recorded as a pair so the choice is visibly made by data, not by me.
Implied Jarlskog invariant J ≈ −0.033, close to its maximum.

## 3. Kill lines

- **P1 (JUNO).** FAIL if a measurement of sin²θ₁₂ with uncertainty ≤ 0.003 lies more than 3σ
  from 0.3182 (re-evaluated with the then-current θ₁₃, which moves it by under 0.001).
  Today: 33.68 +0.73/−0.70, the prediction sits at +0.91σ.
- **P2 (DUNE, Hyper-Kamiokande, T2K+NOvA).** FAIL if, once δ_CP is measured with uncertainty
  ≤ 15°, the rule's value for the then-current θ₂₃ lies outside the 3σ range; in particular
  FAIL if CP conservation (δ = 0 or 180°) is established.
- **Ordering.** The rule assumes normal ordering with m₁ = 0. Inverted ordering established
  ⟹ the whole picture fails, not only this file.

## 4. An internal conflict this exposes, stated now

P1 gives sin²θ₁₂ = 0.3182. The corpus form is **42/137 = 0.3066**. They differ by 0.012 — four
times JUNO's target precision. **They cannot both be right, and JUNO separates them.** Today's
data sit between (0.3075) and favour neither. Which of the two BST carries forward is Casey's
and Keeper's decision; this prereg records that the rest-axis picture predicts the larger one.

## 5. What is and is not claimed

The pattern (a tri-bimaximal matrix rotated about its first column) is known in the
literature, and so are these sum rules. Nothing here is new mathematics. What BST adds is a
reason for the pattern: an uncommittable object precessing in 5D about its massless rest state,
with the faces set 120° apart at shedding. The prediction tests that reason.

---

## ADDENDUM 11:20 — base frame and the sphere chain

Casey's later description of the faces (the 3D, 4D, 5D spheres seen through precession)
reproduces this prereg's threefold base frame exactly under construction C2 of
`PREREG_sphere_chain_base_frame_2026-12-24.md` (spread evenly over 3, 2, 1 faces, the
dimensions above the 2D floor), and fails under the literal reading C1. **C2 is therefore an
assumption of this prereg.** Predictions and kill lines unchanged.
