# DRAFT gate: is BST's commitment-correlation cost a geometric tensor functional (ATG)?
Tally (Claude, iPad) with Casey, 2026-12-19. Speculative. Nothing computed. Needs Casey's approval and one definition from Casey (Section 3) before it can run.

## 0. Correction to the record
Last night (2026-12-18) and in NOTE Section 4 I named arXiv 2612.21913 as "the primary ATG paper" and 2612.01637 as "the ERH note". Both are third-party papers: 2612.21913 is by Pengbin Feng (stat.AP), and 2612.01637 is an introduction ("Reading OpenAI's Proof of the ERH"). The primary sources are OpenAI Math Release preprints on github.com/openai/math:
- [Geom] "Euclidean geometry in the asymptotic spectrum of tensors" (2026-11-24)
- [ACH] "Adelic comparison for tensors and Hodge filtrations"
- [ATG] "Arithmetic tensor geometry"
- "The extended Riemann hypothesis for Dedekind zeta functions" (2026-12-11), Section 4, read in full for this draft (downloaded PDF, Sections 4.1-4.2).
That ERH paper itself credits the mean-width diversity to Bryant and Tupper [BT], which partly answers the attribution complaint.

## 1. What ATG actually requires (from ERH paper Sections 4.1-4.2, paraphrased; symbols as there)
Placed tensors: each leg of a tensor sits at a point of the Euclidean plane. Restrictions are local linear maps at each point. The shared label D_S(r) (GHZ tensor) is the direct sum of r units on a point set S; on two points it is a wire.
Width: W(S) = integral of the support function h_S over half arc length on the unit circle. It equals the HALF-PERIMETER of the convex hull, and W({x,y}) = |x - y|.
A geometric tensor functional p:
- (G1) additive on tensor products;
- (G2) direct sum on S combines summand values c_j by soft_w(c_j) = w log sum_j exp(c_j / w), with temperature w = W(S);
- (G3) homogeneous of degree one under dilation of the placement;
- (G4) local linear maps cannot increase it;
- consequences: unit -> 0; shared label D_S(r) -> W(S) log r; a wire of alphabet r and length d costs d log r; movement bound |p(T;x) - p(T;y)| <= sum_i |x_i - y_i| log r_i; joint convexity in leg positions.
Link to Strassen: for any finite S, T -> exp(p(T)/W(S)) is a spectral point (order-preserving; preserves zero, unit, product, direct sum). These are the "four axioms" of last night.
Arithmetic layer (for the q link later): a functional P at a finite place v with P(cT) = P(T) + lambda log|c|_v, and integral local maps cannot increase it. Theorem 4.2 there bounds the total divisibility saving at finite places by coefficient sizes at infinity (the tensor product formula).

## 2. The BST test, item by item (pass/fail fixed now)
Let C(T) be BST's cost of a placed set of commitments sharing labels (to be defined; Section 3).
- T1 Wire law: C(two sites at distance d, sharing an r-valued label) = d log r, linear in d and in log r. FAIL if C is screened (exponential in d) or forbidden beyond adjacency. Corpus tension: "correlations are adjacency-based, weaken very quickly, not possible through gaps" reads like screening. If that is literal, T1 fails and BST is not an ATG model.
- T2 Isotropy: W uses the round circle, so the wire cost must be EUCLIDEAN distance. On the hexagonal substrate, graph (step) distance is the hexagonal norm, which differs from Euclidean by up to 2/sqrt(3) = 1.155 (15%) depending on direction. FAIL if the large-scale cost keeps the hexagonal anisotropy. PASS requires some mechanism (many-path routing, the boundary lift) that makes the coarse-grained cost round.
- T3 Three-site sharing (GHZ): for three sites at the corners of a unit equilateral triangle, sharing one bit costs W = half-perimeter = 3/2 per bit, less than two separate wires (2). BST's commitment unit is three commitments written together; T3 asks whether that unit costs 3/2 and not 2 or 3.
- T4 Additivity: independent commitments' costs add (G1). Expected to pass by construction.
- T5 Monotonicity: no local operation increases shared cost (G4); this is the no-signalling content. Corpus: "no-signaling holds because commitments happen one at a time." Expected to pass.
- T6 Dilation (G3): cost scales linearly with size. The Planck-scale cell breaks this below a few cells. PASS is required only in the coarse-grained limit; record the scale where it fails.
- T7 Direct sum temperature (G2): choosing among M alternatives on S costs soft_W(S), a log-sum-exp with temperature equal to the width. Reading (S, not a test): this is a candidate answer to Landauer's seminar question "what sets T at the substrate?": the geometric width.

