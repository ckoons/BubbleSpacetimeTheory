# RESULT: Higgs Wilson line, Stage 1b (Gauss-sum frustration, flat), per amendment H7
*Run 2026-12-16 ~10:08 CST. Code: higgs_wilson_stage1b.py. Output: higgs_wilson_stage1b_output.txt.*

Checks: Parseval Σ|g_j|²/136² = 1 exactly; |g_j| = √137 for all 135 nontrivial channels; g₀ = −1 ✓.

| cell | θ_min/π | reading |
|---|---|---|
| CONTROL, phases off, N_f = 3 / 12 | 2.000 (≡ 0) | unbroken; reproduces Stage 1a ✓ |
| **PRIMARY, Gauss phases on, N_f = 3** | **0.000** | **unbroken** |
| Gauss phases on, N_f = 12 | 0.000 | unbroken |

**Diagnostic (important):** the gauge part alone varies by 1.7×10⁻⁶; the matter part with Gauss phases varies by 0.23, about 10⁵× more, with its minimum at θ = 0. The Gauss phases are spread almost uniformly (mean resultant 0.087). Giving every channel its own offset breaks the circle's discrete translation symmetry, so the heavy (lattice-scale) channels no longer cancel and dominate V(θ). The θ-dependence is therefore a cutoff artefact, not an infrared Wilson-line effect.

**Verdict:** UNBROKEN, and the H7 construction itself is unsound: per-channel phase offsets are not a consistent field theory on one circle. My design error; recorded, not rescued.

**Correct framework (for a new freeze, not run):** the affine group of F₁₃₇, x ↦ ax + b, combines the multiplicative circle (a ∈ μ₁₃₆, the gauge/phase side, contains i) and the additive shifts (b, the 137 states with the contact 0). Its unique irreducible representation of dimension 136 = p − 1 is where the 136 phases and the 137 states meet; the Gauss sums are its matrix elements (the change of basis between the two). A consistent Vernier potential has to be built from that representation (a finite-Heisenberg / Weil-representation construction), not by attaching phases channel by channel.
