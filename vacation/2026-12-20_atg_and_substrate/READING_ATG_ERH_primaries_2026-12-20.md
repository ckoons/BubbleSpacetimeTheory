# READING NOTE: OpenAI ATG / ERH primaries and the human source (Tally, 2026-12-20 ~12:00 CST)
Read from github.com/openai/math (commit of 2026-12-19): [ERH] "The extended Riemann hypothesis for Dedekind zeta functions" (Dec 11), Sections 1, 2.4-2.6, 4.1-4.2; [ATG] "Arithmetic tensor geometry" (Dec 9/11), abstract and Section 1; [Geom] "Euclidean geometry in the asymptotic spectrum of tensors" (Nov 24), abstract. Human sources: Bryant & Tupper, "Diversities and the geometry of hypergraphs", DMTCS 16 (2014) [arXiv 1312.5408], Example 10 (mean-width diversity); Strassen (1988); Stepanov (1969); Bombieri (1974). Not read in full: ERH Parts II-VI (Sections 6-20), ACH, the Lean files.

## Status of RH (as the repository states it; not independently checked)
- [ERH] claims a proof of the Riemann hypothesis (K = Q) and the ERH for every number field, plus GRH for Dirichlet and finite-order Hecke L-functions and Artin zeros/poles in the strip.
- lean/docs/384.md: Lean comparator statements exist for the ERH, the classical RH and GRH for primitive Dirichlet characters. I did not build or check the Lean.
- [ERH] 1.1 cites Alpoge's announcements of Claude-assisted GRH/ERH proofs (Nov-Dec 2026) and says the arguments are very different.
Consequence for BST: RH should be treated as (claimed) proved. BST's role is not to supply a missing archimedean step for RH.

## How the archimedean place is handled in [ERH]
- Model: Stepanov's method with Bombieri's simplification (RH for curves). Integers replace curves: "vanishing at p" = divisibility by p; the degree bound becomes a height bound log|n| <= D (the archimedean size).
- Tensors replace single integers. Product formula for tensors (Theorem 4.2): 0 <= sum_p (H(U) - B_p(U)) <= log ||U||_2. H = geometric tensor functional in characteristic 0 (archimedean side, Euclidean norm); B_p = best p-adic functional.
- Placed tensors: each tensor leg sits at a point of an auxiliary Euclidean plane. A shared label among S costs W(S) log r, W = mean width of the convex hull (half-perimeter in the plane) = Bryant-Tupper mean-width diversity.
- Proof shape: a zero off the line gives a persistent excess of primes; then an "excess per output" e(T) is bounded above by o(1) for every admissible family (Thm 5.5) and below by c0 A - o(A) for one constructed family (Thm 5.6). A -> infinity gives the contradiction.
- Archimedean expense: controlled by height and angular budgets (Sec. 5.2) and Lemma 12.1 (o(nX)). So the archimedean place is handled by finite convex geometry in the auxiliary plane plus a height bound. That is Casey's long-held intuition: infinity replaced by finite geometry.

## Direct contacts with today's BST work
1. The ATG triangle bound (ATG Abstract, Thm 1.1): sharing n bits among the vertices of a unit equilateral triangle needs at least 3n/2 - o(n) bits of wire, even allowing a small archimedean error and an error divisible by 2^q (the dyadic place). BST's three-commitment unit is exactly this triangle; our computed unit cost 1.5 bits is their bound, and our W-at-the-prime-2 result is the same dyadic obstruction seen from the commitment side.
2. The placement plane of [ERH]/[ATG] is a flat 2D plane where shared labels cost mean width. BST's completed substrate layer is the same object: today's ATG-on-substrate results (perimeter cost, disc as least-cost layer, isotropy) are statements about that plane.
3. The product formula (sizes at infinity bound divisibility at finite places) matches BST's "addition inside, multiplication at the boundary" (2026-12-14) and the Frobenius functional's two legs: H is the archimedean/geometric leg, B_p the arithmetic leg.
4. Stepanov multiplicity (high-order vanishing) is the mechanism that converts a small excess into a contradiction; in [ERH] it is supplied by "tags" from the Frobenius congruence z^p = z mod p. BST candidate (S): repeated reports (Casey 09:54) as multiplicity.

## Casey's decisions (11:47)
1. RH is not BST's target. Later: perhaps state or prove that RH is the least-cost commitment "stripe".
2. Agreed: BST paper "the placement plane is physical" (substrate = placement plane; commitments = shared labels; mean width = completed-layer cost; product formula = the Frobenius functional's two legs).
3. Agreed: anchor computation, the product formula on the commitment unit (plan below).
4. OK to leave multiplicity aside for now. Casey: "It's interesting if repeated reports of a commitment circle are multiplication."

## Item 3, plan (to be frozen as a PREREG before any number is computed)
U = sum_{a,b in {0,1}} e_a (x) e_b (x) e_{a XOR b}, legs at the corners of a unit equilateral triangle. Integer entries (four 1s), ||U||_2 = 2.
What follows from the cited theorems alone (to be written out as proofs, tier D once checked):
 (a) H(U) = (3/2) log 2: over Q, invertible local maps (H, H, H/2; H Hadamard) take U to 2 x GHZ, and H is scalar-invariant and equal on tensors related by invertible local maps; [Geom] gives (3/2) log 2 for a shared bit on the triangle.
 (b) Odd primes: the same maps are integral with integral inverses at every odd p, so B_p(U) = H(U): zero saving at every odd prime.
 (c) Product formula [ERH Thm 4.2]: sum_p (H - B_p) <= log ||U||_2 = log 2. With (b), the whole budget sits at p = 2: 0 <= H(U) - B_2(U) <= log 2, i.e. at most ONE bit, out of H = 1.5 bits.
Reading (S): the commitment unit's arithmetic content lives only at the prime 2, and the cap is one bit: the parity bit of the [3,2] code (NOTE 2026-12-19 Sec. 12), the bit erased at comparison.
Open, needing [ACH] Sec. A: the exact 2-adic saving. Hypothesis to pre-register: the saving saturates the cap (exactly one bit). If computing B_2 needs machinery not in the papers, the test reports bounds only.
