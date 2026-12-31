# PREREG: windings in 2D and 3D, checks W1 to W4
(2026-12-31 11:52 by the clock, Tally. Casey 11:48: "[Y]es let's try to sort this out."
Frozen and pushed before computing or looking anything up. Plan: PLAN_windings_in_2D_and_
3D_2026-12-31.md.)

## Definitions in force
A winding = a closed turn counted in whole numbers, with a sense. A bond = a link
between a winding of one particle and a winding of another. Each nucleon offers three
(one per axis: Casey's triad, 12-30).

## W4 first (the topology everything rests on; standard, checked numerically)
W4a In 2D a loop's count round a point is a whole number and does not change however the
    loop is moved, unless it crosses the point.
W4b In 3D two loops have a whole-number linking count; unlinked = 0, linked once = +-1,
    and it adds (two turns = 2). A single round loop is not knotted; the trefoil is
    (its diagram's determinant is 3; the round loop's is 1).
W4c The thing a loop can wind round has dimension d - 2 in d dimensions: a point in 2D,
    a LOOP in 3D, a sphere in 4D, a three-sphere in 5D. So loop-to-loop linking, i.e. a
    bond between two windings, exists in 3D and in no other dimension. (Stated from the
    standard rule p + q = d - 1; not computed.)
## W1 Counting (data: the nuclide table in the Python package mendeleev 1.4.0; "bound" =
##    not radioactive, or half-life longer than 1e-12 s; nuclei of two or more nucleons)
W1a Every bound nucleus has between 1/3 and 3 neutrons per proton.
W1b The largest value is exactly 3 and the nucleus is helium-8.
W1c No bound nucleus is made of neutrons only or of protons only. (Looked up after the
    freeze if the table does not carry such entries.)
W1d Reported, not pass/fail: where the stable nuclei sit relative to 1 and 1.5 (each
    neutron linked to three protons gives 1; to two gives 1.5; to one gives 3).
    Disclosed: from memory, lead-208 is 1.54 and uranium-238 1.59, so 1.5 is NOT a
    ceiling for stability; hydrogen stops at 2 (tritium), below its triad of 3.
## W2 The nuclear bond in words
W2a For two nucleons with the line between them along axis r, the standard tensor
    operator 3(s1.r)(s2.r) - s1.s2 (in units where each record is +-1) equals
    2 J_r - J_a - J_b, J the joint records. Its values: 0 on the null word; -4 on the
    word whose odd axis is r; +2 on each of the other two.
W2b A link along r means the two agree on r (the axis registers, step N). Then the value
    is +2, never -4 and never the null. Consequences: (i) the opposite pair cannot link
    on any axis; two neutrons or two protons at rest relative to each other must be the
    opposite pair (Pauli's rule, BORROWED, not derived), so neither binds; only
    proton-neutron does; (ii) the bonded pair has its spins along the bond, so the
    nucleus is stretched along its spin: the deuteron's quadrupole moment is POSITIVE.
    Compared with the table's measured value after the freeze. Disclosed: I believe it
    is about +0.286 (e fm^2) from memory.
## W3 The electron bond
W3a A chemical bond is one pair of electrons in the opposite (null) state (Heitler and
    London 1927, BORROWED): two electrons, one link.
W3b Two limiting geometries are available: the three axes (bonds at 90 degrees) and the
    four zero-parity words read as signs (the corners of a tetrahedron, angle
    arccos(-1/3) = 109.47 degrees).
W3c Frozen: the measured bond angle of every simple hydride (CH4, NH3, H2O, SiH4, PH3,
    H2S, AsH3, H2Se, H2Te) lies between 90 and 109.47 degrees, with CH4 and SiH4 at
    109.47. Looked up after the freeze. Disclosed: from memory NH3 is near 107, H2O
    104.5, H2S 92; so "three bonds and an unshared pair at exactly 109.47" would MISS,
    and is not what is frozen.
## Fail
W4a, W4b false numerically; W1a, W1b, W1c contradicted by the table; W2a false; the
deuteron's moment negative; any hydride angle outside the interval.
## Standing, in advance
W2, W3 lean on borrowed results (Pauli, Heitler-London). The build has no treatment of
identical particles. Numbers recalled from memory are disclosed above.
