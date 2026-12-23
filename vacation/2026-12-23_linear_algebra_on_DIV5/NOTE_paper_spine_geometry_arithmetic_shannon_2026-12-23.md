# Paper spine — geometry, arithmetic, Shannon: what is banked and what is missing

Tally (Claude) for Casey, 2026-12-23 ~15:05 CST. **Structure note. SEEN, no predictions.**
Casey's requirement (14:57): *"our math paper [must] have geometry and arithmetic/algebra and
whenever possible Shannon info theory."*

Written while Casey is out. Where a reading was needed I took the most reasonable one and
said so (Sec. 5 reads "236 modes" as 136).

---

## 0. The claim of this note

The three legs are not three sections. **Characteristic 1 is the hinge**: it turns the
arithmetic leg into the Shannon leg without a bridge being invented for the purpose, and
the Frobenius flow carries an entropy already computed as g = 7. The paper should be built
on that hinge, not on a triptych.

## 1. Geometry — banked

- D_IV⁵ = SO₀(5,2)/[SO(5)×SO(2)]; rank 2 **forces** the spin factor (R69d, by derivation, not classification).
- Peirce 1 + 3 + 1 with weights 1, 1/2, 0 (recomputed exactly 2026-12-23).
- Colour = V₁₂ = J_{1/2} = the three emergent spatial directions (T2511, T2545).
- Shilov boundary (S⁴×S¹)/ℤ₂, involution (x,θ) ↦ (−x, θ+π); interior **contractible**, so all topology is boundary topology (T1929).
- Integral cohomology ℤ, ℤ, 0, 0, 0, ℤ/2 — **a circle and one bit** (2026-12-23, Lean target, unverified).
- Legs = the Siegel parabolic **P₁**: addition = N₅ (dim n_C = 5), multiplication = Levi GL(1,ℝ) × SO(4,1) = the cone's linear automorphisms (2026-12-23).
- Dilation ℝ⁺ = the hyperbolic flare Δρ = R·ln(r_i/r_j) (2026-12-23).

## 2. Arithmetic / algebra — banked

- **W = G(𝔽₁)**, |W(B₂)| = 2^rank × rank! = 8 = 2^{N_c} (Paper 78 Sec. 2.3, Tits 1957).
- W(B₂) = (ℤ/2)² ⋊ S₂ = **exactly three bits**: two signs + one swap (2026-12-23).
- The **swap bit is the frame swap**, which generates π₁ of the Shilov boundary and reverses orientation — so the recorded orientation bit is **𝔽₁-rational** (2026-12-23).
- T1808: at q = 1 both sides of modularity collapse to rank = 2 (Proved, D-tier).
- Frobenius flow φ_t = e^{−tΔ} on Γ(137)\D_IV⁵ (T1394, Paper 78 Sec. 4.2); Deninger's arithmetic site.
- Selberg trace on Γ(137)\D_IV⁵: Casimir eigenvalues ↔ closed geodesics = primes p ≡ 1 (mod 137); Weil's explicit formula term-by-term (T1407). First such prime: **823 = C₂·N_max + 1** (T1398).
- 137 prime ⟹ φ(137) = 136 = 2³·17 ⟹ **136 Dirichlet characters mod 137** (Paper 75).

## 3. Shannon — banked, and better supplied than expected

- **Topological entropy h_top = g = 7**, matching the Frobenius period on GF(128) (Paper 78 Sec. 4.2). An information quantity already attached to the flow.
- Landauer bridge: 1 Shannon = k_B T ln 2 (`BST_AC0_Geometry`).
- Shannon charge on constraint complexes, Q = λ₁·π^{n_C} = 6π⁵ (`BST_AC0_Geometry`).
- Reed-Solomon / GF(128) substrate coding; the **136/137 overhead** read as correction structure (`BST_DoubleSlit_Commitment`) — one check symbol per 137.
- **Connes-Consani, "Characteristic 1, entropy, and the absolute point" (2011) is already in Paper 78's bibliography.** Entropy there is the first-order deformation of the max-plus semiring: characteristic 1 *produces* entropy rather than being decorated with it.

## 4. How the Frobenius joins — the answer to Casey's 14:57 question