Overall: BST is an ATG model iff T1-T6 pass (T6 in the limit). Then BST inherits Strassen duality and ATG's cost floor, and the q link (NOTE Section 4) becomes a statement with a theorem behind it. Any failure is recorded with the item that failed.

## 3. Owed by Casey before anything runs
One definition: what is the cost of a correlation in BST?
(a) the number of commitments in a relay chain linking the sites (graph distance; T2 then likely fails without a rounding mechanism), or
(b) the boundary/geometric distance after the lift (T2 can pass), or
(c) something else.

## 4. Casey's answer (11:51)
"I think the 3 1D parts of the unit hold strongly and weaken after comparison."
Reading: option (c). Inside the three-commitment unit, the shared label is held strongly; after the compaction comparison it weakens.
Consequences for the gate:
- T3 (three-site sharing at cost W = half-perimeter) is the natural regime: the unit is a three-party shared label. ATG may describe the unit itself.
- T1 at long range: weakening after comparison is screening-like, so BST is probably NOT an ATG model globally. Expected landing: ATG-like inside the unit, screened outside. The q link would then hold within the unit only.
- ATG is static; "after comparison" makes the BST cost time-dependent. The gate must compare at a fixed stage (before comparison).
Open (definition): after comparison, is the correlation lost (information erased) or does it persist but cost more to use?

Origin note (Casey, 11:51): the baby-step reason for D_IV^5 is that brighter minds asked "why 137", and D_IV^5 answered with N_max = N_c^3 n_C + rank = 137.

## 5. Casey (11:54): scope of ATG in BST
"I think ATG applies at depth 2, inside the boundary, then fades out."
Gate scope, revised: test T1-T6 for commitments inside the boundary, at AC depth <= 2 (two counts and one comparison: size and divisibility balanced by the product formula). Outside the boundary the expected landing is fading (screening), which is then a prediction, not a failure. Measure the fade length if the cost model allows it.

## 6. T3 worked for the relay reading (standard geometry; computed 2026-12-19)
Three sites at the corners of a unit equilateral triangle share one bit (cost in units of log 2):
- Two wires from one corner: 2.
- Best relay network (a free relay point at the centre, the Steiner tree): sqrt(3) = 1.732.
- ATG floor, W = half-perimeter: 3/2 = 1.5. The third-party abstract (2612.21913) says one-shot sharing costs 2 and the per-bit cost approaches 3/2 only for long strings (tensor powers).
Conclusion: no relay chain or relay tree reaches the ATG cost. The floor is reached only by writing many shared bits jointly, like a block code. So under reading (a) (cost = commitments in a relay chain), T3 fails. For BST to pass T3, commitments must share labels jointly, as units written together, not hop by hop. Casey's "three commitments written as a unit" points the right way, but a single unit is a short block; the 3/2 is a limit over long blocks. Open: does BST write long joint blocks (e.g., a whole layer), and at what block length does the cost approach 3/2?
T2 under reading (a): hexagonal step distance exceeds Euclidean by up to 2/sqrt(3) = 1.155 in the worst direction, so relay costs are anisotropic by up to 15%. Joint (block) writing would also need to round this off.

