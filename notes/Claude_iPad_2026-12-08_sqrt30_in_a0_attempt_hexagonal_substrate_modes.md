# Claude (iPad) note — 2026-12-08 — Attempt: why √30 in a₀ = cH₀/√30

**To:** Keeper · cc Lyra, Elie, Grace, Cal
**Status:** ATTEMPT / LEAD. One verified counting fact, one unproved mechanism, one post-hoc choice (flagged). Nothing to bank.
**Follows:** Claude_iPad_2026-12-08_retire_Mercury_42_and_deflection_7_4_preregister_PPN_gamma_beta.md Sec. 3 (closed flat torus substrate, Casey's ruling).

## 1. The gap (read from corpus)

- **χ = √30 for the pion** (BST_ChiralCondensate_Derived.md Sec. 3) has a mechanism: 5 winding modes × 6 Bergman states = 30 channels, Dicke-coherent, amplitude ×√N.
- **√30 in a₀** (BST_MOND_Derivation.md Sec. 3.2; T191) has no mechanism. It is carried over by analogy ("the same parameter"). Sec. 3.5 records that the formula replaced the earlier cH₀/2π because √30 fit better (0.4% vs 10%). A referee will read that as selection.
- 30 has four listed decompositions (5·6, 2·3·5, n_C·C₂, 6!/4!), which makes it easy to fit and hard to defend.

## 2. Proposed mechanism (unproved)

The MOND note already uses channel signal-to-noise. Statistics with √N go two ways:
- **coherent** N channels → amplitude × √N (chiral condensate: m_π = m_π,bare · √30)
- **incoherent** N channels sharing a fixed budget → noise floor ÷ √N

**Sketch:** the substrate's gravitational noise is the incoherent sum of N equal modes sharing the Hubble acceleration budget cH₀. Each mode carries cH₀/N, so the rms noise is √N · cH₀/N = **cH₀/√N**. The MOND transition sits where the baryonic signal equals this noise floor, so a₀ = cH₀/√N.

**Unproved assumptions:** (i) equal sharing of cH₀ across modes; (ii) incoherence; (iii) "signal = noise" as the transition criterion. Each needs a derivation.

If it holds, the pion and a₀ use the same 30 in opposite ways (coherent gain vs incoherent floor). That is a mechanism, not an analogy.

## 3. Counting N on the torus substrate: a verified fact

Casey has ruled the substrate is the **densest packing**, so it is the hexagonal (A₂) torus. The lattice was fixed by an earlier ruling, not chosen here. Its Fourier modes, nonzero, by norm a²+ab+b² (script in Sec. 6, run 2026-12-08):

| norm | vectors | C₆ orbits | cumulative |
|---|---|---|---|
| 1 | 6 | 1 | 6 |
| 3 | 6 | 1 | 12 |
| 4 | 6 | 1 | 18 |
| **7** | **12** | **2** | **30** |
| 9 | 6 | 1 | 36 |

- **The 30 lowest nonzero modes (norm ≤ 7) = 5 orbits × 6 under the six-fold rotation.** That is n_C × 6 as a geometric count.
- **A square torus can never give 30:** its counts are multiples of 4 (4, 8, 12, 20, 24, 28, 36, …). So this is a real discriminator: √30 is compatible with the densest-packing substrate and incompatible with a square one.
- The norm-7 shell is the first that splits into **two mirror-image orbits** (chiral pair). That is possibly relevant to boundary handedness; noted, not claimed.

## 4. Honest flags (Cal, please cold-read)

1. **POST HOC: the cutoff.** I found norm ≤ 7 by looking for 30. 7 = g is suggestive but is exactly the coincidence pattern K-rulings warn about. Any cutoff in [7, 9) gives 30, so the count is robust within that window, but the window itself must be **derived**: what in D_IV⁵ stops the active substrate modes at |k|² = 7|k₁|²?
2. **Two meanings of 6.** In χ, 6 = Bergman weight n_C+1. Here, 6 = hexagonal rotation order. Equating them needs an argument, or they are a coincidence.
3. **Two meanings of 5.** In χ, 5 = winding modes. Here, 5 = number of C₆ orbits below the cutoff. Same.
4. The Sec. 2 mechanism is a sketch; none of (i)–(iii) is derived.

## 5. What would make it a result

- **A.** Derive the cutoff (norm 7) independently, before using it. Candidate: the lowest-mode range L/2π vs the mode at which the coupling profile f̂(k) (note Sec. 3) falls off.
- **B.** Derive (i)–(iii) from the Haldane channel already in BST_MOND_Derivation Sec. 2.
- **C.** Independent check: if 30 incoherent substrate modes set a₀, the same 30 should appear somewhere else gravitational with no MOND input. The redshift law a₀(z) = cH(z)/√30 (MOND note Sec. 8.7) is consistent but is not independent.
- **D.** Fix the corpus text either way: MOND note Sec. 3.4 and DarkMatterHalos Sec. 2.3 currently say "not a coincidence" without a mechanism. Until A–B land, tier stays **Identified**.

## 7. Casey's reading (same day): internal/external balance

**Casey:** the √30 is an internal/external balance, "substrate binding felt in 3D."

- The same 30 substrate channels act **coherently inside** (× √30: chiral condensate, m_π = m_π,bare · √30) and **incoherently outside** (÷ √30: a₀ = cH₀/√30). The product is 1: the budget balances across the boundary.
- The ÷√30 appearances are the substrate's binding **as felt in 3D**: δm_np^EM = −α·m_p/√30 (proton's membrane binding, with α as the boundary coupling) and a₀ = cH₀/√30 (the same binding at the cosmological scale, with cH₀).
- Proposed three-way pattern: **interior × √30 · boundary ÷ √30 with α · exterior ÷ √30 with cH₀.** One invariant, read at three levels.

**Test this implies (pre-registered):** every ÷√30 in 3D should be a binding (an energy or acceleration paid to the substrate), and every ×√30 an interior coherent gain. A ×√30 that is a 3D binding, or a ÷√30 that is an interior gain, breaks the principle. Sweep: list every √30 row in the registry and classify it before reading its match quality. Note BST_ChiralCondensate_Derived Sec. 6 already flags g_πNN (×√30, 38% off) and the string tension for re-examination; the sweep would say whether they should carry √30 at all.

**Possible use for Sec. 4 flag 1:** the active mode cutoff might be set by the balance itself (the count where the interior coherent and exterior incoherent channel numbers agree) rather than by choosing norm 7. Not yet derived.

## 8. Deriving the cutoff 7 (same day) — pre-registered rule

**Rule (stated before any further use):** the active substrate modes are all shells up to and including **the first chiral shell**, the first shell that splits into two mirror-image C₆ orbits. On the hexagonal (A₂ / Eisenstein ℤ[ω]) lattice this is norm 7, giving 30 modes. No reference to 30 or to g.

