# RESULT — Look-elsewhere count (D4), 2026-12-16
Pre-registered: PREREG_look_elsewhere_2026-12-16.md. Code: look_elsewhere.py. Output: look_elsewhere_output.txt.
Grammar: leaves {1,2,3,5,6,7,137,π}, ops + − × ÷ and integer powers; distinct values: 136 (size 2), 3,085 (size 3), 81,265 (size 4).

| target | BST (size) | other hits, same size | chance E | other hits, size+1 | verdict (frozen rule) |
|---|---|---|---|---|---|
| m_p/m_e | 6π⁵ (3) | 0 | 0.0045 | 0 at ≤4 (E 0.12); 9 at size 5, one closer (1836.1546, 1 ppm) | **SPECIAL at its complexity** |
| sin²θ_W | 3/13 (4) | 10 | 10.2 | 210 | no weight |
| m_H/m_W | (π/2)(1−1/137) (4) | 3 | 11.2 | 204 | no weight |
| m_s/m_d | 20 (4) | 21 | 25.6 | 685 | no weight |
| μ/e | 207 (6, not enumerated) | window width 0.46: an integer lands ~46% of the time | — | — | integer match alone: no weight |
| τ/e | 3479 (7) | window holds 3–4 integers | — | — | integer match alone: no weight |

## Reading
- Only 6π⁵ survives: no other expression of size ≤ 4 from the same atoms comes within 18.8 ppm; chance expectation 0.0045 at size 3. That is real look-elsewhere weight.
- Caveats on 6π⁵: (1) the coincidence is old (F. Lenz, Phys. Rev. 1951) — BST's claim is the DERIVATION, not the numerical match; (2) it misses the measured ratio by 18.8 ppm ≈ 3×10⁵ σ, so the weight is for a special near-match whose correction must still be derived; (3) at size 5 the atoms produce 9 alternatives, one 18× closer, so the result depends on 6π⁵ being the simplest.
- The other headline matches (3/13, Route B, 20, 207, 3479) are what chance gives at their complexity from these atoms. Their weight must come from derivation (forced from geometry before seeing data), not from numerical closeness.
- Grammar bias: atoms are BST's own choice and the grammar omits roots/logs; a wider grammar would only add alternatives, so the verdicts above are generous to BST.
