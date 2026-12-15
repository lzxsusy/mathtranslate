#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AUTHOR-ONLY independent recomputation for sandbox sy0523_elliptic_qft.

Paper: Daniel Berwick-Evans, "Elliptic cohomology and quantum field theory",
arXiv:2408.07693v1.

This script does NOT read, import or parse the paper.  It rebuilds every
expected number in grading/sy0523_elliptic_qft_RUBRIC.md from first principles:

  1. V1  Spin structures on a genus-g surface: enumerate the quadratic
          refinements of the symplectic intersection form on H_1(Sigma;F_2)
          and count the Arf invariant.  At g=1 this reproduces the paper's
          4 spin structures (3 even, 1 odd).
  2. V2  The anomaly shift: the q-normalisation together with the 24th-root
          anomaly character forces the eigenvalues of rP(r) to be k + n/24
          (the paper's Figure 6 caption and (50)); in a chiral theory
          H_-^{(r)}=0, hence H=P and the eigenvalues of H are (k+n/24)/r.
  3. V3  The Dedekind eta function has weight 1/2 and multiplier generating
          the Z/24 character chi.  Thus eta^n Z has weight +n/2 while
          Z/eta^n has weight -n/2, and chi^n has order 24/gcd(n,24).
  4. V4  Complex Clifford algebras Cl_n = M_{2^m}(C) (n=2m) and the unique
          graded irreducible module Lambda^*(C^m) of total dimension 2^m,
          with even and odd dimensions 2^{m-1}|2^{m-1}.
  5. V5  For n=8 and the normalised weight-4 Eisenstein series E_4, expand
          E_4 * eta^8 = q^{1/3} * (a_0 + a_1 q + a_2 q^2 + a_3 q^3 + ...)
          and verify the integrality and the sign of a_3 (the multiplicity
          construction (51) of the paper needs non-negative a_k).

Only standard library (fractions, math) is used.  Run:
    python grading/_ref/sy0523_author_verify.py
"""

from fractions import Fraction
from math import comb, gcd


# ---------------------------------------------------------------------------
# 0.  small helpers
# ---------------------------------------------------------------------------

def frac(x, y=None):
    return Fraction(x) if y is None else Fraction(x, y)


def show(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


# ---------------------------------------------------------------------------
# 1.  V1: spin structures by quadratic enhancements of the symplectic form
# ---------------------------------------------------------------------------

def spin_structure_counts(g):
    """Count q: F_2^{2g} -> F_2 with q(v+w)=q(v)+q(w)+omega(v,w).

    A quadratic refinement is determined by its values on a symplectic basis
    e_1,f_1,...,e_g,f_g (2g bits).  Its Arf invariant is
        Arf(q) = sum_i q(e_i) q(f_i)  (mod 2).
    """
    counts = {0: 0, 1: 0}
    for mask in range(1 << (2 * g)):
        bits = [(mask >> i) & 1 for i in range(2 * g)]
        arf = 0
        for i in range(g):
            arf ^= bits[2 * i] & bits[2 * i + 1]
        counts[arf] += 1
    return counts[0] + counts[1], counts[0], counts[1]


# ---------------------------------------------------------------------------
# 2.  V2: anomaly shift and chiral spectrum
# ---------------------------------------------------------------------------

def momentum_levels(n, r, count=3):
    """Three smallest non-negative eigenvalues of rP(r), and of H in the
    chiral case H_-^{(r)}=0 (so H=P).  rP(r) = k + n/24, k in Z."""
    levels = []
    k = 0
    while len(levels) < count:
        val = frac(24 * k + n, 24)
        if val >= 0:
            levels.append(val)
        k += 1
    rp = levels
    H = [x / r for x in rp]
    return rp, H


# ---------------------------------------------------------------------------
# 3.  V3: modular weights and anomaly character
# ---------------------------------------------------------------------------

def weight_data(n):
    """chi^n has order 24/gcd(n,24).  eta^n Z (resp. Z/eta^n) has weight +n/2
    (resp. -n/2), because eta has weight 1/2."""
    order = 24 // gcd(abs(n), 24)
    w_plus = frac(n, 2)
    w_minus = frac(-n, 2)
    return order, w_minus, w_plus


# ---------------------------------------------------------------------------
# 4.  V4: complex Clifford algebras and their graded irreducible modules
# ---------------------------------------------------------------------------

def clifford_module_data(n):
    """For n = 2m, Cl_n = M_{2^m}(C); the unique graded irreducible module is
    Lambda^*(C^m), with even/odd dimensions 2^{m-1}|2^{m-1} and total 2^m."""
    if n % 2 != 0:
        raise ValueError("this table is for even n")
    m = n // 2
    total = 2 ** m
    even = sum(comb(m, j) for j in range(m + 1) if j % 2 == 0)
    odd = sum(comb(m, j) for j in range(m + 1) if j % 2 == 1)
    dim_cl = 2 ** n
    return dim_cl, total, even, odd


# ---------------------------------------------------------------------------
# 5.  V5: eta^8, E_4 and the split-off of integral modular forms
# ---------------------------------------------------------------------------

def eta_power_product_series(power, N):
    """Coefficients of prod_{k>=1} (1-q^k)^power up to q^N."""
    P = [0] * (N + 1)
    P[0] = 1
    for k in range(1, N + 1):
        new = [0] * (N + 1)
        for j in range(0, min(power, N // k) + 1):
            c = comb(power, j) * ((-1) ** j)
            for i in range(0, N + 1 - j * k):
                new[i + j * k] += P[i] * c
        P = new
    return P


def e4_series(N):
    """Normalised weight-4 Eisenstein series: 1 + 240 sum sigma_3(k) q^k."""
    E = [0] * (N + 1)
    E[0] = 1
    for k in range(1, N + 1):
        sigma3 = sum(d ** 3 for d in range(1, k + 1) if k % d == 0)
        E[k] = 240 * sigma3
    return E


def v5_coefficients(N=8, order=4):
    """Compute rho and a_0..a_{order-1} for f=E_4, n=8:
       f eta^n = q^rho * (a_0 + a_1 q + ...)."""
    n = N
    P = eta_power_product_series(n, order - 1)
    E = e4_series(order - 1)
    product = [sum(E[i] * P[k - i] for i in range(k + 1))
               for k in range(order)]
    # eta^n = q^{n/24} prod.  Since E_4 has constant term 1, rho = n/24.
    rho = frac(n, 24)
    return rho, product


# ---------------------------------------------------------------------------
# 6.  main
# ---------------------------------------------------------------------------

def main():
    line = "=" * 92
    print(line)
    print("AUTHOR INDEPENDENT RECOMPUTATION  --  sandbox sy0523_elliptic_qft")
    print("Paper: D. Berwick-Evans, arXiv:2408.07693v1")
    print("No paper is read/imported.  Everything below is rebuilt from")
    print("quadratic refinements, the anomaly shift, the Dedekind eta")
    print("normalisation, Clifford algebra theory and the E_4 q-expansion.")
    print(line)

    rows = []  # (id, quantity, expected)  -- one row per number

    # ---------------- V1 ----------------
    print("\n[V1] SPIN STRUCTURES  (quadratic refinements of the F_2 symplectic form)")
    for g in (1, 2, 3):
        total, even, odd = spin_structure_counts(g)
        print(f"    genus {g}: total={total:<3d} even={even:<3d} odd={odd:<3d}"
              f"  (even-odd={even-odd}, 2^g={2**g})")
        if g == 1:
            assert (total, even, odd) == (4, 3, 1), "paper's torus count fails"
        if g == 2:
            rows += [("V1a", "g=2 total", total),
                     ("V1b", "g=2 even (Arf=0)", even),
                     ("V1c", "g=2 odd (Arf=1)", odd)]
        if g == 3:
            rows += [("V1d", "g=3 total", total),
                     ("V1e", "g=3 even (Arf=0)", even),
                     ("V1f", "g=3 odd (Arf=1)", odd)]
        assert even - odd == 2 ** g

    # ---------------- V2 ----------------
    print("\n[V2] ANOMALY SHIFT AND CHIRAL SPECTRUM")
    for n, r in ((7, 3), (8, 5)):
        rp, H = momentum_levels(n, r)
        print(f"    n={n}, r={r}:  rP levels = {[show(x) for x in rp]}")
        print(f"                  H levels (chiral H_-=0) = {[show(x) for x in H]}")
        if (n, r) == (7, 3):
            rows += [("V2a", "n=7,r=3 rP level 1", rp[0]),
                     ("V2b", "n=7,r=3 rP level 2", rp[1]),
                     ("V2c", "n=7,r=3 rP level 3", rp[2]),
                     ("V2d", "n=7,r=3 H level 1", H[0]),
                     ("V2e", "n=7,r=3 H level 2", H[1]),
                     ("V2f", "n=7,r=3 H level 3", H[2])]
        else:
            rows += [("V2g", "n=8,r=5 rP level 1", rp[0]),
                     ("V2h", "n=8,r=5 rP level 2", rp[1]),
                     ("V2i", "n=8,r=5 rP level 3", rp[2]),
                     ("V2j", "n=8,r=5 H level 1", H[0]),
                     ("V2k", "n=8,r=5 H level 2", H[1]),
                     ("V2l", "n=8,r=5 H level 3", H[2])]
        # consistency: H = (rP)/r, and rP = k+n/24
        for i, x in enumerate(rp):
            assert x == frac(24 * i + n, 24)
            assert H[i] == x / r

    # ---------------- V3 ----------------
    print("\n[V3] MODULAR WEIGHTS AND ORDER OF chi^n")
    for n in (7, 8, 18):
        order, w_minus, w_plus = weight_data(n)
        print(f"    n={n:>2d}: order(chi^n)={order:<2d}  w_-={show(w_minus):>5s}"
              f"  w_+={show(w_plus):>5s}")
        assert w_minus + w_plus == 0
        assert order == 24 // gcd(n, 24)
        if n == 7:
            rows += [("V3a", "n=7 order", order),
                     ("V3b", "n=7 w_-", w_minus),
                     ("V3c", "n=7 w_+", w_plus)]
        if n == 8:
            rows += [("V3d", "n=8 order", order),
                     ("V3e", "n=8 w_-", w_minus),
                     ("V3f", "n=8 w_+", w_plus)]
        if n == 18:
            rows += [("V3g", "n=18 order", order),
                     ("V3h", "n=18 w_-", w_minus),
                     ("V3i", "n=18 w_+", w_plus)]

    # ---------------- V4 ----------------
    print("\n[V4] COMPLEX CLIFFORD ALGEBRAS Cl_n AND THEIR GRADED IRREDUCIBLE MODULES")
    for n in (2, 4, 6):
        dim_cl, total, even, odd = clifford_module_data(n)
        print(f"    n={n}: dim_C Cl_n={dim_cl:<3d}  module total={total:<2d}"
              f"  sdim=({even}|{odd})")
        assert even == odd
        assert total == even + odd
        assert 2 * even == total
        if n == 2:
            rows += [("V4a", "n=2 dim Cl", dim_cl),
                     ("V4b", "n=2 module total", total),
                     ("V4c", "n=2 even", even),
                     ("V4d", "n=2 odd", odd)]
        if n == 4:
            rows += [("V4e", "n=4 dim Cl", dim_cl),
                     ("V4f", "n=4 module total", total),
                     ("V4g", "n=4 even", even),
                     ("V4h", "n=4 odd", odd)]
        if n == 6:
            rows += [("V4i", "n=6 dim Cl", dim_cl),
                     ("V4j", "n=6 module total", total),
                     ("V4k", "n=6 even", even),
                     ("V4l", "n=6 odd", odd)]

    # ---------------- V5 ----------------
    print("\n[V5] E_4 * eta^8 = q^rho * (a_0 + a_1 q + a_2 q^2 + a_3 q^3 + ...)")
    rho, a = v5_coefficients(N=8, order=4)
    print(f"    rho = {show(rho)}")
    print(f"    a_0..a_3 = {a}")
    print(f"    a_3 = {a[3]}  (negative -> literal non-negative multiplicity fails)")
    assert rho == frac(1, 3)
    assert a == [1, 232, 260, -5760], f"unexpected E_4 eta^8 coefficients: {a}"
    rows += [("V5a", "rho", rho),
             ("V5b", "a_0", a[0]),
             ("V5c", "a_1", a[1]),
             ("V5d", "a_2", a[2]),
             ("V5e", "a_3", a[3])]

    # ---------------- rubric-section-0 table ----------------
    print("\n" + line)
    print("RUBRIC SECTION 0 TABLE  (every expected number, one per row)")
    print(line)
    expected = {
        "V1a": 16, "V1b": 10, "V1c": 6, "V1d": 64, "V1e": 36, "V1f": 28,
        "V2a": frac(7, 24), "V2b": frac(31, 24), "V2c": frac(55, 24),
        "V2d": frac(7, 72), "V2e": frac(31, 72), "V2f": frac(55, 72),
        "V2g": frac(1, 3), "V2h": frac(4, 3), "V2i": frac(7, 3),
        "V2j": frac(1, 15), "V2k": frac(4, 15), "V2l": frac(7, 15),
        "V3a": 24, "V3b": frac(-7, 2), "V3c": frac(7, 2),
        "V3d": 3, "V3e": -4, "V3f": 4,
        "V3g": 4, "V3h": -9, "V3i": 9,
        "V4a": 4, "V4b": 2, "V4c": 1, "V4d": 1,
        "V4e": 16, "V4f": 4, "V4g": 2, "V4h": 2,
        "V4i": 64, "V4j": 8, "V4k": 4, "V4l": 4,
        "V5a": frac(1, 3), "V5b": 1, "V5c": 232, "V5d": 260, "V5e": -5760,
    }
    got = {rid: value for rid, _, value in rows}
    ok = True
    for rid, _, value in rows:
        exp = expected[rid]
        flag = "OK" if value == exp else "FAIL"
        if value != exp:
            ok = False
        print(f"    {rid:4s}  {show(value):>10s}   expected {show(exp):>10s}   [{flag}]")
    assert set(got) == set(expected)
    print(f"    rows: {len(rows)}   all rows:", "PASS" if ok else "FAIL")

    # ---------------- extra independent checks ----------------
    print("\n[EXTRA] independent consistency checks")
    # K-theory coefficient groups / ABS: for even n, graded Cl_n modules modulo
    # those extending to Cl_{-1} tensor Cl_n give Z; for odd n, 0.
    print("    K_n(pt) pattern for n=0..5: Z,0,Z,0,Z,0 (ABS)")
    # eta multiplier under T: eta(tau+1)=exp(2*pi*i/24) eta(tau), so
    # chi^n(T)=exp(2*pi*i*n/24), which has order 24/gcd(n,24).
    for n in (7, 8, 18):
        print(f"    eta^{n}(tau+1)/eta^{n}(tau) = exp(2*pi*i*{n}/24);"
              f" order {24 // gcd(n, 24)}")
    # torus check
    t, e, o = spin_structure_counts(1)
    print(f"    torus spin structures: {t} total, {e} even, {o} odd"
          f"  (paper: 4, 3, 1)")
    # E_4 first coefficients and eta^8 first coefficients
    E4 = e4_series(3)
    P8 = eta_power_product_series(8, 3)
    print(f"    E_4 = {E4}  (1 + 240q + 2160q^2 + 6720q^3)")
    print(f"    prod(1-q^k)^8 = {P8}  (1 - 8q + 20q^2 + 0q^3)")
    print(f"    E_4 * prod(1-q^k)^8 = {[sum(E4[i] * P8[k - i] for i in range(k + 1)) for k in range(4)]}")
    print("\nDone.  Every number in RUBRIC section 0 is printed above.")
    print(line)


if __name__ == "__main__":
    main()
