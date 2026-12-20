"""Runs PREREG_horn_modes_quadrature_flare_2026-12-20 exactly as frozen."""
import mpmath as mp, random
hbarc, rp, mprot = 197.3269804, 0.84075, 938.272
x = {"TE11": mp.besseljzero(1,1,1), "TM01": mp.besseljzero(0,1), "TE21": mp.besseljzero(2,1,1),
     "TE31": mp.besseljzero(3,1,1), "TM21": mp.besseljzero(2,1)}
x_pin = mp.besseljzero(1,1)  # TE01/TM11
E_f = (mprot**2 - (float(x_pin)*hbarc/rp)**2)**0.5
S = {"K+-":493.677,"K0":497.611,"eta":547.862,"omega":782.66,"K*+-":891.67,"K*0":895.55,"eta'":957.78,
     "a0(980)":980,"f0(980)":990,"phi":1019.461,"Lambda":1115.683,"Sigma+":1189.37,"Sigma0":1192.642,
     "Sigma-":1197.449,"f1(1285)":1281.9,"eta(1295)":1294}
def hit(E): return [n for n,m in S.items() if abs(m-E)/E <= 0.02]
print(f"E_flare = {E_f:.1f} MeV")
H = 0
for name, xv in x.items():
    E = ((float(xv)*hbarc/rp)**2 + E_f**2)**0.5; h = hit(E); H += bool(h)
    print(f"  {name}: {E:7.1f} MeV  hits: {', '.join(h) if h else '-'}")
print("observed hits H =", H, "of 5")
random.seed(20261220); N = 200000
c = sum(sum(bool(hit(random.uniform(400,1300))) for _ in range(5)) >= H for _ in range(N))
p = c/N
print(f"null P(hits >= {H}) = {p:.4f}  ->", "PASS (p < 0.01)" if p < 0.01 else "no evidence beyond chance")
