# PREREG: the Higgs as a Wilson line on the 137-circle (to run next session)
*Casey + Claude, 2026-12-15 18:41–18:56 CST. Written BEFORE any computation. Nothing below has been run.*

## Casey's picture (verbatim)
- 18:41: "Higgs suppresses part of the modes in higher dimensions at least; the top cutoff anomaly where Higgs achieves mass is sort of synthetic closed windings."
- 18:46: "Compactification on the circle. Charge etc., all the components of BST exactly as designed. Higgs is just a higher-dimensional representation of the same commitment process; it sort of leaks downward, or it's simply passing information."
- 18:48: "Higgs closed windings is a big clue: it is sort of our 'scale' all the way down, and again I bet the F₁ algebra explains this."
- 18:50: "Can we have a hyperbolic circle?" 18:52: "All three should be tested." 18:54: "Yes to chirality; I sort of see the flip with the multiply by i."

## Standard anchors (D)
- Gauge–Higgs unification (Manton 1979; Hosotani 1983): the extra-dimensional component of a gauge field is a 4D Higgs; its value is the Wilson line (phase around the compact circle). The one-loop potential comes only from windings around the circle and is finite and cutoff-independent (Hatanaka–Inami–Lim 1998).
- Flat circles typically give m_H too light; warped geometry gives realistic m_H (Agashe–Contino–Pomarol 2005).
- Chirality needs an orbifold (S¹/ℤ₂); the Shilov boundary is (S⁴ × S¹)/ℤ₂.
- Iwasawa decomposition G = KAN of SO(5,2): K (rotations: circles, elliptic), A (boosts: hyperbolas, dim A = rank = 2), N (null translations: horocycles, parabolic).

## BST-specific element (S)
On a circle of 137 discrete positions, a closed winding's phase is a 137th root of unity: θ = 2πk/137 (F_{1^137}-type quantisation; the circle → point limit is F₁). Ordinary gauge–Higgs models allow continuous θ.

## Design (frozen)
- **Field content (Casey 18:54):** only the commitment/EM gauge field winds.
- **Twist per turn:** T = −1 (ℤ₂; PRIMARY) and T = i (ℤ₄ quarter-twist; SECONDARY). Note: i² = −1.
- **Geometries (Casey: all three):**
  - K: geodesic circle in a complex geodesic (Poincaré disc) of D_IV⁵, at BOTH holomorphic-sectional-curvature extremes (ratio 2 = rank);
  - A: boost / rapidity direction, discretised with exponential spacing;
  - N: horocycle tangent to the boundary (modes ∝ e^{2πinx} e^{−2πny}).
- **Stage 1 (quick):** minimise the one-loop potential over the allowed θ = 2πk/137; report k_min and the implied ratio of the electroweak scale to the circle's mode spacing (k_min/137). Compare with the corpus's derived Fermi scale only after k_min is recorded.
- **Stage 2:** m_H/m_W from the curvature of the potential at θ_min. Conventions (couplings, normalisations) taken from Hatanaka–Inami–Lim 1998 (flat) and Agashe–Contino–Pomarol 2005 (warped), written into the code header before the first run.
- **Targets:** m_H/m_W = 125.20/80.37 = 1.558 (PDG); corpus m_H = 125.11 GeV as a second reference.
- **Tiers:** STRONG within 0.1%; CLOSE within 1%; SIZE within a factor 2; FAIL otherwise.
- **Look-elsewhere:** up to 8 cells (K × 2 curvatures, A, N; × 2 twists). A single hit pays ×8; a hit counts only if the PRIMARY twist and the geometry Casey names in advance as preferred agree.
- **Foreseen risk:** flat-like cells give m_H too light; warping (A, N, curved K) is expected to matter.

## AMENDMENT H1 (18:57, still before any computation)
Casey 18:56: "I suspect the latter: the two directions multiplied by i."
- PRIMARY twist is now T = i (ℤ₄ quarter-twist) per winding direction; T = −1 becomes SECONDARY. The swap is legitimate because nothing has been run.
- Reading: each of the two directions picks up i, so the bidirectional (charge) loop as a whole picks up i·i = −1, which is the Shilov ℤ₂. The ℤ₂ is recovered as the product of two quarter-twists.
- Open precision point (to settle before running): does the reversed direction pick up i (product −1, as read here) or its conjugate −i (product +1, no net flip)? The two give different potentials. Default if unanswered: both directions pick up i.

