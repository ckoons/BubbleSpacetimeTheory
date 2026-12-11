# PRE-REGISTRATION (DRAFT): Graph RH on the commitment graph via the Ihara zeta
Status: DRAFT for Keeper. The fill rule (Sec. 2) is reconstructed from Casey's stated descriptions and must be confirmed by Casey before any code is written.
Date: 2026-12-11. Origin: Casey chat (p-adic shadows, Γ, depth ≤ 2).

## 1. Question
Casey's position: the substrate is a finite graph that is counted by commitments, has no fixed branching, and evolves as a Markov process with depth ≤ 2.
A depth-2 Markov walk on a graph is the non-backtracking walk. Its transition operator is Hashimoto's edge matrix B (size 2|E| × 2|E|), and

  Z_X(u)^{-1} = det(I − uB)   (Ihara zeta of the graph X; valid for irregular graphs).

Graph RH (the irregular form, following Hoory and Stark–Terras): every non-trivial eigenvalue λ of B satisfies |λ| ≤ √ρ, where ρ is the Perron eigenvalue of B.
For a (q+1)-regular graph this reduces to |λ| = √q, the Ramanujan condition.
**Test:** does a commitment graph grown by BST's fill rule satisfy graph RH, and does it keep satisfying it as the graph grows?

## 2. Fill rule (DRAFT; Casey to confirm or correct)
- F1. Arena: a flat 2D torus of side L, measured in commitment diameters (corpus: closed, finite, no edge).
- F2. Objects: equal circles (each commitment records the same information).
- F3. Placement: each new commitment lands in the existing gap that gives it the most contacts ("as close as possible", "loose sand compacts when a new loose commitment is placed over it"). Ties are broken by (a) seeded random choice or (b) deterministic lowest index. Both are run.
- F4. Edges: two commitments are adjacent if and only if they are in contact (center distance = 1 ± ε, with ε = 10⁻⁹ and ε = 10⁻³ both run).
- F5. Skins and primes are OBSERVED, not input. Shell index and any prime labelling of new skins are recorded, never used to place commitments.
- Open alternatives Casey must choose between: (i) the torus above, or (ii) a growing arena whose boundary recedes, where skins can more than double. See Sec. 4, because this choice decides the outcome.

## 3. Control (known in advance)
A fully packed hexagonal torus is a 6-regular graph whose universal cover (the triangular lattice) is amenable.
Amenable covers can never be Ramanujan in the limit: as L grows, non-trivial eigenvalues approach the trivial one (the spectral gap ~ 1/L²).
**Prediction P0: the perfectly packed flat torus FAILS graph RH, and the fraction of violating eigenvalues does not go to 0.**
This is a sanity check of the code, not a BST test.

## 4. BST predictions and kill lines
- P1 (BST hit): graphs grown by F1–F5 satisfy |λ| ≤ √ρ for all non-trivial λ, or the fraction of violators goes to 0 as N grows, at N = 10², 10³, 10⁴.
- K1 (kill): the fraction of violators stays at or above the P0 control's fraction. Then the gaps add nothing, and graph RH on the substrate would need non-amenable (hyperbolic) growth, i.e. alternative (ii), the "skins double" picture of the 2026-11-30 session.
- Expectation stated in advance: on a fixed flat torus, K1 is likely. If F3 creates only bounded defects, the cover stays amenable. P1 most plausibly needs alternative (ii). Running (i) first is still worth it, because it tests the code and the gap statistics.
- Not evidence: the small integers 2, 3, 5, 6, 7 in any count (null). 137 counts only if it appears as a ratio or limit that is not tuned.

## 5. Measurements (all runs)
- |V|, |E|, degree histogram (the variable branching), number and size of gaps.
- Spectrum of B: dense for 2|E| ≤ ~2×10⁴; sparse (ARPACK, largest-modulus and annulus eigenvalues) above that.
- ρ, the fraction of eigenvalues outside the √ρ circle, and the largest such |λ|/√ρ.
- Depth-1 comparison: the adjacency spectrum against the Alon–Boppana-type bound, so we see whether depth 2 (non-backtracking) matters.
- Γ proxy: rank of the fundamental group, |E| − |V| + 1 (free group rank), and its growth with N.
- Seeds: 10 per configuration. Report the median and the full range. No cherry-picking.

