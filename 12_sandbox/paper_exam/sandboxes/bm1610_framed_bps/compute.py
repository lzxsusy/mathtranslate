#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
compute.py  --  sandbox bm1610_framed_bps (blind solver)

Everything is computed mechanically from the *representation data* (weights,
weight-space multiplicities) plus the charge / mass / defect parameters.
No answer number is hard coded.

Conventions (declared, see answer_sheet.md):
  rank_is   = real dimension of the E_matter fibre (= number of real fermion
              zero modes)
  sign_zero = 0            (sign(0)=0)
  theta_zero= 1            (Theta(x)=1 for x>=0)
  weight j_z is measured in units of alpha   (i.e. weight = j_z * alpha)
  electric charge n_e is measured in units of alpha/2 (charge = (n_e/2) alpha)
  E-M symplectic pairing:  <(m,n_e),(m',n'_e)> = m n'_e - n_e m'
"""

import json
import math
from fractions import Fraction as F

# --------------------------------------------------------------------------
# 0.  small utilities
# --------------------------------------------------------------------------

def sgn(x):
    """sign with sign(0)=0 (declared convention)."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def binom(n, k):
    if k < 0 or n < 0 or k > n:
        return 0
    return math.comb(n, k)


# --------------------------------------------------------------------------
# 1.  input: representation data of the hypermultiplets
#     Each hypermultiplet is one *quaternionic* rep R.  We store the weights of
#     the complex "half" rho (weight = j_z * alpha, with the complex dimension
#     of the weight space).  The complexification R_C = rho + rho^* therefore
#     contains every weight of rho twice (once with j_z, once with -j_z).
# --------------------------------------------------------------------------

REP = {
    # fundamental: j = 1/2, weights +- alpha/2, weight space dim 1
    "fund": [(F(1, 2), 1), (F(-1, 2), 1)],
    # adjoint:     j = 1,   weights 0, +- alpha, weight space dim 1
    "adj":  [(F(1), 1), (F(0), 1), (F(-1), 1)],
}


def complexified(weights):
    """R_C = rho + rho^* : every weight appears twice (the 1.4 accounting)."""
    out = [(w, d) for (w, d) in weights]
    out += [(-w, d) for (w, d) in weights]
    return out


def pair_em(mag, jz):
    """< m H_alpha , j_z alpha > = m * (electric charge of the weight)
       = 2 m j_z ."""
    return 2 * mag * jz


def rank(weights, mag, v, m_r, defects=()):
    """Real dimension of the E_matter fibre:

        rank = (1/2) sum_{w in R_C} dim(w) [ <gamma_em,w> sign(<w,X>+m_r)
                                              + sum_D |<w,P_D>| ]

       mag      : magnetic charge in units of H_alpha
       v        : Higgs vev, X = v H_alpha
       m_r      : real mass (Re(-i m_x))
       defects  : list of 't Hooft charges P (in units of H_alpha)
    """
    tot = F(0)
    for (jz, d) in complexified(weights):
        term = pair_em(mag, jz) * sgn(2 * jz * v + m_r)
        for P in defects:
            term += abs(2 * jz * P)
        tot += d * term
    tot = tot / 2
    assert tot.denominator == 1, ("rank not integral", tot)
    return int(tot)


def rep(*names):
    """multiset union of the weights of several hypermultiplets (direct sum)."""
    out = []
    for nm in names:
        out += REP[nm]
    return out


# --------------------------------------------------------------------------
# 2.  O7 : framed degeneracies of the SU(2) pure theory with a Wilson line
#
#     x = <W_{1/2}> = Y_{(0,1)} + Y_{(0,-1)} + Y_{(1,2c+1)}
#     <W_{kappa/2}> = U_kappa(x/2)          (2nd Chebyshev)
#     U_kappa(x/2) = sum_l (-1)^l C(kappa-l,l) x^(kappa-2l)
#     with x = lambda + lambda^-1 + D,  Y_(m,n_e) = lambda^(n_e-m(2c+1)) D^m
#     =>  Omega'(m,n_e) = C(m+p,p) C(m+q,q),  p+q=kappa-m, p-q=n_e-m(2c+1)
# --------------------------------------------------------------------------

