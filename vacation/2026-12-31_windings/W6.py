# W6: pair-bond ratio at equal numbers. Prereg frozen in commit d68939c2.
import statistics, warnings
warnings.filterwarnings('ignore')
from mendeleev import element
u=931.49410242; mH=1.00782503190; mn=1.00866491590
M={}
for Z in range(1,52):
    for iso in element(Z).isotopes:
        if iso.mass is not None: M[(Z,iso.mass_number-Z)]=iso.mass
sym={Z:element(Z).symbol for Z in range(1,52)}
B=lambda Z,N:(Z*mH+N*mn-M[(Z,N)])*u
def d(Z,N):
    ks=[(Z,N),(Z-2,N),(Z,N-2),(Z-2,N-2)]
    if any(k not in M for k in ks): return None
    return (B(Z,N)-B(Z-2,N)-B(Z,N-2)+B(Z-2,N-2))/4
rows=[]
print(' Z  nucleus   d(Z,Z) MeV   d(Z,Z+2) MeV   R      | d(Z,Z-2) MeV  R proton-rich side')
for Z in range(4,51,2):
    a=d(Z,Z); b=d(Z,Z+2); c=d(Z,Z-2)
    if a is None or b is None: continue
    R=a/b; Rp=(a/c) if c else None
    rows.append((Z,2*Z,a,b,R,c,Rp))
    print('%2d  %-2s-%-3d   %8.3f     %8.3f     %6.2f  | %s'%(Z,sym[Z],2*Z,a,b,R,('%8.3f      %6.2f'%(c,Rp)) if c else '   (mass missing)'))
for name,lo,hi in (('light A 8-16',8,16),('middle A 20-40',20,40),('upper A above 40',41,999)):
    r=[x[4] for x in rows if lo<=x[1]<=hi]; rp=[x[6] for x in rows if lo<=x[1]<=hi and x[6] is not None]
    if r: print('%-18s n=%2d  median R = %.2f  (range %.2f to %.2f) ; proton-rich side median %s'%(name,len(r),statistics.median(r),min(r),max(r),('%.2f'%statistics.median(rp)) if rp else '-'))
print('all regions together: n=%d median R = %.2f'%(len(rows),statistics.median([x[4] for x in rows])))
