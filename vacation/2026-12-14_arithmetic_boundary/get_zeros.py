import mpmath, json, sys
mpmath.mp.dps=20
z=[float(mpmath.zetazero(k).imag) for k in range(1,2001)]
json.dump(z,open("zeta_zeros_2000.json","w"))
print("done",len(z),z[:3],z[-1])
