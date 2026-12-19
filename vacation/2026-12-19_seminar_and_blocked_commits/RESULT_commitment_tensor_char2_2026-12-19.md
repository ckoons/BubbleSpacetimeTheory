# RESULT: the commitment tensor at characteristic 2 versus 0 (per PREREG e47136f4)
Script: commitment_tensor_gf2.py (exhaustive search over GL(2,F2)^3, 216 triples).

1. Over GF(2), the even-parity commitment tensor is EQUIVALENT to the W tensor (the same invertible map [[0,1],[1,1]] on all three legs, a symmetric choice), and NOT equivalent to the shared bit (GHZ). (D, computed)
2. Over characteristic 0 it IS the shared bit (Section 13, Hadamard). (D, computed)
3. Shared-bit content (log2 asymptotic subrank): 1 bit in characteristic 0; h(1/3) = 0.918296 bits in characteristic 2 (standard value for W, cited, not computed here). Deficit: 0.081704 bits per commitment unit.

Reading (S): one and the same commitment is a perfect shared bit in ordinary arithmetic and a W state at the prime 2. In quantum information W and GHZ are the two inequivalent kinds of three-party entanglement; here the choice between them is made by the characteristic. The 0.0817-bit deficit is the size of the 2-adic obstruction for one commitment: the concrete content of the q = 2 side of the product-formula link.
Per the prereg: no target was named, and no BST number is matched to 0.0817 here. Any match must be predicted independently first.