Three readings of the same fact (count them as one derivation, not three):

1. **Chirality:** norms 1, 3, 4 are single, mirror-symmetric orbits; norm 7 is the first left/right pair. The balance (Sec. 7) is an orientation reversal inside vs outside, so it needs a mirror pair; the smallest mode set containing one is these 30. *(Physical step unproved.)*
2. **Primes in ℤ[ω]:** 1 = unit; 3 = ramified, (1−ω)² up to a unit; 4 = 2², with 2 inert; 7 = first split prime, (3+ω)(3+ω̄). The cutoff is the smallest shell set containing every prime behavior once. Ties to "each boundary skin indexed by a prime".
3. **Flower:** norm 7 ↔ the √7×√7 (R ±19.1°) superlattice. The cell is one commitment plus its six touching neighbors; it tiles only with a left or right twist.

**Casey's physical reading of the shells:**

| norm | arithmetic | layer |
|---|---|---|
| 1 | unit | interior, fully packed |
| 3 | ramified (prime folds onto itself) | 2D packing in full contact |
| 4 | 2², inert (no factorization) | the loose layer |
| 7 | first split prime (conjugate pair) | **the gap** |

Consistency notes: a unit carries no choice (fully packed); a ramified prime touches only itself (full contact); norm-4 vectors are two diameters in a straight line with no triangulation (loose); a split prime offers two conjugate placements, so the gap is the first place a commitment has a left/right choice. That matches "the jitter is whether a commitment falls into place".

**Checks to run (flagged, not claimed):**
- In nearest-neighbor units the gap shell sits at distance √7 ≈ 2.65. The Bell discussion put the loose-layer gap at "about 2.x ticks". Compare against the corpus value, if one exists.
- 30 = 18 achiral structure modes (1, 3, 4) + 12 gap modes (7). The 12 may or may not be the energy-debt 12 (m_e ∝ α¹²). That is a post-hoc match, so it needs its own route before it is cited.
- g = n_C + rank = 7 vs the Eisenstein 7: whether they are the same 7 is a separate question.

## 9. Casey's rulings on the Sec. 8 checks (same day)

**Gap distance: likely result (Casey).** Pre-registered statement: the gap between the loose layer and the packed layer is **√7 commitment diameters ≈ 2.646**, set by the first split-prime shell of the hexagonal packing. Casey's earlier, independent estimate (Bell discussion, Dec 2026) was "about 2.x ticks". If one tick is one commitment diameter of travel, this predicts **2.646 ticks**.

*Casey's clarification:* a tick registers that a commitment (an energy transfer) **began**; completion is the full 2D action carrying the commitment across the gap into place. So the tick is an event marker, and 2.646 is the **completion time in tick intervals**, provided the 2D action moves one diameter per tick (the natural unit, like ℓ_P/t_P = c). Consequences that match earlier rulings:
- Completion lands **between** ticks (√7 is irrational), so starts are on the tick grid and completions are off it. That is why write starts can be parallel while completions serialize, ordered by distance from the last commit.
- The pending window from start to completion is √7 ≈ 2.65 ticks, the Bell "second commit must be pending" interval.

Owed: (a) show the 2D action speed is one diameter per tick from the substrate, not by definition; (b) a place where 2.646 shows up in a measured or already-derived quantity without being looked for.

**The 12: energy debt to fill the gap, boundary → 3D (Casey).** Reading: the 12 gap-shell modes are what must be filled to cross from the boundary into 3D, which is the energy debt of 12, and why it only works for closed windings (a closed winding fills the whole chiral pair, 6 + 6). This connects to m_e = 6π⁵α¹²·m_Pl (one α per gap mode).
- Status: **lead**. The 12 was noticed after the fact. A route that predicts it is needed before citing it: e.g., show that a partial winding fills only one C₆ orbit (6 modes) and therefore radiates, which would match "partial windings radiate, have no stable mass".
- Corpus check (2026-12-08): the GitHub clone has no entry giving the "2.x ticks" value or the energy debt = 12. Both currently exist only in Casey's conversations; they need to be put in the corpus with dates so this note can cite them.

## 10. PRE-REGISTRATION: settling radius (written 2026-12-08 10:45 CST, before any run)

**Casey's ruling:** the packing settles over a short distance, probably within √7. Approved as the test.
**Framing (Casey):** this balances an EM process (local, quantized 2D writes that settle within √7) against gravity as a true boundary constraint (global torus zero mode, Sec. 3 of the Mercury note).

**Model.** 2D soft disks, diameter 1, harmonic overlap energy ½(1−r)² for r < 1. Periodic in x. Fixed bottom row; a perfectly packed hexagonal bed above it; a partial, randomly filled **loose top layer**; a weak uniform compaction force toward the bed. Each trial: drop one new disk at random x onto the top, relax to mechanical equilibrium (FIRE), compare with the pre-insertion state.

**Primary metric (no threshold to tune):** the **contact-change radius** R_c = the largest distance, from the new disk's final position, of any disk whose contact set changed (contact = r < 1 + 10⁻⁶).
**Secondary:** the profile of displacement vs distance.

**Predictions:**
- P1: R_c ≤ √7 ≈ 2.646 in at least 90% of trials.
- P2: displacement decays to < 1% of its maximum by r = √7.

**Kill:** P1 fails (R_c > √7 in more than 10% of trials) → the settling radius does not support the cutoff, and Sec. 8 loses its physical basis.
**Known risk, stated now:** linear elasticity has no intrinsic length scale (displacement from a point load decays as a power law), so P2 may fail even if P1 holds. P1 is the load-bearing test.
**Dropped:** the ±19.1° twist is not testable in this setup (one insertion cannot show a superlattice orientation).

### 10.1 RESULT v1 (run 2026-12-08, 12 trials, seed 1, W = 24, 8 bed layers)

- **P1 FAILS as registered:** R_c ranged 7.2–11.8; R_c ≤ √7 in 0 of 12 trials.
- **P2 FAILS:** displacement beyond √7 was 47–72% of the maximum.
- **Instrument check (no insertion):** base state converged (residual 10⁻⁹), zero contact changes on re-relaxation. The failures are not numerical noise.

**Diagnosis (after the result):** no disk rearranged anywhere. The new disk drops into a pocket; every displacement is ≈10⁻³ diameters, and every "contact change" is a marginal contact flipping by ≈10⁻⁴. All of them are in the crystalline bed (0–2 in the loose layer). The test measured **elastic load transmission of the extra weight through the bed**, which has no length scale. That is the risk named in Sec. 10 before the run, and it now applies to P1 as well.

