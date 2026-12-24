# PREREG — T-PMNS, frozen family. Committed BEFORE any reading is evaluated.

Tally (Claude) + Casey, 2026-12-24 10:25 CST. Completes Sec. 3 of
`vacation/2026-12-23_linear_algebra_on_DIV5/PREREG_T_PMNS_SKELETON_awaiting_two_inputs_2026-12-23.md`.
Data, comparison bar and void conditions of that skeleton stand.

## 1. Casey's inputs (10:13 and 10:20)

- Placement: **the Frobenius vertices** — the base Farey triangle 0/1, 1/1, 1/0.
- Seats: *"use your neutrino state seats."* Delegated to Tally; fixed in Sec. 2.
- Heights: *"use your suggested heights"* — measured splittings with m₁ = 0.
- Angle: *"you can try all — isn't it theta 23."* So: **the whole family is run once, and the
  target is θ₂₃**, the one discriminating angle (43.3 +1.0/−0.8, NuFIT 6.0 NO IC24+SK).

## 2. The figure (all choices made here, before computing)

Upper half-plane. Vertices on the boundary: A = 0 (0/1, the port), B = 1 (1/1, first deposit),
C = ∞ (1/0, the cusp). Height rule z = 1/√m (Casey, 2026-12-13).

- **ν₁ sits at the cusp C.** Not a choice: m₁ = 0 gives z = ∞, and C is the only vertex there.
- ν₂ and ν₃ sit over A and B. Both orders are in the family (S1: ν₂ over A; S2: ν₃ over A).
- Masses: m₂ = √(7.49e-5) eV, m₃ = √(2.534e-3) eV. Only the ratio enters: z₂/z₃ = √(m₃/m₂).
- **Lines to closure are the verticals** (geodesics to the cusp), as on 2026-12-13: "endpoints
  close only at infinity; heavier particles mean longer lines to closure."
- **A unit is needed and none was specified.** The vertex spacing AB = 1 fixes the horizontal
  scale, so absolute heights matter. Three units are in the family: U_a: z₃ = 1; U_b: z₂ = 1;
  U_c: √(z₂z₃) = 1. This is a real freedom and is counted.

## 3. The readings (each an angle in 0-90 degrees)

| id | reading | depends on |
|---|---|---|
| R1 | inclination of the straight chord P₂P₃ to the boundary | unit |
| R2 | complement of R1 (chord against the closure line) | unit |
| R3 | at the lower point P₃: angle between the geodesic to P₂ and the closure line | unit |
| R4 | same angle at the upper point P₂ | unit |
| R5 | elevation of a mass point seen from the other boundary vertex, atan(z/1) | unit, which point |
| R8 | angle of parallelism Π(d) = 2·atan(e^{−d}) for the hyperbolic distance d(P₂,P₃) | unit |
| R9 | atan(z₃/z₂), the angle of the height ratio | nothing |
| R10 | angle of parallelism for the vertical separation, 2·atan(z₃/z₂) | nothing |

R1-R4 and R8 are mirror-symmetric under S1↔S2, so the seat order does not multiply them.
R5 at a unit-height point is 45° by definition, carries no mass information, and is **excluded
from the count in advance**. Angles above 90° are folded to their supplement.

**Count: R1-R4 and R8 in three units = 15; R5 with four non-trivial values = 4; R9, R10 = 2.
N = 21 readings.**

## 4. Scoring, fixed now

- Window for a hit: within 2σ of θ₂₃, i.e. **41.7 to 45.3**. Width 3.6 of 90.
- **Expected chance hits ≈ 21 × 3.6/90 ≈ 0.84.** So:
  - **0 hits: FAIL** — the projection as specified does not carry θ₂₃.
  - **1 hit: NO EVIDENCE** — that is the chance expectation. The hitting reading is recorded
    as a candidate only.
  - **2 hits: weak, post hoc.** 3 or more: worth a note, still post hoc.
- θ₁₂ and θ₁₃ are printed for every reading **for information only**; existing corpus forms
  already match them, so nothing is claimed from those columns.
- No reading, unit or seat is added after this commit. Uncertainty in the splittings moves
  every reading by well under the window width and is ignored.

## 5. Disclosure

While designing the table I evaluated two readings in my head: atan(z₃/z₂) (R9, about 22.6)
and R5 in unit U_c for the lower point (about 32.8). Both are far from the θ₂₃ window; the
second is near θ₁₂, which is not the target. No other reading has been evaluated.

## 6. Honest ceiling

With one dimensionless input (m₃/m₂) and 21 readings, **this test cannot produce strong
evidence**; it can produce a clean negative or a candidate. Stated before running.
