# PRE-REGISTRATION SKELETON — T-PMNS from the Dec 13 conformal projection

Frozen by Tally (Claude), 2026-12-23 ~18:05 CST, **before any projection angle is computed.**
Everything here is fixed now. **Two inputs are missing and only Casey can supply them
(Sec. 3). Any choice of those made after seeing a computed angle voids this prereg.**

## 1. The route (Casey, 2026-12-13, `vacation/2026-12-13_polar_records/`)

- Conformal Poincaré projection: **angles are preserved**, lengths scale by 1/z.
- **√m = 1/z**, so mass = height; mass ratios are vertical distances.
- Up/down slices each flat, meeting with a phase; CP = SO(2) holonomy.
- Endpoints close only at infinity.
- That note's own instruction: **"T-PMNS (blind): freeze the formula first."**

## 2. Frozen comparison data — NuFIT 6.0 NO, IC24+SK (as recorded 2026-12-22)

| angle | measured | sin² |
|---|---|---|
| θ₁₂ | 33.68 +0.73/−0.70 | 0.30753 |
| θ₁₃ | 8.56 ± 0.11 | 0.02215 |
| θ₂₃ | 43.3 +1.0/−0.8 | 0.47035 |

### Existing corpus forms, scored here against that data (so T-PMNS must beat or match them)

| corpus form | sin² | θ | vs measured |
|---|---|---|---|
| sin²θ₁₂ = 42/137 | 0.30657 | 33.62 | **−0.09σ** |
| sin²θ₁₃ = 1/45 | 0.02222 | 8.57 | **+0.12σ** |
| sin²θ₁₃ = 3/137 | 0.02190 | 8.51 | −0.46σ |
| sin²θ₂₃ = C₂/c₂ = 6/11 (T1932) | 0.54545 | 47.61 | **+4.31σ** |

**⚠ AUDIT FLAG for Keeper.** T1932's registry row records 6/11 = 0.5454 against "PDG 0.546,
deviation 0.10%." That is a **second-octant** value (θ₂₃ = 47.61). NuFIT 6.0 with IC24+SK
prefers the **first** octant at 43.3, against which 6/11 sits at **+4.31σ**. The octant is
still experimentally open, so this is not a kill — but T1932 is currently scored against a
value the newer global fit does not prefer, and it needs re-scoring. Same species as the
stale DESI line the 12-22 neutrino audit found.

**Bar for T-PMNS:** θ₁₂ and θ₁₃ are already matched at well under 1σ by existing forms. A
projection route that merely reproduces them adds nothing. **The discriminating target is
θ₂₃**, where the corpus form is in trouble and the octant is open.

## 3. THE TWO MISSING INPUTS — Casey only

The projection fixes **heights** (√m = 1/z) but an angle needs two coordinates. Specifically:

**(i) The horizontal placement rule.** What sets the horizontal coordinate of each of the
three mass points? Nothing in the Dec 13 note specifies it, and without it the figure has
three heights on an unspecified baseline — no angle is defined.

**(ii) The angle correspondence.** Given the figure, which angle is θ₁₂, which θ₁₃, which
θ₂₃? Candidates include: the angle between the lines from a common base point to heights i
and j; the angle subtended at height k by heights i and j; the angle between a mass-line and
the vertical; between a mass-line and the boundary; or the closure angle at infinity. Also
whether the match is on θ or on sin²θ.

**I am deliberately not choosing either.** Picking the horizontal rule or the angle reading
after seeing which one lands is fitting, and with this many degrees of freedom it would land.
The two inputs must be written into Sec. 3 of this file, dated, before any computation.

## 4. Frozen kill lines (fixed now, independent of Sec. 3)

Once the two inputs arrive, the computation runs once, and:

- **PASS** requires all three angles within 2σ of Sec. 2's measured values, with **θ₂₃ inside
  its stated window** — the discriminating one.
- **FAIL** if any angle is beyond 3σ.
- **NON-DISCRIMINATING** if the route reproduces only θ₁₂ and θ₁₃ to the precision existing
  corpus forms already achieve, and says nothing new about θ₂₃.
- **VOID** if the horizontal rule or the angle correspondence is chosen or adjusted after any
  angle has been computed, or if more than one reading is tried and the best is reported.
  **One reading, one shot.** If several readings are to be compared, the full candidate list
  goes in Sec. 3 first and the look-elsewhere factor is reported with the result.
- **Prior failure on record:** the 2026-12-22 target-innocent PMNS attempt (twist + cube
  diagonal) produced tri-bimaximal mixing, excluded since Daya Bay 2012 (θ₁₃ at −78σ). That
  route is dead and is not to be re-walked.

## 5. What happens next

Nothing, until Sec. 3 is filled. The data, the comparison bar, the kill lines and the void
conditions are frozen as of this commit, so when the two inputs arrive the computation is a
single pass with no remaining freedom.

---

## Sec. 3 — PARTIAL FILL, 2026-12-24 10:13 CST (Casey), recorded BEFORE any angle is computed

**Casey, on input (i), the horizontal placement:** *"Can we use the Frobenius vertexes?"*

Recorded as the placement rule, subject to his confirmation of the details below: **the three
mass points sit at the three vertices of the base Farey triangle (0/1, 1/1, 1/0)** — the flat
Frobenius triangle of 2026-12-21 16:45, whose corners touch the commitment circle 120° apart in
the Klein picture (`vacation/2026-12-21_horn_geometry/DIV5_five_pages_v1.md`, page 2). Seats
already on record there: 0/1 = the port (electron, inner point); 1/0 = ∞ = the cusp (proton,
outer contact); 1/1 = the first deposit.

**What this does NOT yet fix (still Casey's, still before computation):**

- **(i-a) Which neutrino mass state sits at which vertex.** Six assignments.
- **(i-b) Which masses set the heights** (√m = 1/z): the measured splittings with m₁ = 0, or
  BST's own masses (m₃ is at −3.9σ, so using them would test two things at once).
- **(ii) Which angle is which mixing angle** — unchanged from Sec. 3 above.

**Two facts stated now so they cannot be discovered conveniently later:**

1. **The triangle alone carries no mixing angle.** An ideal triangle is rigid: its hyperbolic
   angles are all 0, and in the symmetric Klein picture its Euclidean angles are all 60°. Any
   prediction must come from how the heights break the threefold symmetry.
2. **The unbroken threefold placement is the dead route.** Three seats 120° apart, treated
   equally, is how tri-bimaximal mixing arises — the 2026-12-22 failure (θ₁₃ at −78σ). If the
   height rule does not break the symmetry, the result is TBM again and counts as a re-walk.

**Alternative Casey may authorize instead of choosing:** freeze the *whole* family here — the
six assignments times a listed set of angle readings — and run all of them once, reporting the
look-elsewhere factor with the result, as Sec. 4's VOID clause permits. That is honest but
weaker: with N readings, one landing within 2σ on three angles is worth correspondingly less.