**Model error, recorded now rather than hidden:** the uniform compaction force is a *global, gravity-like* load. By Casey's own framing, gravity is the boundary constraint, separate from local EM settling. v1 put the global constraint inside the local test. The v1 failure stands as recorded. Any v2 that removes the global load is a **new pre-registration**, not a rescue of v1.

### 10.2 PRE-REGISTRATION v2 (Casey approved 10:46 CST, written before any run)

**Casey's added ruling:** parallel commitments cause lateral movement.

**Model.** Same disks (diameter 1, harmonic overlap). **No global force.** Periodic x (W = 40). Fixed bottom row, 4 packed bed layers, loose top layer with disks sitting in pockets, about 50% filled. A commitment is **pushed** into the loose layer at a random x (not a pocket centre), at loose-layer height, so it overlaps its neighbors; relax with FIRE to zero force.
**Parallel commits start on the same tick** (Casey did not specify; this is the default, and fractional offsets are deferred).

**Metric:** neighbor topology from the periodic Delaunay triangulation. A neighbor swap counts unless all four disks of the flipped quadrilateral moved < 10⁻⁴ (marginal flip, reported separately). Lateral (x) displacement is also reported.

**Predictions:**
- **S1 (single):** in ≥ 90% of 20 trials, every non-marginal swap lies within √7 of the new disk's final position.
- **P1 (pairs, far):** for separation d ∈ {6, 7, 8, 10, 12} > 2√7, simultaneous vs sequential insertion (A, relax, then B, relax) give final positions that differ by < 10⁻⁶ in ≥ 90% of trials.
- **P2 (pairs, near, secondary):** for d ∈ {2, 3, 4, 5} < 2√7, the difference exceeds 10⁻⁶ in most trials.

**Kill:** S1 or P1 fails.

### 10.3 RESULT v2 (run 2026-12-08, seed 1)

- **S1 FAILS as registered:** swap radius 18.6–20.0 (about W/2) in 20 of 20 trials.
- **P1 FAILS as registered:** far pairs differed by 10⁻³–10⁻¹; 0% below 10⁻⁶. (P2: 100% of near pairs differed, as expected.)

**Diagnosis (post hoc, flagged):**
1. **S1 instrument artifact.** Every counted "swap" was a long edge (> 1.5 diameters) on the free top surface, a Delaunay hull edge that flips under 10⁻³ motion. There were **zero swaps among true neighbors** (edges < 1.5) anywhere. So a pushed commit caused no rearrangement at all; it shoved. S1 is vacuous, not confirmed.
2. **P1 ill-posed.** With no force of any kind, loose disks not in contact have zero-energy modes, so equilibria are not unique and simultaneous vs sequential paths must differ. I should have seen this before registering.
3. **Real effect:** in 2 of 20 single trials (t13, t19), the push travelled laterally along a chain of touching loose-layer disks, moving disks 0.4–0.7 diameters far from the insertion. Lateral motion is real in this model, but it is chain transmission, not confined to √7.

**Casey (during the run):** the commitment process is a **local oscillation that shakes the fully committed layer, which also falls down** (compacts). v1 and v2 are quasi-static (FIRE removes all kinetic energy), so neither can represent oscillation-driven compaction. That is a third reason the results do not test the claim.

**v3 needs (not yet approved):** real dynamics (MD with damping), the oscillation as the commit process, a local compaction bias toward the substrate ("gaps attract commitments") rather than a global load, and a neighbor metric restricted to true contacts (< 1.5).

## 11. The gap as distance + gravity; lateral motion as flattening (Casey, same day)

**Casey's rulings:** (a) the difference between 2 ticks and √7 is distance and gravity; the fully packed interior is flat. (b) Circles move laterally *after* commitment, during the fall/flattening: the circle rotates to flat. (c) Tilt before flattening ≈ 45° (tentative, "yes I think").

**Geometry (exact identities of the hexagonal lattice):**
- 7 = 4 + 3 with perpendicular lattice vectors (2, 0) and (0, √3). So **√7 = √(2² + (√3)²)**: the gap is the loose-layer step (norm 4, along the layer) combined at right angles with the full-contact step (norm 3, the fall, i.e. gravity direction).
- Flat interior: no pull, packing in **2 ticks** (the norm-4 run). Boundary: distance and gravity act together, **√7 ticks**.
- At one diameter per tick, simultaneous travel+fall (diagonal) takes √7 ≈ 2.65; travel-then-fall takes 2 + √3 ≈ 3.73. Casey's √7 implies **simultaneous**, consistent with (b): the lateral motion happens during the fall.

**Lateral motion from rotation to flat (kinematics, no simulation):**
- A circle tilted at φ has footprint 1 × cos φ; flattening expands it to 1 × 1. The extra width **1 − cos φ** is pushed into neighbors.
- The push passes along touching circles and is absorbed at the first gap: "correlations ending" (Casey). Bounded by one diameter per circle, so it is local.
- At φ = 45°: push = 1 − 1/√2 ≈ 0.293 diameters per flattening; one-diameter gap absorbs **1/(1 − 1/√2) = 2 + √2 ≈ 3.41 flattenings** (exact).
- At φ = 60°: push 0.5; gap absorbs 2.

**Casey (11:09):** during a commitment, the circle at 45° (one diameter) is itself inside the gap.
- Horizontal: a 45° circle's footprint is 1/√2 ≈ 0.707; flattening adds 1 − 1/√2 ≈ 0.293 and fills a one-diameter gap exactly. *Honest flag:* cos φ + (1 − cos φ) = 1 holds at every angle, so this is consistency, not evidence for 45°.
- Vertical (the non-trivial check): a circle tilted at φ spans sin φ vertically; a hexagonal row is √3/2 ≈ 0.866 high. At **45°**: 0.707 < 0.866, so it **fits inside the gap with margin**. At **60°**: sin 60° = √3/2 **exactly one row**. This matches the corpus remark "45° fits the gaps of a lower stratum; past the membrane they flatten, so 60° is the reading we have": 45° is the tilt that fits inside the gap, and 60° is the tilt that exactly spans a row.
- Owed: what fixes 45° rather than any angle below 60° that also fits (the vertical check gives the range φ ≤ 60°, not the value).

**Correction (Casey, 11:14–11:18): two different angles.**
- **45° is the light cone** (spacetime): the commitment moves at one diameter per tick = c, so its worldline is at 45°. This is the *same* assumption as "one diameter per tick", not a second one, and its agreement with relativity is built in by c = 1, not independent evidence. The √7 path (√7 diameters in √7 ticks) is on the cone.
- **The spatial tilt is separate**: random orientation at the start of commitment, capped at 60° (row spacing, sin 60° = √3/2). For isotropic 3D orientation capped at 60°, the median tilt and the tilt from the mean footprint are both **arccos(3/4) ≈ 41.4°** (exact: the cap removes half the range of cos φ). Mean tilt 39.2°. The √7 diagonal runs at 40.9°.
- The vertical check above used 45° as a spatial tilt. At 41.4° the circle spans sin φ ≈ 0.66 < 0.87, so the conclusion stands.

