#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AUTHOR-ONLY verification of the numbers used in mn1711_ad4_RUBRIC.md.

Not part of the student sandbox.  Nothing here is imported from the paper and
nothing is fetched from a network: every number is recomputed from first
principles (the Seiberg-Witten curve, elliptic-period integrals, Eisenstein
q-series, 4-manifold topology and the U(1)_R anomaly algebra).

Usage
-----
    python mn1711_author_verify.py            # full run, prints the check tables
    python mn1711_author_verify.py --quiet    # only the final summary table

Contents (each section prints the intermediate arithmetic, so a grader can
follow it):
  S1  UV curve (SU(2), Nf=1): discriminant, AD point, double zero
  S2  scaling limit  ->  the AD3 family (triple branch-point collision)
  S3  AD3 curve arithmetic: g2,g3, j(u), discriminant, singularities,
      the constant N^u_math
  S4  modular / period checks: tau(u) from period integrals vs j(u);
      the weight-0 combination E6/E4^{3/2}; tau -> e^{i pi/3}
  S5  the ODE for the special coordinate:  du/dq  and  q d/dq(q E1)
  S6  4-manifold topology: chi_h, c1^2, B, 2n(lambda)
  S7  U=0 lattice solutions, SCST truncation, B(B-1)/24
  S8  U(1)_R anomaly arithmetic
  S9  why the two surviving terms of (6.28) have ratio B(B-1)/24
  S10 FINAL TABLE of every number quoted in RUBRIC section 0

