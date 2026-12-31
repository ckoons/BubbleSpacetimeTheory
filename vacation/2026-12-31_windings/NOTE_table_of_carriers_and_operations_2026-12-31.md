# NOTE: table of carriers: physical operation, mathematical operation, Shannon role
(2026-12-31 13:35 by the clock, Tally. Output: carriers_table_output.txt. A table, not a
test. Corpus read first: data/bst_forces.json (five layers; layer 1 is already named
"Phase communication channel"; layer 5 conserves "Shannon entropy of contact log").)

## Casey 13:31 (verbatim)
"Interesting, I'd be interested in a table that shows all carriers and ther 'physical
operation and their mathematical operation. I think this will be Shannon theory."

## Status labels
STD = standard physics. CORPUS = bst_forces.json or a spine lecture. OURS = a step of the
QM build (A-S). READ = a reading, T2 at best, no weight until tested.

| Carrier | Physical operation | Mathematical operation | Shannon role |
|---|---|---|---|
| Photon | passes energy and phase between charges; changes no label; any range (STD) | phase turn on the S1 circle, zero winding (CORPUS layer 1); clock and shift on the position circle (OURS step P) | the channel symbol: a message that leaves sender and receiver the same kind (READ) |
| Electron | carries one unit of charge; lightest charged carrier; the writer (CORPUS K1732, Casey) | winding count +1 or -1 (CORPUS T1945): add 1 to a counter | the stored record: a write to memory (READ) |
| Neutrino | carries off handedness and the lepton label, no charge (STD); "shed insulation" (Casey) | one handed half only (OURS step F, Weyl); keeps the lepton count balanced | the bit carried away when a record is rewritten (READ) |
| W | hands one unit of charge from one carrier to another; changes the KIND; range 0.0025 fm (STD) | step up or down on a 2-place label; acts on one handed half (STD; OURS A5) | a symbol substitution: the write itself (READ) |
| Z | passes energy and momentum; changes no label; treats the two handed halves unequally (STD) | the clock (diagonal) operator on the same 2-place label, mixed with the photon's phase (STD; mixing angle = our A4) | a read that leaves the symbol unchanged (READ) |
| Pion | passes the proton/neutron label across a bond, or (neutral) passes nothing but momentum; range 1.41 fm (STD) | swap of a pair's labels, tied to an axis along the line joining them (STD; OURS step N tensor values 0, -4, +2, +2) | the mutual information of the pair: 0.4150 bits when bonded (OURS step O; READ) |
| Gluon | passes colour between the three quarks; never leaves the nucleon (STD) | the 8 clock-and-shift products on 3 places (CORPUS: three-place slot, dynamics imported) | reshuffling inside one code word; invisible outside (READ) |
| Higgs | gives mass (STD); "4D to 3D thread" (Casey) | the fourth generator e4 that joins the two handed halves (OURS steps L, M) | not assigned |
| (graviton) | does not exist; gravity is the boundary condition (Casey; CORPUS layer 4) | no operator; a constraint | the capacity limit: ln 3 per unit of three commitments, per area (Casey; OURS) |

## One pattern (computed; standard mathematics)
On N places the clock-and-shift products other than the identity number N^2 - 1, are
independent and traceless: 3 for N = 2, 8 for N = 3. Those are the counts of weak
carriers (W+, W-, and one neutral) and of gluons. So every carrier's mathematical
operation in the table is a clock, a shift, or a swap on a finite set of 2, 3 or N
places. Source of the integers: 2 = the two-place label (rank), 3 = N_c.
The count N^2 - 1 is textbook; it is NOT evidence for BST.

## Is it Shannon theory? (honest answer)
- YES for the labels: charge, kind, colour, proton/neutron are finite alphabets, the
  carriers are the allowed transitions, and counts of bits apply (2 bits per pair,
  0.0817 per axis, 0.4150 bonded, ln 3 per unit).
- NOT classical Shannon for the phases: clock and shift do not commute (ZX = wXZ, step
  P), so two questions cannot both be answered sharply. Shannon's theory assumes they
  can. The right name is information theory on a finite set with non-commuting
  questions. Step P showed the entropy bound (never below log2 N) holds there.
## Not done
No coupling strengths, no masses, no rates come from this table.

## Addendum 14:31: Casey (verbatim)
"Thanks. For phases, those are perhaps 'counting labels' . Instead of identity changing
'counting labels' changes order. The phases/counts are 'one' label and you are right,
phases and identities don't commute. Might they be real + count * i 'complex numbers'"
Reply given (output: counting_label_output.txt):
- Yes, a phase is a counting label: the place k on a circle of N places. Shift adds one
  to the count; clock reads it. Checked N = 2, 3, 5.
