# RESULT: electron lift rule, circle → sphere (PREREG_lift_rule_2026-12-15.md)
*Run 2026-12-15 ~13:15 CST. Code: lift_rule.py. Output: lift_rule_output.txt.*

## Controls
- Circle energy measure: d_E = 87.639 ppm = ζ(2)/N² (87.641) ✓ (reproduces the circle step).
- Circle amplitude measure: d_A = −532.8 ppm = −10/N² exactly (the closed form Σ csc⁴(πn/N) = (N²−1)(N²+11)/45) ✓. Note: the amplitude measure does NOT reproduce the circle step; the circle step was a frequency effect.
- Thomson-137: 20 starts gave 20 distinct local minima (best E = 8499.5346); every one triangulates into 270 faces (the Euler count for 137 vertices). Results vary by < 0.3% across minima.

## Results vs tiers (target F = +241.8 ppm)
| cell | F | verdict |
|---|---|---|
| circle → sphere, energy | +11,070 to +11,111 ppm (46× the target) | **FAIL** (right sign, wrong size) |
| circle → sphere, amplitude | −97,500 to −97,700 ppm | **FAIL** (wrong sign, ~400× too large) |
| area → volume (both measures) | not run (no canonical 137-point object) | PENDING (Casey's definition) |

## Diagnosis (after the fact; not a rescue)
- 137 points on S² resolve only ~√137 ≈ 12 per direction, while 137 points on a ring resolve 137. Discretization error on the sphere scales ~1/N, on the circle ~1/N². The pre-registered objects therefore compare unequal resolutions, and the sphere's error dominates.
- An equal-resolution sphere (~137² points) would put the sphere deficit near 81 ppm (scaling d_E ∝ 1/M from 11,158 ppm at M = 137), giving F ≈ −6 ppm: also FAIL. Estimate only, not run.
- FLAG (numerology, post hoc, NOT a pass): F_E ≈ (137/3) × 242.4 ppm, i.e. F_E × 3/137 lands 0.25% from the target. A factor ~N is expected from the 1/N vs 1/N² scaling; the 3 has no derivation. Recorded under the Plan D4 look-elsewhere rule.

## Status
The simplest lift rule (Thomson-137 sphere vs 137-ring, both measures) fails as pre-registered. The electron's ~242 ppm remainder remains unexplained. Open: Casey's definition for area → volume; whether the lift should compare equal RESOLUTION (sites per direction) rather than equal SITE COUNT, which is a new pre-registration and not a retrofit of this one.

## A2 result: area → volume as topological charge (13:13)
- Topological charge of the Thomson-137 surface (solid angle / 4π) = 1.000000000000: exact, as topology requires.
- Thomson-137 ground state: exactly 12 five-fold sites, 125 six-fold, no seven-fold (no dislocation scars). The Gauss–Bonnet minimum and nothing else: the corpus's 12-defect picture holds for N = 137 with no extra defects. (137 = 12 + 125 = 12 + 5³ is arithmetic, forced once the 12 are; recorded, not read.)
- d_top(S²) = 22,126 ppm (mesh area deficit); d_top(S¹) = 175.3 ppm (= 2ζ(2)/N²).
- **F_top = +21,951 ppm vs target +241.8: FAIL** (right sign, ~91× too large). This is the resolution problem foreseen in A2.
- Lesson: any quantity that depends on how well 137 points approximate a smooth sphere carries ~1–2% error and cannot produce a 2.4×10⁻⁴ effect. What 137 points on S² DO give exactly are integers: charge 1, 12 defects, 270 faces. A viable lift rule must be built from exact topological integers and N alone, frozen before computing.

## A3 result: cutoff scales with the lift (M = 137² = 18,769) — 13:50
**Prior checks (all PASS; lift_A3_prior_checks.txt):**
1. Icosahedron mesh-area deficit = analytic 0.238082205507 (difference 0).
2. Icosphere family (42 … 10,242 vertices): both measures fall as M^(−1.000) (slopes −1.000 at the finest levels).
3. Regression at M = 137 (relaxed from Fibonacci): d_E = 11,158.1, d_A = 22,126.6 ppm vs today's 11,157.7 / 22,126.4; 12 pentagons + 125 hexagons again.
**Series M = 137k, k = 1 … 32 (lift_A3_series_measures.txt):** d·M flat on the relaxed sets: C_E = 1.520–1.529, C_A = 3.031–3.041. Defects obey Gauss–Bonnet throughout (pentagons − heptagons = 12).
**M = 18,769 (Thomson-relaxed, 1,608 iterations, stop rule met; 16.8 min):** d_E = 81.05 ppm, d_A = 161.82 ppm (C_E = 1.5212, C_A = 3.0372); 481 pentagons, 469 heptagons (net 12 ✓). Fibonacci sensitivity: 83.01 / 165.61 ppm.

| readout | value | verdict |
|---|---|---|
| PRIMARY F_E = d_E(137²) − 87.639 | −6.59 ppm (Fibonacci −4.63) | **FAIL** (wrong sign) |
| PRIMARY F_A = d_A(137²) − 175.270 | −13.45 ppm (Fibonacci −9.66) | **FAIL** (wrong sign) |
| SECONDARY S = d_E + d_A (post-hoc form, flagged in A3) | **242.87 ppm** vs 241.8 (Fibonacci 248.62) | CLOSE (1.07 ppm off); configuration spread 5.8 ppm |

**Honest reading.**
- The pre-registered rule (difference) fails: at equal resolution the sphere and circle deficits nearly coincide; the lift adds slightly LESS, not +242 ppm.
- The secondary sum lands 1.07 ppm from the target, but (i) its form was chosen after an extrapolation predicted ~243 ppm, and the computation only confirms that extrapolation (the d·M constants are stable); (ii) because C_A ≈ 2·C_E on every mesh, S ≈ 3·C_E/N². This is the SAME quantity as the 13:13 "137/3" flag (F_E(137)·3/137 = 3·C_E/137²), so it is one coincidence seen twice, not two hits; (iii) the target itself rests on the post-hoc circle step; (iv) the configuration-dependence (5.8 ppm) exceeds the STRONG width.
- Status: NOT evidence. Recorded as: "the total discretisation deficit of the lifted (137²-site) sphere equals the electron remainder to ~0.5%". To become evidence it needs (a) a derivation of WHY the lift's overshoot is the sphere's total (frequency + area) deficit, written before any new use, and (b) an out-of-sample test with the form frozen: the proton's 18.8 ppm in 6π⁵, or quark ratios.
- By-product (D): on relaxed Thomson spheres the lowest-frequency deficit and the area deficit obey C_E ≈ 1.52, C_A ≈ 3.04, C_A/C_E ≈ 2.0, independent of M from 137 to 18,769.

## A4 result: the proton with 3ε (18:26)
| reading | predicted m_p/m_e | vs 1836.15267 | verdict |
|---|---|---|---|
| P1, primary (proton already 3D; only the electron lifted) | 1835.6723 | −261.6 ppm | **FAIL** |
| P2 (proton lifted too; offsets cancel) | 1836.1181 (= 6π⁵) | −18.8 ppm | **FAIL** (unchanged) |

Reading:
- P1 makes the proton 14× WORSE. If the electron really carries +243 ppm from its lift, then 6π⁵ cannot be the ratio to the interior electron; it must already use the observed electron, or the proton must carry a matching lift.
- P2 is consistent with everything but explains nothing: the 18.8 ppm is untouched and remains a separate, proton-specific effect (about 0.23 × the 137²-resolution ε of 81 ppm; not read).
- So the 3ε rule makes no successful out-of-sample prediction. It remains a post-hoc description of the electron alone, and the proton constrains its sign convention: whatever lifts the electron must also lift the proton, or 6π⁵ is referenced to the observed electron.

## A5 (18:30): quarks lifted 1D → 2D → 3D as a unit (Casey 18:26) — analysis from already-computed numbers
Casey: "I know a proton is 3D. Our observed electron is a point in 3D with energy/mass. The quarks themselves as a unit might be lifted 1D → 2D → 3D in protons."
Needed: F_p − F_e = +18.8 ppm (so that 6π⁵ maps to the observed m_p/m_e). All natural readings, using only values computed today (ε₁ = 87.64 ppm on the 137-ring; ε₂ = 81.05 ppm on the 137² sphere; lift differences F_E = −6.59, F_A = −13.45 ppm):
| reading of the extra 1D → 2D lift | F_p − F_e | verdict |
|---|---|---|
| each lift into d costs d·ε₂ (quark 2ε₂ + 3ε₂, electron 3ε₂) | +162.1 ppm | FAIL (8.6× too large) |
| 1D → 2D lift at the ring's resolution, 2ε₁ | +175.3 ppm | FAIL |
| lift = difference of deficits (area measure) | −13.45 ppm | FAIL (wrong sign) |
| lift = difference of deficits (energy measure) | −6.59 ppm | FAIL (wrong sign) |
- No natural reading gives +18.8 ppm. The extra lift is either an order of magnitude too large or of the wrong sign.
- Noted, not claimed: 18.8 ppm ≈ 0.23 ε₂, near the 3D bag-model scalar share ¼ (would give 20.3 ppm, 8% off). Too far off at this precision, and fished.
- Status: the proton's 18.8 ppm is not reached by the lift-counting family. It likely needs a different mechanism (QCD binding / the confined-quark sector), not more lift variants.
