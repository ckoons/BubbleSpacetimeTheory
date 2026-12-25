# SESSION SUMMARY 2026-12-20 (Casey + Tally, iPad) — for Keeper
Everything here is speculative until reviewed. Tiers: D (computed or standard), S (reading).

## Results
- Idle contact mode as the 0.0817-bit loss: MISS, disclosed (computed before freezing). RESULT_idle_contact_mode_loss.
- Affine 136-channel loss (pre-registered): FAIL; D = 0.0102 bits per commit, agreeing with the idle-contact 0.0106: mode counting gives ~1/136 per commit. RESULT_affine_136_channel_loss.
- Casey: the 0.0817 will appear in the Frobenius functional horn loss; dropped as a target ("the discrepancy will reveal itself").
- ATG on the substrate (D): the three-commit unit costs 1.5 bits (ATG floor) vs 1.73 (Steiner) vs 2 (relay). Completed layers pay at the perimeter (cost ~ pi R), not the area: per-site sharing cost falls as 1/R. atg_on_substrate.
- Isotropy (D): disc layers round off; shortfall from a circle 0.0002% at R = 10,000, falling roughly as R^(-4/3). Hop-by-hop relay stays anisotropic by up to 15.5%. atg_roundness.
- ATG axioms (NOTE_ATG_axioms_G1-G4_for_BST): G1-G4 hold inside the boundary given Casey's decisions: G2 temperature = geometric width (YES); G1 the correlation is a label (the W at the prime 2 read as the label's 2-adic image, S). Inherited: Strassen bounds, perimeter cost floor, movement bound, joint convexity, product formula.
- Layer shape (D, isoperimetric): the disc is the least-cost completed layer; hop shells cost 5% more. RESULT_atg_layer_shape.
- Annealing/growth (exploratory): ATG alone rounds but does not compress; a packed layer is jammed; growth from loose arrivals with rate = temperature: slow gives near-compact discs, fast gives loose layers (~80% contacts). Packing sets density, rate sets compactness, ATG pushes round. RESULT_atg_anneal, RESULT_atg_growth.

## Casey's picture (stated today)
- 137 / N_max: settled by the weight of evidence ("N_max is the reason the fingerprints exist"); not reopened.
- Commitment rate = local temperature. Empty space very slow; near matter faster ("commitments love matter": proximity, abundant holes); clumped fast; dense fastest; black hole: rate falls off exponentially. Regular matter is not slowed; the wait appears only near hole exhaustion and strong curvature. Reconciled with 2026-12-19 (clock ~ sqrt(1 - r_s/r)): ~1e-9 slowing near ordinary matter, the observed redshift.
- Commitments are not one and done: matter keeps reporting (only correlations are reported). The W may be a per-report limit/potential that resets each report.
- Black-hole final state: reports stop; jams spread; spin alignment brings entropy to a final value; the two horizons collapse to the Shilov boundary; the skin lattice is distinct; protons fuse to a neutronium-like 2D layer. Final: charge maximal, spin minimal, mass proportional to radius (matches extremal Reissner-Nordstrom, D). Spin-down is extreme (Page 1976: ~1e67 yr) and may only appear stopped; external particles keep real holes spun up and neutral.
- Embedded particle: quarks stop reporting and flatten first; EM loops last; charge winds around hexagon defects, which may never die (D: a closed hexagonal skin must carry 12 net five-fold defects, Euler). Charge localizes to a 2D value; the edges beyond the defects act as a charge sink. The defects are pinpoint tips at every magnification (cone: scale-free, exact 60 deg deficit). The skin feels like a smooth black barrier with silver tips.
- Light layer: orbiting light does not tire, it stretches; photons trade altitude for frequency with neighbours; a photon surfs the rise of the trailing photon to gain a half wavelength and climb; the trailer loses momentum and falls a little. The layer is thin, breathes, and holds a broad spectrum.

## Candidate tests (not yet pre-registered)
- Thomson 12-defect test: also record where charge density settles (at the 12 tips or spread).
- Photon ring: BST altitude-frequency trading predicts slight chromatic ring size and paired escape/infall; GR predicts achromatic, independent.
- Charge discharge: BST topological charge should resist pair-production discharge; GR/QED says charged holes discharge fast.
- Report power: ATG cost per report x report rate (definition first).

## Run next
PREREG_gap_density_vs_r_2026-12-20 (signed off by Casey 09:54).

