#!/usr/bin/env python3
"""Author-side reference computations for 06_martone_sw (Martone, arXiv:2006.14038).

Purpose: independently verify EVERY numeric target that the PROMPT asks the examinee
for and that the RUBRIC grades. No network.  mpmath only.

Run:  python 06_martone_sw_ref.py
"""
from fractions import Fraction
import itertools

import mpmath as mp

mp.mp.dps = 40
p = lambda *a: print(*a, flush=True)


# ----------------------------------------------------------------------------
# T1  rank-1 scale-invariant list:  Delta = 6/h  with mu = exp(2 pi i / Delta)
# ----------------------------------------------------------------------------
p("=" * 70)
p("T1  allowed Delta_u and monodromy traces")
p("=" * 70)

# The eigenvalue condition:  mu = exp(2 pi i / Delta) must be an eigenvalue of an
# SL(2,Z) matrix with |mu| = 1.  Elliptic eigenvalues are the 12th roots of unity
# that are not +-1 = T-roots: {+-1, e^{+-i pi/3}, e^{+-i pi/2}, e^{+-2i pi/3}}.
# For each such mu, Delta = 2 pi / phi with phi = arg(mu) in (0, 2 pi].
allowed_mu = [1, -1,
              mp.expjpi(mp.mpf(1) / 3), mp.expjpi(mp.mpf(-1) / 3),
              mp.expjpi(mp.mpf(1) / 2), mp.expjpi(mp.mpf(-1) / 2),
              mp.expjpi(mp.mpf(2) / 3), mp.expjpi(mp.mpf(-2) / 3)]

deltas = []
for mu in allowed_mu:
    phi = mp.arg(mu)             # in (-pi, pi]
    if phi <= 0:
        phi += 2 * mp.pi         # (0, 2pi]
    D = 2 * mp.pi / phi
    if D >= 1 - mp.mpf('1e-30'):
        deltas.append((D, mu))

Ds = sorted(set(D for D, _ in deltas))

p("Delta values (exact fractions):")
frac = []
for D in Ds:
    f = Fraction(float(D)).limit_denominator(1000)
    frac.append(f)
    p("   Delta = %-6s = %.10f   trace 2cos(2 pi/Delta) = %s"
      % (f, float(D), mp.nstr(2 * mp.cos(2 * mp.pi / D), 15)))
p("count =", len(frac))
p("sum   =", sum(frac), "=", mp.nstr(mp.mpf(sum(frac).numerator) / sum(frac).denominator, 15))
pr = Fraction(1)
for f in frac:
    pr *= f
p("prod  =", pr, "=", float(pr))
p("n(Delta>2) =", len([f for f in frac if f > 2]),
  " n(1<Delta<2) =", len([f for f in frac if 1 < f < 2]),
  " n(Delta in {1,2}) =", len([f for f in frac if f in (1, 2)]))

p("")
p("brute-force: integer 2x2 matrices, det=1, |tr|<=2  ->  which traces occur?")
trs = set()
for a, b, c, d in itertools.product(range(-6, 7), repeat=4):
    if a * d - b * c != 1:
        continue
    tr = a + d
    if abs(tr) <= 2:
        trs.add(tr)
p("   traces =", sorted(trs), "   (|tr|>2 = hyperbolic, excluded by |mu|=1)")
p("   note: an SL(2,Z) matrix with |tr|<=2 is elliptic (|tr|<2) or parabolic (|tr|=2)")

p("")
p("IMPORTANT: Tr M alone does NOT fix Delta (Delta=6 and Delta=6/5 share Tr=1, etc.).")
p("The complete condition is the TRIPLE (Delta, tau, M):  det M = 1,")
p("M (tau,1)^T = exp(2 pi i/Delta) (tau,1)^T, tau = a_D/a.  Brute-force search for M:")

