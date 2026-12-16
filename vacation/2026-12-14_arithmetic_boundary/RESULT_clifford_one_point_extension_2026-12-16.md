# RESULT — 137 as the one-point extension of the Clifford algebra (Casey 19:51 "check Clifford algebra")
Code: clifford7_check.py; output: clifford7_check_output.txt.
## Verified
- Explicit 8×8 gammas satisfy {γᵢ, γⱼ} = 2δᵢⱼ; the 2⁷ = 128 Clifford monomials span all of End(S) (rank 64); ω = γ₁…γ₇ is central and scalar (−i) on this module. Hence Cl(V) ≅ End(S₊) ⊕ End(S₋), 64 + 64 = 128, with two inequivalent irreducible 8-dim modules S₊, S₋ (both the Spin(7) spinor).
## The single object
**The one-point extension A[M] = [[A, M], [0, ℂ]]** (standard construction: Ringel; Assem–Simson–Skowroński) with A = Cl(V), V = H⁰(Q⁵, O(1)) ≅ ℂ⁷, and M = ONE irreducible spinor module S:
 dim Cl(V)[S] = 128 + 8 + 1 = **137**.
It is one algebra (not irreducible as a module, but a single natural structure), meeting K1405's "one count" demand in that weaker sense.
## Features (readings, S)
- It requires exactly ONE chirality (S₊ or S₋). Extending by both gives 145. Corpus derived core: "a single-chirality positive-energy spectrum" (PRESENTATION_STATE_BLOCK).
- Without the extra point it is the square-zero extension Cl(V) ⋉ S, dim 136 = |F₁₃₇^×|; the one-point extension adds exactly one point, as F₁₃₇ = μ₁₃₆ ∪ {0} adds the zero. (Echo; flagged, not claimed.)
- Its three blocks are the polynomial's three terms: Cl(V) = 2⁷ (x⁷), S = 2³ (x³), the point = 1.
## Look-elsewhere (honest)
Natural constructions from Cl(V) and its modules give dimensions 81 (End(S⊕ℂ)), 128, 136, 137, 144, 145, 256. 137 is one of ~7. Its selection needs the rule "one irreducible module + one point", which must be justified independently; the corpus's derived single chirality supplies the first half; the extra point (the vertex / zero) needs its own reason.
## Tier
S/C: a natural single algebra of dimension 137 built only from the compact dual's degree-1 sections and their spinor module. Not a derivation until the selection rule is forced.
