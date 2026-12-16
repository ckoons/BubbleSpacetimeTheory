import mpmath, numpy as np
mpmath.mp.dps=20
z=[float(mpmath.zetazero(n).imag) for n in range(1,2001)]
np.save("zeta_zeros_2000.npy",np.array(z)); print("done",z[-1])
