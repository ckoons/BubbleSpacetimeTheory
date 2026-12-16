# RESULT — H8 textbook skeleton + BST inputs (2026-12-16)
Pre-registered in PREREG_higgs_wilson_line H8 before computing. Script: ew_skeleton_test.py; output: ew_skeleton_test_output.txt.

- Control (measured ŝ²=0.23129 through M_W² = ρ̂ ĉ² M_Z², ρ̂=1.01016): M_W = 80.355, −1.08σ. Skeleton applied correctly.
- **Test 3: ŝ² = 3/13 → M_W = 80.382 GeV.** vs PDG listing 80.3692±0.0133: +12.9 MeV, **+0.97σ → PASS**. vs review fit: +1.84σ (PASS); vs incl. CDF: −1.09σ (PASS).
- BST m_t 172.83 instead of 172.57: +1.1 MeV, negligible.
- **Route B m_H = (π/2)(1−α)·M_W = 125.34 GeV vs 125.20±0.11: +1.3σ → PASS.**
- Test 4 (contact triangle → 3/13): OPEN, no rule proposed.

## Honest reading
- The pass is real but weak: M_W is measured ~6× less precisely (relative) than ŝ². 3/13 vs ŝ² = 0.23129±0.00004 misses by 0.00052 = **13σ** on ŝ² itself; the mass test cannot see that. So: "3/13 + textbook running reproduces M_W and m_H within current mass errors", NOT "3/13 is the measured angle".
- The 3D-running gap (tree 79.98 → 80.37) is closed by ordinary SM loops (ρ̂, top-dominated). No BST-specific running is needed in the electroweak sector at this precision.
- ERRATA (my arithmetic in chat/prereg, not in computation): 3/13 miss on ŝ² is 13σ (H8 said ≈110σ); 32/137 miss is ≈58σ (chat said ≈600σ). Conclusions unchanged: 32/137 is far worse than 3/13.
