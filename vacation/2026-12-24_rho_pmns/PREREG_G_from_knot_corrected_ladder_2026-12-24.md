# PREREG — Newton's G from the knot-corrected ladder (frozen 2026-12-24 14:08 Asia/Shanghai)

**Status: the comparison with CODATA 2022 is POST HOC. The forward content is the fixed value
below against future G measurements.** Tally, with Casey. Not corpus; for Keeper/Cal.

## Rule and where each number comes from

- Bridge (banked, K1953): m_e = 6π⁵ α¹² m_Pl, α¹² = six crossings at α² each.
- Casey 12-19: the commitment circle is the (2,3) torus knot (trefoil): 2 = rank, 3 = N_c.
- Casey 12-24 14:02: the per-crossing loss is "the knot". 14:04: the six are
  **"three crossings met twice."**
- Standard fact: one trip round a knot meets each crossing exactly twice (once over, once
  under). Trefoil: 3 crossings, so 6 passages = rank × N_c = C₂. **This names the source of the 6.**
- Rule: each passage costs α²(1 − α²): the plain cost, less a self-term where the thread
  passes itself.
  **m_e = 6π⁵ [α²(1 − α²)]⁶ m_Pl.**

## How it was found (disclosure)

The gap of the plain bridge (+325 ± 11 ppm) was computed first; I divided it by four candidates
(α, α/π, α/2π, α²) and saw ≈ 6 α². Casey then supplied the knot and the count. **The form
(1 − α²), its sign and its coefficient 1 were read off the number, not derived.** Look-elsewhere:
four tries, target width ±0.2 around an integer.

## Numbers (α and m_e measured; G solved for)

```
plain ladder               G = 6.67864e-11  (+650.2 ppm vs CODATA 6.67430(15); +28.93 sigma)
knot rule a^2(1-a^2) x6    G = 6.67437e-11  (+10.9 ppm vs CODATA 6.67430(15); +0.49 sigma)
```

## Context that matters

CODATA's 22 ppm hides real disagreement: individual G experiments differ from one another by
several hundred ppm. The plain bridge sits outside all of them; the knot-corrected value sits
inside the CODATA band. A future G measurement at the 10 ppm level that settles away from the
frozen value kills the rule.

## Kill lines

- G settles more than 3σ from the knot value with total error below 15 ppm: rule dead.
- If a derivation gives a self-term coefficient other than 1, or the opposite sign: rule dead
  as stated, whatever the number says.
- Owed before this is more than a fit: the sign and the coefficient from the geometry; and a
  second, independent place where the same per-passage factor must appear.
