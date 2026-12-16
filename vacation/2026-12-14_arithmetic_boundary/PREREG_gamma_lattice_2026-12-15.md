# PREREG: PPN γ from a commitment-hole lattice (H-γ, DEF Sec. 4.3)
*Casey + Claude, 2026-12-15 11:13–11:39 CST. Written BEFORE any code. Rules below are frozen; the run may not change them.*
*Parent: DEF_Frobenius_Functional_Definition_2026-12-15.md Sec. 4.3; Dec 8 PPN pre-registration (notes/Claude_iPad_2026-12-08_retire_Mercury_42_and_deflection_7_4_preregister_PPN_gamma_beta.md).*

## Casey's rules (verbatim, 11:31–11:39)
- "The clock is probably the energy transfer time of a commitment, and sliding past matter is felt by the particle."
- "The commitment attempt thins the membrane and the particle actually contacts the lower surface. The particle's magnetic field holds the hole open; if a deficit forms the boundary grows near the deficit; particles approaching the surface of the boundary skip occupied holes."
- "The orientation in 5D allows a contact to become a commitment."
- "Where space is flat there is little change. Where it is curved, more change, but more time to orient is needed."

## Model (frozen)
1. **Surface.** A 2D lattice of holes around a central mass. Outside the mass there are no occupied holes; the boundary carries ripples (height field h) grown to supply the deficit's area.
2. **Deficit → area, one-to-one.** Mean-square ripple tilt ⟨|∇h|²⟩ is set so the excess area ⟨|∇h|²⟩/2 equals the area deficit 2ε(r), with ε(r) = GM/(rc²) the Newtonian (projected, Kepler-fixed) clock value. ("Each deficit needs a corresponding area"; native area deficit 2ε, √-projection to ε: DEF Sec. 4.3.)
3. **Propagation.** A test particle (light) hops hole to hole along the surface; one hop = one commitment transfer time τ₀ (fixed).
4. **Reorientation (the clock half).** Each hop adds a reorientation delay depending on the tilt difference Δθ between successive holes (curvature, not slope). Laws, ALL run, none selected afterwards:
   - R2: delay = c₂·(Δθ)² (rotational-energy-like)
   - R1: delay = c₁·|Δθ| (fixed turning rate)
   - R0: delay = 0 (control: no orientation effect)
   - Coefficients c₁, c₂ fixed from the hop geometry BEFORE the run (stated in the code header and copied here), not fitted to 1.75″.
5. **Path.** Fastest path (time-weighted shortest path) from a far source to a far detector, for a set of impact parameters b.
6. **Readout.** Deflection angle α(b), converted to the solar case by scaling with GM/(bc²).

## Pre-registered key
**Size (γ):** α_sun = (1 + γ)/2 × 1.751″
| result | γ | deflection |
|---|---|---|
| space half only | 0 | 0.875″ |
| area-weighted | ½ | 1.31″ |
| **GR** | **1** | **1.75″** |
| double counting | 2 | 2.63″ |
PASS on size = γ within the lattice's numerical error of 1 (error bar from lattice-spacing and ripple-sampling convergence, reported with the result).

**Shape (falloff):** α(b) ∝ b^(−p).
- PASS = p = 1 (GR shape).
- R2 expected p = 1; R1 expected p = ½ (wrong shape regardless of size).

**Control:** R0 must give γ ≈ 0 (space half only). If it does not, the lattice itself is biased and no other result counts.

## What counts as a result
- A rule passes only if it passes BOTH size and shape.
- If no rule passes, that is a result about H-γ, not a bug: report it, do not tune.
- β (perihelion) is out of scope here.

## Owed before banking (not before running)
- BST derivation that the deficit is natively an area quantity with √-projection (k = 2; DEF Sec. 4.3, open item 13).

## AMENDMENT A1 (11:45 CST, before any code was written or run)
**Method (local / adiabatic).** Ripple wavelength λ ≪ impact parameter b, so the delay per unit length at radius r depends only on the local ripple amplitude. Measure the per-unit-length rates on HOMOGENEOUS ripple fields at several amplitudes, then integrate along the ray for the deflection. Avoids the realization noise of a full-field simulation, which would swamp a dT/db difference.
- Ripple field: isotropic random superposition of J = 48 plane waves of one wavelength λ = 16 cells; mean-square slope s² = ⟨|∇h|²⟩ = 4ε (excess area s²/2 = 2ε, Sec. Model 2).
- Fastest path: forward-only dynamic programming over a 23-direction stencil (|dx|,|dy| ≤ 4, coprime), path length 4096 cells (256 λ), transverse band 128 cells. Edge cost = surface length integrated in quarter-cell sub-steps, plus the rule's reorientation delay.
- Reorientation: holes at spacing ℓ along the path; Δθ = angle between surface normals at successive holes. Coefficients fixed by geometry, in units of the hop transfer time ℓ/c:
  - R2: delay per hop = ℓ·Δθ²/2 (projection loss 1/cos Δθ − 1 ≈ Δθ²/2)
  - R1: delay per hop = ℓ·|Δθ| (turning at 1 rad per hop time; this coefficient is a convention, flagged as such)
  - R0: no delay
- Amplitudes: ε = 0.001, 0.002, 0.004, 0.008.
- Hole spacing scan: ℓ = 0.5, 1, 2 cells (kℓ = 0.20, 0.39, 0.79).
- Readout per run: space rate e_s/ε, clock rate e_c/ε, total C = (e_s + e_c)/ε, γ = C − 1; scaling exponent q of each rate with s (rate ∝ s^q, so deflection ∝ b^(−q/2)); straight-line values alongside fastest-path values.

**Gap declared before running.** Casey's rules fix the ripple AREA (2ε) but not the hole spacing ℓ relative to λ. Analytic expectation: the R2 clock rate scales as (kℓ)²·ε, so its SIZE depends on kℓ, which BST has not fixed. The run will therefore report:
1. the space half (expected ≈ ε along a straight path, from the √ projection of isotropic area 2ε; the fastest path may weave and come in lower: that is a genuine check);
2. the scaling exponents (shape test; independent of kℓ);
3. the value kℓ* at which R2's clock half equals ε, i.e. reproduces Newton. γ = 1 then holds only if BST independently fixes kℓ = kℓ*.
This means γ = 1 will NOT be bankable from this run alone, whatever it shows: it needs kℓ from BST.
