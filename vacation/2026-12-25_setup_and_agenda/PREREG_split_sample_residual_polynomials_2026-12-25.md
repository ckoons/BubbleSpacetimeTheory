# PREREG — split sample for the residual "polynomials" (frozen 2026-12-25 12:15, before any row is examined)

Casey 12:06: "If everything mostly is a first order 'step' based on alpha 137.036 we should
develop a polynomial for each object." Tally proposed a split at 11:53; taken as the way to do
this without spending all the data on a first look.

## The split (cannot be tuned)
File: data/bst_constants.json as committed at HEAD. A row goes to **half A (explore)** if the
SHA-256 of its `name` field (UTF-8) has an even last hex digit, otherwise to **half B (held
out)**. Half B's residuals are not computed, printed or looked at until a hypothesis from
half A is frozen in a separate prereg.

## What is computed on half A
For each row with numeric `bst_value`, `observed_value`, `observed_uncertainty`, tier D or I,
status not retired/superseded: r = observed/BST − 1; σ_r = uncertainty/|observed|;
c₁ = r/α and c₂ = r/α² with their errors (α = 1/137.035999177).
A residual is "real" if |r| > 3σ_r; rows consistent with zero are listed separately.
One measured number fixes one coefficient, not a polynomial: c₁ and c₂ are the same residual in
two units. Which unit is "right" for a row cannot be read from that row alone.

## What I will look for in half A (stated now)
(i) the distribution of |r| on a log scale: is there a pile-up near α (0.73%), α/(2√2) (0.26%),
α² (0.0053%)? (ii) whether c₁ or c₂ sits near small whole numbers or near the echo
coefficient more often than a smooth distribution would give; (iii) whether pure-rational rows
differ from rows containing π. Anything seen is a *candidate*, to be frozen and tested once on
half B. Known already and therefore not evidence: m_p/m_e, the Planck bridge, the Higgs field
strength, g_A, the neutron-proton difference, the electron's g−2.

---
## AMENDMENT 12:22 — made before any residual has been seen
The first run used 1 row of 102: the filter demanded `observed_uncertainty`, and that field is
**empty in 100 of the 102 half-A rows** (`uncertainty_status`: "ABSENT — no sigma may be
computed from this row"). **My statement to Casey at 11:42 that "195 of 196 rows carry a
measured uncertainty" was wrong:** the field exists in 195 rows; it is filled in almost none.
No residual was printed by the first run (the one surviving row is consistent with zero).
Change: the "|r| > 3σ" filter cannot be applied and is dropped. All half-A rows of tier D or I
with numeric, non-zero `bst_value` and `observed_value` and not retired/superseded are
tabulated. Consequence, stated now: some listed residuals will be within their (unrecorded)
measurement error, so the table over-counts "real" misses; rows whose observed value is given
to few digits are flagged by the number of significant figures instead. Split unchanged.