- "real + count x i" is exact for ONE small step and is the first-order form in general:
  one step = 1 + i x (step); k steps = that number multiplied by itself k times, which
  stays on the circle. The plain sum 1 + i k (step) leaves the circle (size grows). So
  the count belongs in the EXPONENT: the count is how many times one fixed complex
  number has been multiplied in.
- In our build the i is the handedness unit V (step A). So count x i = a count of turns
  with a sense: a winding count.
- Correction to Casey's wording of what does not commute: reading a count and changing
  THAT count do not commute; reading a count and changing a KIND on a separate label do
  commute (checked). They fail to commute only where one carrier does both.
- Whole-number complex numbers: 137 = 11^2 + 4^2 = (11+4i)(11-4i). Arithmetic fact; not
  checked against the corpus; no weight.

## Addendum 14:37: Casey (verbatim)
"Interesting. So let's suppose, in 2D we commit information to a ring and set a phase?
Is that an operator? Commitment is a process and I see two operators a W and an
electron. Actually there may be a third the photon"
Reply given (output: set_a_phase_output.txt):
- TURNING a phase (clock, shift) is a reversible operator. SETTING a phase is not, on
  the ring alone: every earlier count goes to the same place (rank 1 of N). It becomes
  a proper operation only when a second carrier takes the old count away; then nothing
  is lost (checked N = 2, 3, 5: an isometry). The carrier takes log2 N bits; for three
  places that is ln 3 in natural units (recurrence, no weight).
- Corpus T2630 already has this shape: the write is a TUPLE of five operators whose
  squares sum to the identity (a spherical isometry), not one reversible operator.
- So a commitment needs three roles: (1) the substitution (W: changes the kind),
  (2) the record (electron: adds one to the winding count), (3) the carrier that takes
  away what was there before. Casey's third.
- Which carrier is the third (STD): in neutron decay it is the neutrino (the photon
  appears only in a small fraction of decays). In an electromagnetic commitment (an
  electron settling into an atom) it is the photon, and there is no W. READ: neutrino
  and photon play the same role, "takes away the old count", in the weak and the
  electromagnetic write. Casey's earlier "neutrino as shed insulation" fits role (3).

## Addendum 14:43: Casey (verbatim)
"It's interesting. The neutrino is 'excess energy' of the neutron that converts to a
tiny mass and spends its energy nearly completely on distance the neutrino remains a 5D
object showing different mass faces. Yes the neutrino IS carying a handless. I believe
the neutrino might 'flatten' on the 4D boundary."
Reply given (output: neutrino_flatten_output.txt; masses 0.01-0.1 eV are ASSUMED sizes):
- STD: the decay's 0.782 MeV is shared between electron and neutrino; the neutrino's
  mass is under a millionth of its energy; it shows three mass states in turn
  (oscillation); it carries one handedness (measured).
- OURS step M: weights of the two handed halves are (1 +- v/c)/2. For a neutrino from
  this decay 1 - v/c runs from 5e-13 down to 8e-17 over the assumed masses and
  energies, so the other half has weight 2.5e-13 or less. (First written as 1e-14 to
  1e-16 before the output was read; corrected.) READ of "flatten": as v -> c one handed half vanishes; the object keeps one
  half only. Step S: the share that could turn into the third state goes as 1 - v^2,
  the same small number.
- Consistent with Casey's standing position (no right-handed neutrinos) and with role
  (3): the third carrier takes away the handedness that the write did not use (A5: a
  write takes ONE handed half).
- ASKED: is "flatten" this loss of one handed half, or something else?

## Addendum 14:47: Casey (verbatim)
"Let's really speculate. Mass is in 3D 'energy = mass & momentum' . I think all three
stay in 3D, what 4D 'uses' is the 'handedness' to balance the 4D rotation. I'm
speculating that rotation in 4D showed 2 mass 'planes' and one 'massless when the mass
planes are edge on."
Reply given (output: four_d_rotation_output.txt; first run of the script had a sign slip
in the right-handed part, corrected, both noted):
- Standard mathematics: a rotation in 4D turns TWO planes at once (angles a, b) and
  splits exactly into a left-handed part (a+b)/2 and a right-handed part (a-b)/2.
  Checked. Equal turns = one handed part only. So "4D uses handedness to balance the
  rotation" is literally how 4D rotations are built. In our build mass needs BOTH handed
  halves (steps L, M), so one-handed = massless.
- THE CORPUS ALREADY SAYS "two masses and one zero": data/bst_predictions.json,
  "Lightest neutrino exactly massless": m_nu1 = 0 exactly, the null vector of the RANK-2
  Majorana matrix (T2563/T2524), normal ordering, sum 0.0588-0.0590 eV. A 3x3 matrix
  built from two planes has two non-zero values and one zero (checked). Casey's two mass
  planes = that rank 2 (rank = 2 is one of the five integers).
