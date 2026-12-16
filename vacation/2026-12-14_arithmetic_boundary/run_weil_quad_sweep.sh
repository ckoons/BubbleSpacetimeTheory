#!/bin/bash
# frozen sweep: primes 11..293, 2a = log p + 1e-9, Omega=60, nquad=400
for p in $(python3 -c "print(' '.join(str(p) for p in range(11,294) if all(p%d for d in range(2,int(p**.5)+1))))"); do
  l2=$(python3 -c "import math;print(repr($p*math.exp(1e-9)))")
  echo "p $p"; ./weil_quad $l2 60 400 zeta_zeros_hp.txt
done
