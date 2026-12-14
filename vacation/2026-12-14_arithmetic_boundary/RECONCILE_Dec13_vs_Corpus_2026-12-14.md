# Reconciliation: Dec 13 polar-records results vs the BST corpus (data/*.json as of 2026-12-14 12:20 CST)
Priority-1 item of PLAN_2026-12-14. Claude, for Keeper.

| quantity | Dec 13 (vacation) | corpus row | agreement |
|---|---|---|---|
| λ = \|V_us\| | √(m_d/m_s) = 0.2241 (M_Z masses) | const_099: 1/(2√5) = 0.22361 (D), via m_s/m_d = 20 (const_156, D) | SAME FORMULA: √(m_d/m_s) with BST's m_s/m_d = 20 IS const_099. ✓ |
| sin θ_C | — | const_020: 2/√79 = 0.22502 (D) | ⚠ CORPUS INTERNAL: two D-tier formulas for the same angle (0.22361 vs 0.22502, 0.6% apart). Keeper to rule. |
| A | √(2/3) = 0.8165 (motivated, not blind) | const_087: 9/11 = 0.8182 (C); K1797 says A is OPEN | 0.2% apart. Two candidates for an open slot. |
| γ = φ₃ | Π_u + Π_d = 65.44° (M_Z masses) | const_021: arctan√5 = 65.91° (I) | 0.47° apart; different formulas. Corpus ρ̄, η̄ give tan γ = η̄/ρ̄ = √5 exactly (internally consistent). |
| β = φ₁ | 22.5° (top at full extension, halved) | implied by ρ̄ = 1/(2√10), η̄ = 1/(2√2): β = 22.78° | 0.28° apart. |
| ρ̄, η̄ | 0.159, 0.348 | const_089: 0.1581 (I); const_090: 0.3536 (S) | close. |
| J | 2.94e-5 | const_077: 3.072e-5 (I) | ours −4%. |
| top "full extension" | Q → 1, φ = 45° | const_157: top = boundary saturation, y_t = 1 (I) | SAME IDEA, independently. ✓ |
| **leptonic CP** | **PREDICTION: δ_PMNS ∈ {0°, 180°}, no leptonic CP** | **pred_122 (S): \|sin δ\| = 2/7, δ ≈ 197° or 343°, J_PMNS ≈ 0.034; "existence forced (odd n_C, T2547)"** | **❌ CONFLICT. Yesterday Claude wrongly reported this as consistent.** |
| m_ν1 / Σm_ν | (withdrawn Dec 13) | pred_003: m₁ = 0, Σ = 0.059 eV | already withdrawn ✓ |
| proton | — | pred_017: τ_p = ∞ (ABSOLUTE) | ✓ |

## The leptonic-CP fork (the important one)
- Dec 13 rule: CP needs an imaginary x₄; neutrino records have REAL x₄ (Q < 2/3 for all masses) ⇒ δ_PMNS = 0 or π exactly.
- Corpus: T2547 forces leptonic CP to EXIST (odd n_C); magnitude |sin δ| = 2/7 is tier S ("magnitude OFF, reverse-fit, K1304").
- Both are falsifiable against each other: 180° vs 197° (or 343°) is a 17° separation, inside DUNE/Hyper-K's long-run reach.
- Either the "real x₄ ⇒ no phase" rule is wrong, or T2547's existence argument is. Keeper should adjudicate; until then, the Dec 13 lepton-CP prediction is CONTESTED, not banked.

## A consistency test this suggests (NOT run; needs Casey's approval of the approach)
Feed the corpus quark-mass formulas (const_106–110, 157/158) into tan Π = √(3Q − 2) and ask whether Π_u + Π_d = arctan√5.
- Obstacle: the corpus masses are at PDG mixed scales (u, d, s at 2 GeV; c, b at their own mass; t pole). The Dec 13 lesson is that Π must use ONE common scale. So the test is well-posed only after running to a common scale, or if BST defines its masses at one scale.
