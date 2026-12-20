# NOTE: evening chat, 2026-12-20 (17:03-17:31 CST): units of three, loop sharing, position as an index, and the annihilation question
Casey + Tally. Readings are tier S unless marked; standard facts marked D.

## Units of three and exotics
- Casey: commitments are written in units of three 1D legs; why would diquarks or tetraquarks exist? Error-correcting codes are required.
- D: every observed hadron has (quarks - antiquarks) divisible by 3 (triality): proton 3, meson 0, tetraquark 0, pentaquark 3. A free diquark (2) is never seen; diquarks occur only as correlations inside baryons.
- Reading: a diquark is a partial commit (two legs latched, the third pending); a meson is a write and its undo (a zero unit); tetra- and pentaquarks are complete units plus zero units held together, never a four-leg commitment. BST stance on a live debate: exotics are molecules, not compact multiquark objects.
- Arithmetic to reconcile: the [3,2] code is mod 2, colour neutrality is mod 3; the corpus Z6 lock (= Z2 x Z3) holds both.

## Binding: loop sharing (Casey)
- D: the nuclear force is the strong force seen from outside colour-neutral packages (the van der Waals pattern); lattice QCD reproduces nucleon-nucleon attraction. Pion exchange is a description, not necessarily the mechanism.
- Casey: "loop sharing": neighbouring units share a common orbit/loop, proximate to both, raising the chance of commitment; a STRONG bond reduces the pair's chance of committing.
- D match: a free neutron decays (~880 s); a neutron bound in a stable nucleus never does. The most tightly bound nuclei (iron/nickel) are the most stable.
- Handle: binding energy = shared loops saved (mass defect ~8 MeV per nucleon, saturating with nearest neighbours). Pion: a zero unit (no net information), environment layer; BST needs its own reason for the pion's lightness (the corpus rejects Goldstone modes).

## Two primary commitments (Casey)
- Protons anchor 3D position; electron transitions read frequency and polarization and commit two bits.
- D: electric dipole transitions run along x, y or z; with "no transition" that is 4 outcomes = 2 bits = the Klein group (identity + half-turns about x, y, z). Frequency is fixed by the levels and carries no information.
- D: quantum jumps start at random but take a finite time (Minev et al. 2019 caught and reversed one mid-flight): matches "write starts at random, completes in a fixed short interval".

## Position is an index (Casey)
- The proton is locked to one position in the boundary; its projected 3D position can be elsewhere; "nearby" means nearby on the Frobenius (the projection), not in 3D.
- Analogy (D): Galois conjugates are "the same point" algebraically but far apart in an embedding; Frobenius cycles them.
- Casey: position is an index; the substrate holds the energy-momentum tensor and combines it by phase into the projected position.
- D: QM builds position from momentum by phase (Fourier pair); over F_137 the additive index is recovered from the 136 multiplicative channels by Gauss-sum phases (the affine computation of 2026-12-20); holography reconstructs bulk points from boundary data by phase-weighted sums (HKLL).
- Consequence: motion changes the projection, not the anchor, so a moving proton commits no more often than a resting one (apart from time dilation).

## OPEN QUESTION (Casey 17:31): what happens to the index when a proton annihilates?
Protons do not decay, but a proton and an antiproton annihilate (D: about 1.88 GeV, mostly into several pions, which then decay to photons and leptons; baryon number is conserved: +1 - 1 = 0 before and after).
Candidate readings to decide between (none chosen):
1. The two indices cancel: the antiproton is the reversed-order record, so the pair is a write and its undo. But commitments are permanent, so this must be a NEW closing commitment that pairs them, not an erasure.
2. The indices persist as history: the anchors stay in the log; only the 3D standing waves disperse into lighter units (pions, then photons). The holes may reopen for new seating.
3. The indices are handed on: the information moves into the products (quantum unitarity says information is not destroyed; the corpus says information is the only thing that persists), so the pions and photons carry the record forward.
Check against: baryon number conservation (already satisfied by any pairing), and "information is the only thing that persists".

## Casey's answer (17:33-17:39): chained records, an updated index
- The substrate persists; the information eventually has a final value.
- Seat vs record (Tally): a seat (location on the substrate) may be refilled; a record (log entry) is never reused.
- Casey: "My databases never changed an entry or deleted it; it wrote a new record and updated the index; it was a simple chain to the previous value." So at annihilation: a new record ("this pair closed; energy into these products") is appended, chained to the previous one, and the index (pointer) moves to it. Nothing is erased; the final value is the head of the chain, from which the history can be walked back (cf. event sourcing, Git).
- Casey: the best index is an integer; every lookup structure (hash, AVL, ...) only finds the integer; the index is pure metadata, exported by writing the value associated with each index into a "snapshot". Reading (S): commitments are integers (corpus: "each commitment in the log is one integer, perhaps just an index"); the 3D world is the snapshot: the projection writes each index's current value out.
