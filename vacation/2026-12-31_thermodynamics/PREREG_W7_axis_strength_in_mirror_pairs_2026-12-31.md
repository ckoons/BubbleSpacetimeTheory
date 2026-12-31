# PREREG W7: the axis (axial) strength in mirror-pair decays
(Frozen 2026-12-31 20:0x by the clock, Tally; commit time is authoritative. Nothing
below has been computed and no table of these decays has been opened today.)

## Casey 20:01 (verbatim)
"Ok. Interesting nature would not have a regular lattice, but I guess 3D is sloppy. Ok
try the weak pairs."

## What is tested
In a mirror pair one nucleus turns into the other by one proton becoming a neutron (or
the reverse). The decay uses both the no-axis route and the axis routes. The no-axis
part is the same in every nucleus (3072.08 s). So the measured rate gives the axis
part alone, and the question is how much of the free neutron's axis strength is left.

## Procedure (frozen)
1. Data: mendeleev 1.4.0 half-lives and atomic masses. Share of decays going to the
   mirror ground state, from memory (the only data not taken from the table):
   n 1, H-3 1, C-11 0.998, N-13 1, O-15 1, F-17 1, Ne-19 1, Al-25 0.991, Si-27 0.998,
   P-29 0.983, S-31 0.989, Cl-33 0.985, Ar-35 0.982, K-37 0.979, Ca-39 1.
2. Count of states f: integral of p W (W0 - W)^2 F(Z,W) with the standard relativistic
   Coulomb factor F (radius 1.2 A^(1/3) fm; sign of the charge for electron or
   positron). Positron: W0 = (mass difference)/m_e - 1. Electron: W0 = 1 + (mass
   difference)/m_e. No radiative, capture, screening or size corrections.
3. ft = f x half-life / share.  rho^2 = 2 x 3072.08 / ft - 1  (axis part / no-axis part).
4. Single-nucleon value s of the spin factor from the ground-state spin and orbit:
   spin 1/2 in an s orbit (n, H-3, Ne-19, P-29, S-31): s = 3;
   p3/2 (C-11): 5/3;  p1/2 (N-13, O-15): 1/3;  d5/2 (F-17, Al-25, Si-27): 7/5;
   d3/2 (Cl-33, Ar-35, K-37, Ca-39): 3/5.
   Na-21 and Mg-23 are EXCLUDED beforehand (their spin 3/2 is not a single orbit's).
5. q^2 = rho^2 / (1.2754^2 x s): the share of the free axis strength that is left.

## Control (frozen): the machinery must first reproduce the constant
Same steps 1-3 for no-axis decays between ground states: Cl-34, Sc-42, V-46, Mn-50,
Co-54 (share 1). Their ft must come out within 3% of 3072 s. If the median misses by
more than 3%, my count of states is not good enough and W7 is VOID, not passed or
failed. If only the heavier ones miss, the test is restricted to nuclei no heavier than
the heaviest control that passes, and that is reported.

## Frozen hypotheses for the median q^2 over the included nuclei (n and H-3 reported
separately, not in the median: the neutron is the reference and H-3 has three bodies)
 H1. No shift:                                   q^2 = 1     band 0.85 - 1.15
 H2. One of the nucleon's three legs is taken:   q^2 = 2/3   band 0.60 - 0.73
 K.  The literature's overall factor 0.75^2:      q^2 = 0.56  band 0.50 - 0.60
 H3. Two of the three legs are taken:            q^2 = 1/3   band 0.28 - 0.40
 Outside every band: none of these.
Source of the integers: 3 = the three axis routes = the three legs (an identification
made today, reading only); 1 or 2 = legs counted as taken. The two-bond picture does
NOT say which, so both are frozen and neither is preferred.
Also reported: the spread (quartiles), and whether q^2 differs by orbit.
CAN FAIL: every hypothesis; and "one constant factor" fails if the quartile range is
wider than 0.25.

## Disclosure of what is already known to me
- Looked up at 13:00 today: overall in-nucleus factor about 0.75; 3072.08 s.
- From memory of the literature: factors relative to FULL shell calculations of about
  0.82 (light, p orbits), 0.77 (d and s orbits), 0.74 (heavier). H2's 0.816 is close to
  the first of these, and I knew that when writing H2. So H2 against K is tier 2 at
  best. Rough values of rho for a few mirror decays are also in memory (O-15, F-17,
  Ne-19, Ca-39), suggesting q^2 against the SINGLE-nucleon values scatters between
  roughly 0.45 and 0.75. The median and the quartiles are not known to me.
- Expected weakness, stated beforehand: single-nucleon values s are crude; scatter
  from that cause is not evidence about legs.
