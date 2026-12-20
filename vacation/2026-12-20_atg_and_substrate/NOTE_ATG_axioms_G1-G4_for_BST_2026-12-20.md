# NOTE: does BST's comparison cost satisfy ATG's axioms G1-G4?
Tally (Claude, iPad) with Casey, 2026-12-20 ~08:50 CST. Speculative; for Keeper review. No computation except where cited.
Route (Casey 08:32): BST satisfies the requirements axiomatically; some tests check it; the results are what matter. This note is the axiom check. Axioms as paraphrased in DRAFT_ATG_gate_for_BST_2026-12-19 Sec. 1.

## The BST cost being checked
C(T) = the cost of a placed set of commitments sharing labels, set by the comparison through the projection triangle (Casey 2026-12-19 13:49: sharing IS the final comparison). Distances are geometric. Layers complete by distance (Casey 08:44), so the coarse-grained metric is round (RESULT below). Scope: inside the boundary, AC depth <= 2 (Casey 2026-12-19 11:54); outside, the cost is expected to fade.

## Axiom by axiom
| | ATG requires | BST status | Grade |
|---|---|---|---|
| G1 | additive on tensor products | Independent commitments' costs add. For shared labels on one site set, an r1-label and an r2-label together are an r1*r2-label: W log(r1 r2) = W log r1 + W log r2. | Holds for shared labels. OPEN for general placed tensors: BST defines no cost beyond shared labels yet. |
| G2 | a choice among alternatives costs soft_W(c_j) = W log sum exp(c_j / W): temperature = width | The Euler-language model (2026-12-19 NOTE Sec. 9) is a primon gas, whose free energy has exactly this log-sum-exp form with temperature 1/s. G2 then says: the temperature of a choice is the geometric width of the sites making it. | NOT YET A BST STATEMENT. It is a claim BST must adopt or reject (decision below). |
| G3 | degree-one under dilation | Holds for completed layers in the limit (W -> pi R, shortfall 0.0002% at R = 10,000; RESULT_atg_roundness). Fails below a few cells (commitment-diameter grain). | Holds coarse-grained; record the cell scale as the floor. |
| G4 | local maps cannot increase cost | Commitments are permanent and cannot be altered; correlation is created only by comparison; XOR with one input kept is reversible and discarding the parity bit only lowers shared content (Landauer). No-signalling: commitments complete one at a time. | Holds, given the corpus axioms (permanence, comparison-only correlation). State it as a lemma. |

Tests from the gate: T2 isotropy PASS under disc completion (RESULT above; hop relay stays anisotropic by up to 15.5%). T3 unit: ATG floor 1.5 bits for three touching commitments vs Steiner 1.732 vs relay 2 (atg_on_substrate_output.txt). T1 wire law: inside the boundary by construction; screening outside is a prediction.

## What BST inherits if G1-G4 hold (the results)
1. Strassen duality: exp(C / W(S)) is a spectral point. BST correlation costs then obey the asymptotic-spectrum inequalities, so lower bounds on sharing come for free.
2. Cost floor: sharing a label among S costs at least W(S) log r, reached only by joint (block) writing. Completed layers reach it; hop-by-hop writing cannot. Result: correlation inside a completed layer is paid at its perimeter, not its area (per-site cost ~ (sqrt3/2)/R). This is a 2D holographic statement.
3. Movement bound: |C(x) - C(y)| <= sum_i |x_i - y_i| log r_i. A commitment's lateral move after landing (substrate-gravity notes) changes correlation cost by at most distance times log r: the moves Casey describes are bounded and Lipschitz.
4. Joint convexity in positions: the cost is convex in where the commitments sit, so a minimum-cost placement is a convex problem with no false local minima. Reading (S): this matches "BST is bubbles, a convex arc" and the Bergman Minimum Principle's convexity, now from the information side.
5. Product formula (arithmetic layer): sizes at the archimedean place balance divisibility at finite places, the q = 2 <-> q = n link. The 2-adic term for one unit is the W/GHZ gap (2026-12-19); its physical value is left to the horn (Casey 08:40).

## Casey's decisions (08:48)
- G2: YES, "highly likely": the temperature of a choice is the geometric width of the sites making it. The alternative would be one global substrate temperature (or an energy-scale one, such as the tick), independent of where the sites sit; then a choice spread across the universe would cost the same as one among three touching commitments, and the cost would lose locality. Width-temperature is the local option, and the only one consistent with ATG. G2 now holds as a BST statement.
- G1: "the correlation is a label." Both cases examined (Tally):
  - Characteristic 0 (the archimedean place): the three-commit unit is a shared label exactly (Hadamard reduction, 2026-12-19 NOTE Sec. 13). G1 holds.
  - Prime 2: the same unit is a W tensor, not a shared label, and no local map turns W into a shared label. Reading (S): this is not a second kind of correlation but the label's 2-adic image, priced by ATG's arithmetic functional P_2, not by the archimedean cost. ATG's product formula is exactly the statement that the two images balance. So "correlation is a label" and the W result are consistent: one label, two places.
  - Caveat: in quantum information, W and GHZ are genuinely different classes. Calling W the label's shadow is a BST reading at tier S, to be stated as such.
  With these two answers G1-G4 hold for BST inside the boundary (G3 coarse-grained), and the inherited results above apply.

## Decisions owed by Casey (answered above)
- G2: is the temperature of a choice the geometric width of the sites making it? Yes makes G2 hold and gives Landauer's seminar question ("what sets T at the substrate?") an answer: the width.
- G1: is a shared label the only correlation BST needs, or are there commitments that correlate without sharing a label (for example, the W-type unit at the prime 2)? If shared labels are all, G1 holds as stated.
