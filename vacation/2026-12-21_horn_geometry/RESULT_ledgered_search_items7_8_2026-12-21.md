# RESULT — ledgered search, items 7 and 8: consistent with chance; no lead qualifies

Prereg: `PREREG_ledgered_search_items7_8_2026-12-21.md` (committed before the run).
Output: `ledgered_search_items7_8_output.txt`. 2025 distinct forms searched, tolerance 0.1%.

| target | expected by chance | hits |
|---|---|---|
| m_mu/m_e = 206.768 | 0.28 | 1: 3 pi^4/sqrt 2 = 206.636 (0.064%) |
| m_tau/m_e = 3477.23 | 0.13 | 0 |
| m_pi+/m_e = 273.132 | 0.27 | 1: (137/7) pi^2 sqrt 2 = 273.173 (0.015%) |
| (m_n - m_p)/m_e = 2.5310 | 0.40 | 1: (5/136) pi^4/sqrt 2 = 2.5323 (0.052%) |
| g_A = 1.2754 | 0.37 | 0 |
| M_W/m_p = 85.657 | 0.32 | 0 |

Instrument note: the script printed the muon hit twice ((3/2) pi^4 sqrt 2 and 3 pi^4/sqrt 2 are the same
number; floating-point rounding kept both keys). Counted once here. Its SCORE line says 4; the true count
is 3.

Verdict: 3 hits against 1.8 expected by chance. No target meets the prereg's "interesting" bar (a hit
while expecting fewer than 0.2). Nothing here is a result.

Notes for Casey (not claims):
- The muon form 3 pi^4/sqrt 2 uses the same pi^4 as the proton's "four half circles", with 3 (colour) and
  the light-cone 1/sqrt 2. Structurally suggestive, statistically chance; it would need a rule fixed in
  advance (why 3, why the projection) to count.
- tau, g_A and the W ratio found nothing in today's alphabet. g_A stays open (the corpus's 4/pi is
  already fired at 5.7 sigma).
- Item 7 still needs an assignment rule from Casey (which mode or gap belongs to which particle) before
  a real test can be frozen. Seat geometry alone (electron 0/1, proton infinity) fixes no ratio without a
  cutoff.
