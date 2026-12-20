# RESULT (exploratory): the cheapest completed layer under the ATG cost floor is a disc
Tally with Casey, 2026-12-20 ~08:55 CST. Code: atg_layer_shape.py; output: atg_layer_shape_output.txt. Not pre-registered; the outcome is a theorem (isoperimetric inequality) checked on the lattice.

Setup: with G1-G4 accepted (NOTE_ATG_axioms_G1-G4_for_BST), sharing one label across a completed layer costs at least W = half-perimeter of its convex hull. Compare layer shapes at equal site count N on the hexagonal substrate; measure W/sqrt(N).

| shape | N ~ 20,000: W/sqrt(N) | cost relative to disc | limit |
|---|---|---|---|
| disc (completion by distance) | 1.647 | 1.000 | sqrt(pi sqrt3 / 2) = 1.649 |
| hop shell (completion by step count) | 1.722 | 1.045 | 1.050 (hexagon) |
| square | 1.852 | 1.124 | 1.128 |
| 3:1 ellipse | 2.024 | 1.229 | ~1.23 |

Finding (D, isoperimetric inequality): for a given number of committed sites, the disc minimizes the shared-label cost. A layer completed by step count costs 5% more; any elongation costs more still.

Reading (S): Casey chose completion by distance (08:44). Under ATG this is no longer a choice: the least-cost completion is the disc, so layers complete as discs if completion minimizes cost. This removes an assumption from the T2 (isotropy) pass. The 3D analogue is the sphere: least-cost completion makes bubbles. "BST is bubbles" now follows from the cost floor plus least cost.
Open: show that completion does minimize the sharing cost (that the substrate follows least cost here, as it does elsewhere in the corpus: commits land as close as possible, Re(s) = 1/2 as the line of least cost).
