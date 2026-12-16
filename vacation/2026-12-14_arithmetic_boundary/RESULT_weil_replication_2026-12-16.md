# RESULT — option 1: Connes–Consani replication (double precision), 2026-12-16
- Archimedean term rewritten as a finite integral over [0, 2a] (ψ integral representation); Gauss–Legendre converged to 1e-13; V2 agreement improved from 2e-6 to 2e-9; smallest eigenvalues now positive (~2.5e-14) where the old R-truncated version gave negative noise (old entry error ~9e-8 — the cause of the 1b267281 floor).
- Primes ≤ 7 (λ² = 10.5) recover the first 10 zeta zeros to 1e-8 – 4e-7; primes ≤ 11 the same. Reproduces Connes–Consani's few-primes behaviour.
- Errors remain floor-limited (λ_min at the double-precision floor), so test (a)/(b) still needs higher precision → C / __float128 implementation next (Casey 18:13).
Files: semilocal_weil.py (weil_matrix2), weil_validate2.py, weil_replicate_cc.py, weil_replicate_cc_output.txt.
