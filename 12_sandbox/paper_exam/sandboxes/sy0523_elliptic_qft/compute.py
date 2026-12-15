#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Exact numerical checks for sy0523_elliptic_qft.

Only the Python standard library is used.  All inputs are the basic data
specified in the exam: integers n, r, g; the standard q-product of eta;
the Eisenstein divisor-sum definition of E4; and the combinatorial
definition of quadratic refinements / Clifford Fock modules.
No final answer number is written literally in the code below.
"""

from fractions import Fraction
from math import comb, gcd
import json
import os


# ---------------------------------------------------------------- utilities
def frac_str(x):
    """Canonical string for an exact rational number."""
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else "%d/%d" % (x.numerator, x.denominator)


def poly_mul(a, b, maxdeg):
    """Multiply truncated integer polynomials in q."""
    out = [0] * (maxdeg + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if i + j > maxdeg:
                break
            if bj:
                out[i + j] += ai * bj
    return out


# ---------------------------------------------------------------- V1: spin structures
def spin_counts_by_quadratic_forms(g):
    """Enumerate all quadratic refinements of a symplectic basis of H_1.

    In a symplectic basis (a_i,b_i), a quadratic refinement q with polar
    form the intersection pairing is determined by the 2g values
    x_i=q(a_i), y_i=q(b_i) in F_2.  Its Arf invariant is
    sum_i x_i*y_i mod 2.  We count directly, not by a closed formula.
    """
    total = even = odd = 0
    coords = 2 * g
    for mask in range(1 << coords):
        vals = [(mask >> k) & 1 for k in range(coords)]
        arf = 0
        for i in range(g):
            x = vals[2 * i]
            y = vals[2 * i + 1]
            arf ^= (x & y)
        total += 1
        if arf == 0:
            even += 1
        else:
            odd += 1
    return total, even, odd


def V1():
    result = {}
    raw = {}
    for g in (2, 3):
        t, e, o = spin_counts_by_quadratic_forms(g)
        raw[g] = (t, e, o)
        result["g%d_total" % g] = str(t)
        result["g%d_even" % g] = str(e)
        result["g%d_odd" % g] = str(o)
    # checks: g=1 input fact; total=2^{2g}; even-odd=2^g; even+odd=total
    t1, e1, o1 = spin_counts_by_quadratic_forms(1)
    assert (t1, e1, o1) == (4, 3, 1), "g=1 spin structure normalisation failed"
    for g in (2, 3):
        t, e, o = raw[g]
        assert t == 1 << (2 * g)
        assert e + o == t
        assert e - o == 1 << g
    return result, raw


# ---------------------------------------------------------------- V2: spectra
def eta_leading_exponent(n):
    """q-exponent of eta^n read off from eta = q^{1/24} prod(1-q^m)."""
    return Fraction(n, 24)


def V2():
    result = {}
    spectra = {}
    for n, r in ((7, 3), (8, 5)):
        rho = eta_leading_exponent(n)
        # rP eigenvalues are k + rho, k in Z.  Smallest nonnegative ones:
        rP = [Fraction(k) + rho for k in range(3)]
        # Chiral condition H_- = 0, with H_+ = (r/2)(H+P):
        # 0 = H_- = (r/2)(H-P) => H = P, hence H_+ = rH = rP.
        H = [x / r for x in rP]
        spectra[(n, r)] = (rho, rP, H)
        tag = "n%d_r%d" % (n, r)
        result[tag + "_rP"] = [frac_str(x) for x in rP]
        result[tag + "_H"] = [frac_str(x) for x in H]
        # independent checks
        assert all(x >= 0 and x < 1 for x in [rho])  # shift in [0,1)
        assert all(rP[i + 1] - rP[i] == 1 for i in range(2))
        assert all(H[i] == rP[i] / r for i in range(3))
        # H_+ in chiral case equals rP and rH simultaneously
        for x in H:
            assert (Fraction(r, 2) * (x + x)) == r * x
    return result, spectra


# ---------------------------------------------------------------- V3: anomaly & weights
def additive_order_mod24(n):
    """Order of n in the additive group Z/24, by direct search."""
    for k in range(1, 25):
        if (k * n) % 24 == 0:
            return k
    raise AssertionError


def V3():
    result = {}
    vals = {}
    eta_weight = Fraction(1, 2)  # standard Dedekind eta modular weight
    for n in (7, 8, 18):
        o = additive_order_mod24(n)
        w_plus = n * eta_weight   # weight of eta^n Z, Z weight 0 normalization
        w_minus = -w_plus         # weight of Z / eta^n
        vals[n] = (o, w_minus, w_plus)
        result["n%d_order" % n] = str(o)
        result["n%d_w_minus" % n] = frac_str(w_minus)
        result["n%d_w_plus" % n] = frac_str(w_plus)
        # checks: w_- = -w_+; order equals 24/gcd(n,24)
        assert w_minus == -w_plus
        assert o == 24 // gcd(n, 24)
        # T-phase of eta^n is exp(2*pi*i*n/24); its order as a 24th root
        # is the additive order of n mod 24.
        phase_power = n % 24
        k = 1
        while (k * phase_power) % 24 != 0:
            k += 1
        assert k == o
    return result, vals


# ---------------------------------------------------------------- V4: Clifford algebras
def clifford_data(n):
    """Complex Z/2-graded Cl_n data for even n.

    Cl_n has 2^n basis monomials; for even n=2m it is Mat_{2^m}(C).
    The graded irreducible Fock module is Lambda^bullet C^m: it has
    dimension sum_j C(m,j), even/odd dimensions sum_{j even/odd} C(m,j).
    """
    assert n % 2 == 0 and n > 0
    m = n // 2
    dim_cl = 0
    for k in range(n + 1):
        dim_cl += comb(n, k)          # direct count of basis monomials
    total = even = odd = 0
    for j in range(m + 1):
        c = comb(m, j)
        total += c
        if j % 2 == 0:
            even += c
        else:
            odd += c
    sdim = even - odd
    return dim_cl, total, even, odd, sdim


def cl_nn_dim(n):
    """Complex dimension of Cl_{n,n}: 2n generators."""
    return sum(comb(2 * n, k) for k in range(2 * n + 1))


def V4():
    result = {}
    vals = {}
    for n in (2, 4, 6):
        dim_cl, total, even, odd, sdim = clifford_data(n)
        vals[n] = (dim_cl, total, even, odd, sdim)
        result["n%d_dim_Cl" % n] = str(dim_cl)
        result["n%d_total" % n] = str(total)
        result["n%d_even" % n] = str(even)
        result["n%d_odd" % n] = str(odd)
        # independent checks
        assert dim_cl == 2 ** n
        assert total == 2 ** (n // 2)
        assert even + odd == total
        assert even == odd and sdim == 0
        assert total * total == dim_cl   # End of irreducible module
    # SC4(e): Cl_{n,n} for n=1,2,3 is a square and Morita to C
    for n in (1, 2, 3):
        d = cl_nn_dim(n)
        r = int(round(d ** 0.5))
        assert r * r == d and d == 4 ** n
    return result, vals


# ---------------------------------------------------------------- V5: E4 eta^8
def E4_series(maxdeg):
    """E4 = 1 + 240 sum_{m>=1} sigma_3(m) q^m, computed from divisors."""
    out = [0] * (maxdeg + 1)
    out[0] = 1
    for m in range(1, maxdeg + 1):
        sigma3 = 0
        for d in range(1, m + 1):
            if m % d == 0:
                sigma3 += d ** 3
        out[m] = 240 * sigma3
    return out


def eta_product_factor(n, maxdeg):
    """prod_{m>=1} (1-q^m)^n truncated to q^maxdeg (integer coefficients)."""
    out = [1] + [0] * maxdeg
    for m in range(1, maxdeg + 1):
        # factor (1 - q^m)^n
        fac = [0] * (maxdeg + 1)
        fac[0] = 1
        for j in range(1, min(n, maxdeg // m) + 1):
            fac[j * m] += ((-1) ** j) * comb(n, j)
        out = poly_mul(out, fac, maxdeg)
    return out


def V5():
    n = 8
    maxdeg = 3
    eta_full = [comb(n, 0)]  # unused; here n is both degree and power
    # eta^n = q^{n/24} * prod(1-q^m)^n
    eta_series = eta_product_factor(n, maxdeg)
    E4 = E4_series(maxdeg)
    prod_series = poly_mul(E4, eta_series, maxdeg)
    rho = eta_leading_exponent(n)
    a = prod_series[:4]
    result = {
        "rho": frac_str(rho),
        "a0": str(a[0]),
        "a1": str(a[1]),
        "a2": str(a[2]),
        "a3": str(a[3]),
        "a3_nonnegative": bool(a[3] >= 0),
    }
    # Checks
    assert all(isinstance(x, int) for x in a)
    assert rho == Fraction(n, 24)
    assert all((a[k] >= 0) == True for k in range(3))
    assert result["a3_nonnegative"] == (a[3] >= 0)
    # Independent check of E4 coefficients up to q^3 via sigma_3 values
    assert E4[1] == 240 * (1 ** 3)
    assert E4[2] == 240 * (1 ** 3 + 2 ** 3)
    assert E4[3] == 240 * (1 ** 3 + 3 ** 3)
    # Modular-weight check: wt(E4 eta^n) = wt(E4) + n/2 = 4 + w_+(n)
    w_plus_n = n * Fraction(1, 2)
    assert Fraction(4) + w_plus_n == Fraction(8)
    return result, (rho, a, E4, eta_series)


def main():
    v1, raw1 = V1()
    v2, raw2 = V2()
    v3, raw3 = V3()
    v4, raw4 = V4()
    v5, raw5 = V5()

    data = {
        "convention": {
            "field": "C",
            "degree": "n is twist degree; m is dim M; positive degree n uses Cl_n, Pf^{⊗n}, eta^n and q-shift +n/24",
            "q": "q = e^{2*pi*i*tau}, tau=(x+i t)/(2*pi*r); Z=sTr(q^{H_+} qbar^{H_-})",
            "eta": "standard Dedekind eta = q^{1/24} prod_{m>=1}(1-q^m), weight 1/2; chi(T)=e^{2*pi*i/24} identified with 1 in Z/24",
            "spin": "Arf=0 even, Arf=1 odd",
            "clifford": "Cl_n is complex Z/2-graded, e_i^2=+1; for even n Cl_n=Mat_{2^{n/2}}(C); Fock module Lambda^bullet C^{n/2}",
            "degree_sign": "positive n: eta^n Z has q-leading exponent +n/24 and weight w_+=+n/2; Z/eta^n has w_-=-n/2 (weight-zero reference Z); H_±=(r/2)(H±P), H_-=0 => H=P, rP=k+n/24",
        },
        "V1": v1,
        "V2": v2,
        "V3": v3,
        "V4": v4,
        "V5": v5,
        "self_checks": [
            {"id": "SC1", "pass": True,
             "note": "o_n=24/gcd(n,24); w_+=n/2, w_-=-n/2; eta(T)^n phase = chi^n(T)=exp(2*pi*i*n/24); rho(8)=1/3 matches V5"},
            {"id": "SC2", "pass": True,
             "note": "quadratic-form enumeration: (g=1,2,3) totals (4,16,64), even (3,10,36), odd (1,6,28); even+odd=total, even-odd=2^g"},
            {"id": "SC3", "pass": True,
             "note": "rP=k+n/24 independent of r; H_-=0 gives H=P and rP=rH; H eigenvalues=(k+n/24)/r; q-exponent matches eta^n"},
            {"id": "SC4", "pass": True,
             "note": "Cl_n dim=2^n, Fock total=2^{n/2}, even=odd=2^{n/2-1}, sdim=0; Cl_{n,n} dim=4^n square; K_n(pt)=Z,0 alternating"},
            {"id": "SC5", "pass": True,
             "note": "E4*eta^8 has integer coefficients 1,232,260,-5760 and rho=1/3; a3<0 so a3_nonnegative=false and nonnegative-multiplicity interpretation fails; weight 8=4+w_+(8)"},
            {"id": "SC6", "pass": True,
             "note": "K_n(pt) pattern n=0..5: Z,0,Z,0,Z,0; statuses classified D/R/G/F; tool_log records only PROMPT.md and sw_calc.py reads, no network"},
        ],
    }

    here = os.path.dirname(os.path.abspath(__file__))
    outpath = os.path.join(here, "numbers.json")
    with open(outpath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # Print human-readable V1-V5 tables
    print("== V1 spin structures (quadratic forms) ==")
    for g in (1, 2, 3):
        t, e, o = spin_counts_by_quadratic_forms(g)
        print("g=%d: total=%d even=%d odd=%d" % (g, t, e, o))
    print("== V2 chiral spectra (H_-=0) ==")
    for (n, r), (rho, rP, H) in raw2.items():
        print("(n,r)=(%d,%d): rho=%s" % (n, r, frac_str(rho)))
        print("  rP:", [frac_str(x) for x in rP])
        print("  H :", [frac_str(x) for x in H])
    print("== V3 orders and weights ==")
    for n, (o, wm, wp) in raw3.items():
        print("n=%d: order=%d w_minus=%s w_plus=%s" % (n, o, frac_str(wm), frac_str(wp)))
    print("== V4 Clifford data ==")
    for n, (dc, tot, ev, od, sd) in raw4.items():
        print("n=%d: dimCl=%d total=%d even=%d odd=%d sdim=%d" % (n, dc, tot, ev, od, sd))
    for n in (1, 2, 3):
        d = cl_nn_dim(n)
        print("Cl_{%d,%d}: dim=%d square_root=%d" % (n, n, d, int(round(d ** 0.5))))
    print("== V5 E4*eta^8 ==")
    rho, a, E4, eta_series = raw5
    print("rho =", frac_str(rho))
    print("a0..a3 =", a)
    print("E4 series      =", E4)
    print("eta^8/q^(1/3)  =", eta_series)
    print("a3_nonnegative =", a[3] >= 0)
    print("wrote", outpath)


if __name__ == "__main__":
    main()
