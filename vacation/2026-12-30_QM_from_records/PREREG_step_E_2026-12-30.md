# PREREG (frozen before any computation): QM from records, step E (2026-12-30, Tally)

Casey 15:36: "Please continue."
STEP E — which outcome, and when. The corpus (Spine Lecture 3) does not claim this: "the
single outcome is a boundary datum". What is attempted here is a DEMONSTRATION that Casey's
own elements are enough to build a mechanism that gives the right statistics, and a
statement of what that mechanism costs. It is not a proof that nature uses it.

Casey's elements used:
 - a commitment is "the smallest change comparison you can make" (12-20): a comparator;
 - alignment is slow because of two clocks that rarely line up (12-29 14:44, 14:47);
 - alignment need only be within a tolerance of the commitment area (12-29 14:53);
 - a third factor: a neutron must arrive (12-29 14:49);
 - commitments happen one at a time and go into ONE log; position is an index, so two sites
   far apart in space sit side by side in the log (12-20, 12-29 14:39).

Mechanism to be tested (deterministic; no dice anywhere except the arrival times in E4):
 the outcome of a write is decided by comparing the PHASE of a steadily turning clock, as
 a fraction u of a turn, with the squared overlap w that step C assigns:
     outcome "yes" if u < w, otherwise "no".
 For two sites sharing the word 000 (step D): the first write uses w = 1/2; the second
 write READS THE LOG and comes out opposite to the first if its own clock phase u2 is below
 cos^2(half the angle between the two axes).
Checks, with pass lines fixed now:
 E1  one site. Clock phase u_k = fractional part of k times the golden ratio (never
     repeats). One million writes at each of six overlaps. PASS if the frequency of "yes"
     is within 0.002 of w.
     Also a clock that repeats after 17 ticks (rate 13/17): report the frequencies. Expected:
     only multiples of 1/17.
 E2  two sites, two clocks (golden ratio; root two minus one), four axis settings in turn.
     PASS if E is within 0.005 of minus the cosine at each setting, S within 0.01 of
     2 sqrt 2, and each site's own "yes" frequency within 0.003 of 1/2 whatever axis the
     other site uses (no signalling). Repeat with the order of the two writes exchanged:
     PASS if the same.
 E3  the same but the second write may NOT read the log (it sees only data shared in
     advance and its own axis). PASS for the argument if S does not exceed 2.01: then the
     shared log is necessary, as Bell's theorem (1964) says it must be.
 E4  when. Arrivals at random times at a steady average rate; a write happens at an arrival
     only if two clocks (periods 13 and 17) are both inside a window of 0.2 of a turn.
     PASS if the fraction still waiting after 1, 2, 3 mean waits is within 0.01 of
     0.368, 0.135, 0.050. Control: the same two clocks checked on every tick with no random
     arrival; expected NOT memoryless (off by more than 0.03 somewhere).
Stated in advance: the thresholds are set equal to step C's squared overlaps. So E cannot
show WHY the comparator's threshold is the squared overlap; it can only show that a
comparator, a clock and one log are sufficient, and that the log cannot be dropped.
Prior art to be named: Bohm 1952 (outcomes fixed by hidden data that is not local);
Bell 1964; Weyl 1916 (a steadily turning phase visits all fractions equally).
Nothing in this file has been computed.
