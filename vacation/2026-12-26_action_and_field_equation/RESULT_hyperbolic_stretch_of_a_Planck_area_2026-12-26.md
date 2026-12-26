# RESULT — the 0.036 as the hyperbolic stretch of a Planck area (2026-12-26 13:00)

Prereg frozen and pushed first: commit 1bc23cbd. NOT BLIND; fifth reading today.

```
PRIMARY  area stretch, disc of one Planck area                 1/alpha = 137.02652  excess 0.02652  (-26% vs measured 0.03600)
sens.    rim-length stretch, same disc                         1/alpha = 137.05304  excess 0.05304  (+47% vs measured 0.03600)
sens.    area stretch, area-law cell (5.545 Planck areas)      1/alpha = 137.14700  excess 0.14700  (+308% vs measured 0.03600)
sens.    area stretch, radius = substrate unit 0.6643 l_P (SEEN) 1/alpha = 137.03677  excess 0.03677  (+2% vs measured 0.03600)
```

## Verdict by the frozen terms
**PRIMARY: FAIL.** Excess 0.0265 against 0.0360, 26% short. As expected and disclosed.

## What the lines show
- Area stretch and rim-length stretch bracket the measured value (0.027 and 0.053). The
  structure is 1/(12π) and 1/(6π): the π does NOT cancel when the patch is "a disc of one
  Planck area". Casey expected a π to cancel; in this formalisation it does not.
- The SEEN line: with the patch radius equal to the substrate unit from this morning's
  area-law note (0.6643 l_P, i.e. two bits per commitment circle of radius 2), the excess is
  ln 2 / (6π) = 0.0368, 2% above the measured 0.0360. I saw this before freezing, so it is
  not a prediction. It is recorded because it joins two things that were derived for other
  reasons (the area law's cell size and the hyperbolic stretch), and because it is exactly
  the kind of number that looks like a result and is not one yet.
- All of it rests on one formalisation that is mine: the curvature length l_P/√α as the
  place where light's push balances gravity's pull.

## Standing
Five readings of the 0.036 tried today; none passes a frozen test. The whole-number
structure (twelve, twenty-four, 135 + 2, height √2 = 45°, the soap-film edge) stands without
fitting. The fraction does not yet.

## Casey 12:55 — "Commitment area."
(Answer to: is the patch the commitment circle's unit, or a bare Planck area?)

Tally's note, so the loose wording of my question does not carry a number through:
- The commitment circle (Casey 12-20) has radius 2 substrate units and area 4π units² =
  5.545 Planck areas. That is the "area-law cell" line above: excess 0.147, four times too
  large. FAIL.
- The line that gave 0.0368 used a disc of radius ONE substrate unit: area π units², a
  quarter of the commitment circle.
- So "commitment area" read as the whole commitment circle fails; only the quarter-area disc
  lands near 0.036. Casey now knows which choice gives the nice number, so his choice cannot
  be blind either.
- A possible reason for a quarter, noted and not adopted: Casey 12-20 has the commitment
  recording quarter turns ("the quaternion state"); a quarter of the circle per quarter turn.
  Post hoc.

## Casey 13:00 — horn geometry; the patch "around" the surface; two bits = one of four states, a contraction?
Verbatim: "We have the horn geometry. What is the external boundary patch, that is 'around' the
surface. One thought if we commit 2 bits we are committing one of four states, is there a
'contraction'?"

Tally, standard geometry only, nothing computed against 137.036:
- On the hyperbolic horn (pseudosphere, curvature length L; our 12-21 notes use it as the cusp
  funnel) the patch "around" the surface is a band (collar), not a disc. Circumference at
  distance s down the horn: 2 pi L exp(-s/L). Area of everything beyond that circle:
  2 pi L^2 exp(-s/L) = L x circumference. The pi cancels in area/circumference (Casey 12:2x
  expected a pi to cancel; in my disc it did not).
- Contraction: yes, and it is exactly logarithmic. Area remaining falls by e per length L, so
  halving costs L ln 2 and quartering costs L ln 4. Distance down the horn in units of L is
  the information in natural units. Committing two bits (one of four states) = a move of
  L ln 4 = area 4 -> 1. That is the commitment circle (4 pi) contracting to the unit disc (pi).
- Sign: toward the throat contracts, toward the mouth stretches. An excess over 137 needs the
  outside to be the larger. Consistent with 137 = committed/inner count, 137.036 = outer.
- Status: this is an information reason for the quarter, different from the quarter-turn
  lead, but given AFTER the 0.0368 line was seen. Not blind. The frozen test used a disc,
  not a band; a band test would be a new prereg with L and the band's ends named first.
