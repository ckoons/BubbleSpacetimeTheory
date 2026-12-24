# PREREG — the full neutrino package: every mixing angle and the phase from one mass ratio

Casey + Tally (Claude), 2026-12-24 12:05 CST. Forward predictions. Supersedes the "δ as a
function of θ₂₃" form of `PREREG_delta_CP_from_rest_axis_precession_2026-12-24.md` by fixing
θ₂₃ itself; that file's P1 (θ₁₂) stands unchanged.

## 1. Casey's statements, 12:02 (verbatim)

1. On θ₂₃: *"I'd say the light cone with a 45 degree angle. This value is 2D and 4D at least."*
2. On why the same 3/2 appears twice: *"Neutrons decay and commit, neutrinos inherit the number
   but don't commit. The unanchoring removes the boundary value alpha. The mass ratios are
   'balance' for the neutrino where the single point 3D and 4D absorb 4D's mass to balance
   spin."*
3. On the absolute scale: *"Absolute mass for commitments is based on m_e and the m_p/m_e ratio
   shows this. Neutrinos are topological insulation that carries the 3D, 4D, 5D spheres and
   probably ground the Higgs mass for example."*

Tally's reading of (2), to be corrected by Casey if wrong: **one rule, two ratios.** The
alignment cost is tr(L_e | V₁₂) = 3/2 times the ratio available to the object. A committing
object meets the boundary, so its ratio is the boundary's, α. An object that never commits has
no boundary value, so its ratio is its own internal balance, m₂/m₃. The clause about "the single
point 3D and 4D absorb 4D's mass to balance spin" is recorded verbatim and **not interpreted**.

## 2. The rules (each dated; none new mathematics)

| step | rule | source |
|---|---|---|
| base frame | faces spread evenly over the 3, 2, 1 dimensions above the 2D floor (tri-bimaximal) | Casey 12-21 / 12-24; construction C2 is Tally's |
| axis | precession about the massless rest state ν₁ | Casey 12-13, 12-24 |
| tilt size | sin φ = (3/2)·(m₂/m₃) | post hoc 11:34; reading 3/2 = tr(L_e \| V₁₂) |
| tilt phase | a pure quarter turn, δ = 270° — the only complex tilt that leaves θ₂₃ at exactly 45° | Casey 12:02 (θ₂₃ = 45°, the light cone) + Casey 11:05 (the tilt is complex) |

Under a rest-axis tilt, θ₂₃ = 45° exactly **if and only if** cos δ = 0. So Casey's 45° and his
complex tilt together fix the phase: δ = 270° or 90°, and 90° is already disfavoured.

## 3. Predictions — one input, m₂/m₃ = √(Δm²₂₁/Δm²₃₁), normal ordering, m₁ = 0

| quantity | predicted | measured (NuFIT 6.0 NO, IC24+SK) | today |
|---|---|---|---|
| θ₁₃ | **8.563°** | 8.56 ± 0.11 | +0.02σ |
| θ₁₂ | **34.34°** (sin² = 0.3182) | 33.68 +0.73/−0.70; JUNO sin² = 0.3092 ± 0.0087 | +0.90σ; +1.04σ |
| θ₂₃ | **45° exactly** | 43.3 +1.0/−0.8 | +1.70σ |
| δ | **270° exactly** | 212 +26/−41 | +2.2σ (non-Gaussian) |

Jarlskog invariant J = −0.0339, the maximum these angles allow.

**Honest reading of today's column:** nothing is excluded, but three of four sit on the same
side by 1-2σ. The package is under mild pressure already, which is what makes it testable.

## 4. Kill lines

- **θ₁₃:** combination sin θ₁₃/√(Δm²₂₁/Δm²₃₁) known to ≤ 0.7% and more than 3σ from 0.86603.
- **θ₁₂:** sin²θ₁₂ known to ≤ 0.003 and more than 3σ from 0.3182 (JUNO).
- **θ₂₃:** known to ≤ 0.5° and more than 3σ from 45° — in either octant.
- **δ:** known to ≤ 15° and more than 3σ from 270°; or CP conservation established.
- **Any one failing fails the package**, since each rule feeds the next. Inverted ordering or
  m₁ ≠ 0 fails all of it.