def _pq(kappa, mag, c, n_e):
    """window: return (p,q) or None if the charge is not in the window."""
    s0 = n_e - mag * (2 * c + 1)          # = n_e - 2 m c - m
    N = kappa - mag
    if N < 0:
        return None
    if (N - s0) % 2 != 0:
        return None
    p = (N + s0) // 2
    q = (N - s0) // 2
    if p < 0 or q < 0:
        return None
    return p, q


def omega_closed(kappa, mag, c, n_e):
    """route (ii): closed form, product of two binomials."""
    r = _pq(kappa, mag, c, n_e)
    if r is None:
        return 0
    p, q = r
    return binom(mag + p, p) * binom(mag + q, q)


def omega_triple(kappa, mag, c, n_e):
    """route (i): triple sum from the direct Chebyshev expansion
       sum_l (-1)^l C(kappa-l,l) C(kappa-2l,m) C(kappa-2l-m,p) ."""
    s0 = n_e - mag * (2 * c + 1)
    tot = 0
    for l in range(0, kappa // 2 + 1):
        N = kappa - 2 * l
        if N < mag:
            continue
        if (N - mag - s0) % 2 != 0:
            continue
        p = (N - mag + s0) // 2
        q = (N - mag - s0) // 2
        if p < 0 or q < 0:
            continue
        tot += (-1) ** l * binom(kappa - l, l) * binom(N, mag) * binom(N - mag, p)
    return tot


def omega_ssum(kappa, mag, c, n_e):
    """route (iii): half-integer spectral-flow sum (Tong-Wong shape), m=1 only.

       Omega' = sum_{j=-kappa/2}^{kappa/2}  j * sign(j - (n_e-2c-1)/2)

       j runs over the weights 2j_z of the (kappa+1)-dimensional irrep, i.e.
       over the half-integers (kappa odd) or integers (kappa even).  The sum is
       restricted to the window (where the Dirac operator is Fredholm);
       outside the window the answer is 0.
    """
    assert mag == 1, "spectral-flow route implemented for m=1"
    s0 = n_e - mag * (2 * c + 1)
    N = kappa - mag
    if N < 0 or (N - s0) % 2 != 0 or abs(s0) > N:
        return 0
    tot = F(0)
    for t in range(kappa + 1):
        j = F(-kappa, 2) + t
        tot += j * sgn(j - F(s0, 2))
    assert tot.denominator == 1, ("ssum not integral", tot)
    return int(tot)


def omega_sign(kappa, mag, c, n_e):
    """Omega = (-1)^{m n_e} Omega'  (quadratic refinement, see answer sheet)."""
    return ((-1) ** (mag * n_e)) * omega_closed(kappa, mag, c, n_e)


def U(kappa, x):
    """Chebyshev U_kappa(x/2) as an integer polynomial in x (x=2t)."""
    tot = 0
    for l in range(0, kappa // 2 + 1):
        tot += (-1) ** l * binom(kappa - l, l) * x ** (kappa - 2 * l)
    return tot


# --------------------------------------------------------------------------
# 3.  the V-tables
# --------------------------------------------------------------------------

def V1():
    Nf = 3
    ws = rep(*(["fund"] * Nf))
    a = rank(ws, 2, 1, F(2, 5))     # m_r = 0.4
    b = rank(ws, 2, 1, F(8, 5))     # m_r = 1.6
    c = rank(ws, 2, 1, F(1))        # m_r = 1.0  (exactly on the wall, sign(0)=0)
    d = rank(rep("fund"), 1, 1, F(0))
    return {"a": a, "b": b, "c": c, "d": d}


def V2():
    ws = rep("fund", "fund", "adj")
    r = rank(ws, 2, 1, F(0))
    r_sep = rank(rep("fund", "fund"), 2, 1, F(0)) + rank(rep("adj"), 2, 1, F(0))
    return {"rank": r, "separate": r_sep}


def V3():
    out = {}
    for k in (1, 2, 3, 5):
        out["k%d" % k] = rank(rep("adj"), k, 1, F(0))
    out["dim_moduli"] = [4 * k for k in (1, 2, 3, 5)]
    out["all_match"] = all(out["k%d" % k] == 4 * k for k in (1, 2, 3, 5))
    return out


def V4():
    ws = rep(*(["fund"] * 3))
    a = rank(ws, 1, 1, F(1, 2))
    b = rank(ws, 1, 1, F(1, 2), defects=(1,))
    return {"no_defect": a, "with_defect": b, "difference": b - a}


def V5():
    a = omega_closed(5, 1, 0, 1)
    b = omega_closed(5, 1, 0, 3)
    c = omega_closed(5, 1, 0, 5)
    d = omega_closed(6, 1, 0, 2)
    tr = [omega_triple(5, 1, 0, 1), omega_triple(5, 1, 0, 3)]
    cl = [omega_closed(5, 1, 0, 1), omega_closed(5, 1, 0, 3)]
    ss = [omega_ssum(5, 1, 0, 1), omega_ssum(5, 1, 0, 3)]
    return {"kappa5_ne1": a, "kappa5_ne3": b, "kappa5_ne5": c, "kappa6_ne2": d,
            "three_routes": {"route_triple": tr, "route_closed": cl,
                             "route_ssum": ss,
                             "all_equal": tr == cl == ss},
            "kappa4_classical": U(4, 2)}


def V6():
    kappa, mag, c = 6, 2, 0
    nes = []
    ncs = []
    for n_e in range(-20, 21):
        r = _pq(kappa, mag, c, n_e)
        if r is not None:
            nes.append(n_e)
            ncs.append(r[0])
    a1 = omega_closed(5, 1, -1, 1)
    a2 = omega_closed(5, 1, 0, 3)
    inv1 = 1 - 2 * 1 * (-1)
    inv2 = 3 - 2 * 1 * 0
    return {"kappa6_m2_count": len(nes), "kappa6_m2_Nc_set": ncs,
            "n_e_list": nes,
            "count_formula": "kappa - m + 1  (for 0<=m<=kappa, else 0)",
            "kappa5_c_minus1_ne1": a1, "kappa5_c0_ne3": a2,
            "invariant_same": (a1 == a2 and inv1 == inv2),
            "invariants": [inv1, inv2]}


def self_checks():
    out = []

    # SC1: adjoint matter rank == real dim of the k-monopole moduli space, k=1..5
    rows = [(k, rank(rep("adj"), k, 1, F(0)), 4 * k) for k in (1, 2, 3, 4, 5)]
    out.append({"id": "SC1", "pass": all(r[1] == r[2] for r in rows),
                "note": "adjoint rank vs 4k: " + str(rows)})

    # SC2: three routes on the m=1 grid (all points of the window) + m=0 closure
    grid = [(5, 1, c, n) for c in (-2, -1, 0, 1, 2) for n in range(-8, 9)]
    grid += [(6, 1, c, n) for c in (-1, 0, 1) for n in range(-8, 9)]
    ok = True
    bad = []
    for (ka, m, c, n) in grid:
        t = omega_triple(ka, m, c, n)
        cl = omega_closed(ka, m, c, n)
        ss = omega_ssum(ka, m, c, n)
        if not (t == cl == ss):
            ok = False
            bad.append((ka, m, c, n, t, cl, ss))
    out.append({"id": "SC2a", "pass": ok,
                "note": "triple == closed == ssum on %d m=1 points; bad=%s"
                        % (len(grid), bad[:5])})

    # SC2b: m=2,3 : triple vs closed (the ssum route is only m=1)
    ok2 = True
    bad2 = []
    for (ka, m) in [(4, 2), (5, 2), (6, 2), (7, 2), (6, 3), (7, 3), (8, 4)]:
        for c in (-1, 0, 1):
            for n in range(-10, 11):
                t = omega_triple(ka, m, c, n)
                cl = omega_closed(ka, m, c, n)
                if t != cl:
                    ok2 = False
                    bad2.append((ka, m, c, n, t, cl))
    out.append({"id": "SC2b", "pass": ok2,
                "note": "m>=2 triple vs closed; bad=%s" % (bad2[:5],)})

    # SC3(alpha) empty matter
    out.append({"id": "SC3a", "pass": rank([], 2, 1, F(0)) == 0,
                "note": "empty R -> rank 0"})
    # SC3(gamma) kappa=0 : only (0,0)
    ok3 = (omega_closed(0, 0, 0, 0) == 1 and
           all(omega_closed(0, 0, 0, n) == 0 for n in range(-4, 5) if n != 0) and
           all(omega_closed(0, m, 0, n) == 0 for m in (1, 2) for n in range(-4, 5)))
    out.append({"id": "SC3c", "pass": ok3, "note": "kappa=0 -> Omega'(0,0)=1 only"})
    # SC3(delta) trivial-holonomy limit: U_kappa(1)=kappa+1
    vals = [(k, U(k, 2)) for k in range(7)]
    out.append({"id": "SC3d", "pass": all(v == k + 1 for (k, v) in vals),
                "note": "U_kappa at x=2 (=all Y->1 except exponentially small): %s"
                        % (vals,)})

    # SC4: room invariance  c -> c+D ,  n_e -> n_e + 2 m D
    ok4 = True
    bad4 = []
    for (ka, m, c, n) in [(5, 1, 0, 1), (5, 1, 0, 3), (7, 2, -1, 0), (8, 3, 2, 1)]:
        base = omega_closed(ka, m, c, n)
        for D in (-3, -1, 1, 2):
            if omega_closed(ka, m, c + D, n + 2 * m * D) != base:
                ok4 = False
                bad4.append((ka, m, c, n, D))
    out.append({"id": "SC4", "pass": ok4,
                "note": "invariance under c->c+D, n_e->n_e+2mD; bad=%s" % (bad4,)})

    # SC5: the lattice congruence n_e == kappa (mod 2)  <=>  N_c integral
    #      (identical statement, c- and m-independent).  Additionally: on the
    #      window the two agree, and the window is exactly 0 <= N_c <= kappa-m.
    ok5 = True
    bad5 = []
    for (ka, m) in [(5, 1), (6, 1), (6, 2), (7, 3), (8, 4)]:
        for c in (-2, -1, 0, 1):
            for n in range(-12, 13):
                s0 = n - m * (2 * c + 1)
                N = ka - m
                n_c2 = (N + s0)          # = 2 N_c
                Nc_integral = (n_c2 % 2 == 0)
                cong = (n - ka) % 2 == 0
                if Nc_integral != cong:
                    ok5 = False
                    bad5.append((ka, m, c, n, Nc_integral, cong))
                if Nc_integral:
                    Nc = n_c2 // 2
                    inwin = (0 <= Nc <= N)
                    if inwin != (abs(s0) <= N):
                        ok5 = False
                        bad5.append(("win", ka, m, c, n))
    out.append({"id": "SC5", "pass": ok5,
                "note": "N_c in Z <=> n_e=kappa (mod 2); window <=> 0<=N_c<=kappa-m;"
                        " bad=%s" % (bad5[:5],)})
    return out


# --------------------------------------------------------------------------
# 4.  main
# --------------------------------------------------------------------------

def main():
    v1 = V1()
    v2 = V2()
    v3 = V3()
    v4 = V4()
    v5 = V5()
    v6 = V6()
    sc = self_checks()

    numbers = {
        "convention": {"rank_is": "real dimension", "sign_zero": "0",
                       "theta_zero": "1"},
        "V1": {"a": v1["a"], "b": v1["b"], "c": v1["c"], "d": v1["d"]},
        "V2": {"rank": v2["rank"],
               "additivity_reason": ("the rank formula is a sum over the weights "
                                     "of R_C and R_C(A+B)=R_C(A) u R_C(B); the "
                                     "3d Dirac operator on a direct sum "
                                     "decomposes, so zero modes add")},
        "V3": {"k1": v3["k1"], "k2": v3["k2"], "k3": v3["k3"], "k5": v3["k5"],
               "dim_moduli": v3["dim_moduli"], "all_match": v3["all_match"]},
        "V4": {"no_defect": v4["no_defect"], "with_defect": v4["with_defect"],
               "difference": v4["difference"],
               "why_sign_independent": ("the defect term |<w,P>| contains no m_r; "
                                        "it is an absolute value because the "
                                        "magnetic charge is absolutely quantized, "
                                        "so neither the sign of X nor the sign of "
                                        "the mass can enter")},
        "V5": {"kappa5_ne1": v5["kappa5_ne1"], "kappa5_ne3": v5["kappa5_ne3"],
               "kappa5_ne5": v5["kappa5_ne5"], "kappa6_ne2": v5["kappa6_ne2"],
               "three_routes": v5["three_routes"],
               "kappa4_classical": v5["kappa4_classical"]},
        "V6": {"kappa6_m2_count": v6["kappa6_m2_count"],
               "kappa6_m2_Nc_set": v6["kappa6_m2_Nc_set"],
               "count_formula": v6["count_formula"],
               "kappa5_c_minus1_ne1": v6["kappa5_c_minus1_ne1"],
               "kappa5_c0_ne3": v6["kappa5_c0_ne3"],
               "invariant_same": v6["invariant_same"]},
        "self_checks": [{"id": s["id"], "pass": s["pass"], "note": s["note"]}
                        for s in sc],
    }

    with open("numbers.json", "w", encoding="utf-8") as f:
        json.dump(numbers, f, indent=2, ensure_ascii=False)

    # ---------------- printed report -------------------------------------
    print("=" * 74)
    print("V1  matter-bundle rank  (SU(2), v=1, Nf=3 fundamental, m=2 H_alpha)")
    print("   (a) m_r=0.4 : %d" % v1["a"])
    print("   (b) m_r=1.6 : %d" % v1["b"])
    print("   (c) m_r=1.0 : %d   (exact wall, sign(0)=0)" % v1["c"])
    print("   (d) Nf=1, m=1, m_r=0 : %d   (calibration: 2)" % v1["d"])
    print("V2  2 fund + 1 adj, m=2, m_r=0 : %d  (separate sum %d)"
          % (v2["rank"], v2["separate"]))
    print("V3  adjoint matter vs dim M_k :")
    for k in (1, 2, 3, 5):
        print("     k=%d : rank=%2d   dim_R M_k=%2d" %
              (k, v3["k%d" % k], 4 * k))
    print("     all_match =", v3["all_match"])
    print("V4  Nf=3, m=1, m_r=0.5 :  no defect %d, one P=H_alpha defect %d, diff %d"
          % (v4["no_defect"], v4["with_defect"], v4["difference"]))
    print("V5  kappa5 m=1 c=0 : n_e=1 -> %d , n_e=3 -> %d , n_e=5 -> %d"
          % (v5["kappa5_ne1"], v5["kappa5_ne3"], v5["kappa5_ne5"]))
    print("     kappa6 m=1 c=0 n_e=2 -> %d" % v5["kappa6_ne2"])
    print("     three routes:", v5["three_routes"])
    print("V5f U_4(1) = kappa+1 = %d" % v5["kappa4_classical"])
    print("V6  kappa=6,m=2,c=0 : #n_e = %d, n_e = %s, N_c = %s"
          % (v6["kappa6_m2_count"], v6["n_e_list"], v6["kappa6_m2_Nc_set"]))
    print("     count formula:", v6["count_formula"])
    print("     kappa5 m=1 c=-1 n_e=1 -> %d ; c=0 n_e=3 -> %d ; invariant same=%s"
          % (v6["kappa5_c_minus1_ne1"], v6["kappa5_c0_ne3"],
             v6["invariant_same"]))
    print("-" * 74)
    print("self checks:")
    for s in sc:
        print("  %-6s %s   %s" % (s["id"], s["pass"], s["note"][:90]))
    print("-" * 74)
    print("Chebyshev U_kappa at x=2 (=2t -> t=1):",
          [(k, U(k, 2)) for k in range(7)])
    print("sample Omega' table kappa=5,m=1,c=0 :",
          [(n, omega_closed(5, 1, 0, n)) for n in range(-6, 7)])
    print("sample Omega' table kappa=6,m=2,c=0 :",
          [(n, omega_closed(6, 2, 0, n)) for n in range(-6, 9)])
    print("wrote numbers.json")
    print("=" * 74)


if __name__ == "__main__":
    main()
