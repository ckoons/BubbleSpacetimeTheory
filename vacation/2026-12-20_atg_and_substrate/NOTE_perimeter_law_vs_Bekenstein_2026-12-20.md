# NOTE: the ATG perimeter law versus the Bekenstein-Hawking area law
Tally with Casey, 2026-12-20 ~14:00 CST. For DRAFT_PAPER_placement_plane_is_physical Sec. 4.3 and open problem 2. Tiers per claim.

## 1. What ATG actually gives: cost linear in size, in every dimension (D)
ATG's geometric functional is homogeneous of degree one under dilation ([ACH] Thm A.1 (1); axiom G3). The cost of sharing one r-valued label across a set S is W(S) log r, W = mean width (Bryant-Tupper), normalized so a segment costs its length. Mean width is linear in size in every dimension: a disc or a ball of radius R has W proportional to R.
- In 2D the boundary measure (perimeter 2 pi R) is also linear in R. So in 2D, and only there, "cost ~ size" and "cost ~ boundary" coincide: W(disc) = pi R = half the perimeter (computed today: 125.4 vs pi*40 = 125.7 at R = 40).
- In d dimensions the boundary measure scales as R^(d-1) while ATG's cost scales as R. They agree only for d = 2.

## 2. Consequence: a "why 2D" argument (D for the scaling; S for the reading)
If information shared across a region must be paid at its boundary (holography), and the cost is ATG's degree-one functional, the two are consistent only when the placement surface is two-dimensional. Holography plus ATG singles out d = 2: the placement plane must be a surface. BST's substrate is exactly that. This is one of the three "why this geometry" points the paper needs (why the plane is 2D).

## 3. The black-hole area law comes from counting on the skin, not from ATG cost in 3D (D/S)
- Bekenstein-Hawking: S = A / (4 l_P^2) nats, an area law in 3+1 dimensions (D, standard).
- One dimension down, the BTZ black hole of 2+1 gravity has S = 2 pi r_+ / (4 G_3): a perimeter law (D, standard). The 2D/perimeter form is the same law one dimension down.
- ATG cost in a 3D placement would be linear in R, so it cannot produce A ~ R^2. An area law arises if the skin itself is the placement surface and entropy counts its cells: S = (number of commitments on the skin) x (bits per commitment). That is the BST picture (completed skin, 2 bits per commitment) (S).

## 4. What the area law then requires of a commitment cell (D given the S assumption)
BH entropy in bits: S = A / (4 ln2 l_P^2) = A / (2.7726 l_P^2), i.e. one bit per 2.7726 l_P^2.
With 2 bits per commitment (Klein-group reading, 2026-12-20), each commitment cell must cover 2 x 2.7726 = 5.5452 l_P^2. As a disc: radius 1.3286 l_P.
This is a requirement, not a match: BST must derive a cell of area 5.545 l_P^2 (radius 1.329 l_P) for the identification to hold. Casey's commitment-circle area 4 pi (radius 2) matches only if the unit is 0.664 l_P; recorded, not claimed.

## 5. Global versus local information on a completed skin (S)
Under a fixed sharing capacity C per unit boundary length, the number of labels that ALL sites of a completed disc can share is C x 2 pi R / (pi R) = 2C: a constant, independent of size. Locally shared information scales with the boundary; globally shared information is O(1). Reading: a completed skin can carry only a fixed handful of global labels, which is the shape of the no-hair theorem (mass, charge, spin).

## Status
D: Sec. 1 scaling; Sec. 3 standard results; Sec. 4 arithmetic. S: the readings in Secs. 2, 3, 5. Open: derive the cell area 5.545 l_P^2 (or its BST equivalent) from the geometry.
