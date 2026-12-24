from math import atan, acos, acosh, sqrt, exp, degrees
m2, m3 = sqrt(7.49e-5), sqrt(2.534e-3)
q = sqrt(m3/m2)                       # z2/z3
units = {'U_a (z3=1)': (q, 1.0), 'U_b (z2=1)': (1.0, 1/q), 'U_c (gm=1)': (sqrt(q), 1/sqrt(q))}
tgt = {'th23': (43.3, 1.0, 0.8), 'th12': (33.68, 0.73, 0.70), 'th13': (8.56, 0.11, 0.11)}
def sig(v, k):
    c, hi, lo = tgt[k]; d = v - c
    return d / (hi if d > 0 else lo)
rows = []
def add(name, v):
    v = v if v <= 90 else 180 - v
    rows.append((name, v))
for un, (z2, z3) in units.items():
    dz = abs(z2 - z3)
    r1 = degrees(atan(dz)); add(f'R1 {un}', r1); add(f'R2 {un}', 90 - r1)
    # geodesic through (0,zA),(1,zB); mirror-symmetric, take nu2 over A
    c = (1 + z3**2 - z2**2) / 2; R = sqrt(c*c + z2*z2)
    add(f'R3 {un}', degrees(acos(min(1, abs(1 - c) / R))))   # at P3 = (1,z3)
    add(f'R4 {un}', degrees(acos(min(1, abs(0 - c) / R))))   # at P2 = (0,z2)
    d = acosh(1 + (1 + dz*dz) / (2*z2*z3))
    add(f'R8 {un}', degrees(2*atan(exp(-d))))
add('R5 U_a z2', degrees(atan(units['U_a (z3=1)'][0])))
add('R5 U_b z3', degrees(atan(units['U_b (z2=1)'][1])))
add('R5 U_c z2', degrees(atan(units['U_c (gm=1)'][0])))
add('R5 U_c z3', degrees(atan(units['U_c (gm=1)'][1])))
add('R9', degrees(atan(1/q))); add('R10', degrees(2*atan(1/q)))
print(f'm3/m2 = {m3/m2:.4f}   z2/z3 = {q:.4f}   N readings = {len(rows)}')
print(f'{"reading":16s} {"angle":>7s} {"vs th23":>8s} {"vs th12":>8s} {"vs th13":>8s}')
hits = 0
for n, v in rows:
    s = sig(v, 'th23'); h = abs(s) <= 2; hits += h
    print(f'{n:16s} {v:7.2f} {s:+8.1f} {sig(v,"th12"):+8.1f} {sig(v,"th13"):+8.1f} {"  <-- HIT th23" if h else ""}')
print(f'\nhits within 2 sigma of theta23: {hits}   (chance expectation 0.84)')
