import math, itertools
HZ = dict(u=1.23e-3, d=2.67e-3, s=53.16e-3, c=0.620, b=2.839, t=168.26)   # M_Z, GeV
PDG = dict(u=2.16, d=4.67, s=93.0, c=1270.0, b=4180.0, t=172760.0)         # MeV
BST = dict(u=2.168, d=4.6973, s=93.946, b=4146.17)
def Pi(m):
    Q = sum(m)/sum(map(math.sqrt, m))**2; return Q, math.degrees(math.atan(math.sqrt(3*Q-2)))
target = math.degrees(math.atan(math.sqrt(5)))
d = [HZ[k]*BST[k]/PDG[k] for k in 'dsb']; Qd, pd = Pi(d)
print('target arctan sqrt5 = %.3f   down: Q=%.4f Pi_d=%.3f' % (target, Qd, pd))
for (cn, c), (tn, t) in itertools.product((('c109', 1277.7), ('c158', 1269.0)), (('t040', 172750.), ('t157', 174000.))):
    u = [HZ['u']*BST['u']/PDG['u'], HZ['c']*c/PDG['c'], HZ['t']*t/PDG['t']]
    Qu, pu = Pi(u); g = pu + pd
    print('%s %s: Q_u=%.4f Pi_u=%.3f  gamma=%.3f  diff=%+.3f' % (cn, tn, Qu, pu, g, g - target))
