#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AUTHOR-ONLY independent recomputation of every expected number in
    grading/sy0101_mirror_tst_RUBRIC.md   (sandbox id: sy0101_mirror_tst)

Paper: Murad Alim, "Lectures on Mirror Symmetry and Topological String Theory",
       arXiv:1207.0496v1.

This script does NOT import, read or parse the paper.  Everything is rebuilt
from first principles:

  * the fourth-order Picard-Fuchs operator of the mirror quintic, obtained
    from the GKZ charge vector (-5,1,1,1,1,1),
  * the Frobenius recurrence at z = 0 (holomorphic period, logarithmic period),
  * the mirror map q = exp(omega_1/omega_0), its inversion z(q),
  * the period normalization S_0(q) = omega_0(z(q)),
  * the flat-coordinate Yukawa coupling, its q-expansion and the genus-zero
    instanton numbers n_d,
  * the BCOV constant-map boundary values F^(g)|_{q=0} and the conifold
    leading coefficients,
  * the local indicial exponents at z=0, z=1/3125 and z=infinity.

Run:  python grading/_ref/sy0101_author_verify.py
Only the Python standard library is used.  No network access.
"""

from fractions import Fraction as F
from math import factorial, log

# ===========================================================================
# 0.  formal power series with exact rational coefficients
# ===========================================================================

N = 24  # coefficients through z^N / q^N（原 N=10，t(1e-4) 截断误差 1.3e-8；见 INCIDENTS INC-0009）


def pmul(a, b, n=N):
    c = [F(0)] * (n + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if i + j > n:
                break
            if bj:
                c[i + j] += ai * bj
    return c


def pdiv(a, b, n=N):
    """Divide two formal series; b[0] must be nonzero."""
    assert b[0] != 0
    c = [F(0)] * (n + 1)
    for k in range(n + 1):
        s = a[k] if k < len(a) else F(0)
        for j in range(1, k + 1):
            bj = b[j] if j < len(b) else F(0)
            if bj:
                s -= bj * c[k - j]
        c[k] = s / b[0]
    return c


def pexp(a, n=N):
    """exp(a) for a formal series with a[0]=0."""
    assert a[0] == 0
    c = [F(0)] * (n + 1)
    c[0] = F(1)
    for k in range(1, n + 1):
        c[k] = sum(j * a[j] * c[k - j] for j in range(1, k + 1)) / k
    return c


def pcompose(f, g, n=N):
    """f(g(z)) for a formal series g with g[0]=0."""
    res = [F(0)] * (n + 1)
    pw = [F(1)] + [F(0)] * n
    for coeff in f:
        if coeff:
            for k in range(n + 1):
                res[k] += coeff * pw[k]
        pw = pmul(pw, g, n)
    return res


def harmonic(n):
    return sum((F(1, k) for k in range(1, n + 1)), F(0))


def line(ch="-"):
    print(ch * 90)


# ===========================================================================
# 1.  the quintic PF operator and its Frobenius solutions
# ===========================================================================
# The GKZ charge vector l = (-5,1,1,1,1,1) gives, in the invariant coordinate
# z = -a1*a2*a3*a4*a5/a0^5, the operator
#        L = theta^4 - 5 z (5 theta + 1)(5 theta + 2)(5 theta + 3)(5 theta + 4).
# Its derivative coefficients a_k(z) in L = sum_k a_k(z) d_z^k are:
#   a0 = -120 z
#   a1 = z (1 - 15000 z)
#   a2 = z^2 (7 - 45000 z)
#   a3 = z^3 (6 - 25000 z)
#   a4 = z^4 (1 - 3125 z)
# (computed from theta = z d/dz; they are used only for the indicial check).

def harmonic_number(n):
    return harmonic(n)


# Frobenius coefficients: omega(z;rho) = sum_n c_n(rho) z^(n+rho),
# c_0 = 1,  c_n = 5 * prod_{j=1}^4 (5(n-1+rho)+j) / (n+rho)^4 * c_{n-1}.
# At rho=0:  a_n = (5n)!/(n!)^5.  d/drho at 0 gives b_n = a_n*5*(H_{5n}-H_n).
a = [F(factorial(5 * n), factorial(n) ** 5) for n in range(N + 1)]


def check_pf_recurrence():
    """Verify L omega_0 = 0 order by order, using a_{n}/a_{n-1}."""
    ok = True
    for n in range(1, N + 1):
        lhs = F(n) ** 4 * a[n]
        rhs = (F(5) * (5 * n - 4) * (5 * n - 3) * (5 * n - 2) * (5 * n - 1) * a[n - 1])
        if lhs != rhs:
            ok = False
            print("   PF recurrence FAILED at n=%d" % n)
    return ok


A = a[:]                       # omega_0(z) = sum a_n z^n
B = [F(0)] + [a[n] * 5 * (harmonic(5 * n) - harmonic(n)) for n in range(1, N + 1)]

# ===========================================================================
# 2.  mirror map, period normalization, Yukawa coupling
# ===========================================================================
S = pdiv(B, A, N)              # omega_1/omega_0 - log z
expS = pexp(S, N)
qz = [F(0)] + expS[:N]         # q = z * exp(S)

# Invert q(z) to get z(q).  z(q) = q + c_2 q^2 + ...
zq = [F(0), F(1)] + [F(0)] * (N - 1)
for n in range(2, N + 1):
    zn = [F(0)] * (N + 1)
    for k in range(1, n):
        zn[k] = zq[k]
    zq[n] = -pcompose(qz, zn, N)[n]

S0 = pcompose(A, zq, N)        # S_0(q) = omega_0(z(q))

# C_ttt(q) = [5/(z^3 (1-3125 z))] (dz/dt)^3 / S_0^2,  t = log q.
# Write z = q h(q), then (dz/dt)/z = (q dz/dq)/z = (1 + q h'/h).
h = [F(0)] * (N + 1)
for n in range(N + 1):
    h[n] = zq[n + 1] if n + 1 <= N else F(0)
hprime = [F(0)] * (N + 1)
for n in range(1, N + 1):
    hprime[n - 1] = n * h[n]
q_hprime_over_h = pdiv(hprime, h, N)     # h'(q)/h(q)
# ratio(q) = (q dz/dq)/z = 1 + q h'(q)/h(q).
ratio = [F(0)] * (N + 1)
ratio[0] = F(1)
for n in range(1, N + 1):
    ratio[n] = q_hprime_over_h[n - 1]

Delta = [F(0)] * (N + 1)
Delta[0] = F(1)
for n in range(1, N + 1):
    Delta[n] = -3125 * zq[n]

ratio3 = pmul(pmul(ratio, ratio, N), ratio, N)
S0sq = pmul(S0, S0, N)
den = pmul(Delta, S0sq, N)
Cttt = pdiv([5 * x for x in ratio3], den, N)

# Instantons: C_ttt(q) = kappa + sum_{d>=1} n_d d^3 q^d/(1-q^d),
# so [q^m] C = sum_{d|m} n_d d^3.  Recover n_d recursively.
n_d = {}
for m in range(1, N + 1):
    known = sum(n_d[d] * d ** 3 for d in range(1, m) if m % d == 0)
    n_d[m] = (Cttt[m] - known) / (m ** 3)

# ===========================================================================
# 3.  the flat coordinate at z = 1/10000
# ===========================================================================
Z0 = 1.0e-4
AA = sum(float(a[k]) * Z0 ** k for k in range(N + 1))
BB = sum(float(B[k]) * Z0 ** k for k in range(N + 1))
t_1e4 = log(Z0) + BB / AA

# ===========================================================================
# 4.  BCOV boundary conditions
# ===========================================================================
# Bernoulli numbers used by the constant-map and conifold formulas:
# B_2 = 1/6, B_4 = -1/30, B_6 = 1/42.
B2 = F(1, 6)
B4 = F(-1, 30)
B6 = F(1, 42)
chi = -200                      # Euler characteristic of the quintic


def constant_map(g):
    """F^(g)|_{q=0} = (-1)^g (chi/2) |B_{2g} B_{2g-2}| / (2g(2g-2)(2g-2)!), g>1."""
    if g == 2:
        bg, bgm = B4, B2
    elif g == 3:
        bg, bgm = B6, B4
    else:
        raise ValueError(g)
    return F((-1) ** g) * F(chi, 2) * abs(bg * bgm) / (
        2 * g * (2 * g - 2) * factorial(2 * g - 2)
    )


def conifold_coeff(g):
    """Coefficient of t_c^(2g-2) in F^(g) ~ b B_{2g}/(2g(2g-2)) t_c^(2g-2), b=1."""
    bg = {2: B4, 3: B6}[g]
    return bg / (2 * g * (2 * g - 2))


F2_0 = constant_map(2)
F3_0 = constant_map(3)
c2_conf = conifold_coeff(2)
c3_conf = conifold_coeff(3)

# ===========================================================================
# 5.  indicial exponents (for the self-consistency section)
# ===========================================================================
# Polynomials in rho represented as lists of Fractions, low order first.

def poly_mul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            if x and y:
                r[i + j] += x * y
    return r


def poly_add(p, q):
    r = [F(0)] * max(len(p), len(q))
    for i, x in enumerate(p):
        r[i] += x
    for i, y in enumerate(q):
        r[i] += y
    return r


def poly_scale(p, s):
    return [s * x for x in p]


def falling(k):
    """rho( rho-1)...(rho-k+1)."""
    p = [F(1)]
    for j in range(k):
        p = poly_mul(p, [F(-j), F(1)])
    return p


def poly_div_linear(p, r):
    """Divide p(x) by (x - r); return (quotient, remainder)."""
    q = [F(0)] * max(1, len(p) - 1)
    rem = F(0)
    # synthetic division, high order first
    acc = F(0)
    for i in range(len(p) - 1, 0, -1):
        acc = p[i] + acc * r
        q[i - 1] = acc
    rem = p[0] + acc * r
    return q, rem


def poly_roots_integer(p):
    """All rational roots of a low-degree polynomial, with multiplicity."""
    # clear denominators to integer coefficients
    from math import gcd
    den = 1
    for x in p:
        den = den * x.denominator // gcd(den, x.denominator)
    ip = [int(x * den) for x in p]
    while len(ip) > 1 and ip[-1] == 0:
        ip.pop()
    if not ip or all(c == 0 for c in ip):
        return []
    roots = []
    poly = [F(c) for c in ip]
    # factor out x = 0 first
    while len(poly) > 1 and poly[0] == 0:
        roots.append(F(0))
        poly = poly[1:]
    if len(poly) <= 1:
        return sorted(roots)
    # rational root candidates from the rational root theorem
    def divisors(n):
        n = abs(n)
        return [d for d in range(1, n + 1) if n % d == 0]
    lead = abs(int(poly[-1]))
    const = abs(int(poly[0]))
    candidates = set()
    for a_ in divisors(const):
        for b_ in divisors(lead):
            for sgn in (1, -1):
                candidates.add(F(sgn * a_, b_))
    for r in sorted(candidates):
        while len(poly) > 1:
            q, rem = poly_div_linear(poly, r)
            if rem != 0:
                break
            roots.append(r)
            poly = q
        if len(poly) <= 1:
            break
    return sorted(roots)


# At z=0 the indicial polynomial is rho^4.
ind0 = [F(0), F(0), F(0), F(0), F(1)]
# At z_c=1/3125: a4 ~ (-1/5^15)(z-zc), a3(zc) = -2/5^15.
# Indicial = a4_lead * falling(4) + a3(zc) * falling(3).
c4_lead = -F(1, 5 ** 15)
c3_val = -F(2, 5 ** 15)
indc = poly_add(poly_scale(falling(4), c4_lead), poly_scale(falling(3), c3_val))
# At z=infinity: prod_{k=1}^4 (5 rho - k), up to a nonzero factor.
indinf = [F(1)]
for k in range(1, 5):
    indinf = poly_mul(indinf, [F(-k), F(5)])

# ===========================================================================
# REPORT
# ===========================================================================
line("=")
print("AUTHOR VERIFY  --  sandbox sy0101_mirror_tst  --  arXiv:1207.0496v1")
print("Every number below is recomputed here; none is copied from the paper.")
line("=")

print("\n[0]  Picard-Fuchs operator and Frobenius coefficients")
print("  GKZ charge vector : (-5, 1, 1, 1, 1, 1)")
print("  PF operator       : theta^4 - 5 z (5 theta + 1)(5 theta + 2)(5 theta + 3)(5 theta + 4)")
print("  discriminant      : Delta = 1 - 3125 z")
print("  singular points   : z = 0, z = 1/3125, z = infinity")
print("  z-coordinate Yukawa: C_zzz = 5/(z^3 Delta)")
print("  PF recurrence     :", "OK" if check_pf_recurrence() else "FAILED")
for n in range(0, 6):
    print("    a_%d = %d" % (n, int(a[n])))
assert int(a[1]) == 120
assert int(a[2]) == 113400
assert int(a[3]) == 168168000
assert int(a[4]) == 305540235000
assert int(a[5]) == 623360743125120

print("\n[1]  mirror map z(q), period normalization S_0(q)")
print("  q(z) = z + %d z^2 + %d z^3 + %d z^4 + ..." % (int(qz[2]), int(qz[3]), int(qz[4])))
print("  z(q) = q + (%d) q^2 + %d q^3 + (%d) q^4 + (%d) q^5 + ..."
      % (int(zq[2]), int(zq[3]), int(zq[4]), int(zq[5])))
print("  S_0(q) = 1 + %d q + %d q^2 + %d q^3 + %d q^4 + ..."
      % (int(S0[1]), int(S0[2]), int(S0[3]), int(S0[4])))
assert int(qz[1]) == 1 and int(zq[2]) == -770 and int(zq[3]) == 171525
assert int(zq[4]) == -81623000
assert int(S0[1]) == 120 and int(S0[2]) == 21000 and int(S0[3]) == 14115000
assert int(S0[4]) == 13414125000

print("\n[2]  flat-coordinate Yukawa coupling C_ttt(q) and instanton numbers n_d")
print("  classical triple intersection kappa = C_ttt(0) = %d" % int(Cttt[0]))
print("  C_ttt(q) = 5 + %d q + %d q^2 + %d q^3 + %d q^4 + ..."
      % (int(Cttt[1]), int(Cttt[2]), int(Cttt[3]), int(Cttt[4])))
# NOTE: the first four coefficients 5, 2875, 4876875, 8564575000 are the
# paper's printed calibration; the q^4 coefficient is not printed there.
assert int(Cttt[0]) == 5
assert int(Cttt[1]) == 2875
assert int(Cttt[2]) == 4876875
assert int(Cttt[3]) == 8564575000
assert int(Cttt[4]) == 15517926796875
for d in range(1, 6):
    print("    n_%d = %d" % (d, int(n_d[d])))
assert int(n_d[1]) == 2875
assert int(n_d[2]) == 609250
assert int(n_d[3]) == 317206375
assert int(n_d[4]) == 242467530000
assert int(n_d[5]) == 229305888887625

print("\n[3]  flat coordinate at z = 1/10000 (our normalization: t = omega_1/omega_0, q = e^t)")
print("  t(1/10000) = %.15f" % t_1e4)
print("  q(1/10000) = %.15e" % (__import__("math").exp(t_1e4)))
assert abs(t_1e4 - (-9.124837256367611)) < 1e-12

print("\n[4]  BCOV constant-map values and conifold leading coefficients")
print("  F^(2)|_{q=0} = %s" % F2_0)
print("  F^(3)|_{q=0} = %s" % F3_0)
print("  conifold g=2: p_2 = 2, c_2 = %s" % c2_conf)
print("  conifold g=3: p_3 = 4, c_3 = %s" % c3_conf)
assert F2_0 == F(-5, 144) and F3_0 == F(5, 36288)
assert c2_conf == F(-1, 240) and c3_conf == F(1, 1008)

print("\n[5]  local indicial exponents")
print("  z = 0          : roots of %s  -> %s" % (ind0, poly_roots_integer(ind0)))
print("  z = 1/3125     : roots of %s  -> %s" % (indc, poly_roots_integer(indc)))
print("  z = infinity   : roots of %s  -> %s" % (indinf, poly_roots_integer(indinf)))
assert sorted(poly_roots_integer(ind0)) == [F(0), F(0), F(0), F(0)]
assert sorted(poly_roots_integer(indc)) == [F(0), F(1), F(1), F(2)]
assert sorted(poly_roots_integer(indinf)) == [F(1, 5), F(2, 5), F(3, 5), F(4, 5)]

print("\n[6]  expected table cross-check")
table = [
    ("V1.a4", int(a[4])),
    ("V1.a5", int(a[5])),
    ("V2.c4", int(zq[4])),
    ("V2.s4", int(S0[4])),
    ("V3.kappa4", int(Cttt[4])),
    ("V3.n4", int(n_d[4])),
    ("V4.t(1e-4)", "%.10f" % t_1e4),
    ("V5.F2(0)", str(F2_0)),
    ("V5.F3(0)", str(F3_0)),
    ("V6.p2", 2),
    ("V6.c2", str(c2_conf)),
    ("V6.p3", 4),
    ("V6.c3", str(c3_conf)),
    ("cal.a1", int(a[1])),
    ("cal.a2", int(a[2])),
    ("cal.a3", int(a[3])),
    ("cal.c2", int(zq[2])),
    ("cal.c3", int(zq[3])),
    ("cal.s1", int(S0[1])),
    ("cal.s2", int(S0[2])),
    ("cal.s3", int(S0[3])),
    ("cal.kappa0", int(Cttt[0])),
    ("cal.kappa1", int(Cttt[1])),
    ("cal.kappa2", int(Cttt[2])),
    ("cal.kappa3", int(Cttt[3])),
    ("cal.n1", int(n_d[1])),
    ("cal.n2", int(n_d[2])),
    ("cal.n3", int(n_d[3])),
]
for key, val in table:
    print("  %-14s %s" % (key, val))

line("=")
print("ALL ASSERTIONS PASSED")
line("=")