## 5b. RESULT, alternative (i) flat torus (run 2026-12-11; L = 10, 20; 10 random-tiebreak seeds plus 1 deterministic; ε = 1e-9 and 1e-3 identical)
- The fill packs almost perfectly hexagonally, with one seam row of 4-contact commitments where the rows don't fit L. The seeds are near-identical (the rule is effectively deterministic).
- Fraction of non-trivial Hashimoto eigenvalues outside √ρ: about 0.29 (L = 10 and L = 20), against 0.02–0.05 for the perfect hexagonal control. Largest |λ|/√ρ: 1.98 → 2.17 and rising (control: 1.49 → 2.20).
- **K1 fires.** The flat torus fails graph RH, worse than the control. This was predicted.
- Correction to Sec. 3 wording: the precise reason is that tori are poor expanders (long-wavelength modes close the gap), not "amenable cover". The conclusion is unchanged.

## 5c. v2 addition (2026-12-11, approved by Casey): alternative (ii), negative curvature via genus
Motivation: by Gauss–Bonnet for equal circles, Σ(6 − contacts) = 12 − 12g. 7s that are not cancelled require genus ≥ 2, i.e. loops that do not commute. See NOTE_Lie_Contact_Bridge Sec. 4 for the Sp(4,ℤ) link.

(ii-a) Genus 2, refining. Hyperbolic genus-2 surface (regular octagon, opposite sides identified, curvature −1, area 4π). Greedy most-contacts packing of equal hyperbolic disks of radius ρ, with ρ chosen to give N ≈ 50, 200, 800, 2000.
Measure:
- the Gauss–Bonnet check on the contact triangulation (net excess of 7s = 12);
- graph RH (Hashimoto), as in Sec. 5;
- H₁ of the surface carried by the contact graph's cycles, with intersection form (expect symplectic ℤ⁴);
- the image of the packing's automorphisms in Sp(4,ℤ).
PRE-STATED EXPECTATION: graph RH FAILS as N grows. A refining mesh of any fixed compact surface is a poor expander, because only 12 commitments carry curvature and the rest are flat. The Sp(4,ℤ) structure on H₁ is EXPECTED to be present; that part is the bridge check, not a BST hit.

(ii-b) Curvature persists per commitment (the Klein-quartic regime). Every commitment has 7 contacts: the {3,7} triangulation of the Klein quartic (genus 3, 24 vertices, symmetry group PSL(2,7) of order 168 = the automorphism group of the Fano plane), and its random n-sheeted covers (genus grows ∝ n).
PRE-STATED EXPECTATION: near-pass. Random covers are known to be near-Ramanujan relative to their base (Friedman; Bordenave–Collins). This is a POSITIVE CONTROL, not a BST hit.

**The BST question (ii) actually decides:** does BST's filling rule put the universe in regime (ii-a) (curvature only at a few defects, the interior flattens; expected to fail graph RH) or in regime (ii-b) (negative curvature kept at the commitment scale, genus growing with the count; can pass)?
Casey's stated picture, "negative until fully packed, then flattening", reads as (ii-a) in the interior, with a (ii-b)-like boundary layer. Then graph RH can only hold for the boundary layer's own graph, not for the whole substrate. Test: run graph RH on the boundary-layer subgraph separately.

## 5d. v3 addition (2026-12-11, approved by Casey): alternative (iii), recession-driven curvature
Rule (NOTE Sec. 4b): newest commitment at h = 0; apparent size r(τ) = R e^{−τ/ℓ}. This is equivalent to packing equal disks of diameter 1 in the hyperbolic plane of curvature −1/ℓ², growing outward from a seed, with the newest commitments at the frontier.
Run: greedy most-contacts placement in H² (hyperboloid model). Ties go to the candidate nearest the seed, so growth is by layers. Edges are contacts. N up to ~1000.
- ℓ ∈ {0.5, 0.75, 1, 1.5, 2, 4, 8} (in commitment diameters), plus the flat limit (ℓ = ∞) as control.
- **ℓ is NOT tuned.** Every ℓ is run and reported. If BST predicts ℓ, that prediction must be written here before results are read.
Measurements: the degree histogram (expect a growing fraction of 7s as ℓ decreases), graph RH (fraction of violators, largest |λ|/√ρ) with leaves pruned, and the same statistics on the frontier (newest-layer) subgraph separately.
Predictions:
- P3: the violator fraction decreases monotonically as ℓ decreases (more curvature per commitment).
- K3: no monotone trend, or the curved runs are no better than the flat control. Then recession-curvature does not help graph RH.
- No prior claim about which ℓ passes. Caveat stated now: finite hyperbolic balls carry a large boundary fraction (non-amenability), so a boundary effect could mimic or mask a pass. The frontier and interior subgraphs are therefore reported separately.