## AMENDMENT H2 (19:16, still before any computation)
Casey 19:14: "The lifts always rotate in the same direction, hence i. And yes, on the 'way back' −i. It's convention really."
- PRIMARY twist: α = π/2 on a one-way traversal (i outward, −i on the return, i.e. the conjugate). This is the standard twisted boundary condition for a complex field (field picks up e^{iα}, its conjugate e^{−iα}). The labelling of +i vs −i is convention; the conjugate-on-return choice is physics: a round trip carries i·(−i) = +1, no net flip.
- Consequence: the Shilov ℤ₂ (−1) is NOT produced by the circle's twist. It stays where DEF Sec. 3 put it: fiber half-turn plus the S⁴ antipode at the external contact. Chirality: all lifts rotating the same way = a fixed handedness.
- Cells now: PRIMARY α = π/2; SECONDARY α = π (the −1 flip); the earlier "i both ways" (net −1) is dropped as superseded. Look-elsewhere count unchanged (2 twists × 4 geometry cells).

## Casey 19:14 (recorded for the Stage 2 design)
"Higgs is the potential sea gaining mass because of curvature as it 'approaches' the dimensional boundary."
Standard anchors to use when fixing Stage 2 conventions (before running):
- Warped geometry (Randall–Sundrum 1999): a Higgs localised near the boundary (IR brane) gets the electroweak scale from the warp factor; curvature sets its mass.
- Anti-de Sitter: a scalar's mass is tied to its boundary scaling dimension, m²L² = Δ(Δ − d). Slightly negative m² (the Higgs's −μ²) is stable above the Breitenlohner–Freedman bound m²L² ≥ −d²/4 (d = 5 for SO(5,2) ⊃ AdS₆ isometry). Candidate BST link (S, to be checked): Δ ↔ the Wallach-set weights (0, 3/2, …).

## AMENDMENT H3 (2026-12-16 09:14, before ANY computation): two design flaws found
1. **Gauge-field-only content is degenerate.** With only the commitment/EM gauge field winding, the twist can be absorbed into the Wilson phase; the one-loop potential then depends only on θ + α and is minimised at θ_min = −α, the unbroken vacuum (m_W = 0). Standard in gauge–Higgs unification: breaking requires matter (fermion) windings with boundary conditions different from the gauge field's. Stage 1 as frozen at H1/H2 would return a trivial answer. NOT RUN.
2. **The quarter-twist i is not a 137th root of unity** (4 ∤ 137), so θ = 2πk/137 can never realise the frozen twist α = π/2 exactly. It IS realised on the multiplicative circle μ₁₃₆ of F₁₃₇ = μ₁₃₆ ∪ {0} (4 | 136; 37² ≡ −1 mod 137). Proposal: the Wilson phase lives on the 136-element circle; 137 counts states (cf. Haldane sphere: 136 flux quanta → 137 lowest-level states).
**Decisions requested from Casey before re-freezing:** (a) matter windings: proposed charged leptons (e, μ, τ) with fermion twist −1 plus the lift twist i (quarks optional, with colour factors); (b) the phase circle: 136 (recommended) or 137.

## AMENDMENT H4 (2026-12-16 09:20, before any computation): re-frozen design for Stage 1
Casey 09:17: "Yes, perhaps matter windings. Don't know if they are 'insulating' the other windings. The phase circle may 'complete' at 136 to permit a 'contact' or winding point."
- **Circle:** the Wilson phase lives on N = 136 sites (μ₁₃₆, where the quarter-twist i is exact); θ = 2πk/136. The 137th element (0) is the contact point, not a phase. N = 137 is run alongside for comparison only.
- **Gauge group:** minimal SU(2), Wilson phase in the Cartan direction. Gauge (W±) KK towers: charge 1, 3 polarisations × 2 states = weight 6, bosonic. The lift twist i is common to all fields and is absorbed into θ.
- **Matter windings:** fermion doublets, charge ½ (fundamental), 4 dof (5D Dirac) × 2 states = weight 8 per doublet, fermionic, twist π RELATIVE to the gauge field (the fermion half-turn). Cells: N_f = 3 (leptons only, PRIMARY) and N_f = 12 (leptons + quarks with 3 colours). N_f = 0 is the control (must give θ_min = 0: unbroken).
- **Potential (Stage 1a, flat circle K, lattice):** V(θ) = Σ_species s·w·Σ_{k=0}^{N−1} F(m_k), with m_k = 2|sin(π(k + φ)/N)| (lattice KK masses, units 1/a), φ = qθ/2π + twist/2π, F(m) = m⁴(ln m² − 3/2) (Coleman–Weinberg form; θ-independent constants drop out), s = +1 bosons, −1 fermions.
- **Readout (descriptive, no pass/fail at Stage 1):** k_min and θ_min/π for each cell; whether breaking is nontrivial (θ_min ≠ 0). Stage 2 (m_H/m_W, needs the 4D gauge-coupling normalisation, to be fixed from Hatanaka–Inami–Lim 1998 before running) carries the pass/fail. Warped geometries A and N follow after K.