## 5. Originality — stated in the prereg so it travels with the numbers

- θ₂₃ = 45° with δ = ±90° is the long-known **μ-τ reflection** pattern.
- First-column tri-bimaximal (TM1) with normal ordering, m₁ = 0, θ₂₃ ≈ 45°, δ ≈ −90° is the
  prediction set of King's **Littlest Seesaw** (2015 onward).
- sin θ₁₃ ≈ 0.865·m₂/m₃ is in arXiv:2609.09262 (September 2026).

**A pass would not distinguish BST from those models.** What BST contributes is one chain of
reasons: an object that cannot commit, precessing in 5D about its massless rest state; faces
standing above the 2D floor; a tilt whose size is the Peirce trace times the object's own
ratio; and a 45° that Casey reads as the light cone. Those reasons are tested only indirectly,
through the neutron prediction that shares the trace (3α/2, BL3).

## 6. A structural note on the 45°, flagged as Tally's

In the algebra the 45° is not a choice of units. The primitive idempotents c± = (e₀ ± v)/2 are
null vectors of the Lorentz form (det = 0): they lie on the light cone of the (1,1) causal core
⟨e₀, v⟩ (T2511), exactly midway between the identity direction and the frame axis. A state
spread evenly over two faces has the same shape. That is one concrete sense in which the 45° is
"2D". Whether it is the sense Casey means, and what the 4D instance is, is his to say.

---

## ADDENDUM 12:06 — Casey on the 4D instance of the 45°

Casey: *"4D splits (3,1) spacetime and 5D (4,1) spacetime."*

Matches the algebra as banked: V = ℝe₀ ⊕ ℝ⁴ carries the Lorentz form of signature (1,4), the
5D case; removing the frame axis v leaves e₀ ⊕ V₁₂ of signature (1,3), ordinary spacetime
(T2545); the causal core ⟨e₀, v⟩ is (1,1) (T2511). Each contains e₀ and has its light cone at
45° to it. **Note for later, not resolved here:** this (3,1) slice is v⊥. The 4D sphere used
at 11:15-11:24 ("every direction paired, no axis") was the Euclidean slice e₀⊥. They are two
different 4D slices of the same 5D. Predictions and kill lines unchanged.

---

## ADDENDUM 12:12 — Casey: which 4D, and the (3,1) check

Casey, 12:09: *"Try 3,1 it should work too. I think it's the 4D pure space because it 'wobbles'
in 3D and 5D and is spin stabilized in 4D."*

**Recorded:** the heaviest state sits on the purely spatial 4D slice (e₀⊥). Reason given: odd
dimensions have an axis and so wobble; in 4D both planes turn and nothing is left to wobble.
Tally's reading, flagged: a 4D double rotation with equal turning in both planes has no
distinguished axis at all, and "equal in both" is what θ₂₃ = 45° says about ν₃'s two faces.

**The (3,1) check (run 12:10, a consistency check, not a test):**

- The 45° works in every Lorentzian slice. In (1,1), (3,1) and (4,1) the primitive idempotent
  (e₀ + u)/2 is null and sits at exactly 45° to e₀.
- (3,1) = e₀ ⊕ V₁₂ is itself a rank-2 spin factor: the 2×2 complex Hermitian matrices. Its
  idempotents are the projectors onto spin-½ states and the unit sphere of V₁₂ is the Bloch
  sphere. Standard mathematics.
- **One thing does not carry over: the trace.** On the middle Peirce stratum it is (n − 2)/2:
  **1 in (3,1), 3/2 in (4,1).** With 1 the tilt rule gives θ₁₃ = 5.7°, against 8.56 ± 0.11.

**Post hoc remark, same status as the tilt rule it rests on:** read backwards, the measured
tilt coefficient 1.5135 ± 0.022 gives n = 2 + 2 × coefficient = **5.03 ± 0.04**. The (3,1)
value and the six-dimensional value are each more than 20σ away. If the tilt rule is real, the
neutrino's tilt counts the five dimensions. Predictions and kill lines unchanged.