## 5e. RESULT, alternative (iii) (run 2026-12-11; N = 300; ℓ sweep as pre-registered)
Violator fraction: ℓ = 0.5: 0.14 | 0.75: 0.12 | 1: 0.13 | 1.5: 0.06 | 2: 0.04 | 4: 0.05 | 8: 0.04. Largest |λ|/√ρ: 1.86 → 1.69.
- **P3 NOT supported.** More curvature did not reduce violators; the trend runs the other way.
- **The run is confounded, for two reasons found during it:**
  1. Equal circles in negative curvature do not close into triangles. The third contact misses by a hair, so contact graphs at generic ℓ are loose (average degree about 4, even inside). Contacts were verified exact (pair distances = d to 1e-14); this is geometry, not a bug.
  2. Finite balls in H² are mostly boundary, as the pre-registration's caveat warned.
- **Structural finding (exact):** a fully packed (triangulated) contact graph of equal commitments in curvature −1/ℓ² exists only at the regular {3,q} tilings:
  cosh(1/ℓ_q) = cos(2π/q) / (1 − cos(2π/q)).
  q = 6 gives ℓ = ∞ (flat); q = 7 gives ℓ = 0.917; q = 8 gives 0.654; q = 9 gives 0.539.
  So **full packing plus negative curvature forces quantized curvature, and q = 7 is the least-curved fully packed option.** Confirmed numerically: greedy packing at ℓ_q reproduces interior degree q exactly. Graph RH on those finite balls: 13–18% violators, still boundary-confounded.
- Consequence for design: the well-posed version is a CLOSED surface at ℓ_7, i.e. the Klein quartic {3,7} and its covers, which is (ii-b). Under Casey's rules (equal commitments, fully packed, curvature from recession), that is no longer just a control. It is BST's forced case.

## 5f. RESULT, forced case: closed {3,7} surfaces (run 2026-12-11)
Every commitment has exactly 7 contacts, so ρ = 6 and the graph RH circle is √6.
| Surface | Genus | Commitments | Violators | Largest \|λ\|/√ρ |
|---|---|---|---|---|
| Klein quartic, PSL(2,7) | 3 | 24 | **0** | 1.000 (on the circle) |
| Hurwitz, PSL(2,13) | 14 | 156 | 12 (3.9%) | 1.50 |
| Hurwitz, PSL(2,29) | 146 | 1740 | 103 (3.0%) | 1.95 |
| Random 7-regular lifts of the Klein graph, n = 2, 8, 32, 64 (3 seeds each) | – | 48 to 1536 | 0 or 1 per graph (≤ 0.3%) | ≤ 1.12 |
| (earlier) flat torus fill | 1 | 110 to 440 | 29% | 2.17 |
Readings:
- **The Klein quartic satisfies graph RH exactly.** All non-trivial non-backtracking eigenvalues lie on or inside the critical circle.
- **All-7 is not sufficient.** The larger, highly symmetric congruence (Hurwitz) surfaces fail mildly (about 3%, not shrinking).
- **Random 7-regular growth passes**, matching the pre-registered (ii-b) expectation (Friedman; Bordenave). The positive control works.
- CAVEAT: the random lifts are covers of the GRAPH, not of the triangulated SURFACE (their faces need not close). Random surface covers are the faithful version and were not run.
- Bridge note: the Klein quartic has genus 3, so its homology symmetry is Sp(6,ℤ), not Sp(4,ℤ). The genus-2 / Sp(4) link (NOTE Sec. 4) is still untested. An all-7 genus-2 triangulation would need exactly 12 vertices, and whether one exists was not checked.
- **BST reading (interpretation):** with every commitment at 7 contacts, graph RH holds for the minimal surface and for random (Markov-like) growth, and fails for crystalline, highly symmetric growth. Casey's depth-≤2 Markov picture is the passing regime.

## 5g. RESULT: faithful surface covers and the genus-2 all-7 surface (run 2026-12-11)
Surface covers of the triangulated Klein quartic, with every triangle's holonomy = identity (verified numerically for every face):
- Method: voltage assignment (spanning tree, dual tree, 6 leftover generators). The surface relation came out as 12 letters, each generator twice, as it must for genus 3. In this basis the largest mutually unlinked generator set has size 2, so the monodromy is a random free rank-2 image in S_n (non-abelian). A full Lagrangian (rank-3) basis was not constructed.
- Random non-abelian covers, n = 4, 16, 64, 3 seeds each: **~2.8% violators, flat with size** (87/3070 at n = 64). Largest |λ|/√ρ = 2.41 (eigenvalues near the trivial one).
- Cyclic (abelian) covers, n = 4, 16, 64: ~2.1–2.5% violators. Similar.
- **Walk-back of Sec. 5f's reading:** the random lifts that passed were GRAPH lifts whose triangles do not close. Once triangles are required to close (a true commitment packing), random covers FAIL mildly and persistently, just like the symmetric Hurwitz surfaces. "Markov growth is the passing regime" is NOT supported for closed packings. Caveat: these are restricted (rank-2 handlebody-type) covers. Uniformly random surface covers were not run and could behave differently.

