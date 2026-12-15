# PREREG: PPN γ from a commitment-hole lattice (H-γ, DEF §4.3)
*Casey + Claude, 2026-12-15 11:13–11:39 CST. Written BEFORE any code. Rules below are frozen; the run may not change them.*
*Parent: DEF_Frobenius_Functional_Definition_2026-12-15.md §4.3; Dec 8 PPN pre-registration (notes/Claude_iPad_2026-12-08_retire_Mercury_42_and_deflection_7_4_preregister_PPN_gamma_beta.md).*

## Casey's rules (verbatim, 11:31–11:39)
- "The clock is probably the energy transfer time of a commitment, and sliding past matter is felt by the particle."
- "The commitment attempt thins the membrane and the particle actually contacts the lower surface. The particle's magnetic field holds the hole open; if a deficit forms the boundary grows near the deficit; particles approaching the surface of the boundary skip occupied holes."
- "The orientation in 5D allows a contact to become a commitment."
- "Where space is flat there is little change. Where it is curved, more change, but more time to orient is needed."

## Model (frozen)
1. **Surface.** A 2D lattice of holes around a central mass. Outside the mass there are no occupied holes; the boundary carries ripples (height field h) grown to supply the deficit's area.
2. **Deficit → area, one-to-one.** Mean-square ripple tilt ⟨|∇h|²⟩ is set so the excess area ⟨|∇h|²⟩/2 equals the area deficit 2ε(r), with ε(r) = GM/(rc²) the Newtonian (projected, Kepler-fixed) clock value. ("Each deficit needs a corresponding area"; native area deficit 2ε, √-projection to ε: DEF §4.3.)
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
- BST derivation that the deficit is natively an area quantity with √-projection (k = 2; DEF §4.3, open item 13).
