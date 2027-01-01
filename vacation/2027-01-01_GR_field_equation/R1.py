# R1: symbolic check of the March note's Sec. 3.2 formulas. Prereg frozen in commit 7d6b7fc9.
import sympy as sp
x,y,th=sp.symbols('x y theta'); X=[x,y,th]
s=sp.Function('s')(x,y); A1=sp.Function('A1')(x,y); A2=sp.Function('A2')(x,y); r=sp.Function('r')(x,y)
A=[A1,A2]; e=sp.exp(2*s)
g=sp.Matrix([[e+r**2*A1**2, r**2*A1*A2, r**2*A1],[r**2*A1*A2, e+r**2*A2**2, r**2*A2],[r**2*A1, r**2*A2, r**2]])
gi=sp.simplify(g.inv())
def ricci(g,gi,X):
    n=len(X)
    G=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(n))/2 for c in range(n)] for b in range(n)] for a in range(n)]
    R=sp.zeros(n,n)
    for b in range(n):
        for c in range(n):
            R[b,c]=sum(sp.diff(G[a][b][c],X[a])-sp.diff(G[a][b][a],X[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(n)) for a in range(n))
    return R,G
R,_=ricci(g,gi,X); R=R.applyfunc(sp.simplify)
# base (2D) quantities
g2=sp.Matrix([[e,0],[0,e]]); g2i=g2.inv(); R2,G2=ricci(g2,g2i,[x,y]); R2=R2.applyfunc(sp.simplify)
F12=sp.diff(A2,x)-sp.diff(A1,y); F=sp.Matrix([[0,F12],[-F12,0]])
FF=sp.Matrix(2,2,lambda a,b: sum(F[a,c]*g2i[c,d]*F[b,d] for c in range(2) for d in range(2)))      # F_ac F_b^c
F2=sum(F[a,b]*g2i[a,c]*g2i[b,d]*F[c,d] for a in range(2) for b in range(2) for c in range(2) for d in range(2))   # F_ab F^ab
def hess(f): return sp.Matrix(2,2,lambda a,b: sp.diff(f,X[a],X[b])-sum(G2[c][a][b]*sp.diff(f,X[c]) for c in range(2)))
Hr=hess(r); Hl=hess(sp.log(r)); box_r=sum(g2i[a,b]*Hr[a,b] for a in range(2) for b in range(2))
# horizontal components of the total Ricci tensor
RH=sp.Matrix(2,2,lambda a,b: R[a,b]-A[a]*R[b,2]-A[b]*R[a,2]+A[a]*A[b]*R[2,2])
z=lambda M: sp.simplify(M)==sp.zeros(*M.shape) if hasattr(M,'shape') else sp.simplify(M)==0
note_i=R2-(r**2/2)*FF+Hl
std_i =R2-(r**2/2)*FF-Hr/r
note_ii=-(r**2/4)*F2-r*box_r
std_ii = (r**4/4)*F2-r*box_r
print('(i)  note formula  R_ab = R_ab(base) - (r^2/2) F F + grad grad ln r      : exact? ',z(RH-note_i))
print('(i)  expected form R_ab = R_ab(base) - (r^2/2) F F - (1/r) grad grad r   : exact? ',z(RH-std_i))
print('(ii) note formula  R_thth = -(r^2/4) F^2 - r Box r                        : exact? ',z(R[2,2]-note_ii))
print('(ii) expected form R_thth = +(r^4/4) F^2 - r Box r                        : exact? ',z(R[2,2]-std_ii))
print('     what is left over for (i) with the note formula :',sp.simplify((RH-note_i)[0,0]).subs({A1:0,A2:0}))
print('     what is left over for (ii) with the note formula:',sp.factor(sp.simplify(R[2,2]-note_ii)))
print('P3a  F_ac F_b^c = (1/2) F^2 g_ab                                          : exact? ',z(FF-F2/2*g2))
Rs=sum(g2i[a,b]*R2[a,b] for a in range(2) for b in range(2))
print('P3b  R_ab(base) = (R/2) g_ab                                              : exact? ',z(R2-Rs/2*g2))
tl=RH-sum(g2i[a,b]*RH[a,b] for a in range(2) for b in range(2))/2*g2
tl_r=(-Hr/r); tl_r=tl_r-sum(g2i[a,b]*tl_r[a,b] for a in range(2) for b in range(2))/2*g2
print('P3c  the part of R_ab(total) that is not a multiple of g_ab comes only from r: exact? ',z(tl-tl_r))
print('P4   independent components of F on a 2D base:',len({sp.simplify(abs(F[a,b])) for a in range(2) for b in range(a+1,2)}))
print('     mixed components R_a-theta (horizontal): zero when r is constant and F is constant?  general value:',sp.simplify((R[0,2]-A1*R[2,2]).subs({s:0})) )
