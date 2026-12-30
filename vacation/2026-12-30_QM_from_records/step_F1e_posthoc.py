# AFTER THE FACT (not frozen): F1e missed its 2% line at e = 0.2, width 20 (packet too fast, e not small).
# Does the miss shrink as the packet is made slower and the mixing angle smaller?
import numpy as np, math
def run(e,s0,t,N):
    ks=2*np.pi*np.fft.fftfreq(N); xs=np.arange(N)-N//2
    gk=np.fft.fft(np.fft.ifftshift(np.exp(-(xs**2)/(4*s0**2))))
    c,s=math.cos(e),math.sin(e)
    om=np.arccos(np.clip(c*np.cos(ks),-1,1))                       # forward branch: phase e^{-i om}
    # eigenvector of S C for eigenvalue e^{-i om}: solve analytically, first component real
    a=c*np.exp(-1j*ks)-np.exp(-1j*om); b=1j*s*np.exp(-1j*ks)
    v0=np.ones(N,complex); v1=-a/b; nrm=np.sqrt(np.abs(v0)**2+np.abs(v1)**2)
    out=np.array([gk*v0/nrm*np.exp(-1j*om*t), gk*v1/nrm*np.exp(-1j*om*t)])
    ps=np.fft.fftshift(np.fft.ifft(out,axis=1),axes=1); d=np.sum(np.abs(ps)**2,axis=0); d/=d.sum()
    m=float(np.sum(xs*d)); return math.sqrt(float(np.sum((xs-m)**2*d)))
for e,s0,t,N in ((0.2,20,4000,2**15),(0.1,80,16000,2**16),(0.05,400,40000,2**18),(0.02,1000,200000,2**20)):
    sd=run(e,s0,t,N); ref=math.sqrt(s0**2+(t/(2*e*s0))**2)
    print(f"e = {e}, width {s0}, {t} ticks: speed spread {1/(2*s0*e):.3f} of light; width {sd:.2f}, Schrodinger {ref:.2f}, miss {abs(sd-ref)/ref:.3%}")
