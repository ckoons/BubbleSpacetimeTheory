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