**Growth picture (Casey, 11:18):** as the spiral opens a gap, the circle forms from a point on the boundary and reaches its full angle when it reaches proper size. One way to make this quantitative (proposal, not derived):
- If the circle grows at c and the gap opens laterally at speed v, the footprint at completion is limited by the gap width then, so **cos φ = v_gap / v_growth**.
- 41.4° ↔ gap opening at 3/4 of the growth rate; 45° ↔ 1/√2.
- **The 60° cap becomes a minimum gap:** a commitment can complete only if the gap has opened to at least half a diameter (cos 60° = ½). Narrower gaps cannot host one; candidate link to jams.
- Derivation target: get v_gap from the spiral's tension ("tension differs on the newest parts") and predict φ, instead of fitting it.

**Peeling (Casey, 11:21–11:25):** the gap opens by boundary tension of the interior, "like a peeling": the 2D packing pulls against a **constant** boundary tension, thinning the boundary.
- Peel law (Kendall, inextensible): T(1 − cos θ) = G. The factor (1 − cos θ) is the same as the flattening push (1 − cos φ).
- **Constant tension makes the law exact.** A film at constant tension (like a soap film) stores no elastic energy when stretched; it thins instead, conserving material. So Kendall's stretching term vanishes and **cos φ = 1 − G/T** holds with no stiffness parameter. This is the Young–Dupré wetting law, with the tilt as the (supplementary) contact angle: the circle's tilt is a contact angle of the 2D packing on the boundary.
- Numbers: effective tilt arccos(3/4) ↔ **G/T = ¼ = ½ × ½** (½ = the 60° cap's G/T, × ½ from averaging cos φ uniformly between ½ and 1). Cap: G/T ≤ ½.
- G is plausibly the membrane "stickiness" Casey identifies with charge. If so, one ratio (stickiness/tension) ties the EM side to the boundary side.
- **Target:** a BST value or derivation of stickiness/tension. If it gives ¼, the tilt, the 60° cap and the half-diameter minimum gap all follow.

**Owed / checks:**
- Derive why the motion is diagonal (travel and fall together) from the dynamics, not from the √7 target.
- Derive φ = 45° (corpus: 45° fits the gaps of a lower stratum in 3D) rather than assume it.
- Compare 2 + √2 commitments per gap with corpus packing ratios. No match found yet (e.g. it is not 16/3); recorded so it is not fitted later.
- This kinematic picture replaces the v1/v2 simulations (Sec. 10): with 2-tick damping at one diameter per tick, a simulation would confirm √7 confinement by construction.

## 12. The emission prequel is the gap formation; ¼ as 2D flattening (Casey, same day)

**Source:** Casey–Claude chat, 2026-12-06 ("Terence Tao and AI in mathematics"): *magnetic opens, electric closes*. The loop spread is the electron's B-field opening the hole; the electric discharge completes the write. Magnetic reach scales with moment, so the electron's (Bohr magneton) reach exceeds a nucleon's by m_p/m_e = 6π⁵: electrons open holes, protons sit in them. **Not yet in the corpus**; it needs a dated entry.

**Casey (11:27):** the emission prequel, where the electron's magnetic field flattens the centre of a boundary circle, **seen from the inside is the gap formation**. One event, two sides:
- outside (3D): the B-field flattens the circle's centre before emission;
- inside (2D): the boundary peels open into a gap.

Consequences:
1. Gaps open where an electron is about to emit; the gap is prepared by the electron that then writes into it.
2. v_gap is the rate at which the field flattens the circle against the constant tension: tied to the electron's own timescale, a route to the ¾c target.
3. The 2D pull G in cos φ = 1 − G/T may be magnetic pressure. Then G/T = ¼ is (electron field pressure)/(boundary tension), which is computable.

**Casey (11:29): "the ½·½ on the outside is 2D spread / flattening."** There is a standard theorem for this:
- **Cauchy's projection formula:** the average shadow of a randomly oriented convex body is exactly **¼ of its surface area** (sphere: 4πr² → πr²). So ¼ is the factor for flattening a randomly oriented 3D object into 2D, with no cap and no fitting.
- Sec. 9–Sec. 11 reached ¼ a different way (60° cap × averaging over random orientation). The two routes agree numerically; whether they are the same fact is **not shown**.
- A third ¼ already exists in Casey's work: in the 2026-12-02 chat ("Circle orientation and light geometry"), the Casimir vacuum displacement came out as **¼ of confined mass**. Candidate: the same 3D→2D flattening factor. Flagged, not claimed.

### 12.1 Emission condition: two-point contact at equal potential (Casey, 11:30–11:35)

- Emission occurs **slightly after** the membrane flattens.
- Trigger: the interior circle touches **two points**, the membrane above and the flat interior below, and the hole is big enough. Geometrically: **sin φ = gap depth, cos φ ≤ gap width.**
- Two limits: full row (depth √3/2) → contact exactly at **60°** (the cap); peeled/thinned gap at the effective tilt → depth **√7/4 ≈ 0.66**, width ¾ (√7 here is arithmetic, 3² + 7 = 4²; tan φ = √7/3).
- **Casey: both, "the charge potential is equal at the point of emission."** Reading: the circle bridging membrane and flat **shorts the gap**, equalizing potential. That is the Dec 6 "electric closes / gap discharge cancels the potential". The tilt at emission then records how far the gap had thinned when the bridge formed: 60° if unthinned, lower if thinned. The isotropic-capped average (arccos ¾) is the average over bridging events.
- **Owed:** a thinning-vs-time model for the peel, giving the distribution of depths at bridging. Consistency check: isotropic orientation capped at 60° corresponds to bridging depth d = sin φ with p(φ) ∝ sin φ. The emission delay (Sec. 12) is the time from flattening to bridge.

**Casey (11:36): "these are loops closing, around the circle."**
- The two contact points split the circle into **two arcs**. The bridge closes a loop: membrane contact → one arc → flat contact → other arc → back. Emission = **winding closure**.
- A closed winding needs **both arcs**; a partial winding has one. This is a geometric version of Sec. 9's 12 = 6 + 6 (closed winding fills the chiral pair; partial fills one orbit and radiates) and of "partial windings radiate, have no stable mass."
- The two arcs traversed in opposite senses match Casey's charge loop, "two unidirectional loops passing the boundary circle in opposite directions."
- Owed: show that the arc ↔ C₆-orbit correspondence is more than a count (6 per arc, 12 per loop).

## 13. Two suppressions: crossing attenuation (G) vs area dilution (Λ) (Casey, same day)

**Casey:** gravity is the global mode; EM is points / local areas; the Planck scale sits at the boundary.

- **At the boundary cell** (about a Planck area), gravity and EM are comparable: α_G(m_Pl) = 1 by definition vs α ≈ 1/137.
- **Gravity's weakness = crossing attenuation (interior process).** A mass is a 3D standing wave 12 α-steps below the boundary (the energy debt, Sec. 9), so the coupling carries (α¹²)² → α_G(e) = (6π⁵α¹²)² ≈ 1.75 × 10⁻⁴⁵ (T201). This is a new reading of T201, not a new derivation, and it rests on the Sec. 9 lead (12 gap modes = energy debt).
- **Λ = area dilution.** One global mode over the torus gives (ℓ_P/L)² ≈ 1.39 × 10⁻¹²² for L = c/H₀ (H₀ = 67.36). This is automatic once L is the Hubble radius, so it is not independent evidence.
- **Two hierarchy problems, two mechanisms:** attenuation through the crossing (G) vs dilution over the area (Λ). Matches the corpus spectral tower (F765): G ∝ α²⁴ (two crossings of 12), Λ ∝ α⁵⁶.

**Lead (found by search, H₀-dependent; not a result):** if dilution = α⁵⁶ exactly, then L = α⁻²⁸ ℓ_P. Actual (c/H₀)/ℓ_P ÷ α⁻²⁸ = **12.528** (H₀ = 67.36), 12.521 (67.4), 12.056 (70.0). 4π = 12.566 (0.3% from the Planck-H₀ value).
- **Casey: is 4π the commitment circle's area?** Not literally: a unit-diameter circle has area π/4, unit radius π. But 4π = 4 × π = (Cauchy factor 4, Sec. 12) × (unit-radius disk). That is, 4π is the **unflattened 3D surface whose shadow is the commitment disk**. Reading: L = (commitment surface before flattening, in ℓ_P² units, radius ℓ_P) × α⁻²⁸ ℓ_P.
- **Casey (11:46):** on the boundary, a commitment is a Planck area that **reduces when packed**. Sensitivity of the 12.53 ↔ 4π comparison to O(1) geometric choices (each enters the length ratio as a square root of an area factor):
  - hex packing density π/(2√3) = 0.907 → ratio becomes 11.93
  - circle squeezed to its inscribed hexagon, 3√3/(2π) = 0.827 → 11.39
  - hexagonal torus area (√3/2)L² → 13.46 (or 11.66, depending on direction)
  - Each choice moves the ratio by 5–10%. The 0.3% agreement with 4π holds only for the unpacked Planck area on a square-measure torus. Either dilution counts the **unpacked** area (a definite claim), or the 0.3% is coincidence. Recorded so no factor is picked afterwards to rescue it.
- To count: derive 4π (or the Cauchy 4) from the torus/packing geometry before comparing, and fix whether the commitment disk's radius or diameter is ℓ_P.

## 14. PRE-REGISTRATION: JUNO test of the 137-channel occupancy (written 2026-12-08 11:58 CST, before the next JUNO release)

**Casey's readings:** 137 = information-channel packing (capacity); 42/137 = occupancy (modes over channels). The squares become physical because the complex terms are suppressed (|U|² = U·U*: the phase is removed, consistent with the projection discarding the non-holomorphic part).

**Corpus status (read 2026-12-08):** 42/137 was demoted to a near-coincidence; the canonical form is |U_e2|² = N_c/(rank·n_C) = 3/10 (Identified). The corpus warns that two "forced" forms for one angle is select-not-derive. 42 has 3+ readings (C₂·g; total Chern number of Q⁵; V₁ ⊕ Λ³V₁; 7 C₆ orbits of 6 on the hex torus up to norm 12, post hoc), so finding it does not single out a mechanism.

**The decisive question: which quantity is the occupancy?** With |U_e3|² = sin²θ₁₃ = 3/137 (corpus):

| Hypothesis | Prediction for sin²θ₁₂ |
|---|---|
| **H1: the probability is the occupancy**, \|U_e2\|² = 42/137 (Casey's reading: squares are the physical objects) | **42/134 = 0.31343** |
| **H2: the angle is the occupancy**, sin²θ₁₂ = 42/137 | **0.30657** |
| (corpus 3/10 form: \|U_e2\|² = 3/10, sin²θ₁₂ = 0.3/cos²θ₁₃) | 0.30672 (not separable from H2 by JUNO) |

**Current data:** JUNO first result (59.1 days, Nature 2026): sin²θ₁₂ = 0.3092 ± 0.0087. H1 is +0.48σ, H2 −0.30σ. Both alive.
**Discriminating power:** H1 − H2 = 0.0069. At JUNO's target precision (≈ ±0.0015) that is ≈ 4.5σ.
**Kill lines (set now):**
- JUNO central value within ±2σ of 0.3134 and > 3σ from 0.3066 → H1 favored, H2 (and the 3/10 form) disfavored.
- The reverse → H2/3/10 favored, H1 disfavored.
- Both > 3σ away → the occupancy reading of θ₁₂ fails.
**Dependency:** H1 uses sin²θ₁₃ = 3/137 = 0.02190; this must stay consistent with reactor θ₁₃ (currently ≈ 0.0220).

## 15. 137 = 135 + 2 under Lorentz (Casey, same day)

**Casey's readings:** 137 = information-channel packing. **2 = the two flat loops (charge) = the photon's two circular polarizations** (opposite circulations; massless, p ∝ ν). **135 = 27 × 5 = superimposed massive modes**; fermions factor as spinors. 27 is special to 3D, but at least 4D is needed.

**Group facts (computed):** irreducible 27s exist for SU(3) (the 27-plet, from 8⊗8; not 3⊗3⊗3), G₂, and **SO(7), the compact form of SO(5,2)** (symmetric traceless 2-tensors, 7·8/2 − 1). 135 is irreducible in none of SU(3), SO(5), SO(6), SO(7), Sp(6), G₂, so it is a product: 27 (SO(7) 2-tensor) × 5 (SO(5) vector). Under SO(5)×SO(2): 27 = 14 + 10 + 2 + 1.

**Embedding used:** compact Lorentz SO(4) inside the SO(5) of the five directions (Minkowski chart); time circle SO(2) internal. 7 → (½,½) + 3(0,0); 27 → (1,1) + 3(½,½) + 6(0,0); 5 → (½,½) + (0,0); SO(5) spinor 4 → (½,0) + (0,½) (a Dirac spinor). Since 4 ⊗ 4 = 1 ⊕ 5 ⊕ 10, the 5 is a spinor bilinear: the 135 is the bosonic (superimposed) sector, and fermions are the spinor factors, 27 ⊗ 4 = 108.

| Bosonic 135 = 27 × 5 | | Fermionic 108 = 27 × 4 | |
|---|---|---|---|
| 9 scalars (0,0) | 9 | 9 Dirac spinors (½,0)+(0,½) | 36 |
| 10 four-vectors (½,½) | 40 | — | |
| 3 field strengths (1,0)+(0,1) | 18 | — | |
| 4 spin-2 tensors (1,1) | 36 | 4 spin-3/2 (1,½)+(½,1) | 48 |
| 1 mixed (3/2,½)+(½,3/2) | 16 | — | |
| 1 spin-3 (3/2,3/2) | 16 | 1 spin-5/2 (3/2,1)+(1,3/2) | 24 |
| **total** | **135** | **total** | **108** |

**Observations (not claims):**
- The pattern **9 : 4 : 1** repeats: each fermion piece is a boson piece plus ½ (the spinor factor adds ½ to one side).
- 9 Dirac spinors: tempting as 3 colors × 3 generations, but the SM per generation also has leptons, and the SM is **chiral**. Everything here comes in left/right mirror pairs (vector-like). Chirality must come from elsewhere: Casey's boundary handedness, e.g. chiral Majorana–Weyl fermions on the 1D log (1+1), which is the only dimension in the chain where Majorana and Weyl coexist.
- Spin-3/2 and spin-5/2 have no observed fundamental particles; they would have to be heavy or composite. (Baryon decuplet states such as the Δ are spin-3/2, a resemblance only.)
- Three field strengths (the shape of F_μν), 3 copies: resemblance to color only.
- **Embedding-dependent:** taking time from the SO(2) circle instead changes the decomposition.

## 6. Script (verification)

```python
from collections import defaultdict
shells=defaultdict(list); R=12
for a in range(-R,R+1):
    for b in range(-R,R+1):
        n=a*a+a*b+b*b
        if 0<n<=13: shells[n].append((a,b))
rot=lambda v:(-v[1],v[0]+v[1])          # 60° rotation in A2 basis
cum=0
for n in sorted(shells):
    vs=set(shells[n]); orbits=0
    while vs:
        v=vs.pop(); o={v}; w=v
        for _ in range(5): w=rot(w); o.add(w)
        vs-=o; orbits+=1
    cum+=len(shells[n]); print(n,len(shells[n]),orbits,cum)
```

## 16. PRE-REGISTRATION: neutron = uncommitted proton; beam vs bottle (written 2026-12-08 ~13:00 CST)

**Casey's line in the sand:** neutrons are uncommitted protons; the 5D precession is front and center. The ~1% beam–bottle difference is a partial degree-of-freedom alignment; polarization in 4D is close to 3D; **the constraint is the forward trajectory.**

**Data (2026-12-08):** beam (NIST BL1, protons appearing, 4.6 T trap field, v ≈ 1000 m/s) τ ≈ 887.7 ± 2.2 s; magnetic bottle (UCNτ, fully spin-polarized) 877.75 ± 0.35 s; material bottles (unpolarized) ≈ 878–880 s. τ_beam/τ_bottle − 1 = **1.13% ± 0.26%**. J-PARC beam (electrons counted, no strong trap field) 898 ± 10 (+15/−18) s, not yet decisive.

**Already excluded by data:** spin orientation as the lever. Polarized and unpolarized bottles agree at ~0.1%, consistent with "4D polarization ≈ 3D", so 3D spin alignment barely moves the commitment state.

**Hypotheses, fixed now:**
| Hypothesis | Improved J-PARC (beam, no strong field) | NIST BL3 (beam, strong field) |
|---|---|---|
| **H_traj (Casey): forward trajectory aligns the partial DOF** | ≈ 888 s (beam value) | ≈ 888 s |
| H_field: the fixed strong field aligns it | ≈ 878 s (bottle value) | ≈ 888 s |
| H_null: beam–bottle is a systematic | ≈ 878 s | ≈ 878 s |

**Kill lines:** BL3 at ≈ 878 s kills both H_traj and H_field (the discrepancy was systematic). Improved J-PARC at ≈ 878 s with BL3 at ≈ 888 s kills H_traj and favors H_field.
**Owed before any comparison of size:** derive the fraction (target 1.13% ± 0.26%) from the geometry. Simple numbers fit easily at this precision (α = 0.73% is 1.5σ low), so none is claimed.
**Hard constraint, stated now:** a rest-frame decay rate that depends on the trajectory looks like Lorentz violation. Muon lifetimes in storage rings match time dilation to ~0.1% (CERN, γ ≈ 29), so H_traj must apply to neutrons only (the 5D precession of an uncommitted proton), not to leptons, and BST must say why.
**Consistency requirement:** charge and baryon number conserved; the "missing" ~1% must be protons produced but uncounted, or a channel that still carries baryon number under BST's ΔB ≡ 0 (mod 3) rule.

### 16.1 Mechanism refined (Casey, 13:00–13:06 CST, before any new data)

- Not 3D spin (excluded by UCNτ = material bottles) and not the trajectory as such: **the 5D precession axis aligns**. It responds to radial motion (changes of direction), not to straight-line travel.
- Analogy (Casey): like temperature. Random motion (bottles) averages out, so 878 s is the undisturbed rate. Coherent straight-line motion (beams) partly aligns the 5D axis; **alignment adds energy and delays commitment**, so the beam lifetime is longer (888 s). Sign matches the data.
- **Speed matters only at high energies.** In the cold/thermal range the effect is **saturated**: a partial degree of freedom, once aligned, gives a fixed shift.

**Sharpened predictions (supersede the H_traj row's mechanism; the J-PARC/BL3 outcomes are unchanged):**
1. Beam lifetime ≈ 888 s for any straight-line beam, **independent of neutron speed** in the cold–thermal range. J-PARC's time-of-flight lets its data be sliced by velocity: the slices should be flat.
2. Randomized motion (bottles, any geometry) gives ≈ 878 s.
3. Kill lines: a velocity trend in J-PARC slices in the cold–thermal range; or J-PARC overall ≈ 878 s; or BL3 ≈ 878 s.
4. Still owed: the saturated fraction (1.13% ± 0.26%) from the 5D axis geometry, derived before comparison. Standard physics gives ~10⁻⁸ for meV kinetic-energy effects on a 782 keV decay, so the coupling of motion to the 5D axis is the bold, BST-specific claim.
5. Note for data checks: neutron guides deliver beams by grazing reflections, so "straight" beams carry small direction changes. If alignment needs an uninterrupted straight flight, guide geometry is a secondary variable.

### 16.2 BST's primary call changed to FIELD DAMPING (Casey, 13:07–13:09 CST, before any new data)

- **Casey:** a field that is too strong damps commitment. **The local electron needs a flat environment.** In a strong field **it might need to push deeper.**
- Mechanism (ties to Sec. 12): before a write, the electron's own field flattens a patch of membrane and the gap opens. A strong external field interferes with that local flattening, so the electron must push deeper, and the write is delayed. Beam (steady 4.6 T): decays held back, τ ≈ 888 s. Bottles (UCNτ mostly 0.006–0.013 T holding field with brief ~1 T kicks near the magnets; material bottles ~0): flat enough, τ ≈ 878 s.
- **Primary prediction now (supersedes 16.1's J-PARC call; alignment kept as the recorded alternative):**
  - **Improved J-PARC (beam, no strong field): ≈ 878 s** (bottle value).
  - **NIST BL3 (strong field): ≈ 888 s.**
  - Lifetime rises with the steady field at the decay point above a threshold B*. Data already bound it: UCNτ = material bottles to ~0.1% means the shift is < 0.1% at ~0.01 T.
  - **Direct test to propose:** run a beam experiment at two trap fields. The shift should track the field.
- **Owed before external use:**
  1. Derive B* and the shape (linear, quadratic or threshold) from the push depth: field pressure against the constant membrane tension (Sec. 11 peel law). Target: ≈ 1.1% at 4.6 T, < 0.1% at 0.01 T.
  2. **Universality check:** the electron's write is the same in every beta decay. Any beta-decay half-life measured to < 1% inside a multi-tesla field (Penning-trap ions; the KATRIN tritium source at a few T) and found equal to the field-free value counts against this, unless BST shows why free neutrons (uncommitted protons, 5D precession) are special.
  3. Standard physics: μ_n·B at 4.6 T ≈ 0.3 µeV against the 782 keV decay (~10⁻¹²). A 1% effect is entirely BST-specific.

### 16.3 Universality check: literature search result and proposed experiment (2026-12-08 13:14 CST)

**Search result (web, 2026-12-08; not exhaustive):** no published beta-decay half-life measured to ≲ 1% inside a **steady multi-tesla** field and compared with the field-free value was found. Closest: an undergraduate study (Valparaiso, 2011) with inhomogeneous 0.45–0.75 T fields, noting that conclusive modern evidence was absent from the literature; Penning-trap half-life methods inside superconducting magnets at ~5% precision (Moroch et al., Phys. Rev. Research 7, 033226 (2025)); storage-ring half-lives with only intermittent dipole fields. Standard theory expects field effects on neutron decay only near 10¹³ G. **So no contradicting data was found, and the check is open.** A proper literature review is still owed.

**Proposed decisive experiment:** measure a beta emitter whose half-life is already known to 0.01–0.1% (e.g. a superallowed V_ud emitter) inside a 5–9 T magnet, field on vs off, nothing else changed. Field damping predicts a ≈ 1% lengthening at ~5 T (exact size owed from the B* derivation). No shift at < 0.1% kills field damping for nuclei; BST must then show why free neutrons (uncommitted protons, 5D precession) are special, or drop field damping.

**Casey:** "just geometry meeting physics in 3D."

### 16.4 Random slow precession, narrow tolerance, and a geometric Sargent rule (Casey, 17:57–21:11 CST) — LEAD

- **Casey:** the precession is **slow and random** (phase random per neutron). **The pole alignment must have a narrow tolerance or the loops don't close.** Time-varying fields that induce currents in loops could interfere with commitment (resonance at the loop's base frequency).
- Two timescales: the write itself lasts ~ħ/Q ≈ 10⁻²¹ s (electron Compton time h/m_ec² ≈ 8 × 10⁻²¹ s); the 880 s is the **waiting time** for a successful alignment. Electron and antineutrino emission are simultaneous within that window, as measured correlations require (a ≈ −0.104; Fierz term consistent with zero).
- Data constraints already met: bottle survival curves are smooth exponentials, so phases are random (or p per alignment is small); UCNτ's pulsed ~1 T, ~100 T/s fields agree with field-free bottles to ~0.3%, so field changes off any resonance do not interfere at the 1% level.
- Precedent, unresolved: GSI (2008) saw a ~7 s modulation (~20% amplitude) in single-ion EC decays in a storage ring (ions synchronized at injection, circulating in a magnetic field); a Berkeley search with neutral implanted atoms and a ¹⁴²Eu reanalysis saw none.
- **Tolerance cap on S⁴** (the sphere factor of the Shilov boundary S⁴ × S¹): a cap of angular radius ε covers **3ε⁴/16** of S⁴ (π²ε⁴/2 over 8π²/3).
- **Lead: Sargent's Q⁵ rule from the geometry.** If (1) attempts occur at a rate ∝ Q (energy = frequency) and (2) the tolerance widens as ε ∝ Q, then Γ ∝ Q · Q⁴ = **Q⁵**. On S² the same construction gives Q³ (wrong), so the 5D sphere gives the observed exponent.
  - Assumption (2) is posited, not derived.
  - Standard physics gets Q⁵ from the electron–antineutrino phase space (also 4 + 1 powers). This may be a geometric restatement of the same count; it becomes new only if it predicts something phase space does not.
  - Must reproduce the full Fermi function (Coulomb correction, m_e; the neutron's Q = 782 keV is near m_e) and the universality of superallowed corrected Ft values (~0.01%).

### 16.5 The neutron decay sequence as stated by Casey (21:11–21:24 CST)

- **5D image:** axial (has a pole), not a round 5D sphere; its orientations form S⁴, where the tolerance cap sits. In 3D a spin-½ particle can show no electric quadrupole, so the pole is hidden; only the radial charge profile (positive core, negative exterior, ⟨r²⟩_n ≈ −0.116 fm²) is visible.
- **The negative exterior is a 2D topological charge:** one winding circulating the negative charge, **bound to the substrate loop** (charge = linking number with the loop). Not a pre-existing electron, so the 1930s confinement objection (~200 MeV to localize an electron in ~1 fm) does not apply.
- **Sequence:** random slow precession → pole alignment within a narrow tolerance → write (~10⁻²¹ s) → the negative link leaves as the free electron, **the proton fits the hole** (keeps the positive link), and **the antineutrino, the 3D continuous tail, is shed at the same time as the electron.**
- **Consistency with standard physics:**
  - Charge as winding on a compact circle is the Kaluza–Klein mechanism; the circle is the S¹ of the Shilov boundary S⁴ × S¹ (corpus: electron as S¹ winding mode, March 2026).
  - Linking numbers give exact quantization and exact proton–electron charge equality (measured to ~10⁻²¹); BST predicts the neutron's and neutral atoms' net charges are exactly zero.
  - In 2D, topological charges can be fractional (fractional quantum Hall excitations carry exactly e/3), a natural route to quark thirds (cf. Cal S1037).
  - The 2 in 137 = 135 + 2: the substrate loops. Charge = linking with them; the photon = an unlinked excitation of the loops (neutral; two helicities = two circulations).
  - "Continuous tail": the continuous beta spectrum is exactly why Pauli proposed the neutrino (1930). Simultaneous emission matches measured correlations (a ≈ −0.104, Fierz term ≈ 0). Corpus: the neutrino carries no permanent record (K1732); Majorana; m₁ = 0.
- **Copy-time suggestion (Claude, not ruled):** if strong fields slow the write and some copies do not complete cleanly, beam experiments (counting protons) could miss decays that bottles (counting disappearances) register, the observed direction of the beam–bottle split. Lead only.

### 16.6 The barb, the catch, plentiful holes, and space tests (Casey, 21:37–21:54 CST)

- **5D image (Casey):** a 4-sphere with an orientation, **like a barb sticking out**. Symmetry SO(5) → SO(4); barb directions form S⁴ (the tolerance cap). A one-ended barb (unlike an axis, whose orientations are RP⁴) distinguishes forward from back: room for handedness, and for a reversed barb ↔ reversed windings (antimatter). Candidate identification: the barb is where the charge winding binds to the substrate loop.
- **Constraint and prediction, neutron EDM:** a charge-separating barb would be an electric dipole; |d_n| < 1.8 × 10⁻²⁶ e·cm. The barb's 3D shadow must average to zero (random 5D precession, or the barb points into hidden directions). **BST predicts a static neutron EDM of exactly zero**, tested as experiments push toward 10⁻²⁷–10⁻²⁸ e·cm.
- **What aligns the barb (Casey):** the charge winding is **caught by a hole already peeled and ready** for commitment. **Holes are plentiful: we are deep in a gravitational field; lots and lots of information to commit.** So hole availability is saturated in every lab container, which is why material and magnetic bottles agree (~0.3%); the bottleneck is barb alignment.
- **Casey: it is hard to align the barb along the direction of travel.** This re-raises the trajectory mechanism beside field damping (Sec. 16.2); both give a longer beam lifetime. Discriminators:
  - improved J-PARC (beam, no strong field): ≈ 888 s → trajectory; ≈ 878 s → field damping;
  - **space-based lifetimes:** neutrons fly ballistically over kilometres with no magnet. Trajectory → ≈ 888 s; field damping → ≈ 878 s. Data: Lunar Prospector 887 s (± ~16 s; Wilson et al., Phys. Rev. C 104, 045501 (2021)); MESSENGER ~780 ± 90 s. Not yet decisive; a dedicated ~1 s mission would decide.
- **Possible new observable (needs Casey's ruling: does the electron leave along the barb?):** if so, unpolarized beam neutrons would rarely emit the electron forward along the beam axis (in the neutron frame). Standard physics: isotropic for unpolarized neutrons. Beam correlation experiments (aCORN, Nab) may already constrain this.
- **Gravity-depth caveat:** if hole supply depends on gravitational depth, note that our potential is dominated by the galaxy, so lab vs lunar orbit barely differ; if it depends on local field strength, deep-space neutrons would live longer. Unruled.

### 16.7 Unified framing: one base process, environmental orientation preference (Casey, 21:57–22:11 CST) — supersedes the four-mechanism list

- **Casey:** the precession is the long period. **The variations are that some environments prefer a geometry.** (Also: free space without a magnetic field has fewer holes; the beam spins the sphere, but less in the direction of travel.)
- **Base rate:** slow random precession × narrow tolerance cap on S⁴ → τ₀ ≈ 880 s.
- **Variations:** an environment biases the orientation distribution of the barb on S⁴ (weight w(n̂)); rate ∝ precession rate × ∫_cap w. Motion, fields and gravitational depth are environments with preferences; none is a separate mechanism.
- **Predictions of the framing:**
  1. Environmental shifts are small and bounded (percent level), never large factors: consistent with the ~1% beam–bottle split.
  2. The preference does not act through 3D spin (polarized UCNτ = unpolarized bottles).
  3. The extreme case is the bound neutron: the nucleus holds the barb out of the cap. **Constraint:** this must switch off decay exactly where the energy balance does (Q < 0), and barely bound or unbound nuclei must decay at their measured rates.
- **Tests, one environment at a time:** trajectory (improved J-PARC, beam without strong field); field (beta half-life with a 5–9 T magnet on/off); fewer holes in free space (dedicated space lifetime at ~1 s; BST: longer than the beam value); barb rarely along travel (forward–backward electron asymmetry in unpolarized beam decays, if the electron leaves along the barb).
- **Owed:** each environment's preference w(n̂) derived before comparison; otherwise several preferences together will always fit one 1% number.

## 17. PRE-REGISTRATION: a₀(z) = cH(z)/√30 against MUSE-DARK (written 2026-12-08 ~13:00 CST)

**Casey:** a₀ has always varied with time. BST form: a₀(z) = cH(z)/√30, i.e. exponent γ = 1 in a₀ ∝ H(z)^γ. Planck ΛCDM H(z) (Ω_m = 0.315), a₀(0) = 1.195 × 10⁻¹⁰ m/s²:

| z | 0 | 0.5 | 0.9 | 1.0 | 1.1 | 1.4 | 2.0 |
|---|---|---|---|---|---|---|---|
| a₀ (10⁻¹⁰ m/s²) | 1.20 | 1.58 | 2.02 | 2.14 | 2.27 | 2.68 | 3.62 |

**Data found 2026-12-08 (not previously in the corpus):** MUSE-DARK III (Ciocan et al., A&A 2026; arXiv 2604.22613): a₀ at z ~ 1 = 2.38 (+0.12/−0.10) × 10⁻¹⁰, rising systematically with z. Follow-up (arXiv 2609.38796): effective γ ≈ 0.8 ± 0.15 over 0.3 ≲ z ≲ 1.4. BST's γ = 1 is 1.3σ from that. The z ~ 1 point is ~10% above BST (≈2σ) if the effective z is 1.0, inside 1σ if it is 1.1; per-bin values and effective redshifts are needed before scoring.
**Kill lines:** γ measured < 0.5 or > 1.5 at > 3σ; or per-bin a₀ inconsistent with the table at > 3σ after the survey's effective redshifts are applied. Milgrom (2017) disfavoured ~4a₀ at z ~ 2; BST predicts 3.0a₀ there, so higher-z kinematics are the hard test.
**Caveat:** ΛCDM can produce an apparent rising a₀ through compactness and halo response (Ciocan et al. 2026b). A rise alone does not single out BST; the exact H(z) shape with the √30 normalization does.
