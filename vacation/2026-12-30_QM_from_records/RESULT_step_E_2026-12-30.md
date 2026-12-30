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

## Addendum — Casey 15:46 on the wait
Verbatim: "I didn't mean a rule when noting nature gave cicadas a prime dormancy period.
The neutron is 'real' it can be perturbed and influenced. The 'free neutron' alignment
takes a 'random; amount of time, when you average them you get about 870-880 seconds. The
alignment can be slowed by any method that impacts spin. The memory less part is 'what is
the current state'. Precession just continues until impacted by the environment. I think
the reason it takes so long is to allow the neutron to experience the environment, and when
it decays that influence is factored into the result recorded."

CORRECTION (Tally): I treated the cicada remark as a rule (RECOUNT section 28) and then
set it against the memoryless law. It was an illustration. The conflict I reported is with
my reading, not with Casey's picture. Withdrawn.

Casey's picture, tested after the fact (step_E4_environment.py; not frozen; a
demonstration, no weight as a test): two steady clocks, a narrow window on each, and a
small random disturbance of the phases each tick.
  no disturbance:            44% never align at all; the rest are not memoryless.
  0.2% of a turn per tick:   all align; waiting after 1, 2, 3 means 0.370, 0.130, 0.045.
  1% to 10% per tick:        all align; 0.364 to 0.368, 0.135, 0.050: memoryless.
So "precession continues until the environment disturbs it" is sufficient for a memoryless
wait, and with no environment a large share would never decay. "Memoryless = only the
current state matters" is the textbook definition (a Markov process).

Two links to known theorems (nothing fitted):
- "The neutron is real" together with three alternatives per write (step C) forces the
  outcome to depend on the surroundings of the write: Kochen and Specker 1967 prove that
  fixed, surroundings-independent outcomes are impossible with three or more alternatives.
  Casey's last sentence ("that influence is factored into the result recorded") is what the
  theorem requires of any real-neutron account.
- Step E3: for two sites the surroundings include the other site's record (the log).

A testable consequence, logged as call 3 in vacation/CALLS_LOG.md: "the alignment can be
slowed by any method that impacts spin". The standard theory says a magnetic field cannot
change the lifetime measurably (the spin's energy in a field of several tesla is about
1e-13 of the decay energy).
