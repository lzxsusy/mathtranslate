#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AUTHOR-ONLY independent recomputation for sandbox sy0516_moduli_rs.

Paper: A. Giacchetto, D. Lewanski, "Les Houches lecture notes on moduli
spaces of Riemann surfaces", arXiv:2410.13273v2.

This script does NOT read, import or parse the paper.  It rebuilds every
expected number in grading/sy0516_moduli_rs_RUBRIC.md from first principles:

  1. The Witten-Kontsevich correlators from the base values
     <tau_0^3>_0 = 1 and <tau_1>_1 = 1/24, using the topological recursion
     (Virasoro constraints) implemented for an arbitrary distinguished
     insertion; the answer is checked to be independent of that choice.
  2. The genus-0 closed formula and the genus-1 closed formula, as two
     independent routes for the low-genus numerical entries.
  3. String and dilaton equations as independent checks for every entry
     that contains tau_0 or tau_1.
  4. M_{0,4}: the kappa_1 / psi / boundary integrals and the genus-one
     Mumford relation (the boundary class delta_1 includes the 1/2 from
     the two half-edges of each stable graph with one edge).
  5. The Givental rotation correlator on M_{0,4} for R(u)=exp(2u) and the
     trivial CohFT.
  6. The Kontsevich ribbon-graph normalization at (g,n)=(1,1).

