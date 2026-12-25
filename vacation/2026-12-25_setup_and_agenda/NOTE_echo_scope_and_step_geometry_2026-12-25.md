# NOTE — scope of the echoes; step geometry for the rest (2026-12-25 11:42-12:00)

Tally with Casey. Not corpus. Nothing computed here beyond numbers already in the 12-24 files.

## Casey's statements (verbatim)
- 11:42: "Can we begin to prove/show the first and second echo account for most of the errors?"
- 11:53: "For the proton it fits and makes sense. The rest are step geometry. I don't know but
  let's 'simplify' our approach. Protons commit and have a boundary echo, the other errors are
  3D and steps away from the boundary, much like the interior of 2D is a 'flat' plane with
  rationals deciding momenta; the 3D is a Lorentzian sphere with hyperbolic properties near
  the upper and lower boundary and 'flat' in between. Here a number probably 6 decimal places
  near a rational sets momentum and position is perhaps independent until near the boundary.
  Make sense?"

## Status of the 11:42 proposal
A census test was designed (all D/I rows with a real residual; hit = within 15% of
α/(2√2) or α²/(2√2); chance rate ~5%; "most" = more than half) and **not frozen, not run**:
Casey narrowed the claim at 11:53 before any row was looked at. No residual in the constants
file has been computed for this purpose. The data are still unlooked-at.

## The simplified position (Casey 11:53), against what is already on file
| claim | what we have | verdict so far |
|---|---|---|
| The echo belongs to committed objects (the proton) | m_p/m_e: α²/(2√2) then −(8/π²)α⁴, +0.3 to +0.7σ (12-21, frozen) | stands; one case |
| Other errors are whole "steps" from the boundary | bridge: −6.10 ± 0.21 α² | fits (one case, post hoc) |
| | Higgs field strength: +8.63 α²; minus the two proton echoes it must carry (m_p enters squared: 2 × 0.3535) = **+7.92**; measured to ±0.005 | near 8 but **not** a whole number at its precision (16σ from 8) |
| | neutron-proton difference: +1.24% ≈ 1.7 α; g_A: +0.34 α; electron spin angle: −0.21 α | first order in α, not steps of α² |
| 3D flat in the middle, hyperbolic near the boundaries | layer spacing: 1.00-1.02 proton diameters in ⁴He, ¹²C, ¹⁶O; steady squeeze to 0.90 in ²⁰⁸Pb (12-24) | same shape; the squeeze has a standard explanation too |
| A rational to about six decimals sets momentum | corpus rows that are pure rationals match measurement at about 10⁻³, not 10⁻⁶ | **unclear what is meant; asked** |

## Tally's reading
- Narrowing the echo to committed objects is the conservative move and removes a claim that
  already looked unlikely (2 of 6 known residuals).
- "Steps" is supported by one number. The Higgs field strength is the natural second case and
  it is close to, but measurably not, a whole number once the proton's echoes are taken out.
  Recorded as a tension, not fitted.
- Three of the known residuals are first order in α. Neither echoes nor α² steps cover them.
  If "hyperbolic near the boundary" is to cover them it needs a form.

## Proposed method for the residuals (for Casey's decision)
Split the constants file once, at random, with the seed committed before looking: half A to
explore freely (what the residuals look like in units of α and α²; whether rational rows
behave differently), half B untouched. Any pattern found in A is frozen and tested once on B.
This keeps one clean test available instead of spending all the data on a first look.

---

## Addendum 12:20 — "a mathematical representation" of 3D objects as projections of 2D objects

Casey 12:11 (verbatim): *"I understand experimental data, I was thinking if 3D objects are
projections of 2D objects besides the proton, we might/should find a mathematical
representation."*

So the "polynomial for each object" is not a fit to residuals. It is the function that
represents the object. **That representation exists and is classical** (standard harmonic
analysis; nothing here is new or fitted):

**The chain.** The levels are the nested spheres S¹ ⊂ S² ⊂ S³ ⊂ S⁴ (rotation groups
SO(2) ⊂ SO(3) ⊂ SO(4) ⊂ SO(5); thread Sec. 28). A mode on the circle is a whole-number
winding k. Lifting it one level (induction; "projection up" in Casey's sense) gives exactly
the modes on the 2-sphere with that winding: one for each ℓ ≥ |k|, and each is a **polynomial**
in the height on the sphere (Legendre). Lifting again gives polynomials on the 3-sphere, then
on the 4-sphere (Gegenbauer). An object at the top is labelled by a ladder of whole numbers
k ≤ ℓ ≤ n ≤ p, one per level, and its function is the product of one polynomial per level.
The rule k ≤ ℓ ≤ n ≤ p is Frobenius reciprocity: it says which lower objects can appear inside
which higher ones.

| level | sphere | polynomial family | index (n−2)/2 | spread-out object's projection on an axis |
|---|---|---|---|---|
| 2D | circle S¹ | Chebyshev (cos kθ) | 0 | 2/π = 0.6366 |
| 3D | S² | Legendre | 1/2 | 1/2 |
| 4D | S³ | Gegenbauer, index 1 (hydrogen's shells, corpus R5) | 1 | 4/(3π) = 0.4244 |
| 5D | S⁴ | Gegenbauer, index 3/2 | 3/2 | 3/8 |

**Two observations (standard facts, flagged because they touch earlier work):**
- The index of the boundary's 4-sphere is **3/2 = (5 − 2)/2**, the same (n − 2)/2 that gave
  tr(L_e | V₁₂) = 3/2 (12-23). Same n = 5, same count (half the directions transverse to the
  chosen axis). So "the trace that keeps appearing" is the index of the boundary sphere's own
  polynomials. An identity of the structure, not a coincidence of numbers.
- The corpus's g_A derivation (March) is one entry of the last column: it used the circle's
  2/π (times two). The column shows what the same projection is at each level: 2/π, 1/2,
  4/(3π), 3/8. Which level the decay samples is exactly the kind of choice Casey's rule says
  must be shown, not assumed.

**What this gives that fitting cannot:** the coefficients (overlaps between a lower object and
a higher one) are fixed numbers, computable in closed form, with no data in them. A
"polynomial for each object" then means: assign the object its ladder (k, ℓ, n, p) from the
corpus's labels, write its function, and read off projections and selection rules.

**Not done:** assigning ladders to the electron, proton, neutron, neutrino. Needs the corpus's
labels checked first (K1953: electron k = 1; proton the first bulk state) and Casey's ruling on
which level each lives at (12-24: proton and electron at the 2D/3D boundary; neutrino at 4D).

**Prior ground in the corpus (found after writing the above; 102 notes mention these
polynomials).** The corpus already uses this machinery in places: K1320 (a flavour ladder
derived two ways, one via Gegenbauer); K1929 (Fock's hydrogen carried through the compact
boundary; the minimal representation is hydrogen in four space dimensions); and, most to the
point, an open item on **"holographic operators" from the 5-dimensional domain to the
4-dimensional one, with Gegenbauer coefficients** (Kobayashi–Pevzner; Labriet), marked as
owing a parameter from Grace and a build from Elie. That item is the rigorous form of Casey's
"projection between dimensions" at the level of the whole domain, not just its boundary
spheres. So the representation Casey asks for is partly in hand and partly a queued task; what
is new today is only putting the ladder, the table of projection factors, and the 3/2 identity
side by side.
