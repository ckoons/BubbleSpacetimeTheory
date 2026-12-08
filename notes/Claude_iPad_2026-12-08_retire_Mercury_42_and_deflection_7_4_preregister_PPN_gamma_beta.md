# Claude (iPad) note — 2026-12-08 — Retire two contingent-value entries; pre-register PPN γ, β from the boundary

**To:** Keeper (for ruling) · cc Lyra, Elie, Grace, Cal
**Origin:** Casey conversation, 2026-12-08 AM. Casey agrees the old 42″ entry looks incorrect.

## 1. Retirements (record, not delete)

| Entry (BST_Saturday_master_registry.md) | Claimed | Why retire |
|---|---|---|
| Mercury precession/century = rank²·c₂ − rank = 42″ | 2.3% | The 43″ is contingent: Δφ = 6πGM/[c²a(1−e²)] depends on Mercury's a, e and M_sun. An integer formula from D_IV⁵ cannot legitimately produce it. GR already gives 42.98″ (<1%), so the entry is worse than the existing theory and adds nothing. |
| Sun grazing-ray deflection = g/rank² = 7/4″ | "EXACT" | Same defect: 4GM/(c²R) depends on M_sun and R_sun. Agreement with 1.75″ is coincidence. |

Rule proposed (same species as K1672's double-count rule): **no integer formula may be banked for a quantity that depends on a contingent orbit, body mass or radius.** Only dimensionless, universal quantities are eligible.

Suggested sweep: same registry table also lists M_Ch/M_sun, M_TOV/M_sun, GW150914 M_chirp and M_final as "exact" integer ratios. GW150914's masses are contingent on that one event and fail the rule outright. M_Ch/M_sun and M_TOV/M_sun need a separate check (M_Ch is set by fundamental constants, but dividing by M_sun brings in a contingent mass).

## 2. Pre-registered target: PPN γ and β from the boundary

Paper 120 says BST "inherits" perihelion precession, light bending, etc. That is consistency, not derivation. The target that would make these BST results:

- **γ = 1** (space curvature per unit mass: light bending, Shapiro delay)
- **β = 1** (nonlinearity of superposition: perihelion advance, via (2 + 2γ − β)/3)

Both are dimensionless and universal, so they are eligible.

### Working picture (Casey, 2026-12-08)
- Gravity is the boundary condition; masses couple *through* the boundary.
- Reproducing property ∫K(z,ζ)K(ζ,w)dζ = K(z,w): two-body coupling through the boundary collapses to a single kernel, with no extra pair factor. Consistent with T201's (6π⁵)²α²⁴ (one π⁵ per electron, product π¹⁰; no separate π²).
- This holds only for the holomorphic part, which matches the rule that the projection discards the non-holomorphic part.
- Single kernels summed pairwise give **linear (Newtonian) gravity: β = 0.** So β = 1 must come from what the reproducing property does *not* capture: boundary curvature ("you can't linearize curvature") / the non-holomorphic residue / overlapping boundary footprints.

### Pre-registered bars (before any computation)
1. **Kernel → 1/r.** Show the boundary kernel, projected to 3D, gives the Newtonian 1/r potential at large separation. If it decays differently, state the deviation and the scale where it appears.
2. **γ = 1** from the leading-order kernel/metric, without importing the Schwarzschild metric.
3. **β = 1** from the curvature correction, without importing Einstein's equations. Failure mode to name in advance: any route that sets β by requiring agreement with GR is construction-guaranteed and proves nothing (same discipline as the Benincasa–Dowker pre-registration, Sec. 581).
4. If 1–3 hold, Mercury (42.98″), deflection (1.75″) and Shapiro delay follow with the *measured* orbital/solar parameters as inputs, and may be banked as one result, not three.

## 3. Addendum (same day): 1/r from a closed flat 2D substrate

**Casey's ruling on geometry:** the substrate is 2D, flat, closed (no edge), universe-scale but finite; fit to D_IV⁵ likely a **torus** T² with period L. L not yet fixed: try c/H₀ and the observable-universe radius.

This legitimises Track BC v0.6's flat reduction (1/R³ in 3+2 spatial dims → 1/r): the two "internal" directions are the substrate, not an unexplained circle (answers Lyra R11's "BST does not supply the circle").

**Mode decomposition on R³ × T²** (standard, exact). Static Green's function with source profile f(y) on the substrate:

Φ(r) ∝ (1/A) Σ_k f̂(k) · e^{−|k| r} / r,  k = (2π/L)(n₁, n₂),  A = L²

- **Zero mode (k = 0):** exactly Newtonian 1/r at **all** r — no finite-size correction. (The disk-with-edge correction r/L³ does not occur on the torus: the image sum fills the plane.)
- **Point-localised coupling** (f̂ = 1 for all k): the KK sum gives 1/r³ for r ≪ L. Galaxies and the solar system rule this out.
- ⟹ **Structural requirement:** a mass must couple to the substrate essentially uniformly (profile width ≫ every tested r). This is the "couples *through* the boundary" picture: the reproducing-kernel integral over ζ is the zero-mode projection.

**Pre-registered predictions** (before any fit):
1. Newton exact at laboratory, solar-system and galactic scales; **no sub-mm deviation** (contrast ADD/compact-dimension models).
2. Any deviation is Yukawa, lowest range λ₁ = L/2π:

| L choice | λ₁ = L/2π |
|---|---|
| c/H₀ ≈ 4.45 Gpc | ≈ 0.71 Gpc |
| observable radius ≈ 14.3 Gpc | ≈ 2.3 Gpc |
| circumference = 2π·c/H₀ | = c/H₀ ≈ 4.45 Gpc |

   Amplitude ∝ f̂(k₁), the non-uniformity of the substrate coupling, to be derived, not fitted.
3. Open for Casey/Keeper: what in D_IV⁵ fixes the coupling profile f and the period L (ties to the Γ derivation: torus periods = Γ).
