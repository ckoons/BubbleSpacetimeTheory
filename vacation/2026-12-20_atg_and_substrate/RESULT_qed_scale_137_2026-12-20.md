# RESULT: the QED momentum at which 1/alpha = 137 exactly (frozen before running)
Tally with Casey, 2026-12-20 14:35 CST. Code: qed_scale_137.py; output: qed_scale_137_output.txt.
Frozen in chat before computing: candidates Q = m_e and Q = 2 m_e (pair threshold), window +/-5%. Method: exact one-loop electron-loop vacuum polarization, spacelike momentum.

- Required screening: Delta_alpha = 2.6270e-4 (1/137.036 -> 1/137).
- 1/alpha = 137 exactly at Q = 1.4292 m_e = 0.7303 MeV.
- 1/alpha(m_e) = 137.0168; 1/alpha(2 m_e) = 136.9745.
- VERDICT: FAIL for both candidates (ratios 1.429 and 0.715). Nothing else tried.

Reading (S): the 0.036 between the interior 137 and the measured 137.036 is exactly the size of electron-positron vacuum polarization at momenta of order m_e (it is crossed between m_e and 2 m_e), so "pair screening at the boundary" is the right physical scale for the horn's phase. But the crossing does not land on a natural scale, so standard QED alone does not single out the horn geometry; the geometry has to supply it (Casey 14:34: the exterior horn bends upward at the boundary).