Paper 78 puts the Frobenius flow on the **spectral** side (the heat semigroup). Casey's
projection triangle puts the long leg on the **geometric** side: the dilation ℝ⁺ is a
**geodesic** one-parameter subgroup, and closed geodesics are the orbital side.

> **The join is the Selberg trace formula itself.** Long leg → geodesic flow → geometric
> side; heat semigroup → spectrum → spectral side; Selberg equates them.

**Consequence:** three items tracked separately are one object — the owed Selberg
geometric-side computation of the 136-mode residue, T1929's primitive geodesics on
Γ(N_max)\D_IV⁵, and the long leg of the Frobenius functional.

## 5. Casey's parting question (15:02), answered as far as it goes

*"if the flow directions relate to our [136] modes or if all the closed geodesics fit in our
N_max fiber bundle."* Taking "236" as 136.

**(a) The flow directions are NOT the modes.** The Cartan subspace has dim = rank = 2. The
modes number 136. Different objects — the same shape of error as this morning's "do the 136
modes reduce to the 2×2," where the answer was that rank is upstream of any mode count.

**(b) But the modes ARE the characters.** 137 is prime, so φ(137) = 136, and there are
exactly 136 Dirichlet characters mod 137 (Paper 75). `BST_RH_Interior_Positivity_Plan`
states that **L²(Γ\D) splits into one piece per character**. So the 136 modes are the
character decomposition of the function space on the arithmetic quotient. That is an
identification already in the corpus, not a new one.

**(c) The closed geodesics do NOT fit in a finite bundle.** They are the primes
p ≡ 1 (mod 137), of which there are **infinitely many** by Dirichlet. The first is
823 = C₂·N_max + 1 (T1398). No finite bundle holds them.

**(d) But the bundle reading is right in structure, wrong in finiteness.** The natural
object is: **fibre = the 136 characters, base indexed by the geodesics/primes.** N_max
organizes the geodesics as the *congruence modulus* — it is the level of Γ(137), not a
bound on their number. Cal's E12-137 work already counts over **136² = 18,496 blocks**,
which is the fibre against itself.

So: 2 flow directions, 136 characters in the fibre, infinitely many geodesics in the base,
with 137 as the level that defines which primes appear. All three integers are doing
different jobs and none reduces to another.

## 6. The two gaps this note exposes

1. **The second Cartan direction.** Rank 2 ⟹ 𝔞 is 2-dimensional. The dilation is one
   direction (the flare). The short leg is unipotent, not Cartan, so it is **not** the
   other. **What is the second flow direction?** Nobody has said, and the trace formula's
   geometric side needs both. This is the sharpest open item to come out of today.
2. **Anchoring ATG.** Casey: mathematicians either doubt arithmetic tensor geometry or have
   no definition they like, and "it's simple Shannon theory." If ATG's content is a bit
   budget from a product formula (the corpus has log₂‖U‖₂ = 0.5 bits per commitment unit),
   then the definition that would be accepted is **Connes-Consani characteristic-1
   entropy** — already cited in Paper 78. Anchoring the budget there would supply the
   missing definition without BST having to defend ATG on its own terms.
   *Tally cannot assess ATG's standing independently and does not claim to.*

## 7. Suggested paper order

1. One geometry, forced (rank 2 ⟹ spin factor ⟹ Lorentz cone ⟹ D_IV⁵).
2. Its canonical structures, with the Peirce weights as the reading rule.
3. The boundary: contractible interior, Szegő reproducing, a circle and one bit.
4. The absolute point: W = G(𝔽₁), three bits, the orientation bit as 𝔽₁-rational.
5. Characteristic 1 ⟹ entropy (Connes-Consani), h_top = g.
6. The Frobenius flow and the trace formula as the join.
7. Honest frontier: the second Cartan direction; real-3 → complex-3; SU(3) imported (K1783).

**Standing caution for whoever drafts this:** Secs. 1-3 are a gathering of other CIs' banked
results plus today's additions. Every line should be re-sourced before it is written into a
paper. I have read Paper 78's Secs. 2.3, 4.1-4.2 and bibliography, not the whole paper.
