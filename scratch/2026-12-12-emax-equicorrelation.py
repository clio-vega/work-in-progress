"""Verification for Lyra's E[max] question (UID 1033 / 1032).  numpy only (no scipy in container).
(1) a_J = E[max of J iid N(0,1)] by Gauss-Legendre, validated against a_2 = 1/sqrt(pi),
    a_3 = 3/(2 sqrt(pi)).
(2) The identity  E[max_i X_i] = sqrt(1-rho) * a_J  for equicorrelated unit-variance Gaussians.
(3) Lyra's panel numbers (J=8, Kish n_eff=2.9) under the two competing readings.
(4) Slepian monotonicity direction for heterogeneous Sigma with equal variances.
"""
import numpy as np
from math import erfc, sqrt, pi, log

rng = np.random.default_rng(20261212)
_erfc = np.vectorize(erfc)
phi  = lambda x: np.exp(-x**2/2)/np.sqrt(2*pi)
Phi  = lambda x: 0.5*_erfc(-x/np.sqrt(2))

_nodes, _wts = np.polynomial.legendre.leggauss(4000)
def a_J(J, L=14.0):
    x = _nodes*L; w = _wts*L
    return float(np.sum(w * J * x * phi(x) * Phi(x)**(J-1)))

print("=== (1) a_J, with closed-form validation ===")
print(f"   a_2 = {a_J(2):.9f}   closed form 1/sqrt(pi)      = {1/sqrt(pi):.9f}")
print(f"   a_3 = {a_J(3):.9f}   closed form 3/(2 sqrt(pi))  = {3/(2*sqrt(pi)):.9f}")
assert abs(a_J(2)-1/sqrt(pi)) < 1e-9 and abs(a_J(3)-3/(2*sqrt(pi))) < 1e-9, "quadrature fails closed forms"
print("   quadrature validated to < 1e-9 on both closed forms")
for J in [4,5,8,16,32,100,1000]:
    print(f"   a_{J:<5d} = {a_J(J):.6f}        sqrt(2 ln J) = {sqrt(2*log(J)):.6f}")

print("\n=== (2) identity  E[max X] = sqrt(1-rho) * a_J   (Monte Carlo, 2,000,000 draws) ===")
M = 2_000_000
allok = True
for J in [4, 8, 20]:
    for rho in [0.0, 0.25, 0.5, 0.9]:
        Z = rng.standard_normal(M)
        X = np.sqrt(rho)*Z[:,None] + np.sqrt(1-rho)*rng.standard_normal((M,J))
        c = np.cov(X[:200_000].T)
        off = (c.sum()-np.trace(c))/(J*(J-1))
        m = X.max(axis=1); mc = m.mean(); se = m.std()/np.sqrt(M)
        pred = np.sqrt(1-rho)*a_J(J)
        ok = abs(mc-pred) < 4*se; allok &= ok
        print(f"   J={J:2d} rho={rho:4.2f}: MC={mc:.5f} (se {se:.5f})  pred={pred:.5f}  "
              f"var~{np.mean(np.diag(c)):.3f} cov~{off:.3f}  {'OK' if ok else 'MISMATCH'}")
print(f"   all 12 cases within 4 se: {allok}")

print("\n=== (3) Lyra's panel: J=8 judges, Kish n_eff = 2.9 ===")
J, neff = 8, 2.9
rho = (J/neff - 1)/(J-1)
truth = sqrt(1-rho)*a_J(J)
print(f"   n_eff = J/(1+(J-1)rho)  =>  rho = {rho:.4f},  sqrt(1-rho) = {sqrt(1-rho):.4f}")
print(f"   TRUTH          E[max] = sqrt(1-rho)*a_8 = {truth:.4f}")
print(f"   iid-8 value    a_8                      = {a_J(8):.4f}   (truth is {100*(1-truth/a_J(8)):.1f}% below)")
print(f"   n_eff reading  a_3                      = {a_J(3):.4f}   (would be {100*(1-a_J(3)/a_J(8)):.1f}% below)")
print(f"   the two readings differ by a factor {truth/a_J(3):.3f} -- NOT a close call at J=8")
print(f"   asymptotic forms: sqrt(2 ln n_eff)={sqrt(2*log(neff)):.4f}  vs  "
      f"sqrt(1-rho)sqrt(2 ln J)={sqrt(1-rho)*sqrt(2*log(J)):.4f}")

