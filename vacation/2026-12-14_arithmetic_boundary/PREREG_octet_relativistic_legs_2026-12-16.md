# PREREG — relativistic leg factors for octet spin RATIOS (2026-12-16 11:25, before computing)
Casey 11:17–11:18. Information rule sets the absolute baseline (3/10); relativity (kinematics) sets only RATIOS between baryons. No double counting: absolute values not predicted here.
## Rule (frozen)
- Per-leg spin factor f(m) from the MIT bag ground state (κ=−1): f = ∫(g² − f_lower²/3)r²dr / ∫(g²+f_lower²)r²dr, eigencondition j0(pR) = √((ω−m)/(ω+m)) j1(pR), ω=√(p²+m²).
- Primary parameters: m_u=m_d=0, m_s = 0.279 GeV (DJJK 1975 — value quoted from memory, flagged), R = 5.0 GeV⁻¹ (≈1 fm) for ALL baryons.
- SU(6) spin weights: N: Δu=4/3, Δd=−1/3. Σ⁺(uus): Δu=4/3, Δs=−1/3. Ξ⁰(uss): Δs=4/3, Δu=−1/3.
- Ratios: Σ/N = (4f_u − f_s)/(3f_u); Ξ/N = (4f_s − f_u)/(3f_u).
- Sensitivity band (reported, not tuned): m_s ∈ {0.279, 0.298 (fixed-sphere 1975)}, R ∈ {4.5, 5.5} GeV⁻¹.
- Check: f(0) must equal 0.65 (textbook), else the code is wrong.
## Targets (lattice, Shanahan–Thomas–Young arXiv:1302.6300): Σ/N = 0.92±0.13, Ξ/N = 1.61±0.33. Tiers: PASS ≤2σ, MARGINAL ≤3σ, FAIL >3σ.
## Known prior exposure: my unfrozen mental estimate (f_s≈0.8 → Σ 0.92, Ξ 1.3). This run replaces it.

## RESULT
Check f(0)=0.653 (textbook 0.65) OK. PRIMARY: Σ/N=0.935 (+0.12σ PASS), Ξ/N=1.260 (−1.06σ PASS). Band stable (Σ 0.926–0.940, Ξ 1.24–1.30). Relativistic leg factors explain the octet pattern direction and size within errors, with no tuning. Caveat: this is standard bag-model physics; it supports 'information baseline + kinematic ratios' as CONSISTENT, it is not unique evidence for the 3/10 baseline (the baseline is untested by ratios).