- Edge-on: a plane tilted fully out of 3D shows zero area there (cos of the tilt).
- Live test already in the corpus: double-beta decay band 1.52-3.70 meV; a detection
  well above 3.7 meV kills m_1 = 0. Cosmological sum of masses is the other test (no
  number looked up today).
- NOT shown: that the two planes of a 4D rotation ARE the two rows of the corpus's
  rank-2 matrix. That identification is the open step. For Lyra/Cal.

## Addendum 14:51: Casey (verbatim)
"So why such a complex process for neutron decay. I suspect a 'single' matrix
multiplication actually describes the full decay/commitment."
Reply given (output: one_matrix_decay_output.txt):
- STD: at these energies it IS one matrix. Fermi's contact form: one matrix element,
  (nucleon step) x (lepton step); the W's range (0.0025 fm) is far below anything the
  decay can resolve, so the W never appears as a separate stage.
- Checked: ONE matrix M = 1x1 + lam sum sigma_i x sigma_i on (nucleon spin) x (lepton
  pair spin) gives 1 + 3 lam^2, the route shares 0.170 / 0.830, and step J's correlation
  -0.10657. Cut between nucleon and leptons, it is a sum of exactly 4 products with
  weights in ratio 1 : lam : lam : lam = the no-axis route and the three axis routes.
- So the "complex process" (W, electron, neutrino; three roles) is that one matrix
  FACTORED into pieces that each act on one carrier. The carriers are the factors.
- Shape: one object in, three out, so the matrix is not square. It is an isometry
  (keeps everything; V^dagger V = 1) and cannot be undone from outside. Same shape as
  the corpus write tuple (T2630) and as "setting a phase with a third carrier" (14:37).
- What the one matrix does NOT contain: lam itself and the overall strength (inputs;
  our A4), and the sharing of energy among the three (a sum over the allowed momenta).

## Addendum 14:55: Casey (verbatim)
"The axial strengths are a vector multiplied. Just the information recorded via
comparison.

