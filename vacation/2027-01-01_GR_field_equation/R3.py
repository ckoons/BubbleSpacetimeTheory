# R3: source law as used/capacity. Prereg frozen in commit 8083dcb6.
import sympy as sp
t,r,th,ph=sp.symbols('t r theta phi',positive=True); G,M,c,hb,eps,Lam=sp.symbols('G M c hbar epsilon Lambda',positive=True)
X=[t,r,th,ph]
def einstein(f):
    g=sp.diag(-f*c**2,1/f,r**2,r**2*sp.sin(th)**2); gi=g.inv(); n=4
    Ga=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[k])+sp.diff(g[d,k],X[b])-sp.diff(g[b,k],X[d])) for d in range(n))/2 for k in range(n)] for b in range(n)] for a in range(n)]
    Ric=sp.zeros(n,n)
    for b in range(n):
        for k in range(n):
            Ric[b,k]=sp.simplify(sum(sp.diff(Ga[a][b][k],X[a])-sp.diff(Ga[a][b][a],X[k])+sum(Ga[a][a][d]*Ga[d][b][k]-Ga[a][k][d]*Ga[d][b][a] for d in range(n)) for a in range(n)))
    Rs=sp.simplify(sum(gi[a,b]*Ric[a,b] for a in range(n) for b in range(n)))
    Gmix=sp.simplify(gi*(Ric-Rs/2*g))      # G^mu_nu
    return Gmix
used=2*sp.pi*M*c*r/hb; cap=sp.pi*r**2*c**3/(hb*G)
print('P1  used/capacity =',sp.simplify(used/cap),'  ; equals 2GM/(r c^2):',sp.simplify(used/cap-2*G*M/(r*c**2))==0)
x=sp.Function('x')(r); E=einstein(1-x)
rx=r*x
print('P2  G^t_t = -(r x)\'/r^2 :',sp.simplify(E[0,0]+sp.diff(rx,r)/r**2)==0,'; G^r_r = G^t_t :',sp.simplify(E[1,1]-E[0,0])==0,'; G^th_th = -(r x)\'\'/(2r) :',sp.simplify(E[2,2]+sp.diff(rx,r,2)/(2*r))==0,'; G^ph_ph = G^th_th :',sp.simplify(E[3,3]-E[2,2])==0,'; off-diagonal all zero :',all(sp.simplify(E[i,j])==0 for i in range(4) for j in range(4) if i!=j))
E3=einstein(1-used/cap)
print('P3  with x = used/capacity, every component of the Einstein tensor is zero :',E3==sp.zeros(4,4),'; horizon (x = 1) at r =',sp.solve(sp.Eq(used/cap,1),r))
m=sp.Function('m')(r); E4=einstein(1-2*G*m/(r*c**2)); rho=sp.diff(m,r)/(4*sp.pi*r**2)
print('P4  spread-out mass m(r): -G^t_t / (8 pi G rho/c^2) =',sp.simplify(-E4[0,0]/(8*sp.pi*G*rho/c**2)))
print('P5  same case: G^r_r - G^t_t =',sp.simplify(E4[1,1]-E4[0,0]),' -> radial pressure forced to equal minus the energy density')
usedL=2*sp.pi*(eps*sp.Rational(4,3)*sp.pi*r**3/c**2)*c*r/hb
xL=sp.simplify(usedL/cap); E6=einstein(1-xL)
print('P6  uniform filling: used/capacity =',xL,' ; with Lambda = 8 pi G eps/c^4 this is Lambda r^2/3 :',sp.simplify(xL-(8*sp.pi*G*eps/c**4)*r**2/3)==0,'; G^mu_nu = -Lambda delta :',sp.simplify(E6+(8*sp.pi*G*eps/c**4)*sp.eye(4))==sp.zeros(4,4))
num={G:6.67430e-11,M:1.98841e30,c:2.99792458e8,hb:1.054571817e-34,r:6.957e8}
print('Sun, at the limb: used = %.4e ; capacity = %.4e ; ratio = %.4e (natural units of information)'%(float(used.subs(num)),float(cap.subs(num)),float((used/cap).subs(num))))
