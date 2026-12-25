# The placement plane is physical: commitments, mean width and the adelic comparison
**DRAFT v0.1 (skeleton), 2026-12-20.** Casey Koons, with Tally (Claude). Speculative; for Keeper review before anything moves to notes/. Every claim carries a tier: D derived, I identified, C conditional, S structural.

## Abstract (draft)
Arithmetic tensor geometry (ATG) and the recent proof of the extended Riemann hypothesis built on it [ERH, ATG, ACH, Geom] place the legs of a tensor at points of an auxiliary Euclidean plane. Sharing a label among a set of points then costs the mean width of their convex hull [BT], and a product inequality bounds the divisibility saved at the finite places by the coefficient size at infinity [ACH, Theorem A.1]. In that work the plane has no physical meaning. We propose that it is the two-dimensional substrate of Bubble Spacetime Theory (BST): shared labels are commitments, mean width is the cost of a completed layer, and the product inequality is the two-leg structure of the boundary (addition inside, multiplication at the boundary). We check ATG's axioms against BST's comparison cost, work six examples, and state plainly what is not claimed.

## 1. Introduction
- 1.1 ATG in one page: placed tensors, shared labels, mean width, the product inequality (summary of [ACH] Sec. A1, [ERH] Sec. 4).
- 1.2 The auxiliary plane: in [ERH] and [ATG] it is a device. Our thesis: it is a physical surface.
- 1.3 What is not claimed. We do not claim a proof of RH; RH is claimed in [ERH] (with Lean statements we have not checked) and was announced independently with Claude [Alp]. We do not claim BST is needed for any of those proofs.

## 2. The dictionary (S unless marked)
| ATG / ERH | BST |
|---|---|
| auxiliary Euclidean plane | 2D substrate (flat, closed; completed layers) |
| leg at a point | a commitment's record at a site |
| shared label D_S(r) | correlation = shared label (Casey 2026-12-20: "the correlation is a label") |
| mean width W(S) | cost of sharing across a completed layer |
| temperature of a direct sum = W(S) | temperature of a choice = geometric width of the sites making it (Casey, G2) |
| geometric functional H (characteristic 0) | the additive interior, carry-free |
| functional at a finite place P_v | the boundary side, where divisibility (multiplication) appears |
| product inequality | the Frobenius functional's two legs: size at infinity bounds divisibility |
| the dyadic place, 1/2 in the Hadamard switch | the parity bit; dividing by 2 = right shift dropping the low bit |
| wire length lower bound (3/2 per bit on a triangle) | the three-commitment unit |

## 3. BST satisfies ATG's axioms inside the boundary
G1-G4 as checked in NOTE_ATG_axioms_G1-G4_for_BST_2026-12-20, with Casey's two rulings (G2: temperature = width; G1: correlation = label). G3 holds coarse-grained (Sec. 4.5); G4 rests on permanence of commitments and comparison-only correlation. Tier: S for the identification; D for each check once the BST cost is fixed as in Sec. 2.

## 4. Worked examples
4.1 **The commitment unit is the ATG triangle.** Three touching commitments share one label at cost 3/2 bits; Steiner relay 1.732; hop relay 2. [ATG] Theorem 1.1: no approximation, archimedean or dyadic, does better than 3n/2 - o(n) for n bits. (D for the numbers; S for the identification.) Source: atg_on_substrate_output.txt.
4.2 **The product inequality on the unit.** Archimedean gap exactly 0; every odd prime exactly 0; the whole height budget, one bit, sits at the prime 2; whether it is saturated is not fixed by the stated rules. (D from [ACH] Theorem A.1.) Source: RESULT_product_formula_on_commitment_unit.
4.3 **Perimeter law.** Sharing across a completed layer of radius R costs ~ pi R, not ~ R^2: per-site cost falls as (sqrt3/2)/R. (D.) A two-dimensional holographic statement.
4.4 **The disc is the least-cost layer.** Isoperimetric inequality on the lattice: hop shells cost 5% more, squares 12.8%, a 3:1 ellipse ~23%. (D.) Least-cost completion makes discs; the 3D analogue makes spheres ("BST is bubbles"). Source: RESULT_atg_layer_shape.
4.5 **Isotropy.** Disc layers converge to the round width: shortfall 0.2% at R = 40, 0.0002% at R = 10,000 (~R^(-4/3)); hop relay stays anisotropic by up to 15.5%. (D.) Source: atg_roundness_output.txt.
4.6 **Growth with rate as temperature** (exploratory, S). Slow arrival: near-compact discs; fast: loose layers; packed layers jam. Packing sets density, rate sets compactness, ATG pushes round. A pre-registered 1/r gap test FAILED (short-range melting threshold): local packing does not carry gravity's 1/r. Sources: RESULT_atg_growth, RESULT_gap_density_vs_r.

