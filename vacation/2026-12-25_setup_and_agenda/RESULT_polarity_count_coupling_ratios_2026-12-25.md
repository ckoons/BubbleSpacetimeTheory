# RESULT — polarity-count rule, strong vs weak at the Z mass (2026-12-25 21:25)

Prereg frozen and pushed first: commit 70251ebe. Inputs looked up afterwards.

## Inputs (sources)
- MS-bar weak angle at the Z mass 0.23122 ± 0.00006; MS-bar 1/alpha at the Z mass
  127.930 ± 0.008; on-shell angle 0.22342 — PDG 2025 electroweak review
  (pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf), read through a page-summary
  tool, first half of the document only. Not checked against the PDF by eye.
- alpha_s(M_Z) = 0.1180 ± 0.0009, PDG world average as quoted in arXiv:2512.23792. The
  electroweak review's fit reportedly uses 0.1177 ± 0.0009; shown as a second line.

## Output
```
alpha_s = 0.118 +- 0.0009 (PDG world average);  alpha_2 = 0.033807;  measured ratio = 3.4904 +- 0.0266
   PRIMARY 16/9 = 1.7778: prediction is -49.07% from measured (-64.3 sigma); implied alpha_s = 0.06010; FAIL (2% band)
   SECONDARY 32/9 = 3.5556: prediction is +1.87% from measured (+2.4 sigma); implied alpha_s = 0.12020; PASS (2% band)
alpha_s = 0.1177 +- 0.0009 (value in the electroweak fit);  alpha_2 = 0.033807;  measured ratio = 3.4816 +- 0.0266
   PRIMARY 16/9 = 1.7778: prediction is -48.94% from measured (-64.0 sigma); implied alpha_s = 0.06010; FAIL (2% band)
   SECONDARY 32/9 = 3.5556: prediction is +2.13% from measured (+2.8 sigma); implied alpha_s = 0.12020; FAIL (2% band)
sensitivity only, on-shell angle 0.22342: measured ratio = 3.3727; 16/9 -47.3%, 32/9 +5.4%
corpus row for comparison: 3/(8 pi) = 0.11937
```

## Verdict by the frozen terms
- **PRIMARY 16/9: FAILS**, by a factor of 1.96. As I expected and disclosed.
- **SECONDARY 32/9 (Casey's "imaginary half"): passes the 2% band on the world-average
  input (+1.87%), fails it on the electroweak-fit input (+2.13%).** It sits on the edge of
  the band and 2.4-2.8 sigma above the measurement. Label as frozen: post-disclosure, one
  binary choice spent, not a prediction.
- The scheme matters: with the on-shell angle the same reading is 5% off. The MS-bar choice
  was fixed before the lookup but I knew the inputs approximately.
- The implied strong coupling, 0.1202, is further from measurement than the corpus's own row
  3/(8π) = 0.1194.

## Honest reading
The polarity count gets the right size only with a factor of two that was proposed after I
said a factor of two was missing, and then only to about 2%, at 2.5 sigma. That is weak
evidence. It is not nothing: 16 gluon polarities against 9 weak ones, doubled, is a rule with
no adjustable number. But the doubling needs its own source ("the imaginary half") before
it counts, and the rule would then have to explain why the same doubling is absent in 2/9.

## Recorded, Casey 21:17
- The Z as the 3D "base mass"; its energy "off" because of the higher-dimension scale.
- No gravitons: gravity is the boundary condition for electromagnetism.

## Recorded, Casey 21:23
"I sort of think the gluon (maybe Higgs) is a film in a 'mass' dimension and relate to
inertia coupling."
Tally's notes: (a) standard physics agrees on the size: nearly all of a nucleon's mass is
gluon-field energy, a few percent comes from the Higgs via quark masses; (b) the corpus has
colour as "imported", not among the ten rotations (T2567), so where the gluon sits in the
geometry is an open slot this idea would fill; (c) if the film lives along the centre axis
(tonight's "mass" turns), that is a candidate source for the gluon-only doubling. Not shown.

## Recorded, Casey 21:26
"The gluon/higgs seem to be 'accounting' for motion of 3D particles."
Tally's notes (standard physics, not derived here): rest mass is trapped light-speed motion in
both cases. Gluon case: massless gluons and nearly massless quarks moving at about c inside
the proton; their confined energy is the mass. Higgs case: a massive electron is a left and a
right piece, each moving at c, swapped by the Higgs direction (tonight's e_L <-> e_R turn);
the swap rate is the mass. With no graviton and gravity as geometry, weight is the same
ledger read by an observer held off free fall, so inertia = weight needs no second number.

## Recorded, Casey 21:28
"Are they first order and second order terms for 'conformal' spacetime?"
Tally's answer (standard physics): yes in a precise sense. A theory with no masses is
scale-free (conformal); mass is the trace of the stress tensor, which measures the breaking.
For a proton the trace has exactly two terms: (1) quark masses × quark density, the Higgs
term, present already classically; (2) the gluon term, (beta function / 2g) × G², absent
classically and produced only by quantum effects (the trace anomaly), starting at one loop.
"Order" = order in loops, not in alpha. Sizes are reversed: term (2) carries nearly all the
proton's mass. Corpus link, not derived here: the one-loop coefficient with six flavours is
11 − 4 = 7, noted in the registry as g = 7 (T2046 text citing T1788). SO(4,2), the conformal
group of spacetime, sits inside SO(5,2) (T1947).