tau_of_Delta = {
    Fraction(6):      mp.expjpi(mp.mpf(1) / 3),      # j=0 curve, y^2 = x^3 + u^5
    Fraction(6, 5):   mp.expjpi(mp.mpf(1) / 3),      # j=0 curve, y^2 = x^3 + u
    Fraction(4):      mp.mpc(0, 1),                  # j=1728, y^2 = x^3 + u^3 x
    Fraction(4, 3):   mp.mpc(0, 1),                  # j=1728, y^2 = x^3 + u x
    Fraction(3):      mp.expjpi(mp.mpf(2) / 3),      # j=0 curve, y^2 = x^3 + u^4
    Fraction(3, 2):   mp.expjpi(mp.mpf(2) / 3),      # j=0 curve, y^2 = x^3 + u^2
    Fraction(2):      mp.mpc(0, 2),                  # any tau
    Fraction(1):      mp.mpc(0, 2),                  # any tau
}
for f in sorted(tau_of_Delta, reverse=True):
    mu = mp.expjpi(2 / f)
    tau = tau_of_Delta[f]
    sols = []
    for a, b, c, d in itertools.product(range(-3, 4), repeat=4):
        if a * d - b * c != 1:
            continue
        lhs = (a * tau + b, c * tau + d)
        rhs = (mu * tau, mu)
        if abs(lhs[0] - rhs[0]) < mp.mpf('1e-20') and abs(lhs[1] - rhs[1]) < mp.mpf('1e-20'):
            sols.append((a, b, c, d))
    p("   Delta=%-5s mu=e^{2 pi i/Delta} tau=%-22s trace of mu = %-4s solutions M= %s"
      % (f, mp.nstr(tau, 8), mp.nstr(mu + 1 / mu, 8), sols[:4]))
    if sols:
        (a, b, c, d) = sols[0]
        p("        witness [[%d,%d],[%d,%d]] det=%d Tr=%d  [Tr = 2cos(2pi/Delta) = %s]"
          % (a, b, c, d, a * d - b * c, a + d, mp.nstr(2 * mp.cos(2 * mp.pi / f), 10)))
p("   => for grading: ANY M with det 1 and M(tau,1) = mu (tau,1) is acceptable;")
p("      the letter strings 'S','T','ST',... are convention dependent and NOT graded.")


# ----------------------------------------------------------------------------
# T2  scaling of the periods:  a(u) ~ u^{1/Delta}
# ----------------------------------------------------------------------------
p("")
p("=" * 70)
p("T2  a(u) ~ u^(1/Delta):  ratio a(16u)/a(u) must be 16^(1/Delta)")
p("=" * 70)
for D in Ds:
    f = Fraction(float(D)).limit_denominator(1000)
    p("   Delta=%-5s  16^(1/Delta) = %s" % (f, mp.nstr(mp.power(16, mp.mpf(1) / D), 12)))
p("   (equivalently the period P(u)=oint dx/y scales as u^(-m/6) resp u^(-m/4))")


# ----------------------------------------------------------------------------
# T3  curve <-> tau <-> j  self-consistency  (the lie detector)
# ----------------------------------------------------------------------------
p("")
p("=" * 70)
p("T3  j-invariant vs period ratio tau")
p("=" * 70)


def j_from_fg(f, g):
    """j of y^2 = x^3 + f x + g."""
    return 1728 * 4 * f ** 3 / (4 * f ** 3 + 27 * g ** 2)


def lam_from_j(j):
    """invert j = 256 (1-l+l^2)^3 / (l^2 (1-l)^2)  (Legendre lambda), pick a root"""
    l = mp.mpf(1) / 2
    for _ in range(200):                      # Newton on  j(l) - j = 0
        num = 256 * (1 - l + l ** 2) ** 3
        den = l ** 2 * (1 - l) ** 2
        F = num / den - j
        h = mp.mpf('1e-20')
        Fp = ((256 * (1 - (l + h) + (l + h) ** 2) ** 3 / ((l + h) ** 2 * (1 - (l + h)) ** 2))
              - num / den) / h
        l = l - F / Fp
    return l


def tau_from_lam(lam):
    """period ratio of y^2 = x(x-1)(x-lam), i.e. tau = i K(1-lam)/K(lam)"""
    return mp.mpc(0, 1) * mp.ellipk(1 - lam) / mp.ellipk(lam)


def j_from_tau(tau):
    """modular j via the theta constants (no memorised closed forms for lambda)"""
    q = mp.exp(1j * mp.pi * tau)   # mpmath nome: q = e^{i pi tau}
    th2 = mp.jtheta(2, 0, q)
    th3 = mp.jtheta(3, 0, q)
    lam = (th2 / th3) ** 4
    return 256 * (1 - lam + lam ** 2) ** 3 / (lam ** 2 * (1 - lam) ** 2)


