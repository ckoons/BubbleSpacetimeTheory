# SPEC v1 (DRAFT for Casey's approval): generation records as 4-coordinate polar vectors
Casey & Claude, 2026-12-13. Nothing here is computed beyond identities already established. The assignment must be approved BEFORE any test.

## 1. The record (one per sector: charged leptons, down quarks, up quarks)
X = (a_R, a_G, a_B ; x₄), plus a sign s.
- a_R, a_G, a_B = √m of (light, middle, heavy), placed on the red, green and blue substrate axes (120° apart), ordered by frequency (Casey, 2026-12-11; matches the lepton orientation δ = +2/9).
- Split a into a∥ (the component along (1,1,1)/√3, the "time-like" axis) and a⊥ (the 2-plane).
- Polar form: a⊥ = |a⊥| · e^{iδ}. δ = the sector's phase in the R/G/B frame (measured 2026-12-11: leptons 12.73° = 2/9 rad; down 6.31°; up 4.26°).
- x₄ = the 4th coordinate (the "checksum" / offset from the visible slice).
- s = ±1, the winding direction (matter/antimatter; the Šilov ℤ₂ half-turn on left-handed records; z6_lock_check.py).
- Quadratic form, signature (3,1): q(X) = |a⊥|² + x₄² − a∥².

## 2. The commitment rule: every record is NULL (a record is a contact), q(X) = 0
This DEFINES x₄: x₄² = a∥² − |a⊥|². It is a re-expression of the masses, NOT a prediction:
- Leptons: x₄ = 0, i.e. on the visible slice. This IS Koide's Q = 2/3 (45°).
- Quarks: x₄² < 0, so x₄ = i·v: rotated by i into the next dimension, off the visible slice, never recorded alone.
  This fits Casey's "rotate by i = 90° into the next dimension" and confinement-as-checksum.
  v/a∥ = √(ρ² − 1) = 1/sinh(d), where ρ is the Klein radius and d the depth of the dual geodesic (2026-12-11): down 0.441, up 0.740.
- Composite families (Λ baryons): x₄ real and ≠ 0 (inside the cone; the bulk).

Classification restated: committed single records (leptons) have x₄ = 0; 1D records (quarks) have imaginary x₄; composites have real x₄.

## 3. Consistency checks (cheap; all must pass before step 4)
- C1: the record form reproduces the ℤ₆ lock. Already PASSED (z6_lock_check.py).
- C2: leptons x₄ = 0 within measurement (|x₄|/a∥ < 10⁻²). Expected to pass (Koide holds to 10⁻⁵).
- C3: a quark-sector composite that commits (a colour singlet built from up and down records) must have real or zero x₄. Formula: the sum of the constituents' imaginary x₄ must cancel. THIS NEEDS A STATED COMBINATION RULE (open, Sec. 5).

## 4. The test it must face (ONE primary observable, to be chosen by Casey BEFORE computing)
Candidate primaries (pick one; the others become secondary, reported but not counted):
- (a) CP violation from the imaginary 4th coordinates: the CKM phase (or J) as a function of v_u and v_d alone. The natural idea: the phase arises only because quarks are i-rotated, which explains why leptons (x₄ = 0) show no CKM-type phase. A formula is needed (open).
- (b) The Cabibbo angle as the angle between the up and down records on the boundary sphere S² of hyperbolic 3-space, using the (3,1) form with x₄ = i·v.
- (c) The unitarity-triangle deficit (angle sum < 180°) from the hyperbolic-3-space triangle formed by the lepton, down and up records (the ρ̄ tension).
Discipline:
- Choose ONE.
- State its formula in writing before any number is computed.
- Pass bar: within the measurement's 2σ.
- Every secondary is reported with no selection.

## 5. Open items in the assignment (Casey to confirm or correct)
1. Is the √mass the right magnitude for a record's axis components, or should the magnitude be the mass itself (the energy debt), or the reversal rate?
2. Does the 4th coordinate belong to the SECTOR record (as above), or does each generation have its own x₄?
3. Combination rule for C3: when quarks combine into a committed hadron, how do their imaginary x₄ cancel (sum? product of phases?)?
4. Which primary observable (Sec. 4)?
