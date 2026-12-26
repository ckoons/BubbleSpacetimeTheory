# RESULT — film pressure with the lift cost from the sphere chain (2026-12-26 12:05)

Prereg frozen and pushed first: commit de5c6db8. NOT BLIND; failure expected and disclosed.

```
unit (hbar c / R) = 234.6 MeV;  m_p = 938.254 MeV
   k = 6 (frozen)             lift cost  161.9 MeV (17.3% of m_p)  P1 cell   pressure   76.1 MeV/fm^3 = 1.22e+34 Pa  (x0.122 of 1e35)  FAIL
   k = 6 (frozen)             lift cost  161.9 MeV (17.3% of m_p)  P3 bubble pressure   43.3 MeV/fm^3 = 6.94e+33 Pa  (x0.069 of 1e35)  FAIL
   k = 1 (sensitivity only)   lift cost   28.9 MeV ( 3.1% of m_p)  P1 cell   pressure   13.6 MeV/fm^3 = 2.17e+33 Pa  (x0.022 of 1e35)  FAIL
   k = 1 (sensitivity only)   lift cost   28.9 MeV ( 3.1% of m_p)  P3 bubble pressure    7.7 MeV/fm^3 = 1.24e+33 Pa  (x0.012 of 1e35)  FAIL
```

## Verdict by the frozen terms
**FAIL.** With the proton's label k = 6 and the proton radius as the sphere's radius, the lift
cost is 162 MeV, 17% of the proton mass, and the pressure comes out at 0.07 to 0.12 of
10³⁵ Pa: outside the factor-of-3 band, eight to fourteen times too low. As expected.

## What the failure says
- On 12-24 the film's work was the whole proton mass and the estimate sat inside the band.
  The lift cost alone is about one sixth of that. So the cost of crossing one boundary is
  not the film; it is a sixth of it. Either the film is more than a crossing cost, or the
  comparison (peak pressure at the centre, an order of magnitude) is the wrong one for a
  film at the surface. The 12-24 prereg already called that comparison nearly powerless.
- Arithmetic, post hoc, not a hit: with the corpus radius r_p = 4ħc/m_p the lift cost is
  exactly (√(11/8) − 1) m_p = 0.1726 m_p. The corpus's hadron scale is m_p/6 = 0.1667 m_p.
  They differ by 3.5%; no tolerance was set, so this is recorded as a near miss and nothing
  more.

## Choices that were mine
k = 6, R = r_p, energy from E² = m_p² + k(ħc/R)², one crossing. Casey may set others; that
would be a new prereg.
