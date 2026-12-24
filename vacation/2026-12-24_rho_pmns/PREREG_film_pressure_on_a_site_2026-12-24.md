# PREREG — pressure of the gluon film on one lattice site (frozen 2026-12-24 15:40, on Casey's "Yes")

**Honest status before anything else: this test has almost no power.** Reasons, all known to
me before freezing:
1. The comparison value is only an order of magnitude: the peak pressure in the proton is
   "about 10³⁵ Pa" (Burkert, Elouadrhiri, Girod, Nature 2018; lattice, Shanahan & Detmold
   2019, same order; the extraction is model-dependent).
2. Any quantity built from the proton's mass and radius has this order (m_p/r_p³ ≈ 2.5e35 Pa).
3. I have already estimated in my head that the forms below give roughly 0.4–0.7 × 10³⁵ Pa.
So a "pass" here shows only that nothing is wildly wrong. It is frozen because Casey asked and
so the forms cannot drift afterwards.

## Inputs (all fixed in Secs. 43-45 of the thread)
γ = (gluon-film work per site) / (cell area); work = m_p (corpus 6π⁵ m_e); spacing d = 2.4177 fm
(helium-4); cell = (√3/2) d²; proton radius r_p = 0.84125 fm (corpus). One face.

## Forms (film law: pressure = 2γ / radius of curvature)
- **P1 (primary): the film lies on the neutron, so its curvature is the neutron's:**
  p = 2γ / r_p.
- P2: a cap spanning one cell with the raise as its height: base half-width a = d/2, height
  h = d − 2 r_p(measured 0.84075) = 0.7362 fm, radius of curvature (a² + h²)/(2h).
- P3 (for reference, Sec. 43's closed bubble): γ = m_p/(4π r_p²), p = 2γ/r_p.

## Rule
Report each in MeV/fm³ and Pa. "Consistent" = within a factor of 3 of 10³⁵ Pa, which is all the
data can support. No further form afterwards. No claim beyond order of magnitude.
