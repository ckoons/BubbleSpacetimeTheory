# RESULT (exploratory demo): annealing loose commitments under the ATG cost alone
Tally with Casey, 2026-12-20 ~09:00 CST. Code: atg_anneal.py; output: atg_anneal_output.txt. Not pre-registered.

Casey (08:57): the local temperature is the commitment rate; recent commitments are loose circles that do not pack immediately, anneal, eventually join a layer and compress to the disc.

Model: N = 823 sites starting as a 3:1 ellipse. A loose commitment hops to an empty site touching the layer; Metropolis acceptance with cost E = W (hull half-perimeter, the ATG shared-label cost) at temperature T; T (the commitment rate) falls geometrically from 2 to 0.01. Fast quench 2,000 steps; slow cooling 40,000 steps; 3 seeds each. Roundness Q = pi * hull area / W^2 (disc = 1).

| run | Q (roundness) | W (cost) |
|---|---|---|
| start, 3:1 ellipse | 0.660 | 57.5 |
| fast quench (3 seeds) | 0.68-0.70 | 59.3-60.9 |
| slow cooling (3 seeds) | 0.86-0.92 | 69.0-73.0 |
| compact disc, same N | 1 | 47.3 |

What we see:
1. Slow cooling rounds the layer (Q 0.66 -> 0.92); a fast quench leaves it nearly as elongated as it started (frozen in: a jam). The rate of cooling matters, as Casey's picture says.
2. But the layer does NOT compress. W rises (57 -> 70) instead of falling toward the disc's 47. The ATG cost sees only the convex hull, so interior holes are free and hot commitments wander outward; nothing pulls them in.

Reading: ATG fixes the SHAPE of the least-cost layer (round) but not its DENSITY. Compression to the disc needs a packing term, the substrate's own contact/packing cost (corpus: the substrate is the densest packing). The ATG cost and the packing cost are two separate ingredients: one sets shape, the other sets density.
Next (needs Casey's agreement on the packing term before any code): add a contact cost (for example, minus the number of touching neighbours) alongside W and repeat slow vs fast.