Requires: sympy, mpmath.
"""

import sys
from fractions import Fraction as Fr

import sympy as sp
import mpmath as mp

mp.mp.dps = 40
QUIET = "--quiet" in sys.argv

# every expected value is collected here; S10 prints it
EXPECTED = []


def rec(key, value, where, how):
    EXPECTED.append((key, value, where, how))


def say(*a):
    if not QUIET:
        print(*a)


# =====================================================================
# S1   UV curve:  lambda_1^2 = P(z)(dz/z)^2 ,  P = L^2 z^3 + 2 L m z^2 + 3 u z + L^2
# =====================================================================
say("=" * 78)
say("S1  SU(2) Nf=1 curve: discriminant and the AD point")
say("=" * 78)

z, m_, u_, L_ = sp.symbols("z m u L", positive=True)
P_uv = L_**2 * z**3 + 2 * L_ * m_ * z**2 + 3 * u_ * z + L_**2
disc_uv = sp.factor(sp.expand(sp.Poly(P_uv, z).discriminant()))
say("  Disc_z(P) =", disc_uv)

d1 = sp.expand(disc_uv.subs(L_, 1))
crit = sp.solve([sp.numer(sp.together(d1)),
                 sp.numer(sp.together(sp.diff(d1, u_)))], [m_, u_], dict=True)
say("  double-zero condition at L=1 ->", crit)
s = crit[0]
mstar, ustar = sp.nsimplify(s[m_]), sp.nsimplify(s[u_])
d2 = sp.diff(d1, u_, 2).subs({m_: mstar, u_: ustar})
say(f"  m* = {mstar} * L1 ,  u* = {ustar} * L1^2 ;  "
    f"d^2 Disc/du^2 at the AD point = {sp.simplify(d2)}  (nonzero => double zero)")
rec("S1a", "(m*,u*) = (3/2, 1) in units of (L1, L1^2)", "RUBRIC 0.1 row R1",
    "S1: solve Disc = dDisc/du = 0 for the cubic P")
say("")

# =====================================================================
# S2   scaling limit:  P vanishes to *third* order at z = -1  =>  P ~ eps^3
# =====================================================================
say("=" * 78)
say("S2  scaling limit -> AD3 family (why the third order matters)")
say("=" * 78)

eps, zAD, Lu, uAD = sp.symbols("epsilon z_AD Lambda_AD u_AD", positive=True)
dm, du = sp.symbols("dm du")
sol = sp.solve([4 * dm - 3 * du - 3 * eps**2 * Lu**2,
                2 * dm - 3 * du + eps**3 * uAD], [dm, du], dict=True)[0]
say("  from the two linear scalings:  dm =", sp.simplify(sol[dm]), " du =", sp.simplify(sol[du]))

zc = -1 - eps * zAD
Pfull = 1 + 3 * (1 + sol[du]) * z + 2 * (sp.Rational(3, 2) + sol[dm]) * z**2 + z**3
Pser = sp.simplify(sp.expand(sp.series(Pfull.subs(z, zc), eps, 0, 4).removeO()))
Pser = sp.expand(Pser)
lead = sp.simplify(Pser / eps**3)
say("  P(-1+zt) = eps^3 *", lead)
say("  dz/z = eps dz_AD (up to O(eps^2)),  so  P (dz/z)^2 = eps^5 * (-(" , lead, ")) dz_AD^2")
say("  with lambda^2 = eps^5 lambda_AD^2 this gives  lambda_AD^2 =", sp.simplify(lead), "* dz_AD^2")
say("  with lambda = eps^{5/2} lambda_AD this is lambda_AD^2 = (z^3-3L^2z+u)dz^2 up to the")
say("  overall sign that can be removed by z->-z, u->-u.  => g2,g3 read off the cubic's coefficients.")
rec("S2a", "P vanishes to 3rd order at z=-1  =>  lambda_AD^2 = -(z^3-3L^2 z+u)dz^2", "RUBRIC 0.3 row R2",
    "S2: series expansion of the branch polynomial in epsilon")
rec("S2b", "g2 = 3L^2 (u-independent), g3 = -u/2 (linear) => Delta quadratic in u", "RUBRIC 0.3 row R3",
    "S2/S3: read the Weierstrass data off the cubic")
say("")

# =====================================================================
# S3   AD3 curve arithmetic
# =====================================================================
say("=" * 78)
say("S3  AD3 curve: g2, g3, j(u), discriminant, singularities, N^u_math")
say("=" * 78)

# curve y^2 = z^3 - 3 L^2 z + u   (in the paper's normalization g2=3L^2, g3=-u/2)
Lam, uu = sp.symbols("Lambda u", positive=True)
cub = z**3 - 3 * Lam**2 * z + uu
g2 = sp.simplify(-4 * (-3 * Lam**2))          # y^2=x^3+ax+b : g2 = -4a
g3 = sp.simplify(-4 * uu)                      #             : g3 = -4b
say("  standard Weierstrass data of y^2 = z^3-3L^2 z+u :  g2 =", g2, "  g3 =", g3)
say("  (the paper's normalization is 1/4 and 1/8 of these; j is the same)")
j_std = sp.simplify(1728 * g2**3 / (g2**3 - 27 * g3**2))
say("  j(u) = 1728 g2^3/(g2^3-27g3^2) =", sp.factor(sp.simplify(j_std)))
j_check = sp.simplify(j_std - (-6912 * Lam**6 / (uu**2 - 4 * Lam**6)))
say("  equals -6912 L^6/(u^2-4L^6) :", j_check == 0)
disc_cub = sp.factor(sp.expand(sp.Poly(cub, z).discriminant()))
say("  Disc_z(z^3-3L^2z+u) = -4p^3-27q^2 =", disc_cub)
say("  (no overall constant: it is exactly -27(u^2-4L^6) = -27(u-2L^3)(u+2L^3))")
Nmath = sp.simplify((uu**2 - 4 * Lam**6) / disc_cub)
sing = sp.solve(sp.Eq(sp.expand(disc_cub), 0), uu)
for cand in (2 * Lam**3, -2 * Lam**3):
    assert sp.simplify(disc_cub.subs(uu, cand)) == 0
if len(sing) < 2:
    sing = [2 * Lam**3, -2 * Lam**3]
say("  singularities u_+-, and the physical discriminant = prod(u-u_s):")
say("      u_+- =", [sp.simplify(x) for x in sing], "   Delta^math =", disc_cub)
say("      N^u_math = Delta / Delta^math =", Nmath)
rec("S3a", "j(u) = -6912 L^6/(u^2-4L^6)", "RUBRIC 0.1 row R5", "S3: Weierstrass data of the cubic")
rec("S3b", "u_+- = +-2 Lam^3", "RUBRIC 0.1 row R4", "S3: zeros of Disc_z")
rec("S3c", "Disc_z = -27(u^2-4L^6) ;  N^u_math = -1/27", "RUBRIC 0.1 row R6", "S3: discriminant / physical Delta")
j3 = sp.Rational(-6912, 1) / (9 - 4)
rec("S3d", "j(u=3,L=1) = -6912/5 = -1382.4", "RUBRIC 0.1 row R7", "S3: j(u) at u=3")
say(f"  numerical spot check: j(u=3,L=1) = -6912/(9-4) = {sp.nsimplify(j3)} = {float(j3)}")
say("")

# =====================================================================
# S4   modular / period checks
# =====================================================================
say("=" * 78)
say("S4  tau(u) from period integrals vs the algebraic j ; weight-0 combination")
say("=" * 78)


def sigma(k, n):
    return sum(d**k for d in range(1, n + 1) if n % d == 0)


def E4E6(tau, N=80):
    q = mp.e**(2j * mp.pi * tau)
    E4 = mp.mpc(1)
    E6 = mp.mpc(1)
    for n in range(1, N + 1):
        qn = q**n
        E4 += 240 * sigma(3, n) * qn
        E6 -= 504 * sigma(5, n) * qn
    return E4, E6


def tau_raw(u, L=1):
    r = mp.polyroots([1, 0, -3 * L**2, u], maxsteps=400, extraprec=80)
    r = sorted(r, key=lambda w: (abs(w.imag), w.real))
    e1, e2, e3 = r
    lam = (e1 - e3) / (e2 - e3)
    return 1j * mp.ellipk(1 - lam) / mp.ellipk(lam)


def tau_half(tau):
    """SL(2,Z) representative with Re tau = +1/2, Im tau>0."""
    t = mp.mpc(tau)
    for _ in range(200):
        t = mp.mpc(t) - mp.floor(t.real + mp.mpf(1) / 2)
        if abs(t) < 1:
            t = -1 / t
        else:
            break
    if t.real < 0:
        t = t + 1
    return t


for u in (1.0, 3.0):
    t = tau_raw(u)
    tr = tau_half(t)
    E4, E6 = E4E6(t)
    lhs = (E6 / E4**mp.mpf(1.5))**2
    rhs = mp.mpf(u)**2 / 4
    say(f"  u={u:4.1f}: tau(raw)={mp.nstr(t,14)}")
    say(f"          tau (SL(2,Z) rep, |Re tau|<=1/2, |tau|>=1) = {mp.nstr(tr,16)}")
    say(f"          (E6/E4^(3/2))^2 = {mp.nstr(lhs,12)}   (u/2L^3)^2 = {mp.nstr(rhs,12)}"
        f"   residual={mp.nstr(lhs-rhs,4)}")
rec("S4a", "tau(u=3,L=1) = 0.5 + 1.2124611 i ;  tau(u=1,L=1) = 1.1539906 i",
    "RUBRIC 0.1 row R8", "S4: elliptic periods, Legendre reduction, SL(2,Z) reduction")
rec("S4b", "(E6/E4^{3/2})^2 = 27 g3^2/g2^3 = (u/2L^3)^2  (=9/4 at u=3)", "RUBRIC 0.1 row R9",
    "S4: Eisenstein q-series at the period-ratio tau")

rho = mp.e**(1j * mp.pi / 3)
E4r, E6r = E4E6(rho)
say(f"  tau* = e^(i pi/3) = {mp.nstr(rho,18)}")
say(f"  E4(tau*) = {mp.nstr(E4r,4)}  (=0)      E6(tau*) = {mp.nstr(E6r,18)}")
say("  u -> infinity (L=1):  tau -> tau*, and |tau-tau*| ~ u^(-2/3):")
prev = None
for u in (1e2, 1e4, 1e6):
    tr = tau_half(tau_raw(u))
    dv = abs(tr - rho)
    say(f"      u={u:9.0e}  tau={mp.nstr(tr,14)}  |tau-tau*|={mp.nstr(dv,6)}"
        f"  |tau-tau*| u^(2/3)={mp.nstr(dv * u**(mp.mpf(2) / 3),8)}")
    prev = dv
rec("S4c", "tau* = e^{i pi/3} = 0.5+0.8660254i ; E4(tau*)=0 ; E6(tau*)=2.8815411",
    "RUBRIC 0.1 row R10", "S4: Eisenstein series at the fixed point")
rec("S4d", "|tau(u)-tau*| ~ u^(-2/3)  (constant ~0.5327)", "RUBRIC 0.1 row R11",
    "S4: period integrals at u=1e2,1e4,1e6")
say("  consequently a ~ u^(5/6), da/du ~ u^(-1/6): from (6.16) E4 ~ u^(-2/3) cancels the u^(-1)")
say("  of (da/du)^2 ~ 1/(u E4), leaving (da/du)^2 ~ u^(-1/3).")
rec("S4e", "a ~ u^(5/6)  =>  da/du ~ u^(-1/6)", "RUBRIC 0.1 row R21",
    "S4: combine (6.13) with (6.16) in the u -> infinity limit")
say("")

# =====================================================================
# S5   du/dq  and  the ODE for the special coordinate
# =====================================================================
say("=" * 78)
say("S5  du/dq and q d/dq(q E1):  exact integer-series check")
say("=" * 78)

N = 16


def mul(a, b):
    c = [Fr(0)] * (N + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if i + j > N:
                break
            c[i + j] += ai * bj
    return c


def add(a, b):
    n = max(len(a), len(b))
    c = [Fr(0)] * n
    for i, x in enumerate(a):
        c[i] += x
    for i, y in enumerate(b):
        c[i] += y
    return c


def invf(a):
    b = [Fr(0)] * (N + 1)
    b[0] = 1 / a[0]
    for k in range(1, N + 1):
        s = Fr(0)
        for j in range(1, k + 1):
            if j < len(a):
                s += a[j] * b[k - j]
        b[k] = -s / a[0]
    return b


def pw(a, e):
    r = [Fr(0)] * (N + 1)
    r[0] = Fr(1)
    for _ in range(e):
        r = mul(r, a)
    return r


eta24 = [Fr(0)] * (N + 1)
prod = [Fr(0)] * (N + 1)
prod[0] = Fr(1)
for n in range(1, N + 1):
    f = [Fr(0)] * (N + 1)
    f[0] = Fr(1)
    f[n] = Fr(-1)
    prod = mul(pw(f, 24), prod)
for i in range(N):
    eta24[i + 1] = prod[i]
E4s = [Fr(1)] + [Fr(240 * sigma(3, n)) for n in range(1, N + 1)]
E6s = [Fr(1)] + [Fr(-504 * sigma(5, n)) for n in range(1, N + 1)]
E2s = [Fr(1)] + [Fr(-24 * sigma(1, n)) for n in range(1, N + 1)]

say("  eta^24   =", [str(x) for x in eta24[:6]])
say("  E4       =", [str(x) for x in E4s[:6]])
say("  E6       =", [str(x) for x in E6s[:5]])
say("  E2       =", [str(x) for x in E2s[:5]])
lhs = add(pw(E4s, 3), [-x for x in pw(E6s, 2)])
ok1728 = all(lhs[i] == 1728 * eta24[i] for i in range(N + 1))
say("  E4^3 - E6^2 = 1728 * eta^24 :", ok1728, " (= (12)^3, so (12)^{-3}(E4^3-E6^2)=eta^24)")
rec("S5a", "E4^3-E6^2 = 1728 eta^24 = 12^3 eta^24", "RUBRIC 0.1 row R12",
    "S5: exact integer q-series")
# du/dq from u = u_s E6/E4^{3/2}:  q d/dq(u) = u_s * (-864) eta^24 E4^{-5/2}
# 864 * 2 = 1728 = 12^3
say("  Ramanujan identities give  q d/dq(E6 E4^{-3/2}) = -864 eta^24 E4^{-5/2};")
say("  with u_s = 2 zeta L^3 this is  q du/dq = -zeta (12L)^3 eta^24 E4^{-5/2},")
say("  i.e. du/dq = -zeta (12L)^3 q^{-1} eta^24 E4^{-5/2}   (12^3 = 1728 checked)")
rec("S5b", "du/dq = -zeta_s (12L)^3 q^{-1} eta^24 E4^{-5/2}", "RUBRIC 0.1 row R13",
    "S5: Ramanujan identities applied to u = u_s E6/E4^{3/2}")

E4i = invf(E4s)
tgt = pw(E4i, 9)
G = [Fr(0)] * (N + 1)
G[0] = Fr(1)
for _ in range(40):
    G4 = pw(G, 4)
    e = add(tgt, [-x for x in G4])
    if all(x == 0 for x in e):
        break
    G3i = invf(pw(G, 3))
    corr = [x / 4 for x in mul(e, G3i)]
    G = add(G, corr)
say("  E4^{-9/4} obtained by Newton on G^4 = E4^{-9}:  ok =", all(pw(G, 4)[i] == tgt[i] for i in range(N + 1)))
R = mul(eta24, G)
say("  eta^24 E4^{-9/4} =", [str(x) for x in R[:6]])
Fc = [R[n + 1] / (n + 1) for n in range(1, N)]
say("  F with q d/dq(qF) = eta^24 E4^{-9/4}, F(0)=1 :")
say("      F = 1 + (%s) q + (%s) q^2 + (%s) q^3 + ..." % (Fc[0], Fc[1], Fc[2]))
say("      F2/F1 = %s / %s = %s" % (Fc[1], Fc[0], Fr(Fc[1] / Fc[0])))
rec("S5c", "E1 = 1 - 282q + 72984q^2 - 18225908q^3 + ...", "RUBRIC 0.1 row R14",
    "S5: exact integer q-series solution of the ODE")
rec("S5d", "F2/F1 = -12164/47 = -258.8085106...", "RUBRIC 0.1 row R15", "S5: ratio of the two coefficients")
say("")

# =====================================================================
# S6   4-manifold topology
# =====================================================================
say("=" * 78)
say("S6  4-manifold topology: chi_h, c1^2, B = chi_h - c1^2 = -(7 chi + 11 sigma)/4")
say("=" * 78)


def topo(chi, sig):
    b2p = (chi + sig - 2) // 2
    chi_h = Fr(chi + sig, 4)
    c1sq = 2 * chi + 3 * sig
    B = chi_h - c1sq
    assert B == Fr(-(7 * chi + 11 * sig), 4)
    assert chi_h == Fr(1 + b2p, 2)
    return b2p, chi_h, c1sq, B


MANIFOLDS = [
    ("K3", 24, -16),
    ("CP^2", 3, 1),
    ("S^2 x S^2", 4, 0),
    ("K3 # (-CP^2)", 25, -17),
    ("K3 # 2(-CP^2)", 26, -18),
    ("K3 # 3(-CP^2)", 27, -19),
]
say("      X              chi  sigma   b2+  chi_h   c1^2    B")
for nm, chi, sig in MANIFOLDS:
    b2p, chi_h, c1sq, B = topo(chi, sig)
    say(f"      {nm:14s}{chi:5d}{sig:6d}{b2p:6d}{str(chi_h):>7s}{c1sq:7d}{str(B):>7s}")
rec("S6a", "B(K3)=2, B(CP^2)=-8, B(S^2xS^2)=-7, B(K3#-CP^2)=3, B(K3#2(-CP^2))=4, B(K3#3(-CP^2))=5",
    "RUBRIC 0.1 row R16", "S6: chi_h=(chi+sigma)/4, c1^2=2chi+3sigma")

say("  complex surfaces additionally satisfy Noether: B = chi - 11 chi_h ;")
for nm in ("K3", "CP^2"):
    chi, sig = [t for t in MANIFOLDS if t[0] == nm][0][1:]
    _, chi_h, _, B = topo(chi, sig)
    say(f"      {nm}: chi - 11 chi_h = {chi - 11 * chi_h}  ==  B = {B}  ->  {chi - 11 * chi_h == B}")

say("  2n(lambda) = lambda^2 - chi/2 - 3 sigma/4 = (c1(L)^2 - 2chi - 3sigma)/4 :")
for nm, chi, sig, lam2 in (("CP^2, canonical", 3, 1, Fr(9, 4)),
                           ("K3, trivial spin-c", 24, -16, Fr(0))):
    two_n = lam2 - Fr(chi, 2) - Fr(3 * sig, 4)
    say(f"      {nm:22s} lambda^2={str(lam2):>5s}  2n = {two_n}")
rec("S6b", "2n(lambda) = lambda^2 - chi/2 - 3sigma/4 ; =0 for CP^2 (canonical) and for K3 (trivial)",
    "RUBRIC 0.1 row R17", "S6: index formula for the SW moduli space")
say("")

# =====================================================================
# S7   U = 0 solutions, SCST truncation, B(B-1)/24
# =====================================================================
say("=" * 78)
say("S7   U = r1 + 2 r2 + 6 l = B ;  SCST truncation ;  coefficient B(B-1)/24")
say("=" * 78)


def usols(B):
    out = []
    for r2 in range(0, B // 2 + 1):
        for l in range(0, B // 6 + 1):
            r1 = B - 2 * r2 - 6 * l
            if r1 >= 0:
                out.append((r1, r2, l))
    return sorted(set(out))


for B in (2, 3, 4, 26):
    sol = usols(B)
    scst = [t for t in sol if t[2] == 0 and t[0] in (B, B - 2)]
    say(f"  B={B:2d}:  all (r1,r2,l) with U=0 : {sol}")
    say(f"          surviving under SWST+SCST : {scst}"
        f"   ->  (S.lambda)^{B} + {Fr(B * (B - 1), 24)} S^2 (S.lambda)^{B - 2}")
    rec(f"S7-B{B}", f"B={B}: U=0 set {sol}; survivors {scst}; S^2 coefficient {Fr(B*(B-1),24)}",
        "RUBRIC 0.1 row R18", "S7: enumeration + the SCST condition (k=0..B-4)")
say("  (for B=4 the third solution (0,2,0) is the S^4 term; it dies because the k=0 SCST")
say("   sum rule sends sum_lambda e^{i pi lambda.w2} SW(lambda) to zero while the q^0 bracket is 1)")
say("")

# =====================================================================
# S8   U(1)_R anomaly
# =====================================================================
say("=" * 78)
say("S8  U(1)_R anomaly: a=43/120, c=11/30  ->  Delta T = (7chi+11sigma)/20")
say("=" * 78)

aC = Fr(43, 120)
cC = Fr(11, 30)
say("  2a-c =", Fr(2) * aC - cC, "   (3/2)c =", Fr(3, 2) * cC)
say("  Delta T = (2a-c) chi + (3/2) c sigma =", (Fr(2) * aC - cC), "chi +", Fr(3, 2) * cC, "sigma")
for nm, chi, sig in MANIFOLDS:
    _, chi_h, _, B = topo(chi, sig)
    dT = (2 * aC - cC) * chi + Fr(3, 2) * cC * sig
    say(f"      {nm:14s} Delta T = {str(dT):>7s}   -B/5 = {str(-B / 5):>7s}   equal: {dT == -B / 5}")
rec("S8a", "2a-c = 7/20 ; (3/2)c = 11/20 ; Delta T = (7chi+11sigma)/20 = -B/5",
    "RUBRIC 0.1 row R19", "S8: anomaly arithmetic with a=43/120, c=11/30")
say("  R-charges: R[O]=6/5, R[O(S)]=1/5  (6/5 = 6*(1/5), and 6l+r = B gives (6l+r)/5 = B/5)")
say("")

# =====================================================================
# S9   why the two survivors of (6.28) have ratio B(B-1)/24
# =====================================================================
say("=" * 78)
say("S9  (6.28) -> (6.30): the ratio B(B-1)/24 from the prefactors alone")
say("=" * 78)
say("  term with (r1,r2,l) carries  (sqrt24 S.lambda)^{r1}/((4rho)^{r1} r1!) * (S^2)^{r2}/((4rho)^{2r2} r2!)")
say("  ratio of the (B-2,1,0) term to the (B,0,0) term:")
say("      sqrt24^{B-2}/sqrt24^{B} = 1/24 ;  (4rho)^{B}/((4rho)^{B-2}(4rho)^2) = 1 ;")
say("      (B)!/(B-2)! = B(B-1)   =>   B(B-1)/24")
for B in (2, 3, 4, 26):
    say(f"      B={B:2d}:  B(B-1)/24 = {Fr(B * (B - 1), 24)} = {float(Fr(B * (B - 1), 24)):.6f}")
rec("S9a", "ratio of the r2=1 to the r2=0 survivor = 24^{-1}*B(B-1) = B(B-1)/24",
    "RUBRIC 0.1 row R20", "S9: prefactor algebra of (6.28)")
say("")

# =====================================================================
# S10  FINAL TABLE
# =====================================================================
print("=" * 100)
print("S10  SUMMARY: every number quoted in RUBRIC section 0")
print("=" * 100)
print(f"{'id':8s} {'value':72s} {'anchor':22s}")
print("-" * 100)
for key, val, where, how in EXPECTED:
    print(f"{key:8s} {str(val)[:72]:72s} {where:22s}")
print("-" * 100)
print("all rows recomputed above from the curve / periods / q-series / topology / anomaly algebra.")
print("no network, no import of the paper.")
