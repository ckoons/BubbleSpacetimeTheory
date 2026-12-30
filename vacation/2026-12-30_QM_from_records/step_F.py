import numpy as np, math
X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.array([[1,0],[0,-1]],complex); I2=np.eye(2); sig=[X,Y,Z]
print("RULE 1 (one line, two halves, mixing angle e)")
def step_real(psi,e):
    R=np.roll(psi[0],1); L=np.roll(psi[1],-1)          # right half steps right, left half steps left
    c,s=math.cos(e),math.sin(e)
    return np.array([c*R+1j*s*L, 1j*s*R+c*L])
N=1024; psi=np.zeros((2,N),complex); psi[0,N//2]=1/math.sqrt(2); psi[1,N//2]=1/math.sqrt(2)
tot=[]; 
for t in range(200):
    psi=step_real(psi,0.05); tot.append(float(np.sum(np.abs(psi)**2)))
print(f" F1a total after each of 200 ticks: min {min(tot):.14f}, max {max(tot):.14f}")
dens=np.sum(np.abs(psi)**2,axis=0); x=np.arange(N)-N//2
print(f" F1b amount found beyond 200 cells after 200 ticks: {float(dens[np.abs(x)>200].sum()):.1e}; farthest cell reached: {int(np.abs(x[dens>0]).max())}")
def Uk(k,e):
    c,s=math.cos(e),math.sin(e)
    C=np.array([[c,1j*s],[1j*s,c]]); S=np.diag([np.exp(-1j*k),np.exp(1j*k)])
    return S@C
e=0.05; worst=0
for k in (0.01,0.03,0.1,0.2,0.3):
    w=np.angle(np.linalg.eigvals(Uk(k,e))); om=abs(w[0]); ref=math.sqrt(k*k+e*e); worst=max(worst,abs(om-ref)/ref)
    print(f" F1c wave number {k:.2f}: rule's frequency {om:.6f}, sqrt(k^2+e^2) = {ref:.6f}")
print(f"     worst relative miss {worst:.4%}", "PASS" if worst<0.01 else "FAIL")
def evolve_packet(k0,e,s0,t,N):
    ks=2*np.pi*np.fft.fftfreq(N); xs=np.arange(N)-N//2
    g=np.exp(-(xs**2)/(4*s0**2)+1j*k0*xs); gk=np.fft.fft(np.fft.ifftshift(g))
    out=np.zeros((2,N),complex)
    for i,k in enumerate(ks):
        w,v=np.linalg.eig(Uk(k,e)); j=int(np.argmin(np.angle(w)))     # forward-in-time branch: phase e^{-i omega}, omega>0
        vec=v[:,j]/np.linalg.norm(v[:,j]); vec=vec*np.exp(-1j*np.angle(vec[0]))   # fix the arbitrary phase the solver returns, so the packet keeps its shape
        out[:,i]=gk[i]*vec*w[j]**t
    ps=np.fft.fftshift(np.fft.ifft(out,axis=1),axes=1); d=np.sum(np.abs(ps)**2,axis=0); d/=d.sum()
    m=float(np.sum(xs*d)); sd=math.sqrt(float(np.sum((xs-m)**2*d))); return m,sd
m0,_=evolve_packet(0.2,0.05,40,0,8192); m1,_=evolve_packet(0.2,0.05,40,2000,8192)
v=(m1-m0)/2000; ref=0.2/math.sqrt(0.2**2+0.05**2)
print(f" F1d packet speed {v:.5f} cells per tick; relativistic value {ref:.5f}; miss {abs(v-ref)/ref:.3%}", "PASS" if abs(v-ref)/ref<0.01 else "FAIL")
_,sd0=evolve_packet(0.0,0.2,20,0,32768); print(f"     (width at the start: {sd0:.2f} cells)")
_,sd=evolve_packet(0.0,0.2,20,4000,32768); ref=math.sqrt(20**2+(4000/(2*0.2*20))**2)
print(f" F1e width after 4000 ticks {sd:.2f} cells; Schrodinger value with mass e: {ref:.2f}; miss {abs(sd-ref)/ref:.3%}", "PASS" if abs(sd-ref)/ref<0.02 else "FAIL")
ref2=math.sqrt(20**2+(4000/(2*math.tan(0.2)*20))**2); print(f"     (with mass tan e = {math.tan(0.2):.4f} instead of e: {ref2:.2f}; miss {abs(sd-ref2)/ref2:.3%})")
print("\nRULE 3 (three axes in order 1, 2, 3; no mass)")
from scipy.linalg import expm
def W(k,sign=-1): 
    E=[expm(sign*1j*k[i]*sig[i]) for i in range(3)]; return E[2]@E[1]@E[0]
rng=np.random.default_rng(4)
k=rng.normal(size=3); print(" F3a keeps the total:",np.allclose(W(k).conj().T@W(k),np.eye(2)))
for size in (0.1,0.01,0.001):
    miss=[]; hel=[]; helm=[]; corr=[]
    for _ in range(2000):
        k=rng.normal(size=3); k*=size/np.linalg.norm(k)
        w,v=np.linalg.eig(W(k)); j=int(np.argmin(np.angle(w))); om=-np.angle(w[j]); kn=np.linalg.norm(k)
        miss.append(abs(om-kn)/kn); vec=v[:,j]/np.linalg.norm(v[:,j])
        hel.append(float((vec.conj()@sum(k[i]/kn*sig[i] for i in range(3))@vec).real))
        corr.append((om-kn, -k[0]*k[1]*k[2]/kn))
        w2,v2=np.linalg.eig(W(k,+1)); j2=int(np.argmin(np.angle(w2))); vec2=v2[:,j2]/np.linalg.norm(v2[:,j2])
        helm.append(float((vec2.conj()@sum(k[i]/kn*sig[i] for i in range(3))@vec2).real))
    c=np.array(corr); slope=float(np.sum(c[:,0]*c[:,1])/np.sum(c[:,1]**2)); resid=float(np.max(np.abs(c[:,0]-c[:,1]))/np.max(np.abs(c[:,1])))
    print(f" |k| = {size}: F3b largest relative miss from |k|: {max(miss):.2e} (ratio to |k|: {max(miss)/size:.3f}); F3c spin along travel: {min(hel):+.4f} to {max(hel):+.4f}; other choice: {min(helm):+.4f} to {max(helm):+.4f}; F3d correction / (-k1k2k3/|k|) = {slope:.4f}, largest leftover {resid:.1e} of it")
print(" largest possible size of k1k2k3/|k|^3 over directions:", round(1/(3*math.sqrt(3)),4))