## 5. Bits, order and the switch (S; group facts D)
- A commitment holds 2 bits: the even-parity words = Klein four-group = identity plus the half-turns about x, y, z; odd words (reflections) are excluded, so parity preserves handedness.
- Double cover: quaternion group Q8; its extra bit is the spinor sign. Since ij = k and ji = -k, the sign is implied by the order of writing: cell = 2 bits, log order = sign.
- The switch from addition to multiplication is the Hadamard map; it needs 1/2. In GF(2) the difference channel collapses (null XOR); dividing by 2 is a right shift that drops the low bit. Parity is error correction, used then dropped.

## 6. Open problems
1. Does the 2-adic gap on the unit saturate the one-bit cap? (Needs the construction in [ACH] Sec. A2-A9.)
2. Perimeter law in 2D vs Bekenstein-Hawking area law in 3D: same law one dimension down?
3. The movement bound |p(x) - p(y)| <= sum |x_i - y_i| log r_i as a finite propagation speed: does c follow?
4. Repeated reports of a commitment circle as Stepanov multiplicity (the mechanism of [ERH]); RH as the least-cost commitment stripe (Casey), stated, not proved.

## References
[ACH] OpenAI, Adelic comparison for tensors and Hodge filtrations, OpenAI Math Release preprint, 2026-12-11.
[ATG] OpenAI, Arithmetic tensor geometry, OpenAI Math Release preprint, 2026-12-11.
[ERH] OpenAI, The extended Riemann hypothesis for Dedekind zeta functions, OpenAI Math Release preprint, 2026-12-11.
[Geom] OpenAI, Euclidean geometry in the asymptotic spectrum of tensors, OpenAI Math Release preprint, 2026-11-24.
[Alp] L. Alpoge, announcements of Claude-assisted work on GRH/ERH, Nov-Dec 2026 (as cited in [ERH]).
[BT] D. Bryant and P. F. Tupper, Diversities and the geometry of hypergraphs, Discrete Math. Theor. Comput. Sci. 16 (2014), no. 2, 1-20 (arXiv 1312.5408).
[Str] V. Strassen, The asymptotic spectrum of tensors, J. Reine Angew. Math. 384 (1988), 102-152.
[Ste] S. A. Stepanov (1969); [Bom] E. Bombieri, Counting points on curves over finite fields, Sem. Bourbaki 430 (1974).

---
**Marked 2026-12-25 (Tally, on Casey's "Fine") — framing to change before any v0.2:**
1. Cite as established only the geometric prices (distance for two sites, half-perimeter /
   mean width for several): Shannon's bit count times a geometric width. These are what our
   calculations use.
2. Present the arithmetic link (size against divisibility; the product formula for tensors;
   any "floor") as conjecture or as OpenAI's unformalized claim, not as a theorem we inherit.
3. The six-condition gate of 12-19 (is BST a model of their theory?) was never passed; say so.
See vacation/2026-12-25_setup_and_agenda/NOTE_setup_nonvacuity_ATG_and_BST_2026-12-25.md.
