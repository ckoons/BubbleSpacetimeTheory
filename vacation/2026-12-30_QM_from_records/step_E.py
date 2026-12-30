import numpy as np, math
N=1_000_000; k=np.arange(1,N+1,dtype=np.float64)
g=(math.sqrt(5)-1)/2; r2=math.sqrt(2)-1
u1=np.mod(k*g,1.0); u2=np.mod(k*r2,1.0)
print("E1 one site: frequency of 'yes' against the squared overlap w")
ok=True
for w in (0.05,0.1464,0.25,0.5,0.8536,0.95):
    f=np.mean(u1<w); ok&=abs(f-w)<0.002; print(f"   w = {w:.4f}: frequency {f:.5f}")
print("   PASS" if ok else "   FAIL")
u17=np.mod(k*13/17,1.0)
print("   clock repeating after 17 ticks:",[round(float(np.mean(u17<w))*17,3) for w in (0.05,0.1464,0.25,0.5,0.8536,0.95)],"seventeenths")
def run(order):
    a_s=[0.0,math.pi/2]; b_s=[math.pi/4,-math.pi/4]; E={}; marg={}
    setting=(np.arange(N)%4)
    for s in range(4):
        m=setting==s; a=a_s[s//2]; b=b_s[s%2]; th=a-b; w=math.cos(th/2)**2
        if order=="A first":
            x=np.where(u1[m]<0.5,1,-1); y=np.where(u2[m]<w,-x,x)
        else:
            y=np.where(u1[m]<0.5,1,-1); x=np.where(u2[m]<w,-y,y)
        E[s]=float(np.mean(x*y)); marg[s]=(float(np.mean(x==1)),float(np.mean(y==1))); 
        print(f"   setting {s}: angle {math.degrees(th):6.1f} deg, E = {E[s]:+.4f}, -cos = {-math.cos(th):+.4f}; 'yes' at site A {marg[s][0]:.4f}, site B {marg[s][1]:.4f}")
    S=abs(E[0]+E[1]+E[2]-E[3]); return E,marg,S
for order in ("A first","B first"):
    print(f"E2 two sites, {order}")
    E,marg,S=run(order)
    a_s=[0.0,math.pi/2]; b_s=[math.pi/4,-math.pi/4]
    okE=all(abs(E[s]+math.cos(a_s[s//2]-b_s[s%2]))<0.005 for s in range(4))
    okM=all(abs(m-0.5)<0.003 for s in range(4) for m in marg[s])
    print(f"   S = {S:.4f} (2 sqrt 2 = {2*math.sqrt(2):.4f}); correlations {'PASS' if okE else 'FAIL'}; S {'PASS' if abs(S-2*math.sqrt(2))<0.01 else 'FAIL'}; no signalling {'PASS' if okM else 'FAIL'}")
print("E3 second write may not read the log (shared direction fixed in advance, each site reads its sign along its own axis)")
lam=2*math.pi*u1; best=0
for a,a2,b,b2 in [(0,math.pi/2,math.pi/4,-math.pi/4),(0,math.pi/2,math.pi/4,3*math.pi/4),(0,math.pi/3,math.pi/6,-math.pi/6)]:
    Ef=lambda p,q: float(np.mean(np.sign(np.cos(lam-p))*-np.sign(np.cos(lam-q))))
    S=abs(Ef(a,b)+Ef(a,b2)+Ef(a2,b)-Ef(a2,b2)); best=max(best,S); print(f"   S = {S:.4f}")
print("   largest:",round(best,4),"PASS (log is necessary)" if best<=2.01 else "FAIL")
print("E4 when")
rng=np.random.default_rng(11); T1,T2,wd=13.0,17.0,0.2
waits=[]; t=0.0; last=0.0
gaps=rng.exponential(1.0,size=6_000_000); ts=np.cumsum(gaps)
hit=(np.mod(ts/T1,1.0)<wd)&(np.mod(ts/T2,1.0)<wd); th=ts[hit]; waits=np.diff(th); mu=waits.mean()
sv=[float(np.mean(waits>j*mu)) for j in (1,2,3)]
print(f"   random arrivals: {len(waits)} waits, mean {mu:.2f}; still waiting after 1, 2, 3 means: {np.round(sv,4)} (memoryless: 0.3679 0.1353 0.0498)", "PASS" if all(abs(s-e)<0.01 for s,e in zip(sv,(0.3679,0.1353,0.0498))) else "FAIL")
tk=np.arange(1,2_000_000,dtype=np.float64)
hit=(np.mod(tk/T1,1.0)<wd)&(np.mod(tk/T2,1.0)<wd); th=tk[hit]; w2=np.diff(th); mu2=w2.mean()
sv2=[float(np.mean(w2>j*mu2)) for j in (1,2,3)]
print(f"   control, every tick, no random arrival: mean {mu2:.2f}; still waiting after 1, 2, 3 means: {np.round(sv2,4)}; distinct waits seen: {len(np.unique(w2))}")
