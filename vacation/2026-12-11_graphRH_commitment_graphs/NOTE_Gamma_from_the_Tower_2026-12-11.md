# NOTE: Γ from the tower — one restriction rule, applied at every level
Casey & Claude, 2026-12-11 (iPad session). SPECULATIVE — for Keeper review. Check script: code/gamma_tower_check.py.

## Casey's principle (stated)
- Γ (or rather the quotient) is the intersection of its dimensional lifts with each domain in the chain.
- The converse also holds: every geodesic level of the chain applies the same restriction rule, and only "real" terms express.
- Expectation: everything reduces to one rule, a single tower, as in F₁ algebra.

## 1. The tower (tier D: standard geometry)
D_IV¹ = SO(1,2)/SO(2) (the hyperbolic plane = the negatively curved substrate) ⊂ D_IV³ (the substrate slice, SO(3,2) ≅ PSp(4,ℝ)) ⊂ D_IV⁴ (the visible slice, SO(4,2), particles on the equatorial S³) ⊂ D_IV⁵.
Each level is a totally geodesic slice of the next (orthogonal decomposition of the quadratic space). Arithmetic quotients of lower levels sit in higher ones as special cycles.

## 2. The bottom is forced by the substrate (tier D, given the substrate rules)
- Rules: equal commitments, full packing, negative curvature (recession). Together they force the {3,q} tilings; q = 7 is the least-curved option (PREREG Sec. 5e).
- The symmetry group is the (2,3,7) triangle group, which is arithmetic over K = ℚ(cos 2π/7), a cyclic cubic field of conductor 7. Its congruence quotients PSL(2,7), PSL(2,13), PSL(2,29) are the surfaces used in today's runs.
- Invariant quaternion algebra, via the Hilbert symbol (tr²x − 4, tr[x,y] − 2) with tr x = 0, tr y = 1, tr xy = λ = 2cos(π/7) (Fricke: tr[x,y] = λ² − 1). This gives (−4, λ² − 3).
  VERIFIED numerically: the ternary norm form is (1,2) at the main place and positive definite (3,0) at the other two. The algebra is split at one real place and ramified at two.

## 3. The lift through the tower (tier D construction; the choice of complement is open)
V = (pure quaternions, reduced norm) ⊕ ⟨1,1,1,1⟩ over K.
VERIFIED: signature (5,2) at the main place (BST's form) and (7,0) at the other two.
Γ = SO(V)(O_K) is an arithmetic lattice in SO(5,2):
- it is cocompact (anisotropic over K, so NO CUSPS): a closed quotient, matching the finite, edgeless substrate;
- it contains the substrate's (2,3,7)-type group as the stabilizer of the bottom slice;
- the Hurwitz curves embed as special cycles.
Its compact factors at the other places are SO(7) × SO(7), the definite partner used in the morning's p-neighbour run.
OPEN: the 4-dimensional definite complement is a CHOICE (⟨1,1,1,1⟩ is the simplest, the analogue of the corpus's I₅). The tower principle fixes the field and the bottom form, not this piece.

## 4. "Only real terms express" = Galois invariance (tier D facts; tier S identification)
K has Gal(K/ℚ) ≅ ℤ/3, with three real embeddings. The rule "only real terms express" read as Galois-fixed means: only ℚ-rational quantities are observable, and the two Galois-conjugate copies (the compact SO(7) factors) never express.
- ζ_K(s) = ζ(s) · L(s,χ) · L(s,χ̄), with χ the cubic character mod 7. VERIFIED via prime splitting for all p < 2000 (302 primes, 0 mismatches): x³+x²−2x−1 has 3 roots mod p iff p ≡ ±1 mod 7, and 0 otherwise.
- The Galois-fixed ("real") term is Riemann's ζ. The conjugate pair L(χ), L(χ̄) carry the phases 1, ω, ω² (third turns). They express only together, as a product.
- PARALLEL, NOT DERIVED: this ℤ/3 has the same structure as colour triality (NOTE_Hadrons: qqq ✓, q q̄ ✓, qq ✗ by third-turn closure). The field forced by q = 7 carries the same ℤ₃ that governs which composites commit.

## 5. Conflict for Keeper (must be adjudicated)
- The corpus's QED lane (T1448/T1451, K1785) uses Selberg on Γ(137)\D_IV⁵ with Γ over ℚ from I₅ ⊕ −I₂. That is NON-compact and has an Eisenstein continuous spectrum, a term the lane uses.
- The tower-derived Γ is cocompact and has no Eisenstein spectrum.
- Possible resolutions to test: (a) the QED lane is reworked without the continuous term; (b) the ℚ-form is the "real shadow" of the K-form, in a sense still to be made precise (the two are different ℚ-groups, so this cannot be literal equality); (c) the tower principle is wrong at the top.

## 6. Toward one rule (Casey: "like F₁, a single tower")
The same operation, restriction to the fixed part, appears at every level met today:
- h = 0 (substrate contact = Lie contact restricted);
- x₄ = 0 (visible particles on the equatorial S³);
- Galois-fixed (only ℚ-rational terms express; ζ is the real factor of ζ_K);
- phase closure mod 3 (only colour singlets commit).
Conjecture (C, not established): these are one rule, "a term expresses iff it is fixed by the tower's restriction", seen at four levels. This is the shape of the F₁ programmes (Connes–Consani; Borger's λ-rings: ℤ as the fixed structure of a tower of Frobenius lifts). Making it precise would be the single tower.
