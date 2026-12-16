# RESULT: Higgs Wilson line, Stage 1a (flat circle K), per amendment H4
*Run 2026-12-16 ~09:25 CST. Code: higgs_wilson_stage1.py. Output: higgs_wilson_stage1_output.txt.*

| circle | matter windings | k_min | θ_min/π | reading |
|---|---|---|---|---|
| 136 | none (control) | 0 | 0 | unbroken, as required ✓ |
| **136** | **3 lepton doublets (PRIMARY)** | **0** | **0** | **unbroken: no W mass** |
| 136 | 12 doublets (leptons + quarks × 3 colours) | 0 | 0 | unbroken |
| 137 | 0 / 3 / 12 | 0 | 0 | unbroken (comparison) |

**Code validation (not test cells):**
- periodic fundamental fermions: minimum at θ → 2π (the SU(2) centre; the W is still massless).
- periodic ADJOINT fermions (the textbook Hosotani breaking case): minimum exactly at θ = π (k = 68 = 136/2) ✓. The code finds breaking where it exists.

**Verdict:** with the frozen BST content (SU(2) gauge windings plus fundamental matter windings carrying the fermion half-turn relative to the gauge field), the flat-circle potential keeps electroweak symmetry UNBROKEN for every matter content tried. Stage 2 (m_H/m_W) cannot pass for the flat-K, SU(2) design: there is no W mass to compare. Consistent with the literature: minimal SU(2) gauge–Higgs with fundamental matter does not break; realistic models need a larger gauge group and warping.

## Pointer for the redesign (standard physics, recorded before any new freeze)
The most successful gauge–Higgs model, the minimal composite Higgs (Agashe–Contino–Pomarol 2005), uses a warped extra dimension with bulk gauge group **SO(5) × U(1)_X** broken to SO(4) × U(1)_X; the Higgs lives on the coset **SO(5)/SO(4) = S⁴**. BST's maximal compact subgroup is **K = SO(5) × SO(2)** (SO(2) ≅ U(1)), and its Shilov boundary is (**S⁴** × S¹)/ℤ₂. Same group, same 4-sphere. A redesign should use SO(5) × SO(2) gauge windings on the warped (A or N) geometry, with matter in SO(5) representations (5 or 10), frozen before running.
