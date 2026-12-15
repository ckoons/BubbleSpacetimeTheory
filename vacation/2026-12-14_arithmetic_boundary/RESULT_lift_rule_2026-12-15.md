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