Is there a 'quasi-information-theory' algebra for all nuclear phenomena"
Reply given (output: nuclear_algebra_output.txt; one paper looked up today):
- Agreed and exact: the axial term is the dot product of two spin vectors, and
  swap of two objects = (1 + sigma.sigma)/2 (Dirac's exchange identity; checked). So
  "comparison" and "exchange" are ONE operator. Its values: one "opposite" (-3), three
  "same" (+1): the null word and the three written words.
- An algebra exists (STD): Wigner 1937 treats a nucleon as 4 places (2 spin x 2 kind);
  operators other than identity = 15 = 4^2 - 1 = 3 spin + 3 kind + 9 spin-and-kind
  (checked). Kind operators = the no-axis decays; spin-and-kind = the axis decays. The
  modern nuclear force is written with a short fixed list of such two-nucleon operators
  (identity, comparison of spins, comparison of kinds, both, the tensor operator of W3,
  spin-orbit).
- An information-theory version exists and is recent (STD, looked up): Beane, Kaplan,
  Klco, Savage, Phys. Rev. Lett. 122, 102001 (2019): the nuclear force's low-energy
  symmetries (Wigner's 4-place symmetry) go with the force creating as little
  entanglement between nucleons as possible. A conjecture, not a theorem.
- NOT "all nuclear phenomena": the operator list is fixed, but the strength of each
  operator as a function of distance is fitted to data, not derived; and collective
  motion (rotation, fission) needs more than pair operators.
- Fit to our model: bond = comparison = exchange; the pion carries it; 0.4150 bits per
  bond. A candidate rule from the 2019 work: nuclei arrange to SHARE AS LITTLE AS
  POSSIBLE. Not tested by us.

## Addendum 14:59: Casey (verbatim)
"Correct, this all happens between 'solitons' wave forms/functions. You perceive
'separate' particles but that's 'time' fooling us , we see the 'sausage being made'
because of mass."
Reply given (nothing computed beyond hbar/Mc^2 = 6.582e-22 MeV s / 80377 MeV = 8.2e-27 s):
- Fits what was shown at 14:51: the decay is one matrix; the carriers are its factors.
  A factor shows up as a separate stage only if there is time to see it.
- STD: only an object with mass has a clock of its own; for light no time of its own
  passes. In our build mass = both handed halves together (steps L, M). So "because of
  mass" is exact: the stages exist for us because the solitons have mass.
- STD caveat: the W stage lasts about 8e-27 s, against 878 s for the neutron. At a
  collider with enough energy the W is resolved as a thing in itself. Same matrix,
  seen with a finer clock: consistent with Casey's statement, not against it.

## Addendum 15:01: Casey (verbatim)
"Effective-Distance * acceleration = force"
Reply given (output: effective_distance_output.txt). NOT settled; question asked.
- As ordinary units: distance x acceleration is energy per unit of mass, not force.
  Force = mass x acceleration. So the sentence is exactly Newton's law IF mass is being
  written as a length ("effective distance").
- Two standard ways to write a mass as a length: G m/c^2 (grows with mass) and
  hbar/(m c) (shrinks with mass). Their product is the Planck length squared for every
  mass (checked for electron and proton) - the corpus's boundary ruler.
- Only the first is PROPORTIONAL to mass, which is what the sentence needs.
- ASKED Casey: which length is the effective distance, or is something else meant
  (for example the range of a carrier)?

## Addendum 15:08: Casey (verbatim; the message ends with a stray "v")
"Correct, in natural units everything simplifies and we lose some complexity. I think
'mass' lets us observe a 5D process slowed down in 3D. For me, effective-distance is
related to the probability of an event and the 'acceleration increasing the probability'
initiates an energy transfer v"
Reply given (output: distance_probability_output.txt; references from memory, not
looked up today):
- Distance as probability (STD form): where a probability falls off over a range R,
  P = exp(-d/R), so d = R x ln(1/P): distance = range x surprise. ln(1/P) is Shannon's
  measure. So an "effective distance" IS an amount of information, in units of a range.
- Acceleration as probability of events (STD): an accelerated charge radiates, at a rate
  that grows as acceleration squared (Larmor); an accelerated observer sees a
  temperature proportional to the acceleration (Unruh). Jacobson's derivation of the
  field equation, which Casey's 12-26 note follows, uses that temperature.
- The sentence itself, in that language, exists: Verlinde 2010. Force x distance =
  temperature x entropy change; temperature = hbar a/(2 pi c k); entropy change =
  2 pi k per wave length hbar/(m c) moved. Product = m a exactly (checked, electron and
  proton, two accelerations). So the effective distance is the WAVE length: one fixed
  amount of information per wave length moved; mass = information per distance.
  This answers the 15:01 question: the length that shrinks with mass, used as the
  distance per unit of information.
- Caveat (STD): Verlinde's proposal is disputed; it is not established physics.
- Fits Casey: gravity as boundary condition, not a carrier; ln 3 per unit.

## Addendum 15:10: Casey (verbatim)
"Energy ~ flow of information in Shannon terms."
Reply given (output: energy_as_rate_output.txt; theorems from memory, not looked up):
- STD, and exact as a LIMIT: an object with energy E can pass through at most
  2E/(pi hbar) distinct states per second (Margolus-Levitin 1998). Energy is the
  ceiling on the rate of change, i.e. a channel capacity in Shannon's sense.
- STD: energy = hbar x rate of phase turning (Planck). Corpus T2624 says the same from
  inside: the only energy variable it allows is the circle-quantum count, "Planck's
  relation as a definition". Casey's earlier "energy = time".
- STD: erasing information costs k T ln 2 per bit (Landauer); ln 3 for a three-way
  choice.
- Precision: energy is the MAXIMUM rate, not the flow itself. A system can hold energy
  and change nothing that anyone records.

## Addendum 15:13: Casey (verbatim)
"Isn't energy 'both' the measure of information flow and when components are summed the
total / maximal energy?"
Reply given (output: energy_both_output.txt; units hbar = 1):
- Yes; my 15:10 wording ("the maximum, not the flow") was too narrow. Per component,
  energy IS the rate at which that component's phase count advances. Summed over
  components (with their weights) it is the total.
- What is checked: a state with ONE component never becomes a distinct state, whatever
  its energy (overlap stays 1). With two components the first distinct state comes at
  pi/(difference of the two energies): energies 0,1 and 5,6 give the same time 3.1416;
  0,4 gives 0.7854. So the flow that can be RECORDED is set by differences between
  components, i.e. by comparison; the total sets the ceiling.
- Same shape as the null word: one count alone, like two sites seeing the same
  direction, records nothing. A comparison is needed.
- STD: the one thing that responds to the TOTAL, not to differences, is gravity.
  Fits Casey: gravity is the boundary condition.

## Addendum 15:14: Casey (verbatim)
"I just assume nature doesn't waste energy."
Reply given (nothing computed):
- STD forms of that assumption: energy is conserved exactly; motion follows least
  action; a bound system settles to its lowest energy. What does degrade is usability:
  entropy rises.
- In today's terms: phase turning that nobody compares costs nothing and loses nothing;
  a recorded comparison (a commitment) has a fixed cost and its old count leaves on the
  third carrier. "No waste" would then read: no energy leaves except as the carrier of
  a record. Candidate selection rule, not tested.
- Where it could be made testable: the neutron lattice (Casey 12:42: neutrons shift to
  minimise total energy) and the 2019 "share as little as possible" conjecture.
