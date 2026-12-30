# RESULT: QM from records, step E (2026-12-30, Tally)

Frozen first: PREREG_step_E_2026-12-30.md (commit c0d81999), then computed. Script
step_E.py, output step_E_output.txt. Nothing changed after the freeze. Score: E1, E2, E3
PASS; E4 FAIL. A follow-up on E4 was run after the fact and is labelled so.

## E1 — PASS. A comparator on a turning clock gives the squared odds
"Yes if the clock's phase is below the squared overlap", with a clock that never repeats:
the frequency of "yes" equals the overlap to five decimals at all six values tried. No
dice were used. A clock that repeats after 17 ticks gives only whole seventeenths
(1, 3, 5, 9, 15, 17 of 17): with a finite clock the odds come in steps of one over the
cycle length.

## E2 — PASS. One shared log gives the quantum correlations, without signalling
Two sites, two clocks, the second write reads the first from the log: E = -0.7071,
-0.7071, -0.7071, +0.7071 at the four settings (minus the cosine exactly), S = 2.8285.
Each site's own "yes" frequency stays at 0.500 whatever axis the other uses. Exchanging
which site writes first changes nothing. Deterministic throughout.

## E3 — PASS. The log cannot be dropped
If the second write may not read the log, S = 2.0000 at best. This is Bell's theorem
(1964) reproduced, not new. Cost stated plainly: the mechanism is not local in space. It is
local in the log, where position is an index (Casey 12-20, 12-29 14:39).

## E4 — FAIL as frozen
Random arrivals at one per tick, two clocks of periods 13 and 17 with windows of 0.2:
fraction still waiting after 1, 2, 3 mean waits = 0.396, 0.379, 0.043 against 0.368,
0.135, 0.050. Not memoryless. The control with no random arrivals has only four distinct
waits, as expected.
AFTER THE FACT (step_E4_posthoc.py; not frozen; no weight as a test): the wait becomes
memoryless once arrivals are rarer than about ten ticks, i.e. a few times longer than a
clock window; and then the mean wait = (mean gap between arrivals) / (fraction of time
both clocks are in their windows) = gap / 0.04, with no dependence on 13 x 17.
What this corrects:
- RECOUNT section 29 (12-29): "the random meeting gives the exponential" is true only if
  the random arrival is the SLOW step. If arrivals are frequent, the clocks' regular
  pattern shows through and the law is not exponential.
- RECOUNT section 28 (12-29): I set the target "the product of the two periods must be
  about 2.0e26 cycles". In the memoryless regime the product of the periods does not set
  the wait at all. The two clocks set the FRACTION of time aligned; the arrivals set the
  rate. Casey's cicada rule (wait = product of the periods) and a memoryless law cannot
  both set the neutron's wait. Measured decay is memoryless. To put to Casey.

## What step E does and does not show
Does: a comparator (Casey 12-20), a clock phase and ONE log are sufficient to produce every
statistic of steps C and D with no dice, including 2 sqrt 2 and no signalling.
Does not: explain why the comparator's threshold is the squared overlap (it was set equal
to step C's value); show that nature decides this way (a random choice gives the same
statistics); remove non-locality (it relocates it into the log).
Prior art: Bohm 1952 and later non-local hidden-data models do the same job; Weyl 1916 for
the even spread of a turning phase. What is Casey's: the log as the place where far-apart
sites are neighbours, and the comparator as the write.
Label: demonstration of sufficiency, count 1. One real failure (E4) with a correction that
bears on the decay picture.
