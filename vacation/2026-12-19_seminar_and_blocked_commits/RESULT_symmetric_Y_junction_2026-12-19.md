# RESULT: symmetric three-horn junction (per PREREG 37e293f2)
Script: symmetric_Y_junction.py. Output: symmetric_Y_junction_output.txt.

Every link of the pre-registered chain HOLDS:
1. Lossless + reciprocal + fully symmetric: reflection cannot vanish. Minimum |a| = 1/3 exactly (power split 1/9 reflected, 4/9 to each other port). The three-port theorem, made quantitative. (D, computed; the eigen-parametrization covers every permutation-symmetric S)
2. An EQUAL three-way split (|a| = |b| = 1/sqrt(3)) is feasible, and it requires the eigenphase difference to be exactly 120 degrees: Casey's "120-degree junction". (D, computed)
3. One excitation entering any such junction excites all three ports; the output tensor equals the W tensor exactly after local rescaling, for both the maximal-transmission and the 120-degree junction. (D, computed) Weights do not matter: every nonzero split is W-class.
4. W's shared-bit content is h(1/3) = 0.918296 bits (standard value, cited); the loss relative to a shared bit is 0.081704 bits.

What this establishes: two INDEPENDENT routes land on the same object. (i) Arithmetic: the commitment tensor at the prime 2 is W (RESULT_commitment_tensor_char2). (ii) Geometry: a single excitation through any symmetric lossless three-horn junction is W, because the three-port theorem forces reflection. Same class, so the same 0.0817-bit deficit. Neither route used 0.0817 as an input.
What it does NOT establish (S, owed): that a BST commitment physically is one excitation through a three-horn junction. That is the physical identification; it is not shown here.
Remark (D, standard): the equal-split 120-degree junction is a balanced three-port, the order-3 analog of the magic tee. Its Fourier transform needs 1/3 and the cube roots of unity, so it is obstructed at the prime 3, as the magic tee (order 2) is at the prime 2. Next, per Casey: the one-to-two junction.
