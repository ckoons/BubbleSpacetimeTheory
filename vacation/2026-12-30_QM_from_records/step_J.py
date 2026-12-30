import numpy as np
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
I2=np.eye(2); sing=np.array([0,1,-1,0],complex)/np.sqrt(2); Pn=np.outer(sing,sing.conj()); Pw=np.eye(4)-Pn
def rho(pol): return (I2+sum(pol[i]*s[i] for i in range(3)))/2
def weights(theta,beta):
    pe=np.array([0,0,1.0]); pv=np.array([np.sin(theta),0,np.cos(theta)])
    r=np.kron(rho(-beta*pe),rho(pv))            # electron against its motion (strength v/c); antineutrino along
    return np.trace(r@Pn).real, np.trace(r@Pw).real
print('J1  theta  v/c   null weight  (1+b cos)/4   written  (3-b cos)/4')
m=0
for beta in(1.0,0.7,0.3):
    for th in np.linspace(0,np.pi,7):
        n,w=weights(th,beta); m=max(m,abs(n-(1+beta*np.cos(th))/4),abs(w-(3-beta*np.cos(th))/4))
        if beta==1.0: print('    %5.0f  %.1f   %.4f       %.4f        %.4f   %.4f'%(np.degrees(th),beta,n,(1+beta*np.cos(th))/4,w,(3-beta*np.cos(th))/4))
print('J1 worst miss over all angles and speeds: %.1e'%m)
al=1/137.035999
for name,l in(('measured l = 1.2754',1.2754),('frozen 12-28 l = (4/pi)(1+alpha/pi) = %.5f'%((4/np.pi)*(1+al/np.pi)),(4/np.pi)*(1+al/np.pi))):
    beta=0.8; th=np.linspace(0,np.pi,181); c=np.cos(th)
    rate=np.array([weights(t,beta)[0]+l**2*weights(t,beta)[1] for t in th])
    A=np.vstack([np.ones_like(c),beta*c]).T; k,res,_,_=np.linalg.lstsq(A,rate,rcond=None)
    a=k[1]/k[0]; print('J2 %s: fitted a = %.5f ; (1-l^2)/(1+3l^2) = %.5f ; fit residual %.1e'%(name,a,(1-l*l)/(1+3*l*l),np.abs(A@k-rate).max()))
    print('    null route share of all decays %.4f ; back to back at v=c the null share is %.4f ; together %.4f'%(1/(1+3*l*l), weights(np.pi,1)[0]/(weights(np.pi,1)[0]+l*l*weights(np.pi,1)[1]), weights(0,1)[0]/(weights(0,1)[0]+l*l*weights(0,1)[1])))
    meas=[('aSPECT 2020',-0.10430,0.00084),('aCORN corrected 2024',-0.10859,(0.00125**2+0.00133**2)**0.5)]
    w=[1/e**2 for _,_,e in meas]; avg=sum(wi*v for wi,(_,v,_) in zip(w,meas))/sum(w); err=sum(w)**-0.5
    chi=sum(((v-avg)/e)**2 for _,v,e in meas); S=max(1,chi**0.5)
    for n_,v,e in meas: print('    vs %-22s %.5f +- %.5f : %.1f standard errors'%(n_,v,e,(a-v)/e))
    print('    vs weighted mean of the two %.5f +- %.5f (the two disagree by %.1f; error widened x%.1f = %.5f): %.1f plain, %.1f widened'%(avg,err,chi**0.5,S,err*S,(a-avg)/err,(a-avg)/(err*S)))
