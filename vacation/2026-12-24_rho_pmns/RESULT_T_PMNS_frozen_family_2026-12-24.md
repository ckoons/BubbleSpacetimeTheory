# RESULT — T-PMNS frozen family: 2 hits against 0.84 expected. Weak, post hoc. No evidence earned.

Run once, 2026-12-24 10:30 CST, after the prereg commit ae7cfab7. Script `t_pmns_family.py`,
output `t_pmns_family_output.txt`. Nothing was added or changed after the freeze.

## Verdict by the frozen scoring

**2 of 21 readings fall within 2σ of θ₂₃ (41.7-45.3); chance expectation 0.84.**
P(≥ 2 | 0.84) ≈ 0.21. By the rule fixed in advance: **"2 hits: weak, post hoc."** Not a pass.

| reading | angle | vs θ₂₃ |
|---|---|---|
| R1, unit U_c — chord inclination with √(z₂z₃) = 1 | 42.27 | −1.3σ |
| R10 — angle of parallelism of the vertical separation, 2·atan(z₃/z₂) | 45.04 | +1.7σ |

## Why it is weak, beyond the count

- **The two hits are not independent.** Every reading is a function of one number, m₃/m₂.
- **R1 needs unit U_c**, one of three units nobody specified.
- **R10 is 45° in disguise.** It lands at 45.04, i.e. maximal mixing, which is the same +1.7σ
  the dead tri-bimaximal route scored on 2026-12-22. It hits the window from the far edge.
- **Neither reading says anything about θ₁₂ or θ₁₃.** A PMNS route has to give three angles
  from one rule; this gives one angle from two unrelated rules.

**So: the projection with the Frobenius vertices, as specified, does not yet carry the PMNS
matrix.** The clean statement is NON-DISCRIMINATING, with two candidates on file.

## One by-product, flagged POST HOC and outside the test

R10 ≈ 45° means z₃/z₂ ≈ tan(π/8) = √2 − 1, i.e.

    m₃/m₂ ≈ (1 + √2)² = 3 + 2√2 = 5.8284      measured 5.8165 ± 0.079   (+0.15σ)

For comparison the corpus ratio 40/7 = 5.7143 sits at −1.3σ on the ratio (and m₃² at −3.9σ
against the splitting alone, the "one bad number" of 2026-12-22). **This was not the target,
was seen after the run, and is one coincidence with an unknown look-elsewhere.** It is not a
replacement for 10/3 and must not be used as one — the standing rule bars fitted forms after
seeing numbers. Recorded because the next sharper Δm²₃₁ can test it: 3 + 2√2 and 40/7 differ
by 2%, and the ratio is currently known to 1.4%.

## For information only (declared in advance as not claimed)

R5 U_c at the lower point gives 32.78, −1.3σ from θ₁₂ (disclosed before the run). The corpus
form 42/137 already matches θ₁₂ at −0.09σ, so nothing is added.

## What would make this a real test

One rule, stated before computing, that yields all three angles — which needs ν₁ to enter the
figure with more than "it sits at the cusp," and needs the unit fixed by the geometry rather
than chosen. Both are Casey's to supply if the picture has them.

---

## ADDENDUM 10:32 — Casey's objection to the figure itself

Casey: *"These are not clear, they are all neutrinos; neutrinos stay outside the boundary."*

The Frobenius vertices are seats on the commitment circle — the port, the first deposit, the
cusp — and they seat committed things. On Casey's picture a neutrino never commits. So seating
the three mass states at those vertices contradicts the picture the test was meant to probe.
The seating was delegated to Tally and is Tally's construction. **The run stands as recorded
(weak, post hoc, non-discriminating), and on this objection its two hits mean less still: the
figure was the wrong figure.** No re-run; a different figure needs its own prereg.
