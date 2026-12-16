from fractions import Fraction as Fr
from itertools import combinations
rho=(Fr(5,2),Fr(3,2),Fr(1,2))
pos=[]
for i,j in combinations(range(3),2):
    for s in (1,-1):
        v=[0,0,0]; v[i]=1; v[j]=s; pos.append(tuple(v))
for i in range(3):
    v=[0,0,0]; v[i]=1; pos.append(tuple(v))
dot=lambda a,b: sum(x*y for x,y in zip(a,b))
def dim(lam):
    lr=tuple(Fr(l)+r for l,r in zip(lam,rho)); d=Fr(1)
    for a in pos: d*=dot(lr,a)/dot(rho,a)
    return d
print("validation:",[int(dim(w)) for w in [(1,0,0),(1,1,0),(2,0,0),(3,0,0)]], "expect [7,21,27,77]")
for k in range(0,4):
    print(f"H0(T_Q(x)O({k})) = V(({k+1},1,0)) dim {int(dim((k+1,1,0)))}")
