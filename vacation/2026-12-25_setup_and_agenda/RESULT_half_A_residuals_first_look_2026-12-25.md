# RESULT — first look at the residuals, exploration half only (2026-12-25 12:30)

Prereg and amendment: `PREREG_split_sample_residual_polynomials_2026-12-25.md`.
Output: `half_A_residuals_output.txt`. **Half B (94 rows) is sealed: nothing computed on it.**

## Casey's statements this hour (verbatim, 12:06)
"Neutron proton difference is geometry and lattice 'energy'; I think neutrons are born heavier
via projection. I think gluon field couples strongly to the lower boundary and Higgs field to
the upper boundary. We see energy in 3D and in 2D have 'potential': the commitment circles and
gaps. Let's suggest for investigation that Higgs = 3D commitment 'spheres' and the gluon field
is Casimir/potential. Which is like a film over the 2D substrate. Probably a projection of the
2D disc packed commitments. If everything mostly is a first order 'step' based on alpha
137.036 we should develop a polynomial for each object."
(Recorded for investigation as asked. Note for whoever picks it up: the Casimir thread closed
negative on 12-23 was a specific 136-mode sum; it does not decide this suggestion.)

## A correction of mine
At 11:42 I told Casey 195 of the 196 rows "carry a measured uncertainty". They carry the
*field*; it is empty in almost all of them (the file says so itself: no sigma may be computed).
So nothing below can say whether a given miss is larger than its measurement error. Rows whose
observed value is stored to only 2-3 figures are especially unreliable. **For Grace: this is
the single biggest limit on any residual analysis of the constants file.**

## What half A holds
42 rows of tier D or I with numbers; 8 agree exactly as stored; 34 have a non-zero residual
r = measured/BST − 1. The full table (each row's residual in units of α and of α²) is in the
output file; that column **is** the first coefficient of Casey's "polynomial for each object",
for these 34.

| question asked beforehand | half A |
|---|---|
| pile-up near the echo sizes? | α²/(2√2): 2 of 34 — the proton (known) and one rounding artefact. α/(2√2): 1 of 34. Chance level (about 5% each). |
| c₁ near whole numbers? | 2 of 11, against about 2 expected by chance. No. |
| c₂ near whole numbers (steps of α²)? | none that the measurement precision can support. No. |
| where do the residuals sit? | half of them (17 of 34) between 0.1% and 1%; ten rows have |c₁| between 0.13 and 0.28, i.e. a miss of about 0.1-0.2%. |
| sign | 22 measured below BST, 12 above (not significant). |
| rows with π vs without | median miss 0.06% with π, 0.2% without. |

## Reading
1. **No echo and no step structure outside the proton.** That supports Casey's narrowing at
   11:53 and closes the 11:42 question for this half: the echoes do not account for most
   errors here.
2. **The typical miss is about 0.2 α (0.15%).** In size that is "first order in α", as Casey
   says. But the coefficients are not whole numbers and do not repeat a simple value, and a
   catalogue built by accepting matches at the few-tenths-of-a-percent level will pile up
   exactly there whatever the physics. So the pile-up is not yet evidence of anything.
3. **What would separate physics from selection:** the corpus's own null catalogue (random
   small-integer formulas, Toy 1543). If its accepted matches pile up at the same 0.1-0.3%,
   the pile-up is selection. If BST's is distinctly tighter or structured, that is a finding.
   This control does not need half B.
4. **"A polynomial for each object":** one measured number gives one coefficient. The table
   supplies c₁ for each object as a *description*. It becomes a *derivation* only where the
   geometry predicts the coefficient first (as it did for the proton).

## Not done
No hypothesis has been frozen for half B; none of the above is sharp enough to deserve it yet.
