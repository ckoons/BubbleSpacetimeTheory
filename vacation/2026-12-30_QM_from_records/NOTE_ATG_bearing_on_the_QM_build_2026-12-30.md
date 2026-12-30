# NOTE: does arithmetic tensor geometry (ATG) support the QM-from-records build?
(2026-12-30 17:05, Tally. Casey: "Does arithmetic tensor geometry improve/support any of
the areas?" Read first: READING_ATG_ERH_primaries (12-20), NOTE_ATG_axioms_G1-G4 (12-20),
PREREG/RESULT_commitment_tensor_char2 and NOTE_trace_seminar Sec. 11-12 (12-19),
NOTE_setup_nonvacuity (12-25), DRAFT_PAPER placement plane v0.1. Structure only; nothing
here concerns encryption. One line of arithmetic: atg_link_output.txt.)

## Where it supports
1. THREE STATES AGAINST FOUR (today's decision; step C). Established 12-19 (tier D): the
   commitment tensor "c = a XOR b" is ONE object with whole-number entries. Its words are
   000, 011, 101, 110: exactly step C's four. With 2 inverted it is a shared label (one
   bit). At the prime 2 it is the W pattern. Today: dropping the unwritten word 000 leaves
   011, 101, 110, which is the W pattern (one mark among three legs, bits flipped). So
   Casey's "three written, null unwritten" and the four-word shared label are the two
   images ATG already assigns to one object, and its product formula says how far apart
   they can be: at most one bit, all of it at the prime 2 (12-20: the parity bit).
   Shared record per unit: 1 bit against 0.918; gap 0.082 bits (12-19).
2. HOW TWO SITES COMBINE (the build's weakest assumption). ATG is a theory of tensors with
   each leg placed at a site. Its four axioms were checked for BST on 12-20: costs add on
   products (G1), a choice costs width x log of the alternatives (G2), costs scale with
   size (G3), local operations cannot raise them (G4). They hold for shared labels inside
   the boundary; G1 is open for general tensors. That is a route to DERIVE the combining
   rule from cost, for shared records, instead of assuming it.
3. THE PRICE OF THE LOG (step E). Sharing a record among sites costs their mean width times
   the log of the number of states; the floor is reached only by joint writing; a moved
   site changes the cost by at most distance x log(states). So the non-locality that step
   E3 shows is necessary has a price and a speed limit in ATG's terms, and G4 is the
   no-signalling statement.
4. ln 3. G2 with three equal alternatives gives width x ln 3. Casey accepted on 12-20 that
   the temperature of a choice is the width. That is today's "T ln 3 per commitment".
5. DIRECTION DEPENDENCE (step F cost). ATG test T2 on 12-20: joint (disc) completion is
   isotropic; hop-by-hop relay is anisotropic by up to 15.5%. Same shape as F3d (fixed
   order has a direction-dependent cost; out-and-back removes the first order). Loose.

## Where it does not help
- Why odds are squares: ATG's choices carry thermal (exponential) weights, not squares.
- Forces and couplings; the value of any mass; which outcome occurs.
- The lecture's five writes against three-plus-null (Q1 of step G): ATG speaks to
  three-against-four, not to the five.

## Standing of the support (Casey's rule of 12-25: constraints shown simultaneously)
- Geometric side (mean width, the spectrum of tensors, the W and shared-label classes):
  established mathematics, independent of the ERH paper.
- Arithmetic side (the product formula used in item 1's "at most one bit"): from a claimed
  proof whose setup Casey questioned on 12-25 (both constraints asserted on one object, not
  exhibited). Item 1's bound is therefore CONDITIONAL; the two-images fact itself (12-19)
  is not.
- BST uses ATG's geometric cost only (Casey 12-25).

## Suggested next step
Use ATG's unit to attack the weakest assumption: derive the space of two sites from the
placed tensor and the four axioms, for shared records, and see whether step D's unique
pair state comes out without assuming the product rule.