Run:  python grading/_ref/sy0516_author_verify.py
"""

from fractions import Fraction
from functools import lru_cache
from math import factorial

# ----------------------------------------------------------------------------
# 0.  basic helpers
# ----------------------------------------------------------------------------

def dfact(n):
    """Double factorial, 0!! = 1!! = (-1)!! = 1."""
    if n <= 0:
        return 1
    r = 1
    while n > 0:
        r *= n
        n -= 2
    return r

def C(n, k):
    if k < 0 or n < 0 or k > n:
        return 0
    return factorial(n) // (factorial(k) * factorial(n - k))

def multinom(total, parts):
    if any(p < 0 for p in parts) or sum(parts) != total:
        return 0
    r = factorial(total)
    for p in parts:
        r //= factorial(p)
    return r

def F(x, y=None):
    return Fraction(x) if y is None else Fraction(x, y)

def show(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"

# ----------------------------------------------------------------------------
# 1.  Witten-Kontsevich correlators via the Virasoro / TR recursion (2.70)
# ----------------------------------------------------------------------------

@lru_cache(None)
def W(g, ds):
    """<tau_{d_1}...tau_{d_n}>_g, computed from the recursion (2.70)."""
    ds = tuple(sorted(ds, reverse=True))
    n = len(ds)
    if n == 0:
        return F(0)
    if 2 * g - 2 + n <= 0:
        return F(0)
    if sum(ds) != 3 * g - 3 + n:
        return F(0)
    if g == 0 and n == 3 and ds == (0, 0, 0):
        return F(1)
    if g == 1 and n == 1 and ds == (1,):
        return F(1, 24)
    d1 = ds[0]
    rest = ds[1:]
    total = F(0)
    for j, dm in enumerate(rest):
        if d1 + dm - 1 < 0:
            continue
        coeff = F(dfact(2 * d1 + 2 * dm - 1),
                  dfact(2 * d1 + 1) * dfact(2 * dm - 1))
        newds = (d1 + dm - 1,) + rest[:j] + rest[j + 1:]
        total += coeff * W(g, newds)
    for a in range(0, d1 - 1):
        b = d1 - 2 - a
        coeff = F(1, 2) * F(dfact(2 * a + 1) * dfact(2 * b + 1),
                            dfact(2 * d1 + 1))
        total += coeff * W(g - 1, (a, b) + rest)
        k = len(rest)
        for mask in range(1 << k):
            I1 = tuple(rest[i] for i in range(k) if (mask >> i) & 1)
            I2 = tuple(rest[i] for i in range(k) if not ((mask >> i) & 1))
            for g1 in range(0, g + 1):
                total += coeff * W(g1, (a,) + I1) * W(g - g1, (b,) + I2)
    return total

def W_first(g, ds, first_index):
    """Top-level recursion with another insertion distinguished (symmetry check)."""
    ds = list(ds)
    d1 = ds.pop(first_index)
    n = len(ds) + 1
    if 2 * g - 2 + n <= 0:
        return F(0)
    if sum(ds) + d1 != 3 * g - 3 + n:
        return F(0)
    Rest = tuple(sorted(ds, reverse=True))
    total = F(0)
    for j, dm in enumerate(Rest):
        if d1 + dm - 1 < 0:
            continue
        coeff = F(dfact(2 * d1 + 2 * dm - 1),
                  dfact(2 * d1 + 1) * dfact(2 * dm - 1))
        total += coeff * W(g, (d1 + dm - 1,) + Rest[:j] + Rest[j + 1:])
    for a in range(0, d1 - 1):
        b = d1 - 2 - a
        coeff = F(1, 2) * F(dfact(2 * a + 1) * dfact(2 * b + 1),
                            dfact(2 * d1 + 1))
        total += coeff * W(g - 1, (a, b) + Rest)
        k = len(Rest)
        for mask in range(1 << k):
            I1 = tuple(Rest[i] for i in range(k) if (mask >> i) & 1)
            I2 = tuple(Rest[i] for i in range(k) if not ((mask >> i) & 1))
            for g1 in range(0, g + 1):
                total += coeff * W(g1, (a,) + I1) * W(g - g1, (b,) + I2)
    return total

# ----------------------------------------------------------------------------
# 2.  closed forms in genus 0 and genus 1  (independent routes)
# ----------------------------------------------------------------------------

def genus0(ds):
    n = len(ds)
    if n < 3 or sum(ds) != n - 3:
        return F(0)
    return F(multinom(n - 3, list(ds)))

def genus1(ds):
    n = len(ds)
    if n < 1 or sum(ds) != n:
        return F(0)
    first = F(multinom(n, list(ds)))
    second = F(0)
    for mask in range(1 << n):
        eps = [(mask >> i) & 1 for i in range(n)]
        k = sum(eps)
        if k < 2:
            continue
        parts = [ds[i] - eps[i] for i in range(n)]
        if any(p < 0 for p in parts):
            continue
        second += F(multinom(n - k, parts)) * factorial(k - 2)
    return (first - second) / 24

# ----------------------------------------------------------------------------
# 3.  checks: string / dilaton / symmetry
# ----------------------------------------------------------------------------

def string_check(g, ds):
    ds = tuple(ds)
    if 0 not in ds:
        return None
    idx = ds.index(0)
    rest = list(ds[:idx] + ds[idx + 1:])
    rhs = F(0)
    for i, x in enumerate(rest):
        if x > 0:
            nr = list(rest)
            nr[i] = x - 1
            rhs += W(g, tuple(sorted(nr, reverse=True)))
    return (W(g, ds), rhs, W(g, ds) == rhs)

def dilaton_check(g, ds):
    ds = tuple(ds)
    if 1 not in ds:
        return None
    idx = ds.index(1)
    rest = list(ds[:idx] + ds[idx + 1:])
    m = len(rest)
    lhs = W(g, ds)
    rhs = F(2 * g - 2 + m) * W(g, tuple(sorted(rest, reverse=True)))
    return (lhs, rhs, lhs == rhs)

def symmetry_check(g, ds):
    base = W(g, ds)
    for k in range(len(ds)):
        if W_first(g, ds, k) != base:
            return (False, k, base, W_first(g, ds, k))
    return (True, None, base, None)

# ----------------------------------------------------------------------------
# 4.  M_{0,4}, kappa_1, psi, boundary, and Givental rotation
# ----------------------------------------------------------------------------

def M04_data():
    int_kappa1 = W(0, (2, 0, 0, 0, 0))
    int_psi = W(0, (1, 0, 0, 0))
    sum_psi = 4 * int_psi
    # Stable graphs of type (0,4) with one edge: the three unordered 2+2
    # splittings.  The boundary pushforward j_* counts the two orderings of
    # the two half-edges of the node, hence 2*3 = 6, and delta_1 has 1/2.
    ordered_splittings = sum(1 for mask in range(1 << 4)
                             if bin(mask).count('1') == 2)
    j_push = ordered_splittings * W(0, (0, 0, 0))
    delta1 = F(1, 2) * j_push
    H1 = int_kappa1 - sum_psi + delta1
    return int_kappa1, int_psi, sum_psi, delta1, H1

def givental_M04(a=2):
    R1 = F(a)
    E00 = F(-a)
    int_kappa1, int_psi, sum_psi, delta1, H1 = M04_data()
    integral = R1 * sum_psi + 3 * E00 * int_kappa1
    return integral, R1, E00, sum_psi, int_kappa1

def kontsevich_11():
    return F(2, 1) * F(1, 6) * F(1, 2) ** 3

# ----------------------------------------------------------------------------
# 5.  the numerical task table
# ----------------------------------------------------------------------------

TASKS = [
    ("V1a", (1, (1, 1, 1, 1, 1)), F(1)),
    ("V1b", (1, (3, 1, 1, 0, 0)), F(1, 2)),
    ("V2a", (2, (2, 2, 2)), F(7, 240)),
    ("V2b", (2, (4, 2, 0)), F(11, 1440)),
    ("V2c", (2, (0, 3, 3)), F(29, 2880)),
    ("V3a", (3, (3, 3, 3)), F(583, 96768)),
    ("V3b", (3, (1, 4, 4)), F(607, 241920)),
    ("V3c", (3, (0, 4, 5)), F(37, 48384)),
    ("V4a", (4, (5, 6)), F(487, 18579456)),
    ("V4b", (4, (2, 4, 6)), F(1081, 2322432)),
]

def main():
    line = "=" * 92
    print(line)
    print("AUTHOR INDEPENDENT RECOMPUTATION  --  sandbox sy0516_moduli_rs")
    print("Paper: Giacchetto-Lewanski, arXiv:2410.13273v2")
    print("No paper is read/imported.  Everything below is rebuilt from the")
    print("two base correlators and the recursion (2.70).")
    print(line)

    print("\n[1] RECURSION SELF-TEST (six values printed in Table 1)")
    known = [
        (1, (1,), "1/24"), (1, (2, 1, 0), "1/12"), (2, (4,), "1/1152"),
        (2, (3, 2), "29/5760"), (3, (7,), "1/82944"), (4, (10,), "1/7962624"),
    ]
    ok = True
    for g, ds, exp in known:
        got = show(W(g, ds))
        flag = "OK" if got == exp else "FAIL"
        ok &= got == exp
        print(f"    ({g}, {ds}) = {got:>12s}  expected {exp:>12s}  [{flag}]")
    print("    all self-tests:", "PASS" if ok else "FAIL")

    print("\n[2] RUBRIC SECTION 0 TABLE  (V1-V4: psi intersection numbers)")
    print("    id     (g; d_1,...,d_n)                 value        "
          "closed(g0/g1)    string   dilaton  symmetry")
    all_ok = True
    for tid, (g, ds), exp in TASKS:
        got = W(g, ds)
        closed = genus0(ds) if g == 0 else (genus1(ds) if g == 1 else None)
        sc = string_check(g, ds)
        dc = dilaton_check(g, ds)
        sy = symmetry_check(g, ds)
        cflag = "n/a" if closed is None else ("OK" if closed == got else "FAIL")
        if closed is not None:
            all_ok &= closed == got
        sflag = "n/a" if sc is None else ("OK" if sc[2] else "FAIL")
        if sc is not None:
            all_ok &= sc[2]
        dflag = "n/a" if dc is None else ("OK" if dc[2] else "FAIL")
        if dc is not None:
            all_ok &= dc[2]
        all_ok &= sy[0]
        print(f"    {tid:5s} ({g}; {','.join(map(str, ds)):>13s})"
              f"  {show(got):>13s}   {cflag:5s}           "
              f"{sflag:4s}    {dflag:4s}    {'OK' if sy[0] else 'FAIL'}")
        if got != exp:
            all_ok = False
            print(f"        *** EXPECTED {show(exp)} MISMATCH ***")
    print("    all V1-V4 values:", "PASS" if all_ok else "FAIL")

    print("\n[3] V5  GIVENTAL ROTATION ON M_{0,4}, R(u)=exp(2u)")
    integral, R1, E00, sum_psi, int_kappa1 = givental_M04(2)
    print(f"    R_1 = {show(R1)},  E_{{0,0}} = {show(E00)},  "
          f"int sum psi_i = {show(sum_psi)},  int kappa_1 = {show(int_kappa1)}")
    print(f"    int R Omega_{{0,4}} = R_1 * int sum psi + 3 E_00 * int kappa_1"
          f" = {show(integral)}")
    print("    expected 2 ->", "PASS" if integral == 2 else "FAIL")

    print("\n[4] V6  M_{0,4}: kappa_1, psi, boundary, genus-one Mumford relation")
    int_kappa1, int_psi, sum_psi2, delta1, H1 = M04_data()
    print(f"    int kappa_1 = {show(int_kappa1)}")
    print(f"    int psi_i   = {show(int_psi)}  -> sum_i = {show(sum_psi2)}")
    print(f"    int delta_1 = {show(delta1)}   (j_* ordered two half-edges, 1/2)")
    print(f"    H^1_{{0,4}} = kappa_1 - sum psi_i + delta_1 = {show(H1)}")
    print("    expected 1, 4, 3, 0 ->",
          "PASS" if (int_kappa1, sum_psi2, delta1, H1) == (1, 4, 3, 0) else "FAIL")

    print("\n[5] EXTRA CHECKS")
    print(f"    Kontsevich (1,1): 2*(1/6)*(1/2)^3 = {show(kontsevich_11())}  (expected 1/24)")
    for g, ds, exp in [(0, (0, 0, 0), "1"), (1, (1,), "1/24"),
                       (1, (1, 1, 1, 1), "1/4")]:
        print(f"    <{ds}>_{g} = {show(W(g, ds))} (expected {exp})")
    print("\nDone.  Every number in the RUBRIC section-0 table is printed above.")
    print(line)

if __name__ == "__main__":
    main()