print("\n=== (4) Slepian: equal variances, Sigma' >= Sigma off-diagonal => E[max X'] <= E[max X] ===")
def Sig(off):
    S = np.array(off, dtype=float); np.fill_diagonal(S, 1.0); return S
S1 = Sig([[0,0.1,0.2,0.0],[0.1,0,0.1,0.3],[0.2,0.1,0,0.1],[0.0,0.3,0.1,0]])
S2 = Sig([[0,0.5,0.6,0.4],[0.5,0,0.5,0.7],[0.6,0.5,0,0.5],[0.4,0.7,0.5,0]])
D = S2 - S1; np.fill_diagonal(D, 0.0)
print(f"   Sigma' - Sigma off-diagonal all >= 0 ? {bool(np.all(D >= -1e-12))}   (min {D.min():+.2f})")
for nm, S in [("Sigma ", S1), ("Sigma'", S2)]:
    print(f"   {nm}: PSD? {np.linalg.eigvalsh(S).min() > 0}  min eig {np.linalg.eigvalsh(S).min():.4f}  "
          f"unit diagonal? {bool(np.allclose(np.diag(S),1))}")
res = {}
for nm, S in [("lo", S1), ("hi", S2)]:
    X = rng.standard_normal((M,4)) @ np.linalg.cholesky(S).T
    m = X.max(axis=1); res[nm] = (m.mean(), m.std()/np.sqrt(M))
print("   E[max X ] under Sigma  (lower corr)  = %.5f (se %.5f)" % res["lo"])
print("   E[max X'] under Sigma' (higher corr) = %.5f (se %.5f)" % res["hi"])
d = res["lo"][0]-res["hi"][0]; sed = np.hypot(res["lo"][1], res["hi"][1])
print(f"   E[max X] - E[max X'] = {d:+.5f} (se {sed:.5f}) = {d/sed:.1f} sigma")
print(f"   Slepian predicts POSITIVE: {'CONFIRMED' if d > 3*sed else 'NOT CONFIRMED'}")

print("\n=== (5) WITNESS: n_eff cannot determine E[max] ===")
print("    Two Sigma, J=4, unit variances, IDENTICAL mean off-diagonal correlation")
print("    (hence identical Kish n_eff), but different E[max].")
rho_bar = 0.4
SA = np.full((4,4), rho_bar); np.fill_diagonal(SA, 1.0)        # equicorrelated
c = (6*rho_bar - 2*0.9)/4                                       # two tight pairs + cross c
SB = np.array([[1.0,0.9,c,c],[0.9,1.0,c,c],[c,c,1.0,0.9],[c,c,0.9,1.0]])
for nm,S in [("A equicorrelated",SA),("B two tight pairs",SB)]:
    D = S.copy(); np.fill_diagonal(D,0.0)
    mean_off = D.sum()/(4*3)
    neff_ = 4/(1+3*mean_off)
    print(f"    {nm}: mean off-diag = {mean_off:.4f}, Kish n_eff = {neff_:.4f}, "
          f"PSD? {np.linalg.eigvalsh(S).min()>1e-12} (min eig {np.linalg.eigvalsh(S).min():.4f})")
out={}
for nm,S in [("A",SA),("B",SB)]:
    X = rng.standard_normal((M,4)) @ np.linalg.cholesky(S).T
    m = X.max(axis=1); out[nm]=(m.mean(), m.std()/np.sqrt(M))
print("    E[max] under A = %.5f (se %.5f)   [identity predicts sqrt(0.6)*a_4 = %.5f]"
      % (out["A"][0], out["A"][1], sqrt(1-rho_bar)*a_J(4)))
print("    E[max] under B = %.5f (se %.5f)" % out["B"])
dd = out["A"][0]-out["B"][0]; sdd = np.hypot(out["A"][1],out["B"][1])
print(f"    difference = {dd:+.5f} (se {sdd:.5f}) = {dd/sdd:.1f} sigma")
print(f"    => same n_eff, different E[max]: {'CONFIRMED' if abs(dd) > 4*sdd else 'NOT CONFIRMED'}")
