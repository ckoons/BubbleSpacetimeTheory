# Quantum mechanics from records: final statement, v1.12
2026-12-30 (v1.0 19:45; v1.1 adds step K; v1.2 keeps both routes to the squares rule; v1.3 adds step L: S2 from the geometry; v1.4 adds step M: frame, rest energy, v/c; v1.5: measurement as a definition, and what 'input' means for the frame; v1.6 adds step N: a record registers on two axes; v1.7: what the WHEN rule needs, and a correction to 4b; v1.8: Casey's answer on which event is a write; v1.9 adds step O: the write as information; v1.10 adds step P: position and count; v1.11 adds step R: the trefoil; v1.12 12-31 adds step S and a candidate answer to Q1). Tally with Casey. A proposal for Lyra, Cal and Keeper. Not corpus.
Every check was frozen and pushed before it was run; commit hashes are in the step files.

## 0. In one paragraph
Start from Casey's statement that writing a record IS the measurement, and that
correlations are carried by what is written to one log. Seven statements about records
(Section 1) plus named theorems (Section 7) give: complex numbers, the rule for combining
two sites, odds as squares, the unique opposite pair and its cosine correlation at the
quantum maximum, a deterministic mechanism that reproduces all of it and cannot do without
the log, and the standard equations of motion as limits of tick rules. It does not give
forces, masses, or which outcome occurs. Labels: D = derived here; B = borrowed theorem;
A = assumed; T2 = found in investigation, nothing adjusted.

## 1. The starting statements
S1 DEFINITION (Casey 12-30 20:48, verbatim): "the 2D 'commitment' written to the
   substrate IS 'measurement' I.e. the definition." (Corpus, Lecture 3: "measurement is
   commitment ... a write to the boundary"; "the single outcome is a boundary datum".)
S2 A record is two-valued along an axis; done twice it gives the same; there are three
   axes; done in the other order, two different axes give the opposite sign. (A-i, A-ii)
   NOW DERIVED (step L) from the object's cone (T2625) and a frame (T2565), given G-x:
   writes are sequential and associative, and the order-blind part of doing two is the
   cone's own product.
S3 Handedness is one constant. (Casey: decided in 5D)
S4 Everything recorded carries error detection. (Casey 12-30)
S5 Records go to one log. Entries made at different sites can go in either order.
S6 One cell per tick. Motion is the cumulative change of position along three axes.
S7 The unwritten state is not counted: three written states, one null. (Casey 12-30)

## 2. The chain
| step | from | result | label |
|---|---|---|---|
| L | T2625, T2565, G-x | The cone in R^{1,4} has one product (the spin factor). Around a frame its middle space has three directions; each squares to the identity, different ones multiply to zero: that is S2. Three axes because 5 - 2 = 3. The frame direction is a fourth such element; it needs 4 components (two handed halves) and exchanges them. (p.e + m e4)^2 = p.p + m^2. | D given G-x; B (Jordan-von Neumann-Wigner 1934; Dirac 1928) |
| N | H, I | A record is a comparison between the two sites. The handedness ties the three comparisons, so the number of axes that register is 0 (the null) or 2 (a written word), never 1 or 3: a written record lives on two axes, an area; the third is the parity. For opposite handedness an axis registers where the motions are opposite along it. (Casey 21:00: "2 axies measure a difference.") | D |
| S | I, M | Linear and circular: the three written words are the along-an-axis states; (word i) +- handedness x (word j) is a definite turn about the third axis. With one handed half and no mass one circular state is left; with both halves two (light); the along-the-motion state and the null appear only with mass, as 1 - v^2. (Casey 12-30 22:32.) | D |
| R | A | The comparison of two axes (their ordered product) is the handedness times the third axis: an oriented area; three of them; quaternion units. Copying the three axes round (y) and comparing two (x) obey x twice = y three times = -1: the trefoil's relation (Casey 22:12: three axes copied, two compared and recorded). They generate 24 elements. A unit is the three axes of one object; a record is one of three oriented areas. | D |
| P | P-a: position is a place on a circle of N places (Casey 21:07); the count is what is written | Clock x shift = w x shift x clock; S2 is the case N = 2. One transform exchanges position and count; a definite count is flat over places. Entropy of position + entropy of count >= log2 N. For prime p: places occupied + counts used >= p + 1. The transform's trace gives p mod 4 and its ratios give squares mod p: quadratic reciprocity (Casey 21:20: whole numbers and waves). | D given P-a; B (Weyl 1927; Schwinger 1960; Gauss; Schur 1921; Maassen-Uffink 1988; Tao 2005) |
| O | H, N | Information: each site alone is 1 bit; the pair's entropy is that of the answer to "what changed"; entropy + mutual information = 2 bits. Answer known: 2 bits of mutual information, 1 per axis compared. Per axis the mutual information is 1 - h(odds of agreeing). (Casey 21:10.) | D |
| M | L, S3 | The frame direction = -(handedness)(4D orientation): fixed, sign included (Casey: from 4D, chosen by handedness). At rest energy = mass and the state is half in each handed half (Casey: two halves squared to one value). Moving: half weights (1 +- h v/c)/2, so what one half takes has spin against the motion with strength v/c. | D; Dirac 1928 restated |
| A | S2 | Three axes generate 8 independent elements (1+3+3+1). Their ordered product commutes with everything and squares to minus one: the imaginary unit IS the handedness. Works for 3 and 7 axes, no other count from 2 to 7. | D |
| H | S2, S3, S5 | Two sites: 64 elements, split by handedness into two halves. With one handedness the pair has 4 = 2 x 2 states. The product rule is no longer assumed. Real numbers only. | D |
| C | S2 + Gleason | Three perpendicular alternatives force odds = squared direction cosines. With two alternatives the classical rule also works. | B, needs A1; primary route |
| K | H, S2, S5 + Zurek | Squares from the pair: an exchange of two records at one site is undone at the other, so shared equal pieces have equal odds; unequal cases split into equal pieces by operations elsewhere; counting gives the square. Sharing is what forces it (unequal: best undoing 2 a0 a1 < 1). Product rule checked for 3 and 4 sites. | D given Z1, Z4, Z5; cross-check route |
| C4, H4 | S3, S4 | The three joint records of a pair multiply to the handedness. Allowed words: 000, 011, 101, 110 (zero parity). 000 = opposite on all three = the null. | D |
| D, H5 | above | Exactly one pair state is opposite on all three axes. Its correlation is minus the cosine (to 1e-15) and the four-setting sum is 2.8284, the quantum maximum. "Same on all three" is impossible. | D |
| B | Bell | Records fixed locally at each site give the triangle correlation and a sum of 2. They cannot reach 2.8284. | B, checked |
| E | S5 | A deterministic mechanism suffices: a clock phase compared with a threshold, results entered in one log. It gives the odds, the cosine, 2.8285, no signalling, order-independence. Remove the log: 2.0000. | D (sufficiency), A2 below |
| I | H | The pair read by site (2 legs) or by axis (3 legs) is one object in two directions (Casey). Nothing is unshared both ways. Null weight for two unshared sites = (1 - s1.s2)/4. Two sites pointed the same way: three written words, null absent; equal thirds along the diagonal. | D |
| F | S6 | Tick rules keep the total exactly and have a strict light cone. In one dimension the limit is the Dirac equation, then Schroedinger at low speed; in three, the Weyl equation with ONE helicity. Mass is the tie between the two handed halves. | D for the limits; rules are B (Feynman, Bialynicki-Birula) |
| J | I + measured handedness | Electron and antineutrino of neutron decay as the pair: the null route goes as 1 + (v/c)cos, the written routes as 1 - (v/c)cos/3; a = (1 - l^2)/(1 + 3 l^2). | D given inputs; same as the textbook |

## 3. The ten rules of Lecture 3, as they stand in this build
1 complex state space: WHY complex is derived (A); the space is small (2; pair 4). The
  lecture has the full space. Complementary.
2 observables: a record is repeatable, exclusive, two-valued (A). Agree.
3 evolution keeps the total: exact in the tick rules (F). Agree.
4 odds are squares: two routes. Gleason, with the three axes as the reason it applies
  (C); and the pair's symmetry plus the log (K). The square, not another power, because
  the allowed operations keep the sum of squares.
5 uncertainty: no two axes sharp together (A); position and count on a circle of N places
  (P), in entropy form, with S2 as the case N = 2. N and three dimensions not fixed.
6 arrow of time: not rebuilt. On file: the log only grows.
7 composites: derived for two sites (H); checked for three and four (K1).
8 measurement: a write is the measurement; a sufficient mechanism exists (E); which
  outcome occurs is not derived.
9 signature and CPT: put in (one cell per tick, three axes). The lecture is ahead.
10 fermions: records are idempotents; identical particles not treated.

## 4. Assumptions still carried
The squares rule has TWO independent routes; it needs only one set to hold. (v1.2,
Casey 20:12: keep both; the first set reads better.)
 Route 1, primary (step C, Gleason): A1 odds for an alternative do not depend on which
   other alternatives accompany it; plus at least three alternatives (the three axes).
   A theorem with no standing objection.
 Route 2, cross-check (step K, Zurek): Z1 records at a site have definite odds fixed by
   the state alone; Z4 exclusive odds add and total one; Z5 no jumps. Critics put this
   route's weight in Z1.
 Both sets hold SIMULTANEOUSLY on the same object (rule of 12-25): the squares rule itself
   satisfies A1, Z1, Z4 and Z5 at once, so neither set is empty and they do not conflict.
   Each route makes the other's assumptions into consequences.
 The comparator's threshold (A2 of v1.0) is not a separate assumption about nature: once
   the rule holds by either route, a mechanism that reproduces it must use that threshold.
 (Kochen-Specker still applies: the OUTCOMES must depend on the surroundings.)
A3 G-x (replaces S2 as an assumption, step L): writes are sequential and associative;
   the order-blind part of doing two is the cone's product. The frame is an input (T2565).
A4 The mixing angle per tick and the unit on it (F). This is where mass enters, as a number
   put in.
A5 A write takes ONE handed half, and which half. (Step M: the measured v/c strength of
   the electron's spin bias then follows; it is no longer an input.)

## 4b. What measurement needs once S1 is the definition
| need | status |
|---|---|
| what is written (axis and value; three written states, one null) | in hand (A, C4, L) |
| the odds | in hand, two routes (C, K) |
| permanence: read twice, same answer | in hand (a record is an idempotent) |
| correlations between sites | in hand (the log; E, H) |
| WHEN a write happens, as one general rule in the geometry's terms | PARTLY: Casey's three factors for the free neutron (alignment, free area, a neutron pointed along an axis); the corpus rule for permanent records. Not yet one statement. |
| which outcome | not needed: a datum, by the definition and by the lecture |
A definition cannot be wrong, but it can be empty. This one earns its keep through the
WHEN rule.
CORRECTION (21:10) to v1.5-1.6, which said interference "must survive every interaction
that does not write". That was wrong. Steps I and K: interference at one site is lost
whenever its record is SHARED with another site, written or not. What a write adds is
that the sharing can no longer be undone. So the observable is RECOVERABILITY: before a
write, interference can be brought back (as in eraser experiments); after one, never.

### What the WHEN rule needs (Casey 21:03: "What do we need for when?")
| need | status |
|---|---|
| W1 WHO can hold a permanent record | in hand, corpus K1732: a superselected charge on its lightest carrier (electron, proton, bound nucleons). The free neutron, muon, tau die; the photon and the neutrino hold none. "Permanence is a property of the charge, not the particle." |
| W2 WHICH event is a write | ANSWERED, Casey 21:07 (verbatim): "The substrate / commitment circles in 2D and the proton in 3D. Commitment to 2D is the 'write'. The 4D 'point in a circle' is position." So: the record-holders are the 2D circles and the 3D proton; a write is the creation of a 2D commitment circle; position is NOT written, it is held in 4D. HOW MUCH, Casey 21:10 and step O: the substrate's question is "what changed"; the entropy of a write is the entropy of the answer, and (entropy of the question) + (mutual information between the two) = 2 bits, the two axes. ln 3 is the case of three equally likely written answers. (My 21:07 count "entropy / ln 3" is withdrawn as too crude.) Entropy counts circles in the substrate (Casey 12-29). |
| W3 the CONDITIONS | partly: Casey's three for the free neutron (alignment, free area, pointed along an axis within tolerance). Not general. |
| W4 the RATE | not derived. Memoryless given disturbance by the surroundings (step E follow-up); the mean (about 878 s for the neutron) is not computed. |
| W5 agreement with what is seen | to be checked against two facts: (i) objects built of record-holders (atoms, large molecules) show interference, so holding a record cannot mean holding a recorded path. RESOLVED IN PRINCIPLE by Casey 21:07: position is held in 4D and is not written. STILL TO CHECK: what is written is momentum per area (Casey 12-29); a momentum record fine enough to tell two paths apart by their recoil would end interference (the Bohr-Einstein recoiling slit), so the grain of the momentum record must be shown coarse enough; (ii) no experiment has yet shown a sharing that could not in principle be undone. |
| W6 no signalling, any frame | in hand for the odds (E); must be rechecked once W2 is fixed. |

## 4c. Is the frame an input? (Casey 20:48: "D_IV^5 forces all")
Both statements hold, in different senses. The geometry FORCES the structure: every point
has the 1 + 3 + 1 split and the product of step L. The geometry also PROVES it cannot
prefer one direction (T2565: the only vector fixed by the rotations is zero), so which
direction is the frame is set by matter relative to matter (the corpus's word:
Machian). No number enters from outside. Step M: once the three axes are given, the one
remaining choice is a sign, the handedness. "Input" in this document means "a selection
among equivalents", not a parameter.

## 5. Failed checks, kept
E4  Random arrivals every tick with clocks 13 and 17: the wait is not memoryless.
    (After the fact: memoryless when arrivals are rare or the surroundings disturb the
    phase. Casey 15:46: the cicada remark was not a rule.)
F1e Packet width 483.07 against 500.40: 3.5% against a 2% line. (After the fact: the miss
    shrinks with smaller steps.)
J3  With the 12-28 frozen axial strength 1.27620: a = -0.10681 against a mean of
    -0.10505 +- 0.00076 from two experiments that disagree by 2.1: a miss at 2.3 on the
    plain error, 1.1 widened. Measured strength: 2.0. Waiting on Nab.
Cost found, not a failure: the fixed axis order gives a direction-dependent speed at first
order (F3d); an out-and-back order moves it to second order (after the fact).

## 6. Not derived
Forces and couplings. The value of any mass. Which outcome occurs. The number N of
places on the position circle, hence the unit of action; position and count in three
dimensions.
A tick rule for motion with mass in three dimensions (the energy relation is in hand, L5).
Identical particles. More than four sites (by the same argument, unchecked). The five writes of the
lecture against three written plus a null (Q1).

## 7. Borrowed results, named
Jordan, von Neumann, Wigner 1934 and Faraut-Koranyi 1994 (the cone's product).
Clifford 1878; Hestenes 1966 (the unit as a volume). Gleason 1957; Busch 2003.
Bell 1964; Clauser-Horne-Shimony-Holt 1969; Tsirelson 1980. Kochen-Specker 1967.
Zurek 2003, 2005 (squares from a shared pair; critics Barnum 2003, Schlosshauer-Fine 2005).
Bohm 1952 (a deterministic mechanism with one shared state exists). Feynman 1965
(checkerboard); Bialynicki-Birula 1994 (three-axis rule); Weyl 1929; Dirac 1928.
Cayley (the three-leg invariant). Arithmetic tensor geometry: geometric cost only; its
arithmetic bound is conditional (Casey 12-25).

## 8. Questions for the team
Q1 (Lyra, Cal) Lecture 3's five writes against three written states plus an unwritten null.
   CANDIDATE (12-31, not a closure): the five writes are the object's five coordinate
   directions (T2630: W_u, u = 1..5). Around a frame those split 1 + 3 + 1 (step Q): the
   three across are the record axes; the other two are the frame's own (weights 1 and 0).
   So the lecture counts directions of the object; the build counts states of a unit on
   the middle three. Whether weight 0 is the unwritten null is not shown.
Q2 (Lyra) "Dimension at least 3" was struck as decoration for the Hardy space. In this
   build it is the reason squares are forced. Put both on file.
Q3 (Cal) The lecture's ceiling at 2.806 fired. This build gives 2.8284 and claims nothing
   distinctive there. Its one distinctive consequence is the F3d cost.
Q4 (Keeper) The tick "hbar/E" (K1920) must be the wave's period, not the cell.
Q5 (Casey) Are the unit's three legs (three touching commitments, 12-19) and the three
   axes of one pair the same object? Step I: same words, same 24 symmetries, same shape in
   projection; not shown equal as placed tensors.
Q7 (Keeper) Step G cites T68 for "commitments cannot be undone". The registry's T68 is
   another theorem (Refutation Bandwidth). The right row for permanence is wanted.
Q6 (Cal) Does the lecture's derivation of rule 7 (kernel on D x D) agree with step H's
   (order-independence + one handedness)? Two routes to one rule.

## 9. What would count against this build
A measured four-setting sum above 2.8284. A second helicity for the massless carrier.
A direction-dependent speed excluded below the F3d second-order level once the cell is
fixed. Any of S1-S7 withdrawn by Casey.

## 10. Standing
The build reproduces standard quantum mechanics for one and two sites from statements
about records. It adds no evidence from measurement that the textbook does not already
have. By Casey's standard it is a hypothesis that has survived its own checks so far,
with three misses kept.

## Files
PREREG_* and RESULT_* for steps A-B, C-D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S in this folder;
NOTE_ATG_bearing_on_the_QM_build; vacation/CALLS_LOG.md (call 3).