mm = '1e-35'
p("(a) j=0 family  y^2 = x^3 + u^m :  j = %s exactly" % mp.nstr(j_from_fg(0, 1), 12))
lam0 = mp.expjpi(mp.mpf(1) / 3)
tau0 = tau_from_lam(lam0)
p("    lambda = e^{i pi/3};  tau = iK(1-lam)/K(lam) = %s ;  j(tau) = %s"
  % (mp.nstr(tau0, 15), mp.nstr(j_from_tau(tau0), 12)))

p("(b) j=1728 family y^2 = x^3 + u^m x : j = %s exactly" % mp.nstr(j_from_fg(1, 0), 12))
tau1 = tau_from_lam(mp.mpf(1) / 2)
p("    lambda = 1/2;  tau = iK(1/2)/K(1/2) = %s ;  j(tau) = %s"
  % (mp.nstr(tau1, 15), mp.nstr(j_from_tau(tau1), 15)))

p("(c) Delta=2 family, the 'any tau' entry.  Take tau = 2i:")
tau2 = mp.mpc(0, 2)
q2 = mp.exp(1j * mp.pi * tau2)
lam2 = (mp.jtheta(2, 0, q2) / mp.jtheta(3, 0, q2)) ** 4
p("    lambda(2i) = %s   [closed form (sqrt2-1)^4 = %s]"
  % (mp.nstr(lam2, 20), mp.nstr((mp.sqrt(2) - 1) ** 4, 20)))
p("    j = 256(1-l+l^2)^3/(l^2(1-l)^2) = %s   [66^3 = %s]"
  % (mp.nstr(256 * (1 - lam2 + lam2 ** 2) ** 3 / (lam2 ** 2 * (1 - lam2) ** 2), 18), 66 ** 3))
p("    back: iK(1-lam)/K(lam) = %s" % mp.nstr(tau_from_lam(lam2), 18))
p("    => the curve y^2 = x(x-1)(x-lambda), lambda = %s, has tau = 2i and j = 287496"
  % mp.nstr(lam2, 12))
p("    (equivalently a cubic with e1+e2+e3 = 0 and the same cross ratio)")

p("(d) y^2 = x^3 - x = x(x-1)(x+1)  (j=1728, tau=i): period over the cycle [0,1]")
I1 = 2 * mp.quad(lambda x: 1 / mp.sqrt(x * (1 - x ** 2)), [0, 1])
p("    oint dx/y = 2 int_0^1 dx/sqrt(x(1-x^2)) = %s" % mp.nstr(I1, 20))
p("    Gamma(1/4)^2/sqrt(2 pi) = %s  (same)"
  % mp.nstr(mp.gamma(mp.mpf(1) / 4) ** 2 / mp.sqrt(2 * mp.pi), 20))

p("(e) pure number in front of the u^{1/Delta} law, from y^2 = x^3 + 1:")
I2 = 2 * mp.quad(lambda x: 1 / mp.sqrt(x ** 3 + 1 + 0j),
                 [mp.expjpi(-1 / 3), mp.expjpi(1 / 3)])
p("    oint dx/y = %s" % mp.nstr(I2, 20))
p("    and 16^(-1/6) = %s  (the period ratio between u and 16u)"
  % mp.nstr(mp.power(16, mp.mpf(-1) / 6), 15))

# ----------------------------------------------------------------------------
# T4  order of vanishing of the discriminant  = 12 (1 - 1/Delta)
# ----------------------------------------------------------------------------
p("")
p("=" * 70)
p("T4  ord_{u=0} Disc(y^2 = x^3 + f x + g) = 12(1 - 1/Delta)")
p("=" * 70)
curves = {
    Fraction(6, 5): ('y^2 = x^3 + u', 0, 1),
    4: ('y^2 = x^3 + u^3 x', 3, 0),
    Fraction(4, 3): ('y^2 = x^3 + u x', 1, 0),
    Fraction(3, 2): ('y^2 = x^3 + u^2', 0, 2),
    2: ('y^2 = x^3 + u^2 x + u^3', 2, 3),
    3: ('y^2 = x^3 + u^4', 0, 4),
    6: ('y^2 = x^3 + u^5', 0, 5),
    1: ('y^2 = x^3 + 1  (constant)', 0, 0),
}
for D, (name, m, l) in curves.items():
    f = Fraction(float(D)).limit_denominator(1000)
    # Disc = -16 (4 f^3 + 27 g^2); order = min(3m, 2l) if both present
    orders = []
    if m:
        orders.append(3 * m)
    if l:
        orders.append(2 * l)
    p("   Delta=%-5s %-26s  ord = %-2s   12(1-1/Delta) = %s"
      % (f, name, min(orders) if orders else 0, mp.nstr(12 * (1 - mp.mpf(1) / D), 12)))


