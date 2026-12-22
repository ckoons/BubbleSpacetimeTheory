"""Runs PREREG_pmns_target_innocent_2026-12-22.md against NuFIT 6.0 (NO, with SK)."""
from math import asin, sin, cos, degrees, radians, sqrt

# NuFIT 6.0, normal ordering, IC24 with SK (Esteban et al., JHEP 12 (2024) 216)
meas = {"theta12": (33.68, 0.73, 0.70), "theta13": (8.56, 0.11, 0.11), "theta23": (43.3, 1.0, 0.8)}
alt23_IO = (47.9, 0.7, 0.9)

def sig(val, m):
    c, up, dn = m
    return (val - c) / (dn if val < c else up)

t12_pred = degrees(asin(1 / sqrt(3)))
print(f"R1 theta_23 = 45.000 deg  vs {meas['theta23'][0]} +{meas['theta23'][1]}/-{meas['theta23'][2]}: "
      f"{sig(45.0, meas['theta23']):+.2f} sigma   (IO octant {alt23_IO[0]}: {sig(45.0, alt23_IO):+.2f} sigma)")
print(f"R2 theta_12 = {t12_pred:.3f} deg vs {meas['theta12'][0]} +{meas['theta12'][1]}/-{meas['theta12'][2]}: "
      f"{sig(t12_pred, meas['theta12']):+.2f} sigma")
s2_pred, s2_meas = 1/3, sin(radians(meas['theta12'][0]))**2
s2_hi = sin(radians(meas['theta12'][0] + meas['theta12'][1]))**2
print(f"   sin^2 theta_12: predicted {s2_pred:.4f}, measured {s2_meas:.4f} (1 sigma up {s2_hi:.4f})")
print(f"R3 theta_13 = 0     vs {meas['theta13'][0]} +-{meas['theta13'][1]}: "
      f"{-meas['theta13'][0]/meas['theta13'][1]:.0f} sigma  -> the packed correction")
# R4: unitarity of the first row with theta_13 switched on, TBM 2nd column kept
s2_tbr = 1 / (3 * cos(radians(meas['theta13'][0]))**2)
print(f"R4 with theta_13 on, keeping the (1,1,1)/sqrt3 column: sin^2 theta_12 = {s2_tbr:.4f} "
      f"-> theta_12 = {degrees(asin(sqrt(s2_tbr))):.3f} deg, {sig(degrees(asin(sqrt(s2_tbr))), meas['theta12']):+.2f} sigma")
print(f"   direction check: prediction moves theta_12 {'UP' if s2_tbr > s2_pred else 'DOWN'}; "
      f"data sit {'BELOW' if s2_meas < s2_pred else 'ABOVE'} 1/3")
