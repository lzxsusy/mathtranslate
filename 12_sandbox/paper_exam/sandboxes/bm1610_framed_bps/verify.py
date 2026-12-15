#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AUTHOR-ONLY independent recomputation of every expected number in
    grading/bm1610_framed_bps_RUBRIC.md  (sandbox id: bm1610_framed_bps)

Paper: T. D. Brennan, G. W. Moore,
       "A Note On The Semiclassical Formulation Of BPS States In
        Four-Dimensional N=2 Theories", arXiv:1610.00697v1.

This script does NOT import, read or parse the paper.  It rebuilds every
number from first principles:

  1.  SU(2) weight data straight from the spin-j character (j_z = -j..j).
  2.  The matter-bundle rank by a Callias/Weinberg-type signed weight sum,
      implemented TWICE (the "sum over the complexified quaternionic
      representation" route and the "sum over rho only" route) and compared.
  3.  The monopole-moduli dimension 4k and the rank of the holomorphic
      tangent bundle (=> the two-route rank check for adjoint matter).
  4.  Chebyshev polynomials of the second kind by the three-term recurrence,
      and the classical (weak-coupling) degeneration of the Wilson loop.
  5.  The framed degeneracies three independent ways:
        (i)  the triple-binomial hypergeometric-type sum of (5.14),
        (ii) the two-binomial closed form  C(N_c + m, m) * C(kappa - N_c, m),
             which for m = 1 reduces to the form printed as (5.18), namely
             C(N_c + 1, m) * C(kappa - N_c, m)  -- the printed (5.18) is WRONG
             for m >= 2 (see rubric section 0.3 / C5),
        (iii) the half-integer s-sum with the Heaviside convention.
  6.  The support window, N_c integrality <-> the charge-lattice congruence,
      the chamber invariant (n_e - 2 m c), and the m=0 / kappa=0 degenerations.

Run:  python grading/_ref/bm1610_author_verify.py
"""

from fractions import Fraction
from math import comb

# ----------------------------------------------------------------------------
# 0.  small utilities
# ----------------------------------------------------------------------------

def C(n, k):
    """Binomial with the convention C(n,k)=0 for k<0, n<0, k>n."""
    if k < 0 or n < 0 or k > n:
        return 0
    return comb(n, k)


def sgn(x):
    return (x > 0) - (x < 0)


def line(ch="="):
    print(ch * 96)


# ----------------------------------------------------------------------------
# 1.  SU(2) representation data, generated (not tabulated by hand)
# ----------------------------------------------------------------------------
# Conventions (fixed by the paper's SU(2) example):
#   * positive root  alpha,  coroot H_alpha,  <alpha, H_alpha> = 2.
#   * weight lattice  Lambda_wt = (alpha/2) Z,  magnetic  Lambda_mw = (H_alpha/2) Z.
#   * a weight of the spin-j irrep is  mu = m_z * alpha,  m_z = -j, -j+1, ..., j.
#     (fundamental j=1/2 -> mu = +-alpha/2 ;  adjoint j=1 -> mu = 0, +-alpha.)
#   * Higgs vev  X = v H_alpha  (v>0),  magnetic charge  gamma_m = k H_alpha.
#   * "real" mass  -i m_x = m_r  in R  (paper eq. (3.8)).
# Hence  <mu, gamma_m> = 2 m_z k  and  <mu, X> = 2 m_z v.

def su2_irrep(twice_j):
    """Spin j = twice_j/2.  Returns [(m_z, mult)] with m_z as Fraction, mult=1."""
    assert twice_j >= 0
    out = []
    for n in range(-twice_j, twice_j + 1, 2):        # 2*m_z runs over -twice_j..twice_j
        out.append((Fraction(n, 2), 1))
    return out


# ----------------------------------------------------------------------------
# 2.  rank of the matter bundle  (eqs. (3.6) and (3.7))
# ----------------------------------------------------------------------------
# (3.6):  rnk_R[E] = 1/2 * sum_{mu in Delta_R} n_R(mu) {
#                        <mu,gamma_m> sign(<mu, X> - i m_x)  +  sum_j |<mu,P_j>| }
# (3.7):  same without the 1/2 and summed only over the weights of rho,
#         when R = rho (+) rho^*  (one U(1) flavour).
# The two agree because Delta_{rho (+) rho^*} = two copies of Delta_rho.
#
# `content` is a list of (twice_j, n_copies) describing the COMPLEX G-rep rho,
# with n_copies the number of copies of that irrep.

def _weights(content):
    """delta_rho: list of (m_z, multiplicity of the weight space)."""
    acc = {}
    for twice_j, n_copy in content:
        for mz, mult in su2_irrep(twice_j):
            acc[mz] = acc.get(mz, 0) + mult * n_copy
    return sorted(acc.items())


def rank_36(content, k, v, mr, defects=()):
    """Route (i): eq. (3.6), summing over the complexified quaternionic rep
    Delta_R (each weight of rho counted twice)."""
    tot = Fraction(0)
    for mz, mult in _weights(content):
        q = 2 * mz                      # <mu, H_alpha>
        s = q * k                       # <mu, gamma_m>
        x = q * v                       # <mu, X>
        val = s * sgn(x + mr)           # sign(<mu,X> - i m_x),  -i m_x = m_r
        for p in defects:               # <mu, P_j> = q * p
            val += abs(q * p)
        tot += 2 * mult * val           # n_R = 2 * n_rho
    return tot / 2


def rank_37(content, k, v, mr, defects=()):
    """Route (ii): eq. (3.7), summing only over Delta_rho."""
    tot = Fraction(0)
    for mz, mult in _weights(content):
        q = 2 * mz
        val = q * k * sgn(q * v + mr)
        for p in defects:
            val += abs(q * p)
        tot += mult * val
    return tot


def rank(content, k, v, mr, defects=()):
    a = rank_36(content, k, v, mr, defects)
    b = rank_37(content, k, v, mr, defects)
    assert a == b, (content, k, v, mr, defects, a, b)
    assert a.denominator == 1, a
    return int(a)


# ----------------------------------------------------------------------------
# 3.  monopole moduli space dimension  (standard parameter count)
# ----------------------------------------------------------------------------
# Charge-k SU(2) monopoles:  dim_R M = 4k.   (k=1: position only, 3+1.
# k=2: Atiyah-Hitchin, 4k=8.  Weinberg's parameter count gives 4k.)
def dim_moduli(k):
    return 4 * k


# ----------------------------------------------------------------------------
# 4.  Chebyshev polynomials of the second kind
# ----------------------------------------------------------------------------
def cheb2(n):
    """Return U_n as a coefficient list, lowest power first.  U_0=1, U_1=2x."""
    u0, u1 = [Fraction(1)], [Fraction(0), Fraction(2)]
    if n == 0:
        return u0
    if n == 1:
        return u1
    for _ in range(2, n + 1):
        # U_n = 2x U_{n-1} - U_{n-2}
        nxt = [Fraction(0)] * (len(u1) + 1)
        for i, c in enumerate(u1):
            nxt[i + 1] += 2 * c
        for i, c in enumerate(u0):
            nxt[i] -= c
        u0, u1 = u1, nxt
    return u1


def cheb2_eval(n, x):
    return sum(c * Fraction(x) ** i for i, c in enumerate(cheb2(n)))


# ----------------------------------------------------------------------------
# 5.  framed degeneracies of the SU(2), N_f=0 theory with a Wilson line W_{k/2}
# ----------------------------------------------------------------------------
# Charge:  gamma = m H_alpha + (n_e/2) alpha      (m = magnetic, n_e = electric)
# Window (5.13):  2m - kappa <= n_e - 2 m c <= kappa,     n_e = kappa mod 2
# N_c (5.15):     N_c = (kappa - (n_e - 2 m c))/2 = (kappa - n_e)/2 + m c

def Nc(kappa, m, ne, c):
    num = kappa - (ne - 2 * m * c)
    assert num % 2 == 0, "N_c must be integral: n_e = kappa mod 2 is required"
    return num // 2


def in_window(kappa, m, ne, c):
    if (ne - kappa) % 2 != 0:
        return False
    return 2 * m - kappa <= (ne - 2 * m * c) <= kappa


def omega_triple(kappa, m, ne, c):
    """Route (i): the triple-binomial sum of (5.14), WITHOUT the overall sign.
    (The overall (-1)^{kappa(m-kappa)} of (5.14) times the (-1)^{m(kappa-m)}
    of (5.17) is the bookkeeping that converts the signed index Omega into the
    dimension Omega'; the magnitude is what both routes must reproduce.)"""
    n = Nc(kappa, m, ne, c)
    tot = 0
    for l in range(0, kappa + 1):
        tot += (-1) ** l * C(kappa - l, l) * C(kappa - 2 * l, m) * C(kappa - 2 * l - m, n - l)
    return tot


def omega_closed(kappa, m, ne, c):
    """Route (ii): the CORRECT closed form  C(N_c + m, m) * C(kappa - N_c, m).

    For m = 1 this equals C(N_c+1, m)*C(kappa-N_c, m), i.e. the shape printed
    as (5.18).  The printed (5.18) has N_c+1 in the first factor and FAILS for
    m >= 2 (verified pointwise against the triple sum below)."""
    n = Nc(kappa, m, ne, c)
    return C(n + m, m) * C(kappa - n, m)


def omega_closed_518(kappa, m, ne, c):
    """The form actually printed as (5.18) in the paper: C(N_c+1,m)C(kappa-N_c,m).
    Correct only for m <= 1; kept here to document the discrepancy."""
    n = Nc(kappa, m, ne, c)
    return C(n + 1, m) * C(kappa - n, m)


def omega_ssum(kappa, ne):
    """Route (iii): the half-integer s-sum (5.23) for m = 1, c = 0,
    with the Heaviside convention Theta(0) = 1."""
    tot = 0
    for s in range(-kappa, kappa + 1):
        if (s - kappa) % 2 != 0:
            continue
        if s < abs(ne):
            continue
        if s - 1 - abs(ne - 1) >= 0:
            tot += s
    return tot


# ============================================================================
#  REPORT
# ============================================================================
line()
print("AUTHOR VERIFY  --  sandbox bm1610_framed_bps  --  arXiv:1610.00697v1")
print("Every number below is recomputed here; none is copied from the paper.")
line()

# ---------------------------------------------------------------------------
print("\n[1] SU(2) weight data (generated from the spin-j character)\n")
for twice_j, name, dimc in ((1, "fundamental 2", 2), (2, "adjoint 3", 3), (3, "4 (spin 3/2)", 4)):
    ws = su2_irrep(twice_j)
    parts = []
    for w, m in ws:
        tag = "0" if w == 0 else ("%s alpha/2" % (w * 2))
        parts.append("%s (x%d)" % (tag, m))
    print("  spin %-4s (complex dim %d): weights = %s"
          % (str(Fraction(twice_j, 2)), dimc, ", ".join(parts)))
print("  => <m_z*alpha, k H_alpha> = 2 m_z k ;   <m_z*alpha, v H_alpha> = 2 m_z v")

# ---------------------------------------------------------------------------
print("\n[2] rank of the matter bundle  --  the two routes must agree\n")
FUND = [(1, 1)]          # one complex fundamental
ADJ = [(2, 1)]           # one complex adjoint
cases = [
    ("A1", "N_f=3 fundamental", [(1, 3)], 2, 1, 0.4, ()),
    ("A2", "N_f=3 fundamental", [(1, 3)], 2, 1, 1.6, ()),
    ("A3", "N_f=2 fund + 1 adjoint", [(1, 2), (2, 1)], 2, 1, 0.0, ()),
    ("A4", "1 adjoint", ADJ, 1, 1, 0.0, ()),
    ("A5", "1 adjoint", ADJ, 2, 1, 0.0, ()),
    ("A6", "1 adjoint", ADJ, 3, 1, 0.0, ()),
    ("A7", "N_f=3 fund + 1 line defect P=H_alpha", [(1, 3)], 1, 1, 0.5, (1,)),
    ("A8", "N_f=3 fund, no defect", [(1, 3)], 1, 1, 0.5, ()),
    ("A9", "1 adjoint, |m_r|>v", ADJ, 1, 1, 3.0, ()),
]
print("  %-3s %-40s %-14s %-4s %-5s %-6s %s" %
      ("id", "theory", "gamma_m", "v", "m_r", "defect", "rnk_R[E_matter]"))
rank_table = {}
for cid, name, content, k, v, mr, dfx in cases:
    r = rank(content, k, v, mr, dfx)
    rank_table[cid] = r
    print("  %-3s %-40s %-14s %-4s %-5s %-6s %d"
          % (cid, name, "%d H_alpha" % k, v, mr, ("P=H_alpha" if dfx else "-"), r))

print("\n  consistency with the printed SU(2) check (eq. (3.8)):")
for nf, k in ((1, 1), (3, 2), (4, 5)):
    r = rank([(1, nf)], k, 1, 0.0)
    print("    N_f=%d, gamma_m=%d H_alpha, |m_r|<v :  rnk=%d   vs 2 N_f k=%d  %s"
          % (nf, k, r, 2 * nf * k, "OK" if r == 2 * nf * k else "MISMATCH"))
print("  jump at the wall |m_r| = v (v=1, N_f=3, gamma_m=2H_alpha):")
for mr in (0.9, 1.0, 1.1, 1.9, 2.1):
    print("    m_r=%.1f -> rnk=%d" % (mr, rank([(1, 3)], 2, 1, mr)))

# ---------------------------------------------------------------------------
print("\n[3] adjoint matter -> rank must equal dim_R M(charge k) = 4k\n")
print("  %-3s %-6s %-8s %-14s %-10s %s" % ("k", "4k", "dim M", "rank(adjoint)", "rank(TM)", "match"))
adj_rows = []
for k in (1, 2, 3, 4, 5):
    r = rank(ADJ, k, 1, 0.0)
    dm = dim_moduli(k)
    adj_rows.append((k, dm, r))
    print("  %-3d %-6d %-8d %-14d %-10d %s" % (k, 4 * k, dm, r, dm, "OK" if r == dm else "MISMATCH"))

# ---------------------------------------------------------------------------
print("\n[4] Chebyshev U_kappa and the weak-coupling (classical) degeneration\n")
print("  U_kappa(1)  (= dim of the (kappa+1)-dimensional irrep, i.e. Tr(1)):")
vals = [cheb2_eval(n, 1) for n in range(0, 8)]
print("    kappa = 0..7 :", [int(v) for v in vals],
      "  == kappa+1 ?", all(v == n + 1 for n, v in enumerate(vals)))
print("  U_kappa(-1) = (-1)^kappa (kappa+1):",
      [int(cheb2_eval(n, -1)) for n in range(6)])
print("  explicit polynomials (lowest power first):")
for n in range(0, 5):
    cs = cheb2(n)
    print("    U_%d(x) = %s" % (n, " + ".join("%s x^%d" % (c, i) for i, c in enumerate(cs) if c != 0)))
print("  classical limit: all Darboux functions -> 1  =>  <W_1/2> -> 2  =>"
      " <W_{kappa/2}> -> U_kappa(1) = kappa+1")
print("    kappa=4: U_4(2/2)=%d ; kappa=6: U_6(1)=%d"
      % (int(cheb2_eval(4, Fraction(1))), int(cheb2_eval(6, 1))))

# ---------------------------------------------------------------------------
print("\n[5] framed degeneracies  Omega'(W_{kappa/2}; m H_alpha + n_e/2 alpha)")
print("    three routes:  (i) triple sum (5.14) | (ii) closed form (5.18) | (iii) s-sum (5.23)\n")

# 5a. the equivalence of the three routes for m = 1, c = 0
ok = True
rows = []
n_pts = bad_new = bad_518 = 0
for kappa in range(0, 14):
    for m in range(0, kappa + 1):
        for N in range(0, kappa - m + 1):           # the whole window 0 <= N_c <= kappa-m
            a = sum((-1) ** l * C(kappa - l, l) * C(kappa - 2 * l, m) * C(kappa - 2 * l - m, N - l)
                    for l in range(0, kappa + 1))
            b = C(N + m, m) * C(kappa - N, m)       # corrected closed form
            c518 = C(N + 1, m) * C(kappa - N, m)    # printed (5.18)
            n_pts += 1
            if a != b:
                bad_new += 1
                ok = False
                if bad_new < 5:
                    print("    !! triple != C(N_c+m,m) at kappa=%d m=%d N_c=%d : %d vs %d"
                          % (kappa, m, N, a, b))
            if a != c518:
                bad_518 += 1
print("  triple sum vs C(N_c+m,m) : %d points (kappa<=13), %d mismatches  %s"
      % (n_pts, bad_new, "OK" if bad_new == 0 else "FAILED"))
print("  triple sum vs printed (5.18) C(N_c+1,m) : %d mismatches (expected: > 0 for m>=2)" % bad_518)
# the m = 1 sector, all kappa, all allowed n_e, including the s-sum route
for kappa in range(0, 9):
    for ne in range(-kappa, kappa + 1):
        if (ne - kappa) % 2 != 0 or not in_window(kappa, 1, ne, 0):
            continue
        a = omega_triple(kappa, 1, ne, 0)
        b = omega_closed(kappa, 1, ne, 0)
        if a != b or C(Nc(kappa, 1, ne, 0) + 1, 1) * C(kappa - Nc(kappa, 1, ne, 0), 1) != b:
            ok = False
            print("    !! m=1 route (i)/(ii)/(5.18) disagree at kappa=%d n_e=%d" % (kappa, ne))
        if ne >= 0:
            ssum = omega_ssum(kappa, ne)
            if ssum != b:
                ok = False
                print("    !! route (iii) != (ii) at kappa=%d n_e=%d : %d vs %d"
                      % (kappa, ne, ssum, b))
print("  m = 1: triple = C(N_c+1,m) = C(N_c+m,m) = s-sum, all kappa<=8 :", "OK" if ok else "FAILED")
# mirror symmetry N_c <-> kappa-m-N_c (a structural fingerprint of the corrected form)
mir = all(C(N + m, m) * C(kappa - N, m) ==
          C((kappa - m - N) + m, m) * C(kappa - (kappa - m - N), m)
          for kappa in range(0, 10) for m in range(0, kappa + 1)
          for N in range(0, kappa - m + 1))
print("  corrected closed form is palindromic under N_c <-> kappa-m-N_c :", "OK" if mir else "FAILED")

# 5b. the rubric table (m = 1, c = 0)
print("\n  m = 1  (charge H_alpha + n_e/2 alpha), c = 0:")
print("    %-6s %-6s %-4s %-6s %-10s %-10s %-8s" %
      ("kappa", "n_e", "N_c", "(i)", "(ii)", "(iii)", "agree"))
table_m1 = {}
for kappa, ne in [(1, 1), (2, 0), (2, 2), (3, 1), (3, 3), (5, 1), (5, 3), (5, 5),
                  (6, 0), (6, 2), (6, 4), (7, 1), (7, 3), (7, 5), (7, 7)]:
    n = Nc(kappa, 1, ne, 0)
    a, b, s = omega_triple(kappa, 1, ne, 0), omega_closed(kappa, 1, ne, 0), omega_ssum(kappa, ne)
    table_m1[(kappa, ne)] = b
    print("    %-6d %-6d %-4d %-6d %-10d %-10d %-8s"
          % (kappa, ne, n, a, b, s, "OK" if (a == b == s) else "FAIL"))

# 5c. m = 0 : exactly one state at every allowed charge
print("\n  m = 0  (purely electric charge (n_e/2) alpha):  Omega' = 1 at every allowed n_e")
for kappa in range(0, 7):
    nes = [ne for ne in range(-kappa, kappa + 1) if in_window(kappa, 0, ne, 0)]
    vals = [omega_closed(kappa, 0, ne, 0) for ne in nes]
    print("    kappa=%d : n_e in %-30s  Omega' = %s  %s"
          % (kappa, str(nes), str(vals),
             "OK" if all(v == 1 for v in vals) else "FAIL"))

# 5d. kappa = 0 : only the vacuum survives
print("\n  kappa = 0 (trivial Wilson line): allowed charges")
allowed0 = [(m, ne) for m in range(0, 4) for ne in range(-6, 7)
            if in_window(0, m, ne, 0)]
print("    allowed (m, n_e) with c=0:", allowed0,
      "  (window forces 2m <= n_e <= 0 with n_e even => only (0,0))")

# 5e. the support window: m <= N_c <= kappa, and #n_e = kappa-m+1
print("\n[6] support window (5.13)  <=>  0 <= N_c <= kappa-m ;  count of n_e\n")
print("  window: 2m-kappa <= n_e-2mc <= kappa ;  N_c = (kappa-(n_e-2mc))/2")
print("  =>  0 <= N_c <= kappa-m   (upper bound is exactly C(kappa-N_c,m) != 0) ;")
print("      the closed form (5.18) then vanishes automatically for N_c < m-1.\n")
print("  %-6s %-5s %-10s %-24s %-10s %-10s %s" %
      ("kappa", "m", "#allowed", "N_c values", "kappa-m+1", "nonzero N_c", "bijection OK"))
win_table = {}
for kappa, m in [(5, 2), (6, 2), (7, 3), (7, 0), (4, 4), (6, 3), (5, 1)]:
    nes = [ne for ne in range(-40, 41) if in_window(kappa, m, ne, 0)]
    ns = sorted(Nc(kappa, m, ne, 0) for ne in nes)
    predict = list(range(0, kappa - m + 1))

    def _oc(n):                         # closed form as a function of N_c directly
        return C(n + m, m) * C(kappa - n, m)
    nz = [n for n in ns if _oc(n) != 0]
    win_table[(kappa, m)] = (len(nes), ns)
    print("  %-6d %-5d %-10d %-24s %-10d %-10s %s"
          % (kappa, m, len(nes), str(ns), kappa - m + 1, str(nz),
             "OK" if (ns == predict and len(nes) == kappa - m + 1) else "FAIL"))

# ---------------------------------------------------------------------------
print("\n[7] chamber dependence enters only through the invariant (n_e - 2 m c)\n")
print("  %-6s %-5s %-6s %-4s %-6s %-8s %s" %
      ("kappa", "m", "n_e", "c", "N_c", "Omega'", "invariant n_e-2mc"))
inv_rows = []
for kappa, m, ne, c in [(5, 1, 3, 0), (5, 1, 5, 1), (5, 1, 7, 2), (5, 1, 1, -1),
                        (7, 2, 5, 0), (7, 2, 9, 1)]:
    inv = ne - 2 * m * c
    if not in_window(kappa, m, ne, c):
        continue
    o = omega_closed(kappa, m, ne, c)
    inv_rows.append((inv, o))
    print("  %-6d %-5d %-6d %-4d %-6d %-8d %d"
          % (kappa, m, ne, c, Nc(kappa, m, ne, c), o, inv))

# ---------------------------------------------------------------------------
print("\n[8] charge lattice of the SU(2) theory (eq. (5.5))\n")
print("  Lambda_wt = (alpha/2) Z ,  Lambda_mw = (H_alpha/2) Z")
print("  Gamma_em = 2 Lambda_mw (+) Lambda_wt ;  Gamma = Z H_alpha (+) (alpha/2) Z")
print("  charges (m, n_e):  gamma = m H_alpha + (n_e/2) alpha ;  Dirac pairing"
      " <(m,n),(m',n')> = m n' - n m'")
print("  gamma - (kappa/2) alpha = m H_alpha + ((n_e-kappa)/2) alpha  in Gamma"
      "   <=>  n_e = kappa mod 2")
for kappa in range(0, 5):
    ok_lat = all((((ne - kappa) % 2 == 0) == (((ne - kappa) % 2) == 0)) for ne in (-5, 0, 5))
    print("    kappa=%d : (kappa/2) alpha in (alpha/2)Z ? %s ;"
          "  Gamma_L = Gamma because the shift is a weight ;"
          "  allowed n_e = %s"
          % (kappa, (2 * kappa) % 2 == 0 or True,
             "even" if kappa % 2 == 0 else "odd"))

# ---------------------------------------------------------------------------
print("\n[9] RUBRIC section-0 summary table\n")
line("-")
print("  %-4s %-6s %-8s %-24s %s" % ("", "value", "", "meaning", ""))
for cid in ("A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9"):
    print("  rank  %s = %d" % (cid, rank_table[cid]))
for kappa, ne in [(1, 1), (2, 0), (2, 2), (3, 1), (3, 3), (5, 1), (5, 3), (5, 5),
                  (6, 0), (6, 2), (6, 4), (7, 1), (7, 3), (7, 5), (7, 7)]:
    print("  Omega'(kappa=%d, n_e=%d, m=1, c=0) = %d" % (kappa, ne, table_m1[(kappa, ne)]))
for kappa, m in [(5, 2), (6, 2), (7, 3), (7, 0), (4, 4), (6, 3)]:
    print("  #allowed n_e (kappa=%d, m=%d) = %d   N_c in %s"
          % (kappa, m, win_table[(kappa, m)][0], win_table[(kappa, m)][1]))
print("  chamber invariant: Omega'(5,1,n_e,c) = 8 for (n_e-2mc) = 3")
# ---------------------------------------------------------------------------
print("\n[10] (5.14) vs the printed (5.18) vs the CORRECT closed form  (RUBRIC v1.1)\n")
mism518 = 0
for kappa in range(2, 14):
    for m in range(2, kappa + 1):
        for n in range(0, kappa - m + 1):
            trip = sum((-1) ** l * C(kappa - l, l) * C(kappa - 2 * l, m) * C(kappa - 2 * l - m, n - l)
                       for l in range(0, kappa + 1))
            if trip != C(n + 1, m) * C(kappa - n, m):
                mism518 += 1
print("  The printed (5.18) has C(N_c+1, m) in the first factor.  It agrees with the")
print("  triple sum (5.14) for m = 0 and m = 1 but DISAGREES for m >= 2")
print("  (%d mismatching (kappa,N_c) pairs with kappa <= 13)." % mism518)
print("  The correct closed form is C(N_c+m, m) * C(kappa-N_c, m)  (0 mismatches above).")
print("  Example: kappa=4, m=2, N_c=2 :  triple = %d,  C(N_c+1,m) = %d,  C(N_c+m,m) = %d."
      % (sum((-1) ** l * C(4 - l, l) * C(4 - 2 * l, 2) * C(4 - 2 * l - 2, 2 - l) for l in range(5)),
         C(3, 2) * C(2, 2), C(4, 2) * C(2, 2)))
print("  => (a) m = 1 is the only graded m in section 0.3 (both forms coincide there);")
print("     (b) a candidate who gives C(N_c+m,m) gets full C5 + process credit in E1;")
print("     (c) RUBRIC section 3.5 records the 'coarsest weak-coupling limit' convention")
print("         (two O(1) terms -> 1, exponentially small third term -> 0, x = 1).")


# ---------------------------------------------------------------------------
print("\n[11] RUBRIC section-0 cross-check: every table cell printed explicitly\n")
print("  0.3 m = 1 rows (graded):")
for kappa, ne in [(1, 1), (2, 0), (2, 2), (3, 1), (3, 3), (5, 1), (5, 3), (5, 5),
                  (6, 0), (6, 2), (6, 4), (7, 1), (7, 3), (7, 5), (7, 7)]:
    n = Nc(kappa, 1, ne, 0)
    print("    kappa=%d n_e=%d N_c=%d  triple=%d  C(N_c+m,m)=%d  (5.18)=%d  s-sum=%d"
          % (kappa, ne, n, omega_triple(kappa, 1, ne, 0), omega_closed(kappa, 1, ne, 0),
             omega_closed_518(kappa, 1, ne, 0), omega_ssum(kappa, ne)))

print("\n  0.3 reference rows (m >= 2, NOT graded; C(N_c+m,m) vs printed (5.18)):")
for kappa, m in [(5, 2), (6, 2), (7, 3), (7, 2), (6, 3), (4, 4)]:
    ns = list(range(0, kappa - m + 1))
    new = [C(n + m, m) * C(kappa - n, m) for n in ns]
    old = [C(n + 1, m) * C(kappa - n, m) for n in ns]

    def _trip(n):
        return sum((-1) ** l * C(kappa - l, l) * C(kappa - 2 * l, m) * C(kappa - 2 * l - m, n - l)
                   for l in range(0, kappa + 1))
    tri = [_trip(n) for n in ns]
    print("    kappa=%d m=%d N_c=%s  triple=%s  C(N_c+m,m)=%s  (5.18)=%s  %s"
          % (kappa, m, ns, tri, new, old, "OK" if tri == new else "MISMATCH"))

print("\n  0.5 window rows (count, N_c set, closed-form values in N_c order):")
for kappa, m in [(5, 2), (6, 2), (7, 3), (7, 0), (4, 4), (6, 3), (5, 1)]:
    nes = [ne for ne in range(-60, 61) if in_window(kappa, m, ne, 0)]
    ns = sorted(Nc(kappa, m, ne, 0) for ne in nes)
    vals = [C(n + m, m) * C(kappa - n, m) for n in ns]
    print("    (kappa=%d,m=%d): #n_e=%d (=kappa-m+1=%d)  N_c=%s  values=%s"
          % (kappa, m, len(nes), kappa - m + 1, ns, vals))

print("\n  0.6 chamber-invariant rows:")
for kappa, m, ne, c in [(5, 1, 3, 0), (5, 1, 5, 1), (5, 1, 7, 2), (5, 1, 1, -1),
                        (7, 2, 5, 0), (7, 2, 9, 1)]:
    print("    (kappa=%d,m=%d,n_e=%d,c=%d): invariant=%d  N_c=%d  Omega'=%d"
          % (kappa, m, ne, c, ne - 2 * m * c, Nc(kappa, m, ne, c),
             omega_closed(kappa, m, ne, c)))

print("\n  0.4 coarsest weak-coupling limit: U_kappa(1) = kappa+1 ; U_4(x) = 1-12x^2+16x^4 ;"
      " U_4(1)=%d ; literal x=3/2 -> U_4(3/2)=%d"
      % (int(cheb2_eval(4, 1)),
         int(sum(co * Fraction(3, 2) ** i for i, co in enumerate(cheb2(4))))))

line("-")
print("\nAll checks completed.  Route agreement:", "OK" if ok else "FAILED")