# ----------------------------------------------------------------------------
# T5  Weyl group orders = product of degrees of the invariant ring
# ----------------------------------------------------------------------------
p("")
p("=" * 70)
p("T5  |W(g)| = prod(degrees),  rank = #degrees = dim_C CB")
p("=" * 70)
degs = {
    'A_r = su(r+1)': lambda r: list(range(2, r + 2)),
    'BC_r = sp(2r), so(2r+1)': lambda r: [2 * k for k in range(1, r + 1)],
    'D_r = so(2r)': lambda r: [2 * k for k in range(1, r)] + [r],
}
for name, fn in degs.items():
    for r in (1, 2, 3, 4, 5, 6):
        d = fn(r)
        pr = 1
        for x in d:
            pr *= x
        p("   %-26s r=%d  degrees=%-28s |W|=%d" % (name, r, d, pr))
exc = {'G2': [2, 6], 'F4': [2, 6, 8, 12],
       'E6': [2, 5, 6, 8, 9, 12], 'E7': [2, 6, 8, 10, 12, 14, 18],
       'E8': [2, 8, 12, 14, 18, 20, 24, 30]}
for name, d in exc.items():
    pr = 1
    for x in d:
        pr *= x
    p("   %-26s r=%d  degrees=%-28s |W|=%d" % (name, len(d), d, pr))
p("   table values: G2=12, F4=1152, E6=51840, E7=2903040, E8=696729600")


# ----------------------------------------------------------------------------
# T6  beta function, monodromy -T^n
# ----------------------------------------------------------------------------
p("")
p("=" * 70)
p("T6  b = T(adj) - sum_h T(R_h) = 4 - N_f  for su(2) with N_f fundamentals")
p("=" * 70)
for Nf in range(0, 7):
    b = 4 - Nf
    tag = 'conformal' if b == 0 else ('IR-free' if b < 0 else 'asympt. free')
    p("   N_f=%d  b=%2d  n=-b=%2d  M=-T^n  tr M=%d  %s" % (Nf, b, -b, -2, tag))
p("   su(3) fundamental: T(adj)=6, b = 6 - N_f ; N_f=6 -> b=0 conformal")


# ----------------------------------------------------------------------------
# T7  IR-free metric from (5.18): positivity radius |u| = Lambda/e
# ----------------------------------------------------------------------------
p("")
p("=" * 70)
p("T7  IR-free metric  ds^2 = -(n/4pi){ln(|u|^2/L^2)+2} du du")
p("=" * 70)
for x in (0.05, 0.1, 0.2, 1 / mp.e, 0.5, 1.0):
    val = mp.log(x ** 2) + 2
    p("   |u|/L = %-8s  ln+2 = %-12s  -(1/4pi)(ln+2) = %s"
      % (mp.nstr(x, 6), mp.nstr(val, 12), mp.nstr(-val / (4 * mp.pi), 12)))
p("   zero of the coefficient:  |u| = L/e = %s" % mp.nstr(1 / mp.e, 20))


# ----------------------------------------------------------------------------
# T8  class-S: dim H^0(C, K^{ox d}) by Riemann-Roch
# ----------------------------------------------------------------------------
p("")
p("=" * 70)
p("T8  dim H^0(C,K^{ox d}) = (2d-1)(g-1)  for d>=2 ;  = g for d=1 ; = 1 for d=0")
p("=" * 70)


def h0(d, g):
    if d == 0:
        return 1
    if d == 1:
        return g
    return (2 * d - 1) * (g - 1)


for (N, g) in ((2, 2), (2, 3), (3, 2), (2, 1)):
    degrees = list(range(2, N + 1))
    tot = sum(h0(d, g) for d in degrees)
    p("   g=su(%d), genus %d, degrees %s -> dim CB = %s   [(N^2-1)(g-1) = %s]"
      % (N, g, degrees, tot, (N ** 2 - 1) * (g - 1)))

p("")
p("done.")