## AMENDMENT H5 (2026-12-16 09:46, before any SO(5) computation): redesign after Stage 1a
Casey 09:38–09:43: "Yes [SO(5) × SO(2)] … separate tests. Does matter have a 'thick' winding pattern? I'd expect matter to cover the 137/contact point until aligned." "It's not tuning c. At high energy the insulation 'fails' or the winding tension pulls away from the contact. 1. I think of the SO(5) direction as a barb. 2. Assume untuned thickness. 3. If top, I think the winding must be heavy, but perhaps the top contracts at high energy. Big accelerations. Sort of GR."
- **Gauge windings:** SO(5) × SO(2) (= K; minimal composite Higgs SO(5) × U(1)_X → SO(4) × U(1)_X; coset SO(5)/SO(4) = S⁴ = Casey's "barb").
- **Geometries:** warped A (boost direction) and N (horocycle), run SEPARATELY; implementation as a deconstructed warped chain on 136 sites (phase circle μ₁₃₆; the contact point = the 137th state carried by matter).
- **Matter thickness, untuned canonical values:** TEST 1 (leptons only): c = +½ (flat, conformal profile). TEST 2 (top-like, separate): c = −½ (boundary-hugging, "covers the contact"). Matter in the SO(5) fundamental (5); the 10 as a recorded alternative, not run unless frozen.
- **Energy dependence** (insulation fails at high energy; top contracts, GR-like): recorded as a Stage 3 idea, c(E); NOT part of Stages 1–2.
- **OPEN, must be fixed from BST geometry before running:** the total warp (UV/IR scale ratio). Candidates: Bergman curvature × 136-step chain length; a ratio of 137 across the chain; other (Casey). Choosing it to hit 10¹⁶ or m_H would be fitting and is forbidden.

## AMENDMENT H6 (2026-12-16 09:55, before any SO(5) computation): warp and Stage 2 target
Casey 09:47: "Bergman for physicists. 137 if that fails, or both. Look at the corpus for your Higgs question. I think this is curvature completing the windings because of Higgs geometry. It sort of rolls up to the boundary and the boundary completes a circuit."
- **Warp (fixed):** the 136 phase sites on a hyperbolic circle, one Bergman length apart; 2π·L·sinh(ρ/L) = 136 with L = 1/√|K|; warp = e^{ρ/L}. Bergman holomorphic sectional curvature pinched in [−2/5, −1/5] (corpus, toy 5754; the older "−2/7" was a genus/g conflation): warp ≈ 27.4 (K = −2/5) and ≈ 19.4 (K = −1/5), both run. SECONDARY: warp = 137.
- **Geometry reading:** the interval S¹/ℤ₂ (circuit completed by reflection at the boundary) = BST's (S⁴ × S¹)/ℤ₂; the Higgs profile is IR-localised ("rolls up to the boundary").
- **Stage 2 target (corpus, pre-existing):** Route B, m_H/m_W = (π/2)(1 − α) = 1.5593 (measured 125.20/80.37 = 1.5578). The sharpened test: does the quarter-twist warped potential give m_H/m_W = π/2 at LEADING order (1.5708), with (1 − α) as a boundary correction? Tiers unchanged (vs both 1.5708 at leading order and 1.5578 measured). Route A (λ = 1/√60, m_H = 125.11 GeV) is recorded for cross-checking.
- **Bookkeeping:** Route B's source label "T231" clashes with the registry (T231 = Larmor precession); flagged for Keeper.
- **Implementation:** deconstructed warped chain (discrete composite-Higgs type), validated against a published MCHM/4DCHM result BEFORE any cell is run.

## AMENDMENT H7 (2026-12-16 10:03, before computing): Gauss-sum (Vernier) frustration
Casey 09:54/09:59: "The tension between windings 136 and full contact; uncovered, it's mass, with the boundary pinch a complete circuit." "This is better by far. The Frobenius is implicit." (Earlier freezes may still be tested.)
Correction recorded: the Gauss-sum structure holds for EVERY prime p (|g| = √p; F_p = μ_{p−1} ∪ {0}); it proves the p − 1 / p relationship is necessary and exact, NOT that p = 137.

**Construction (S: modelling choice, stated before running):**
- Gauge windings live on the multiplicative circle μ₁₃₆; channel j = the multiplicative character χ_j (χ_j(3^k) = e^{2πijk/136}); the Wilson phase θ shifts channel j: lattice mass m_j(θ) = 2|sin(π(j + θ/2π)/136)|; bosonic, weight 6.
- Matter windings live on the 137 additive states (including the contact 0). Re-expressed in the gauge's multiplicative channels via the exact identity e^{2πix/p} = (1/(p−1)) Σ_χ g(χ̄) χ(x), so channel j carries weight |g_j|²/136² (Parseval: Σ_j |g_j|² = 1 + 135·137 = 136²) and an intrinsic phase φ_j = arg g(χ̄_j). That phase acts as the channel's preferred offset (the Vernier frustration): m_j(θ) = 2|sin(π(j + (θ + φ_j + π)/2π)/136)| (the +π is the fermion half-turn, as in H4). Fermionic, total weight 8·N_f.
- Potential: V(θ) = Σ_species s·Σ_j w_j F(m_j), with F(m) = m⁴(ln m² − 3/2), as in Stage 1a.
**Stage 1b (flat, quick):** N_f = 3 (PRIMARY), 12. CONTROL: set every φ_j = 0; this must reproduce Stage 1a (θ_min = 0, unbroken).
**Readout:** θ_min (scan of 4096 points on [0, 2π)); whether nontrivial. Then, only if nontrivial: the warped SO(5) × SO(2) build (H5/H6) and Stage 2 against Route B (π/2)(1 − α).

## AMENDMENT H8 (2026-12-16 10:30 CST+8, written BEFORE computing): textbook skeleton + BST inputs
Casey (10:22): "the textbook gives us good leads; when in doubt apply BST." (10:26): "all tests are fine." Higgs = the uneaten leftover component.

**Skeleton (fixed, no freedom):** PDG 2024 Eq. (10.26): M_W² = ρ̂ ĉ²_Z M_Z², ĉ²_Z = 1 − ŝ²_Z (MS-bar at M_Z). ρ̂ = 1.01016 ± 0.00009 (PDG, SM loops, top-dominated). M_Z = 91.1876 GeV.
**BST input (corpus only, nothing new):** ŝ²_Z = 3/13 = N_c/(N_c+2n_C).

**Test 3 (main):** predict M_W from 3/13 through the skeleton.
- Measured: 80.3692 ± 0.0133 (PDG listing avg, excl. CDF); review fit 80.360 ± 0.012; with CDF 80.3946 ± 0.0115.
- Tiers: PASS |Δ| ≤ 2σ (≈27 MeV); MARGINAL ≤ 5σ; FAIL > 5σ.
- Caveats frozen now: (a) ρ̂ uses SM loops with measured m_t, m_H — BST's m_t 172.83 changes Δρ by ~0.3% of 0.010, negligible (state it, compute it). (b) The control: the skeleton with measured ŝ² = 0.23129 must reproduce M_W within its own error, else the skeleton is mis-applied. (c) 3/13 vs measured ŝ² is itself −0.19% (≈ 110σ on ŝ²); Test 3 asks only whether the *mass* lands, i.e. how much of the ŝ² miss the mass is sensitive to.
- Also report: on-shell s²_W implied = 1 − M_W²/M_Z².

**Test 4 (secondary):** can the contact triangle (11, 4, √137) give 3/13 by a rule fixed in advance? Rule frozen: none proposed yet — reported as OPEN, not computed.
**Higgs:** report m_H predicted from Route B (π/2)(1−α)·M_W(Test 3) vs 125.20 ± 0.11 GeV (PDG 2024), same tiers.
