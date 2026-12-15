# RESULT: PPN γ lattice (PREREG_gamma_lattice_2026-12-15.md + Amendment A1)
*Run 2026-12-15 ~11:50 CST. Code: gamma_lattice.c. Raw output: gamma_lattice_seed1.txt, gamma_lattice_seed2.txt, gamma_lattice_check_kl1.txt.*

## Normalization
Finite J = 48 leaves the random field slightly anisotropic along the path: measured ⟨g_x²⟩ = 0.476 (seed 1) and 0.557 (seed 2) versus 0.5 ideal. All "normalized" values divide by ⟨g_x²⟩/0.5 (0.952, 1.114). Raw numbers are in the output files.

## Results vs the frozen key
**1. Control R0 (no orientation effect): PASS (lattice unbiased).**
- Space half, weak field (ε = 0.001), normalized: 0.997 ε (seed 1), 0.997 ε (seed 2). Expected: exactly ε (isotropic area 2ε, √ projection to the path).
- So C = 1.00 → γ = 0 reading (0.875″), as pre-registered for "space half only".
- Fastest path = straight path at ε = 0.001 (identical to 4 digits). Weaving through ripple valleys appears only at larger amplitude (ε ≥ 0.004), where it lowers the space half (to ~0.77 ε at ε = 0.008). The solar case (ε ~ 2×10⁻⁶) is deep in the no-weaving regime.

**2. R1 (delay ∝ |Δθ|): FAIL on shape and size.**
- Clock rate ∝ ε^(−1/2) relative to ε (e_c/ε: 6.6, 4.5, 3.1, 1.9 as ε doubles: ratio ≈ √2 per step) → deflection ∝ b^(−1/2), not 1/b.
- Size 2–30 × ε. Ruled out, as pre-registered.

**3. R2 (delay ∝ Δθ², projection loss): PASS on shape; size set by kℓ.**
- Clock rate ∝ ε (e_c/ε constant in ε) → deflection ∝ 1/b. Shape passes.
- Size: e_c/ε ≈ (kℓ)², as declared in A1. Straight path, normalized: kℓ = 0.196 → 0.037; 0.393 → 0.145; 0.785 → 0.56; 1.000 → 0.89 (finite-difference reduction ~6% at kℓ = 1).
- Therefore **C = 1 + (kℓ)² (to within finite-difference corrections), γ_eff = (kℓ)².**
- **γ = 1 ⇔ kℓ ≈ 1 (≈ 1.05 including the finite-difference correction): hole spacing ℓ ≈ λ/2π, one hole per radian of ripple phase.**
- At kℓ = 1 (check run, seed 1): C = 1.80 raw = 1.89 normalized at ε = 0.001.
- Artifact (stated, not hidden): fastest-path values at ℓ = 2 are invalid. The stencil's unit edges let the path take 1-cell hops, so it reproduces ℓ = 1. Straight-path values at ℓ = 2 are valid, and in the weak field fastest = straight.

## What this shows, and what it does not
- **Shown (construction, weak field):** with the deficit's area 2ε carried by isotropic ripples, the path stretch is exactly ε. The fastest path does not escape it. The reorientation clock (R2) has GR's 1/b shape. R1 is ruled out.
- **Newton pins kℓ.** The clock half must equal Kepler's ε, so kℓ is not free once R2 is the clock: kℓ ≈ 1. Given that, C = 2 → **1.75″, γ = 1.**
- **Not bankable yet.** γ = 1 here rests on two inputs BST must supply independently:
  1. the native area deficit is 2ε (the √ projection, k = 2; DEF open item 13);
  2. the reorientation clock IS the Newtonian clock, i.e. hole spacing ℓ ≈ λ/2π. This is a new structural prediction: one hole per radian of boundary ripple.
- **Observation for later (not pre-registered):** at larger amplitude the fastest path weaves and the space half drops below ε, so C < 2. If the ripple picture holds into strong fields, it predicts departures from GR there. Not tested; recorded only.
- β (perihelion) untouched.

## Casey 11:45 (arrived during the run)
"Assume the 'sea' of the boundary bends near matter and the height of boundary waves can sum to a new area."
- This is the model as run: the new area is the sum over the ripple heights (excess area ⟨|∇h|²⟩/2).
- A smooth large-scale bend adds area only as its slope², which falls off like 1/r⁴. In the weak field it is negligible next to the ripple sum. It would matter in strong fields, the same regime as the weaving observation above.
