# Decompose 27 (x) 4 under Lorentz (compact SO(4)=SU2xSU2).
# Embedding as in the 135 table: 27 -> (1,1)+3(1/2,1/2)+6(0,0); SO(5) spinor 4 -> (1/2,0)+(0,1/2).
from fractions import Fraction as F
from collections import Counter
h=F(1,2)
def su2(a,b):
    out=[]; j=abs(a-b)
    while j<=a+b: out.append(j); j+=1
    return out
def tensor(X,Y):
    out=Counter()
    for (a1,b1),m1 in X.items():
        for (a2,b2),m2 in Y.items():
            for a in su2(a1,a2):
                for b in su2(b1,b2): out[(a,b)]+=m1*m2
    return out
R27=Counter({(F(1),F(1)):1,(h,h):3,(F(0),F(0)):6})
S4=Counter({(h,F(0)):1,(F(0),h):1})
V5=Counter({(h,h):1,(F(0),F(0)):1})
dim=lambda c:sum(m*(2*a+1)*(2*b+1) for (a,b),m in c.items())
for name,X in [("27 x 4 (fermion sector)",tensor(R27,S4)),("27 x 5 (check)",tensor(R27,V5))]:
    print(f"== {name}: total dim {dim(X)}")
    for (a,b),m in sorted(X.items(),key=lambda t:(-(t[0][0]+t[0][1]),-t[0][0])):
        print(f"  ({str(a):>3},{str(b):>3})  spin up to {str(a+b):>3}  x{m}  -> {m*(2*a+1)*(2*b+1)} states")