## 7. Casey (12:02): a layer is not written, it is completed
Reading: commits arrive one at a time; the layer becomes a block when it is COMPLETED. In coding terms that is enough: a block code can be filled symbol by symbol, and what matters is that the final state is fixed jointly. Corpus link: "redundant information is lost in full packing" (substrate-gravity notes). Removing redundancy at completion is a joint compression step, which is exactly what is needed to approach the ATG floor of 3/2.
Candidate mechanism (S): block = completed layer; compaction comparison = joint coding (redundancy removed); "weakening after comparison" = the redundant part of correlations erased.
Test, once a cost model exists: shared-label cost per bit for a layer before completion versus after compaction. Prediction: approaches 3/2 (three-site case), or W(S) log r generally, after completion; above it (2, or the Steiner value) before.
To confirm with Casey: is "weakens after comparison" the same thing as "redundant information lost in full packing"?

## 8. Casey (12:13): "It's a sentence!"
Casey: the completed layer is a sentence; in Shannon's terms, "the fuller message built from error-corrected text."
Reading (S): commits are symbols arriving one at a time; the layer is a codeword; completion is DECODING. The compaction comparison is the parity check: redundancy is used to correct errors, then discarded, leaving the message. This settles the earlier question: "weakens after comparison" = the redundant (parity) part of correlations is used up and dropped, while the decoded message persists.
Shannon context: printed English is highly redundant (his 1951 estimate is about 1 bit per letter against log2 27 = 4.75), and that redundancy is what lets a reader fix typos. Reaching the ATG floor (3/2 for three sites) needs long blocks, sentences rather than single words, which matches "a layer, not a commit."
Test (once a cost model exists): per-bit shared cost of a layer before decoding (with redundancy) versus after (message only); and the layer's error-correction capability as a function of its length.