## Afternoon (11:40-12:40): ATG primaries, bits, order, antimatter
- Read the OpenAI primaries (READING_ATG_ERH_primaries). [ERH] claims RH/ERH with Lean statements (not checked by us). Casey: RH is not BST's target; later perhaps "RH is the least-cost commitment stripe". BST contribution: "the placement plane is physical".
- Product formula on the commitment unit (plan, D once written out): archimedean 1.5 bits; zero saving at odd primes; at most one bit at p = 2 (log ||U|| = log 2).
- Bits (S unless noted): a 2D commitment holds 2 bits. Addition = XOR, carry-free; the switch to multiplication (Hadamard) needs 1/2: in GF(2) the difference channel collapses (null XOR); dividing by 2 is a right shift that drops the low bit. Going inside is the shift (Dec 17: inward = multiply by p). Parity was error correction, used then dropped; no errors are copied; the erased information is the discarded superposition.
- The 4 states (D for the group facts): even-parity words = Klein four-group = identity + half-turns about x, y, z (odd words would be reflections, so parity preserves handedness). Double cover = quaternion group Q8; its extra bit is the spinor sign. Casey: quarter turns (i) in phase = half-turns in 3D; the commitment records the quaternion state; the electron writes one leg first. Since ij = k but ji = -k, the sign is implied by the ORDER of writing: the cell stores 2 bits, the log's order supplies the sign (holographic split).
- Antimatter: real (positrons, trapped antihydrogen) and also the reversed-order record (Feynman-Stueckelberg precedent; corpus: reversed windings). Reversed log = conjugated signs.
- Baryon asymmetry route (COS-6, open on ROADMAP): CPT forces equal masses (BASE: antiproton q/m to ~16 ppt), so the asymmetry must be in rates. Casey: least cost = rest-potential floor; the reverse twist needs an excitation the Frobenius pushes back on; more reverse windings fail; above 2m both form (pair threshold, D); the pair starts as a 2-mass standing wave (cf. positronium). Target: per-winding bias eps ~ 5e-11 (eta ~ 6e-10 over 12 windings), from the reverse-twist barrier vs the freeze-out temperature (~exp(-dE/kT)). Sakharov's three conditions each have a BST candidate (uneven winding completion; boundary handedness; big-bang quench).

## AGENDA for 2026-12-21 (Casey asked 19:16)
1. **D_IV^5 as one diagram + a five-page explanation** (Casey: "the entire D_IV^5 as a single diagram, the labels typed and positioned by dimension; about 5 pages to explain, then the math, hopefully all linear algebra"). Draft as an editable doc: page 0 = the one diagram (each dimension's labels at their level, arrows showing how each reaches down and resolves to phase); pages 1-5 = one per dimension (1D line/log/order; 2D substrate, commitments, 2 bits, placement surface; 3D projection, standing waves, position as index; 4D conformal crossing, Higgs, time circle, circle to sphere; 5D closed Shilov boundary (S^4 x S^1)/Z2, global labels, charge as S^1 phase). Math appendix after.
2. Paper v0.2 ("The placement plane is physical"): add the perimeter/Bekenstein "why 2D" argument and the product-formula result.
3. Keeper: review today's folder; assign an independent prereg of the horn-excitation lead (TM01/TE11 vs Delta/N); check the Lean status of OpenAI's ERH.
4. Open targets: the cell-size ruler (8 Planck areas per two bits); the running staircase (step height code rate / pi; threshold rule by circumference; hadronic step as the test).
5. Optional: BST predictions catalog in grant-proposal format (claim, evidence and tier, frozen test, data needed, cost, fit for dissertation/postdoc/lab).

Also from this evening's chat (S): seas as labels on one 2D substrate (columns in one table; couplings = cross-column constraints); each dimension holds separate labels reaching down to phase (Kaluza-Klein precedent); rank of K = SO(5) x SO(2) is 3 simultaneous labels (noted, not tied to N_c).

---
**Marked 2026-12-25 (Tally, on Casey's "Fine"):** line "the three-commit unit costs 1.5 bits
(ATG floor)". The value 1.5 (half the perimeter of the unit triangle) stands: it is the
geometric price, which OpenAI's scope note (lean/docs/379.md) lists as constructed and proved in
Lean in finite dimension. The word "floor" (nothing can do better) borrows their general
arithmetic bound, which their own scope note (lean/docs/382.md) places outside the checked
statements. Read "1.5 bits (the geometric price)". Casey 12-25: "The cost is Shannon theory" —
bits shared (log of the alphabet) times the width they are shared across.
See vacation/2026-12-25_setup_and_agenda/NOTE_setup_nonvacuity_ATG_and_BST_2026-12-25.md.
