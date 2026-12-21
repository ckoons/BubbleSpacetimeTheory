# PREREG — ledgered search, items 7 and 8 (a SEARCH, not a prediction)

Written 2026-12-21 15:00 CST, Casey away. Frozen before running.

## Why a search

Item 7 (which mode or gap each particle sits on) has no assignment rule yet beyond electron at 0/1 and
proton at infinity; seat geometry alone fixes no mass ratio without a cutoff (the Ford-circle cutoff was
already seen to fail: 137^2 vs 1836). Item 8 targets have no derived mechanism. So instead of inventing
rules after the fact, we search today's alphabet ONCE, with a fixed tolerance, and report every hit with
its chance rate. A hit is a lead to derive, never a result.

## Frozen alphabet (only numbers that appeared in today's work)

Integers N in {1, 2, 3, 4, 5, 6, 7, 8, 12, 60, 136, 137}; forms (N1/N2) * pi^m * sqrt(2)^s with
m in {-2, ..., 5}, s in {-1, 0, 1}.

## Frozen targets

| id | quantity | value | item |
|---|---|---|---|
| T1 | m_mu/m_e | 206.7682830 | 7 |
| T2 | m_tau/m_e | 3477.23 | 7 |
| T3 | m_pi+/m_e | 273.1320 | 7 |
| T4 | (m_n - m_p)/m_e | 2.5310 | 8 |
| T5 | g_A/g_V magnitude | 1.2754 | 8 |
| T6 | M_W/m_p | 85.657 (80.3692 GeV / 0.93827209 GeV) | 8 |

## Scoring

- HIT: |form/target - 1| <= 0.1%.
- Chance rate per target: number of distinct forms in [target/2, 2*target] times (2 * 0.001)/(2 ln 2),
  i.e. hits expected if values were spread evenly in log.
- Report: every hit, and hits found versus hits expected. A target is "interesting" only if it has a hit
  while expecting fewer than 0.2.