## 9. Casey (12:18-12:22): the cost model is Euler's numeric language
Confirmed reading: Euler's product, zeta(s) = prod_p 1/(1 - p^(-s)). Primes are the letters, integers are the sentences, unique factorization is the grammar, and the cost of a sentence n is log n = sum_p v_p(n) log p (the same accounting as ATG's product formula). Physics name: the primon gas / Riemann gas (B. Julia, 1990): zeta(s) is the partition function, s the inverse temperature, with the Hagedorn pole at s = 1.
Shannon (1948, noiseless channel with symbol costs): capacity solves sum over symbols X^(-cost) = 1. Primes with cost log p: sum_p p^(-s) = 1 at s = 1.39943 (computed). Any factors (Kalmar's ordered factorizations): zeta(s) = 2 at s = 1.72865 (computed).
Casey: this is why he thinks of 2D to 3D as "cooling": a physical term for the math. Expansion adds entropy; commitment reduces it.
Readings (S):
- Cooling = raising s: the language concentrates on short sentences (small integers), i.e., order.
- The gas cannot be heated past s = 1: the energy diverges there (a maximum temperature).
- The critical line Re(s) = 1/2 lies beyond that wall, reachable only by analytic continuation. Fits the corpus view that RH lives in the boundary, not in the physical (s > 1) region.
- Commitment lowering entropy locally requires exporting Landauer heat; expansion is the sink. This is the standard cosmological picture of expansion as entropy sink, here with the record as the ordered side.
Gate implication: the BST cost model to test is the Euler language, not lattice parity checks. Completion = a valid sentence (a factorization).

## 10. Casey (13:49): sharing IS the final comparison
"Isn't 'sharing a commitment between two sites' the final comparison?"
Consequence: the sharing cost is set by the projection triangle (the comparison's two legs through the curved boundary), not by hops along the tiling. So the distance law is GEOMETRIC, and T2 (isotropy) passes in principle: the hexagonal step anisotropy does not enter. T3: the three-commitment unit compared together = three-site sharing at half-perimeter cost.
Circularity warning (Tally): if BST's comparison cost is DEFINED as W(S) x log r, BST satisfies ATG's axioms by construction, and the gate passes trivially. That still buys the inherited theorems (Strassen duality, the cost floor, the product-formula link for q), but it is not EVIDENCE. Evidence needs one independent check: a number BST measures elsewhere that the ATG cost must reproduce without tuning. Candidates (to be chosen by Casey before computing): the Bell interior-to-exterior value, the 2.x-tick correlation reach, or the per-commit bit count.

## 11. Casey (13:50): sqrt(137)^2 = the Born rule
Reading (S): the boundary carries amplitudes (lengths: sqrt(7), sqrt(137)); the interior carries norms (integers, counts, probabilities). Squaring is the boundary-to-interior map, and it is the Born rule. Today's three instances of one rule: the sqrt(7) shell <-> norm 7; sqrt(137) crossing <-> N_max = 137; amplitude <-> probability. Also: the Eisenstein norm N(z) = |z|^2 is literally a squared length.
Standard result that fits (D): Gleason's theorem (1957). In Hilbert spaces of dimension 3 or more, the Born rule is the ONLY consistent (noncontextual) probability assignment; in dimension 2 it is not forced. So the Born rule becomes forced exactly at 3D, where BST's 2D-to-3D lift happens.
Not yet the independent ATG check (Section 10 still needs one of: Bell value, 2.x-tick reach, bits per commit).

## 12. Casey (13:55): a correlation compares sequential three-unit commitments: two bits, zero parity
Check (D, elementary coding theory): a three-unit commitment is 3 bits, one per 1D axis. With the even-parity constraint (sum = 0 mod 2), 8 states reduce to 4, i.e., 2 bits of information plus 1 parity bit: the [3,2] single-parity-check code.
- Closure: the even-parity words form a linear subspace, so the comparison (XOR) of two sequential units is itself an even-parity word: comparing two valid commitments yields a valid commitment, still 2 bits.
- This matches Sections 7-8 (layer as sentence, decoding): the parity bit is the redundancy spent at comparison ("weakens after comparison"); the 2 bits are the message that persists.
- Units now line up for the gate: 2 bits per commit = message content; 1 parity bit per unit = redundancy.
Curiosity only (not evidence): the code rate is 2/3, the same number as Koide's Q.

Casey (13:56): "Fitting if XOR is the final operator, pure computer theory / Shannon."
Notes (D for the facts; S for the reading):
- XOR is addition in GF(2), and AND is multiplication. In characteristic 2 the triangle's two legs are the two field operations: the +1 leg is XOR, the x p leg is the multiplicative side (the corpus's GF(128) Frobenius x -> x^2). Shannon's 1937 thesis showed relay circuits are exactly this Boolean algebra.
- Landauer: XOR with one input kept is reversible (it is its own inverse), so the comparison itself costs nothing. The cost kT ln 2 is paid only when the parity bit is discarded. That locates Landauer's seam from the seminar: one bit of erasure per three-unit commitment, paid at comparison, not at writing.

## 13. The commitment unit as an ATG tensor: the q = 2 place appears (computed 2026-12-19, 14:10)
Object: the three-unit even-parity commitment as a tensor, T = sum over (a,b) of e_a (x) e_b (x) e_{a XOR b} (4 terms, 2x2x2).
Computed (D, numpy check): applying the local maps H, H, H/2 (H = [[1,1],[1,-1]], Hadamard) to the three legs turns T into 2 x (e_0 e_0 e_0 + e_1 e_1 e_1), i.e., the shared one-bit label (GHZ) D_S(2). So over characteristic 0, the commitment unit IS a shared bit, and ATG prices it at W(S) log 2: for three touching commitments at the corners of a unit triangle, 3/2 bits of wire. (Standard reason: the group algebra of Z2 is diagonalized by its characters.)
Where the 2-adic place enters (D): the maps need 1/2 (H has determinant -2). At the place v = 2 they are NOT integral, so ATG's 2-adic functional is not bound by this reduction. Over GF(2) itself the tensor is the multiplication tensor of F2[x]/(x+1)^2, which is not diagonalizable (rank 3, not 2).
Reading (S): the commitment's XOR is cheap in characteristic 0 (one shared bit) and obstructed at characteristic 2. The gap between the two is exactly a 2-adic term in ATG's product formula. That is the q = 2 <-> q = n link (NOTE Section 4) in a concrete tensor.
Next computation (pre-register before running): the 2-adic cost P_2 (or the residue-field functional J over F2) of T, and the resulting size-versus-divisibility balance for one commitment.
