from math import sqrt, pi
MZ=91.1876; rho=1.01016; alpha=1/137.035999
def mw(s2,r=rho): return MZ*sqrt(r*(1-s2))
ctrl=mw(0.23129); pred=mw(3/13)
print(f"control (meas s2=0.23129): MW={ctrl:.4f}  vs 80.3692±0.0133 -> {(ctrl-80.3692)/0.0133:+.2f}σ")
for lab,m,e in [("PDG listing excl CDF",80.3692,0.0133),("review fit",80.360,0.012),("incl CDF",80.3946,0.0115)]:
    print(f"pred 3/13: MW={pred:.4f} vs {lab} {m}±{e}: Δ={1000*(pred-m):+.1f} MeV = {(pred-m)/e:+.2f}σ")
# top sensitivity: Δρ_t = 3 GF mt^2/(8√2π²)
GF=1.1663788e-5
d=lambda mt:3*GF*mt**2/(8*sqrt(2)*pi**2)
r2=rho+(d(172.83)-d(172.57))
print(f"BST mt 172.83: Δρ shift {d(172.83)-d(172.57):.2e}, MW={mw(3/13,r2):.4f}")
print(f"implied on-shell s2W = {1-(pred/MZ)**2:.5f} (meas 0.22348)")
mh=(pi/2)*(1-alpha)*pred
print(f"Route B mH = {mh:.3f} vs 125.20±0.11 -> {(mh-125.20)/0.11:+.1f}σ ({100*(mh/125.20-1):+.3f}%)")
