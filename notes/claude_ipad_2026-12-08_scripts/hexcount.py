# Count nonzero vectors of the hexagonal (A2) lattice by norm a^2+ab+b^2,
# and their orbits under 6-fold rotation (C6) and under full D6.
from collections import defaultdict
shells=defaultdict(list)
R=12
for a in range(-R,R+1):
    for b in range(-R,R+1):
        n=a*a+a*b+b*b
        if 0<n<=13: shells[n].append((a,b))
def rot(v):  # 60-degree rotation in A2 basis: (a,b)->(-b,a+b)
    a,b=v; return (-b,a+b)
cum=0
for n in sorted(shells):
    vs=set(shells[n]); orbits=0
    while vs:
        v=vs.pop(); o={v}; w=v
        for _ in range(5): w=rot(w); o.add(w)
        vs-=o; orbits+=1
    cum+=len(shells[n])
    print(f"norm {n:2d}: {len(shells[n]):2d} vectors, {orbits} C6-orbits, cumulative {cum}")
# square lattice for contrast
sq=defaultdict(int)
for a in range(-R,R+1):
    for b in range(-R,R+1):
        n=a*a+b*b
        if 0<n<=13: sq[n]+=1
c=0; print("square:", end=" ")
for n in sorted(sq): c+=sq[n]; print(f"{n}:{c}", end=" ")
print()