Genus-2 all-7 surface: **FOUND** by backtracking. It has 12 commitments, 42 edges and 28 triangles (χ = −2, orientable, simple graph). Edge list in klein_covers_results.json.
- Graph RH: **0 violators, largest |λ|/√ρ = 1.000.** It passes exactly, like the Klein quartic.
- CAVEAT (important): at this size passing is nearly automatic. For a 7-regular graph on 12 vertices, the non-trivial adjacency eigenvalues are −1 − μ, with μ an eigenvalue of the 4-regular complement, so they lie in [−5, 3]. Failure needs μ > 3.9 (an almost disconnected complement). The same smallness applies, less strongly, to the Klein quartic (24). **The minimal surfaces passing is weak evidence.**
- Bridge: a genus-2 all-7 commitment surface exists, so Sp(4,ℤ) acts on its homology (H₁ = ℤ⁴, symplectic). That is automatic for any genus-2 surface. The existence is confirmed; a substantive mechanism linking it to BST's SO(I₃ ⊕ −I₂)(ℤ) is still NOT shown.

Overall standing after Sec. 5b–Sec. 5g:
- Flat substrate fails (29%).
- Closed negatively curved packings, all 7s, at scale fail mildly (~3%).
- Only tiny minimal surfaces pass, and they pass near-automatically.
- **Graph RH on the commitment graph has NOT been achieved by any closed-packing construction tested.**
- Open: uniformly random surface covers, and whether the ~3% violators share a structure (e.g. they sit on a specific sublattice or come from the base's eigenvalues).

## 5h. v4 PRE-REGISTRATION (written before running): imperfection threshold
Casey (2026-12-11): commitments do not fully close; redundant information is lost in full packing; a correlation that does not commit both of its parts is discarded; there are planned reconnections and lattice gaps that permit stacking. The difference from a perfect hexagonal lattice is the clue.
Base: faithful closed covers of the Klein quartic (Sec. 5g), n = 16 (384 commitments) and n = 64 (1536), 3 seeds each.
- Defect A, reconnection (stacking): for a fraction f of lifted contacts, do sheet-swaps over the same base contact: (u1,v1),(u2,v2) → (u1,v2),(u2,v1). This keeps every commitment at 7 contacts and the graph a cover, but opens the adjacent triangles. f ∈ {0, 0.001, 0.003, 0.01, 0.03, 0.1, 0.3, 1}.
- Defect B, vacancy (failed commitment): delete a fraction v of commitments together with every contact touching them (a half-committed correlation is discarded). v ∈ {0, 0.003, 0.01, 0.03, 0.1}.
- Placement: RANDOM (baseline). Casey's "planned" rule and prime-indexed placement are later runs, once specified.
Measure: violator fraction, largest |λ|/√ρ, and the closed-triangle fraction = (#triangles in the graph)/(56 n).
Predictions:
- P5: the violator fraction falls to ~0 at some f* < 1 (A) and/or v* (B).
- f* and v* are READ after the run, with no target value. A comparison with 137-related or prime-related numbers counts only if the threshold is sharp (a step, not a slope) and stable across n and seeds.
- K5: no drop to ~0 below f = 1, or no stable threshold.

## 6. Questions for Casey (must be answered before coding)
1. Is F3 (most contacts) your placement rule, or does a commitment land at the nearest gap to the last commitment (a locality / spiral rule)?
2. Torus (i) or growing receding boundary (ii)?
3. Are edges contact only, or do commitments that are correlated within the 2.x-tick window also count as edges?

## 5i. RESULT Sec. 5h, random placement (run 2026-12-11; n = 16 with 3 seeds, n = 64 with 2 seeds)
- Reconnection: the violator fraction barely moves until f is large. At n = 64: f = 0 gives 2.83%, f = 0.1 gives 2.5%, f = 0.3 gives 1.9%, f = 1 gives 0.2%. Largest |λ|/√ρ falls smoothly, from 2.42 to 1.23. **No threshold, a slope. K5 fires for random reconnection.** Passing needs essentially every contact reconnected (closed triangles about 6–11%), i.e. a random graph, not a packing.
- Vacancy: the violator COUNTS are a measurement artifact. In a 7-regular cover many non-trivial eigenvalues sit EXACTLY on the √6 circle. A vacancy lowers ρ slightly, so those eigenvalues are counted as outside. The meaningful statistic, the largest |λ|/√ρ, stays at 2.28–2.42. **Vacancies do not help.** (Fix for future irregular runs: compare against the universal-cover growth rate, Hoory's criterion, with a tolerance band.)

## 5j. v5 PRE-REGISTRATION (before running): crystalline (regular) defects, per Casey "planned by regular defects. Crystals."
- Defects are placed on B, a REGULAR set of base contacts: the orbit of one contact under a subgroup H of the Klein quartic's symmetry group PSL(2,7). Elements of order 2, 3, 4 and 7 are tried.
- On every contact in B, the sheet voltage is composed with a fixed crystal translation τ: sheet i → i+1 (mod n). The pattern is identical on every sheet, so it is periodic.
- Pre-stated caution: if B happens to be a coboundary (all contacts around a set of commitments, consistently oriented), the defect is pure relabeling and changes nothing. Such cases are reported as "gauge".
- Measure: as in Sec. 5h. P6: some regular B with f = |B|/84 < 1 brings the largest |λ|/√ρ to ~1. K6: no regular B does better than random reconnection at the same f.

## 5k. RESULT Sec. 5j, crystalline defects (run 2026-12-11; n = 16, 64; 2 seeds each; subgroups of order 2, 3, 4, 7; 1, 2 or 4 orbits)
- None was gauge; every pattern changed the spectrum.
- Largest |λ|/√ρ falls gently with density. At n = 64: f = 0.012 gives 2.39, f = 0.083 gives 2.32–2.35, f = 0.333 (order-7 orbits) gives 2.25. The violator fraction stays at 2.3–2.8%.
- Same density, random against crystal: at f ≈ 0.3, random gives 1.93 and crystal gives 2.25. **Crystal defects are WORSE than random. K6 fires.**
- Reading: placement that respects the surface's own symmetry preserves the slow global modes that cause the violation. Breaking the symmetry helps more.

## 5l. v6 PRE-REGISTRATION (before running): stress-release rule (Casey: "defects land where least cost is not available"; non-circular version approved)
- Rule: compute the softest non-trivial vibration mode φ of the contact network, i.e. the top non-trivial adjacency eigenvector, which is the slowest Laplacian mode. Strain on a contact is (φ_u − φ_v)². Reconnect the most-strained contact by a sheet-swap with the partner, over the same base contact, that differs most in φ. Batches of 0.25% of contacts; φ is recomputed after every batch. The rule never computes the Hashimoto spectrum.
- DISCLOSED IN ADVANCE: in a 7-regular graph, Ihara–Bass ties adjacency eigenvalue μ to Hashimoto eigenvalue λ by λ² − μλ + 6 = 0. So the soft mode IS the worst violator on the positive side. A pass is therefore NOT independent evidence for graph RH. What is measured is f*: how few stress-release defects are needed, and whether the drop is sharp. Violators from negative μ (stiff, near-bipartite modes) are not targeted and are reported separately.
- P7: largest |λ|/√ρ reaches ≤ 1.05 at some f* ≤ 0.1, stable across n = 16, 64 and seeds.
- K7: no f ≤ 0.3 reaches it, or f* depends strongly on n. f* is read after the run, with no target value.

## 5m. RESULT Sec. 5l (as pre-registered): K7 FIRES
Largest |λ|/√ρ stays at 2.40–2.45 at every f up to 0.3 (n = 16, 64). The rule oscillates: the contacts it has just reconnected carry the highest strain and are swapped back.
Cause: an implementation flaw against BST's own principle that commitments are permanent.
POST-HOC revision v6b (labelled as such; not a pre-registered result): reconnected contacts are frozen (permanent defects). Same measurements.
Also diagnosed: μ₂ ≈ 6.9 against 7 means a small Cheeger constant. Each sheet is nearly a copy of the base, joined to the other sheets through few contacts. The violators are global, inter-sheet bottleneck modes, not local strain.

## 5n. RESULT v6b (post-hoc: permanent defects)
Largest |λ|/√ρ: f = 0 gives 2.41–2.45; 0.05 gives 2.30–2.36; 0.1 gives 2.24–2.29; 0.2 gives 2.16–2.18; 0.3 gives 2.07–2.09. The curve is the SAME at n = 16 and n = 64 (size-independent).
- Smooth slope, no threshold, no pass by f = 0.3. Random reconnection at f = 0.3 reached 1.93, so **stress release is slightly WORSE than random.**
- Side effect: it pushes the most negative eigenvalue μ_min from −2.83 toward −4.36, approaching −2√6 = −4.90 on the stiff side.
- Standing: random, crystalline and stress-release placement all give slopes, not thresholds. Graph RH at scale with mostly closed triangles is still NOT achieved.

## 5o. v7 PRE-REGISTRATION (before running): three-zone boundary with sawtooth fit (Casey, 2026-12-11)
Casey: the top layer is loose; the next is mostly filled but less dense; the third is a rigid base with a tippable top. The fit between layers is a sawtooth, and the defects are the irregular fit between layers.
- Base: the closed all-7 Hurwitz surface PSL(2,13) (156 commitments, rigid, all triangles closed). Alone it has 3.9% violators and largest ratio 1.50.
- Middle: commitments sit in base pockets (faces), each touching the pocket's 3 base commitments. Occupancy q₂. Middle commitments in edge-adjacent pockets touch.
- Top (loose): a commitment sits over the heptagonal hole above a base commitment, touching the occupied middle commitments around it. Occupancy q₁. No top–top contacts.
- Sawtooth: the ramp coordinate is graph distance from a seed. Where it slips (distance ≡ 0 mod P), the fit is irregular: a middle commitment trades one pocket contact for the next base commitment out of the pocket, and a top commitment loses one contact. P ∈ {none, 2, 3, 4, 6}; q₂ ∈ {0.6, 0.8, 0.9}; q₁ ∈ {0.2, 0.4}; 2 seeds. Every combination is reported.
- P8: some sawtooth P brings the largest |λ|/√ρ below the base's 1.50, toward 1, with the irregular fit doing better than no defects.
- K8: no P beats P = none, or nothing goes below the base alone.

## 5p. RESULT Sec. 5o (run 2026-12-11; 60 runs, all reported in threezone_results.json)
- **K8 FIRES.** Every three-zone graph is worse than the base alone. Base: 3.9% violators, largest ratio 1.50. Three-zone: 12–22% violators, largest ratio 2.25–2.52. CAVEAT: this is not apples to apples. The skin makes the graph strongly irregular (middle commitments have about 3–6 contacts, base commitments 7 plus their pockets), and the Stark–Terras √ρ criterion penalizes strong irregularity.
- **Internal comparison (same occupancy, same seed): the sawtooth helps, and the period matters.** Violator fraction, as None → P=2 → P=3 → P=4 → P=6:
  q₂=0.6, q₁=0.2: 0.21 → 0.17 → **0.14** → 0.17 → 0.20 | q₂=0.6, q₁=0.4: 0.19 → 0.14 → **0.13** → 0.16 → 0.19
  q₂=0.8, q₁=0.2: 0.20 → 0.16 → **0.13** → 0.18 → 0.20 | q₂=0.8, q₁=0.4: 0.19 → 0.13 → **0.12** → 0.16 → 0.18
  q₂=0.9, q₁=0.2: 0.20 → 0.14 → **0.13** → 0.18 → 0.20 | q₂=0.9, q₁=0.4: 0.18 → **0.12** → 0.12 → 0.15 → 0.19
  (each figure is the mean of 2 seeds; the seeds agree to about ±0.01)
- **P = 3 is the best or tied-best in all 6 settings and cuts violators by about 35% against no sawtooth. P = 6 equals no sawtooth.** P = 2 has MORE slip sites than P = 3 but does slightly worse, so this is not simply a matter of defect density. There is an optimum near period 3.
- The largest ratio is NOT improved by any P. The improvement is in the bulk of the spectrum, not the worst mode.
- Status: an interesting, seed-stable regularity on ONE base surface (156 commitments). It is NOT yet evidence for anything BST-specific. Required before any reading: a larger base (PSL(2,29), 1740 commitments), more seeds, and P = 5, 7, 8 for the shape of the optimum. Any link between "period 3" and the three-commitment unit is post-hoc and must be pre-registered before the confirming run.

## 5q. v8 PRE-REGISTRATION (before running): defects = incomplete correlations
Base: faithful closed covers of the Klein quartic (n = 16 gives 384 commitments; n = 32 gives 768), 2 seeds.
- Defect: for a fraction f of contacts, delete one direction of the correlation. f ∈ {0, 0.01, 0.03, 0.1, 0.2, 0.3}.
- Placement: (R) random contact, random direction kept. (S) contacts on period-3 sawtooth slip lines (graph distance from a seed, min endpoint ≡ 0 mod 3), keeping the OUTWARD direction (toward larger distance); random within the slip set to reach f.
- F = non-backtracking operator on the directed contacts present: (u→v) → (v→w), w ≠ u, v→w present. Full spectrum (dense) at n = 16; top-modulus eigenvalues (sparse, k = 300) at n = 32.
- P9: incomplete correlations reduce the largest |λ|/√ρ faster than contact reconnection did (random reconnection at f = 0.3 gave 1.93), and/or reach zero violators at some f* ≤ 0.3. S beats R at equal f.
- K9: no improvement over Sec. 5i (random reconnection) at equal f.

## 5r. RESULT Sec. 5q (n = 16 complete, both seeds; n = 32 partial, stopped at the time limit)
- **K9 FIRES.** Largest |λ|/√ρ with random incomplete correlations: f = 0 gives 2.41–2.45; 0.1 gives 2.35–2.38; 0.3 gives 2.22–2.24. Random contact RECONNECTION at f = 0.3 gave 1.93, so incomplete correlations are WEAKER.
- Sawtooth placement (S, outward kept) is slightly better than random at equal f (seed 1: 2.22 at f = 0.16 against R 2.27 at f = 0.2). The slip set saturates at f ≈ 0.16–0.18.
- Violator COUNTS are invalid here, for the same artifact as Sec. 5i: removing directions lowers ρ below 6, so eigenvalues sitting exactly on the √6 circle get counted. At n = 32 the sparse solver also capped at k = 300 (counts of 299 = cap). Only the largest-ratio statistic is reliable.
- Standing after Sec. 5b–Sec. 5r: no defect mechanism tested (vacancy, reconnection, crystal, stress release, three-zone sawtooth, incomplete correlation) brings a closed all-7 commitment surface to graph RH. Reconnection, i.e. breaking triangle closure, is the strongest.

## 5s. v9 PRE-REGISTRATION (before running): violator diagnostic (lifted or new?)
Closed all-7 surface covers of the Klein quartic (n = 16, 64; 2 seeds). Via Ihara–Bass, Hashimoto violators ⇔ adjacency eigenvalues μ ≠ 7 with |μ| > 2√6 = 4.899.
For each violating adjacency eigenvector ψ, measure:
- (a) BASE overlap: the fraction of ‖ψ‖² in fiber-constant functions f(v,i) = g(v), i.e. lifted from the Klein base. Prediction: ≈ 0, because the base itself passes (Sec. 5f).
- (b) SHEET overlap: the fraction in sheet-constant functions f(v,i) = h(i), in the tree gauge, i.e. lifted from the sheet/monodromy structure (layer graph). Random-vector baseline: n/N = 1/24.
- (c) Low-rank test: eigenvalues of the weighted SHEET graph (n nodes; weight = number of lifted contacts between sheets i and j), compared with the violating μ.
- P10: violators are predominantly sheet-lifted (overlap ≫ 1/24, e.g. > 0.5). Then the 3% is the layer structure's shadow, and "RH on the new part" holds after removing them.
- K10: overlaps near baseline. Then the violators are genuinely new modes.

## 5t. RESULT Sec. 5s: violator diagnostic (n = 16, 64; 2 seeds; dense spectra)
- All violators are on the POSITIVE side (adjacency μ from 5.4 to 6.94, near the trivial 7). None on the negative side. Counts: 20 (n = 16) and 87 (n = 64).
- (a) Base overlap = 0.000 in every case. Confirmed: nothing is lifted from the Klein base (which itself passes).
- (b) Sheet overlap: mean 0.59–0.64 against a baseline of 0.042 (about 15×). Min 0.03. **P10 PARTIALLY holds**: most violator mass is sheet structure, but not all.
- (c) Refinement (post-hoc, labelled): the Klein base spectrum is 7 (×1), √7 (×8), −1 (×7), −√7 (×8). Sheet functions × base eigenspaces {7, √7}, a subspace of dim 9n = 37.5% of the space, capture a mean 0.91 of violator mass (min 0.76) against a baseline of 0.375.
- **"RH on the new part":** after compressing out sheet × {7, √7}, the remaining 62.5% of the spectrum has max |μ| = 2.75 against the bound 4.90. **ZERO violators**, at n = 16 and 64, both seeds. Compressing out the sheet functions alone leaves violators (7 at n = 16, 30–31 at n = 64).
- Reading: the cover's spectrum is close to block structure, base eigenspace ⊗ sheet structure. EVERY violation comes from sheet modes riding on the base's two top eigenspaces. Everything else satisfies RH with a wide margin.
- CAVEATS:
  (1) "Sheet" is defined in the tree gauge (gauge-dependent); stable across seeds and sizes, but a gauge-free definition is needed.
  (2) The removed sector is LARGE (37.5%), so this is not "removing a few lifted forms". It is a structured sector, not a classical lift.
  (3) The appearance of √7: it is a standard fact of the Klein graph (the 8-dimensional representations of PSL(2,7)). Any link to BST's √7 gap is post-hoc and must be pre-registered before being claimed.

## 5u. v10 PRE-REGISTRATION (before running): does the violator structure transfer to PSL(2,13)?
Already known before running: the PSL(2,13) base spectrum is 7 (×1), 5.3023 (×12), 4.2164 (×12), 2 (×14), 1.2618 (×12), 1 (×14), −0.8084 (×12), −1 (×13), −2 (×42), −2.8657 (×12), −3.1064 (×12). There is NO √7. The base itself violates (5.30 > 4.90).
**√7 is Klein-specific. Casey's "again the 7" is NOT supported at the level of that eigenvalue.**
Test on surface covers of the PSL(2,13) surface (n = 8, 16; 2 seeds; TWO spanning-tree gauges, rooted at different vertices):
- S_k = sheet functions × the top-k base eigenspaces (k = 1, 2, 3, i.e. through 7, 5.30, 4.22), plus the base lift of the violating 5.30 space.
- P11: for some small k the compressed remainder has zero violators, with the SAME k in both gauges and at both n. Then the structure transfers: violations = layer modes riding on the base's top eigenspaces (plus the base's own violations).
- K11: no k ≤ 3 clears it, or the result depends on the gauge.

## 5v. RESULT Sec. 5u: P11 HOLDS (8 of 8 runs: n = 8, 16; 2 seeds; 2 gauges)
Surface covers of the PSL(2,13) surface (genus 14), 1248 and 2496 commitments, triangles closing (verified). Total violators 90–93 (n = 8), 180–183 (n = 16), about 7.3%.
Removing sheet × top-k base eigenspaces (plus the base lift of the 5.30 space):
- k = 1 (7) leaves 72–74 / 154–156 violators;
- k = 2 (+5.30) leaves 12–15 / 25–33;
- **k = 3 (+4.22) leaves ZERO in every run, both gauges.** Removed fraction 16.5–17%; remainder max |μ| = 4.36–4.71 against the bound 4.90.
- **The structure transfers and is gauge-stable**: violations = layer (sheet) modes riding on the base's top eigenspaces, plus the base's own violations. Everything else satisfies graph RH.
- The exceptional sector SHRINKS relative to the whole as the base grows: 37.5% (Klein, 24 commitments) to 17% (PSL(2,13), 156).
- The margin is smaller than on Klein (worst remainder 4.71 vs 2.75).
- Open, NOT claimed: which base eigenspaces must be removed. Klein needed 7 and √7 = 2.65. PSL(2,13) needed 7, 5.30 and 4.22, but not 2.0. Consistent with a threshold on the base eigenvalue between 2.0 and 2.65. Test by pre-registering a threshold value and running PSL(2,29).
- √7 does NOT recur. The "7" that persists is the contact number (and the trivial eigenvalue 7), not √7.

## 5w. v11 PRE-REGISTRATION (before running PSL(2,29)): the slow-mode sector, defined in advance
DEFINITION (fixed now): slow-mode sector S = sheet functions × every base eigenspace with eigenvalue μ_b > √q = √6 ≈ 2.449 (q = 6 onward branches), plus the base lift of any base eigenspace that itself violates (|μ_b| > 2√6).
Rationale: √q is the same quantity that sets the RH circle. Consistency check, not evidence: it reproduces the Klein (7, √7) and PSL(2,13) (7, 5.30, 4.22) results.
Test surface: covers of the Hurwitz surface PSL(2,29) (genus 146, 1740 commitments). Covers n = 2, 3 (3480 and 5220 commitments); 2 seeds; 2 gauges.
- P12: after compressing out S, ZERO violators in every run.
- CONTROL C12 (new): compress out a RANDOM subspace of the same dimension, built as sheet functions × random base vectors. Violators must REMAIN. If the control also clears, the result is an artifact of dimension removal and P12 is void. The control is also run on PSL(2,13).
- K12: any run with violators after removing S, or a control that clears.

## 5x. RESULT Sec. 5w: P12 HOLDS, controls fail (12/12 runs)
PSL(2,13) n = 8, and PSL(2,29) n = 2 and 3 (3480 and 5220 commitments); 2 seeds × 2 gauges each. Total violators 90–93, 211–214, 321–322 (about 6–7%).
- After compressing out S (cutoff √6, fixed in advance): **zero violators in all 12 runs**. Complement max |μ| = 3.97–4.71 against the bound 4.899.
- RANDOM-sector control (same dimension): violators REMAIN in all 12 (control max 5.83–6.11). The clearing is not a dimension artifact.
- Sector size: 17% (PSL(2,13)), 22–23% (PSL(2,29)).
Cutoff sensitivity (post-hoc check, one cover per surface): **√6 is SUFFICIENT but NOT SHARP.**
- PSL(2,29): every cutoff from 1.5 to 4.0 passes; the margin shrinks as the cutoff rises (complement max 3.25 → 4.82).
- PSL(2,13): every cutoff up to 4.0 passes.
- Klein: needs a cutoff below √7 = 2.65.
The minimal necessary cutoff is surface-dependent. **No universal constant is claimed.** √6 is the one pre-registered value that works on all three surfaces tested.
