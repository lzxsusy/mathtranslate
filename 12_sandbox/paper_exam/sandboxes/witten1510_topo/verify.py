#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AUTHOR-ONLY independent recomputation for sandbox `witten1510_topo`.

Paper: E. Witten, "Three Lectures On Topological Phases Of Matter",
       arXiv:1510.07698v2.

This script does NOT read, import or parse the paper.  It mechanically
recomputes every expected number in grading/witten1510_topo_RUBRIC.md from
the input models written in the exam prompt:

  V1  QWZ two-band lattice model: critical u's, Chern numbers at u=-1,+1
  V2  Haldane honeycomb model: M_c, K/K' gaps, Chern, spin Hall coefficient
  V3  lattice Weyl model: Weyl points/chiralities and Berry fluxes k*
  V4  six massive 2+1 Dirac flavours with a domain wall
  V5  fractional quantum Hall model with r=8, q=3

Only the Python standard library and numpy are used.  No network.
Run:  python grading/_ref/witten1510_topo_author_verify.py
"""

import sys
from fractions import Fraction

import numpy as np

PI = np.pi
SQ3 = np.sqrt(3.0)


def sgn(x):
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def check(cond, msg):
    if not cond:
        print("CHECK FAILED:", msg)
        sys.exit(1)


# ===========================================================================
# Generic gauge-invariant FHS Chern number for a two-band Hamiltonian
# H = h0 I + d(k).sigma, lower band.  Grid is a periodic parallelogram:
#   k = s*b1 + t*b2,  s,t in [0,1).
# ===========================================================================
def chern_fhs(d_func, N, b1=None, b2=None):
    """Chern number of the lower band on a periodic 2-torus.

    d_func(kx, ky) -> array (3, n, n).  If b1,b2 are None the fundamental
    domain is the square [-pi,pi)^2; otherwise k = s*b1 + t*b2.
    """
    def kmap(ss, tt):
        if b1 is None:
            return -PI + 2 * PI * ss, -PI + 2 * PI * tt
        return ss * b1[0] + tt * b2[0], ss * b1[1] + tt * b2[1]

    ss, tt = np.meshgrid((np.arange(N) + 0.5) / N, (np.arange(N) + 0.5) / N,
                         indexing="ij")
    X, Y = kmap(ss, tt)

    def state(Xg, Yg):
        dd = d_func(Xg, Yg)
        hh = np.sqrt(np.sum(dd * dd, axis=0))
        nn = dd / hh
        theta = np.arccos(np.clip(nn[2], -1.0, 1.0))
        phi = np.arctan2(nn[1], nn[0])
        u1 = -np.sin(theta / 2.0)
        u2 = np.exp(1j * phi) * np.cos(theta / 2.0)
        return np.stack([u1, u2], axis=0)

    Xs, Ys = kmap(ss + 1.0 / N, tt)
    Xt, Yt = kmap(ss, tt + 1.0 / N)
    Xst, Yst = kmap(ss + 1.0 / N, tt + 1.0 / N)
    U00 = state(X, Y)
    U10 = state(Xs, Ys)
    U11 = state(Xst, Yst)
    U01 = state(Xt, Yt)

    def link(A, B):
        z = np.sum(np.conj(A) * B, axis=0)
        return z / np.abs(z)

    Ux = link(U00, U10)
    Uy = link(U00, U01)
    Ux1 = link(U01, U11)
    Uy1 = link(U10, U11)
    prod = Ux * Uy1 * np.conj(Ux1) * np.conj(Uy)
    # With A = i<u|du>, the overlap product is exp(-i oint A);
    # hence C = -(1/2pi) sum Arg(prod).
    return -np.sum(np.angle(prod)) / (2.0 * PI)


# ===========================================================================
# V1  QWZ model:  H = sin kx sx + sin ky sy + (u + cos kx + cos ky) sz
# ===========================================================================
def d_qwz(X, Y, u):
    return np.array([np.sin(X), np.sin(Y), u + np.cos(X) + np.cos(Y)])


def qwz_chern_analytic(u):
    # Four TRIM points; chirality chi = sign det d(hx,hy)/d(kx,ky).
    trim = [((0.0, 0.0), +1, u + 2.0),
            ((PI, 0.0), -1, u),
            ((0.0, PI), -1, u),
            ((PI, PI), +1, u - 2.0)]
    return Fraction(sum(chi * sgn(mass) for _, chi, mass in trim), 2)


def qwz_critical_points():
    pts = []
    # sin kx = sin ky = 0 -> kx,ky in {0,pi}; gap closes when
    # u + cos kx + cos ky = 0.
    for kx in (0.0, PI):
        for ky in (0.0, PI):
            u = -(np.cos(kx) + np.cos(ky))
            pts.append((u, (kx, ky)))
    # group by u
    out = []
    for u in sorted(set(round(p[0], 12) for p in pts)):
        mom = [(kx, ky) for uu, (kx, ky) in pts if abs(uu - u) < 1e-9]
        out.append((u, mom))
    return out


# ===========================================================================
# V2  Haldane model
# ===========================================================================
A1 = np.array([SQ3, 0.0])
A2 = np.array([SQ3 / 2.0, 1.5])
DELTA = [np.array([0.0, 1.0]),
         np.array([SQ3 / 2.0, -0.5]),
         np.array([-SQ3 / 2.0, -0.5])]
B1 = A1
B2 = -A2
B3 = A2 - A1
# reciprocal vectors: rows of B, with A @ B^T = 2 pi I
ALAT = np.array([A1, A2])
BREC = 2.0 * PI * np.linalg.inv(ALAT).T
REC1 = BREC[0]
REC2 = BREC[1]


def haldane_d(X, Y, t, t2, phi, M):
    def dot(v):
        return X * v[0] + Y * v[1]

    hx = t * (np.cos(dot(DELTA[0])) + np.cos(dot(DELTA[1])) + np.cos(dot(DELTA[2])))
    hy = -t * (np.sin(dot(DELTA[0])) + np.sin(dot(DELTA[1])) + np.sin(dot(DELTA[2])))
    hz = M + 2.0 * t2 * np.sin(phi) * (
        np.sin(dot(B1)) + np.sin(dot(B2)) + np.sin(dot(B3)))
    return np.array([hx, hy, hz])


K_POINT = np.array([2.0 * PI / (3.0 * SQ3), 2.0 * PI / 3.0])
KP_POINT = -K_POINT


def haldane_chirality(k):
    """Sign of det d(hx,hy)/d(kx,ky) at a Dirac point."""
    eps = 1e-6
    J = np.zeros((2, 2))
    for i in range(2):
        dk = np.zeros(2)
        dk[i] = eps
        v = (haldane_d(np.array(k[0] + dk[0]), np.array(k[1] + dk[1]), 1.0, 1.0, 0.0, 0.0)
             - haldane_d(np.array(k[0] - dk[0]), np.array(k[1] - dk[1]), 1.0, 1.0, 0.0, 0.0))
        v = np.array(v)
        J[:, i] = v[:2, 0, 0] / (2 * eps) if v.ndim == 3 else v[:2] / (2 * eps)
    return sgn(np.linalg.det(J))


def haldane_chern_analytic(t, phi, M):
    t2 = 1.0 / SQ3
    hzK = M + 2.0 * t2 * np.sin(phi) * (
        np.sin(K_POINT @ B1) + np.sin(K_POINT @ B2) + np.sin(K_POINT @ B3))
    hzKp = M + 2.0 * t2 * np.sin(phi) * (
        np.sin(KP_POINT @ B1) + np.sin(KP_POINT @ B2) + np.sin(KP_POINT @ B3))
    chiK = haldane_chirality(K_POINT)
    chiKp = haldane_chirality(KP_POINT)
    return Fraction(chiK * sgn(hzK) + chiKp * sgn(hzKp), 2), hzK, hzKp


# ===========================================================================
# V3  lattice Weyl model:
# H = sin kx sx + sin ky sy + (cos kx + cos ky + cos kz - mu) sz
# ===========================================================================
MU = 0.5


def weyl_d(X, Y, Z):
    return np.array([np.sin(X), np.sin(Y),
                     np.cos(X) + np.cos(Y) + np.cos(Z) - MU])


def weyl_points():
    pts = []
    for kx in (0.0, PI):
        for ky in (0.0, PI):
            c = MU - np.cos(kx) - np.cos(ky)
            if -1.0 <= c <= 1.0:
                kz = np.arccos(c)
                zs = [kz] if (abs(kz) < 1e-12 or abs(kz - PI) < 1e-12) else [kz, -kz]
                for z in zs:
                    chi = sgn(np.cos(kx) * np.cos(ky) * (-np.sin(z)))
                    pts.append((kx, ky, z, chi))
    return pts


def torus_flux(centers, rho, N=180):
    """Berry flux of the lower band through U x U'.

    Boundary normal x.  U is the kx circle; U' is a circle in (ky,kz)
    around `centers`.  Coordinates (theta, kx) are used, which is the
    orientation for which a positive-chirality Weyl point contributes +1.
    """
    th = (np.arange(N) + 0.5) * 2.0 * PI / N
    kx = (np.arange(N) + 0.5) * 2.0 * PI / N
    TH, KX = np.meshgrid(th, kx, indexing="ij")
    ds = 2.0 * PI / N
    KY = centers[0] + rho * np.cos(TH)
    KZ = centers[1] + rho * np.sin(TH)
    d = weyl_d(KX, KY, KZ)
    n = d / np.sqrt(np.sum(d * d, axis=0))
    n1 = (np.roll(n, -1, axis=1) - np.roll(n, 1, axis=1)) / (2 * ds)
    n2 = (np.roll(n, -1, axis=2) - np.roll(n, 1, axis=2)) / (2 * ds)
    integ = np.sum(n * np.cross(n1, n2, axis=0), axis=0)
    return np.sum(integ) * ds * ds / (4.0 * PI)


def torus_inside(ky, kz, center, rho):
    dy = (ky - center[0] + PI) % (2.0 * PI) - PI
    dz = (kz - center[1] + PI) % (2.0 * PI) - PI
    return dy * dy + dz * dz < rho * rho


def weyl_kstar_by_sum(pts, center, rho):
    return sum(chi for (_, ky, kz, chi) in pts if torus_inside(ky, kz, center, rho))


# ===========================================================================
# V4  six massive 2+1 Dirac flavours with a domain wall at x^1 = 0
# ===========================================================================
MASSES = [
    (2.0, 2.0),      # species 1
    (0.5, 0.5),      # species 2
    (-3.0, -3.0),    # species 3
    (4.0, -4.0),     # species 4
    (-1.0, -1.0),    # species 5
    (1.0, -1.0),     # species 6
]


def cs_coeff(mass_list):
    return Fraction(sum(sgn(m) for m in mass_list), 2)


# ===========================================================================
# V5  fractional quantum Hall data
# ===========================================================================
R_FQH = 8
Q_FQH = 3


def main():
    print("=" * 78)
    print("witten1510_topo author verify  (independent recomputation, no paper read)")
    print("=" * 78)

    # ---------------- V1 ----------------
    print("\n[V1] QWZ model  H = sin kx s1 + sin ky s2 + (u+cos kx+cos ky) s3")
    crit = qwz_critical_points()
    print("  V1.critical (u, gap-closing momenta):")
    for u, mom in crit:
        print("    u = %+d : %s" % (int(round(u)), ", ".join("(%.6f,%.6f)" % m for m in mom)))
    Cm1 = chern_fhs(lambda X, Y: d_qwz(X, Y, -1.0), 240)
    Cp1 = chern_fhs(lambda X, Y: d_qwz(X, Y, +1.0), 240)
    Cm1_a = qwz_chern_analytic(-1.0)
    Cp1_a = qwz_chern_analytic(+1.0)
    print("  V1.C(-1): numerical = %+.12f  analytic = %s" % (Cm1, Cm1_a))
    print("  V1.C(+1): numerical = %+.12f  analytic = %s" % (Cp1, Cp1_a))
    check(abs(Cm1 - int(Cm1_a)) < 1e-6, "QWZ C(-1) numerical vs analytic")
    check(abs(Cp1 - int(Cp1_a)) < 1e-6, "QWZ C(+1) numerical vs analytic")
    check(int(round(Cm1)) == 1 and int(round(Cp1)) == -1, "QWZ expected C signs")
    check(sorted([int(round(u)) for u, _ in crit]) == [-2, 0, 2], "QWZ critical u set")
    check(len(crit[1][1]) == 2, "QWZ u=0 has two gap-closing momenta")
    for u, mom in crit:
        for kx, ky in mom:
            check(abs(u + np.cos(kx) + np.cos(ky)) < 1e-9, "QWZ gap-closing condition")

    # ---------------- V2 ----------------
    print("\n[V2] Haldane model  t=1, t2=1/sqrt(3), phi=-pi/2")
    t, t2, phi = 1.0, 1.0 / SQ3, -PI / 2.0
    M_c = 3.0 * SQ3 * abs(t2 * np.sin(phi))
    print("  V2.M_c = %.12f" % M_c)
    check(abs(M_c - 3.0) < 1e-12, "Haldane M_c = 3")
    check(np.max(np.abs(ALAT @ BREC.T - 2.0 * PI * np.eye(2))) < 1e-12,
          "Haldane reciprocal lattice A @ B^T = 2 pi I")
    for M in (1.0, 4.0):
        C_an, hzK, hzKp = haldane_chern_analytic(t, phi, M)
        C_num = chern_fhs(lambda X, Y: haldane_d(X, Y, t, t2, phi, M), 220,
                          b1=REC1, b2=REC2)
        dK = 2.0 * abs(hzK)
        dKp = 2.0 * abs(hzKp)
        print("  V2.M=%g: h_z(K)=%.6f h_z(K')=%.6f  Delta_K=%.6f Delta_Kp=%.6f"
              % (M, hzK, hzKp, dK, dKp))
        print("        C numerical = %+.12f  analytic = %s" % (C_num, C_an))
        check(abs(C_num - int(C_an)) < 1e-6, "Haldane C numerical vs analytic M=%g" % M)
        if M == 1.0:
            check(sorted([round(dK, 9), round(dKp, 9)]) == [4.0, 8.0], "Haldane gaps M=1 (set {4,8})")
            check(int(C_an) == +1, "Haldane C M=1")
        else:
            check(int(C_an) == 0, "Haldane C M=4")
    for Msign in (+1.0, -1.0):
        _, hzKc, hzKpc = haldane_chern_analytic(t, phi, Msign * M_c)
        check(abs(hzKc) < 1e-9 or abs(hzKpc) < 1e-9,
              "Haldane gap closes at M=+-M_c")
    # spin Hall coefficient at M=1: two identical spin copies
    C_M1 = int(haldane_chern_analytic(t, phi, 1.0)[0])
    Hall_spin_M1 = 2 * C_M1
    print("  V2.Hall_spin(M=1) = %+d" % Hall_spin_M1)
    check(Hall_spin_M1 == +2, "Haldane spin Hall coefficient")

    # ---------------- V3 ----------------
    print("\n[V3] Weyl model  H = sin kx s1 + sin ky s2 + (cos kx+cos ky+cos kz-1/2) s3")
    pts = weyl_points()
    print("  V3.Weyl points (kx,ky,kz) and chiralities:")
    for kx, ky, kz, chi in pts:
        print("    (%s, %s, %s) : %+d" % (fmt_pi(kx), fmt_pi(ky), fmt_pi(kz), chi))
    check(len(pts) == 4, "four Weyl points")
    check(sum(p[3] for p in pts) == 0, "Weyl chirality sum zero")
    # loops: L1..L4 small circles around projected Weyl points; L5 pair at ky=0
    # identify projections by (ky sign, kz sign)
    def center_for(ky_target, kz_sign):
        for (kx, ky, kz, chi) in pts:
            if abs(ky - ky_target) < 1e-9 and sgn(kz) == kz_sign:
                return (ky, kz), chi
        raise RuntimeError("projection not found")

    loops = []
    for label, ky_t, kzs, rho in [("L1", PI, +1, 0.3), ("L2", PI, -1, 0.3),
                                  ("L3", 0.0, +1, 0.3), ("L4", 0.0, -1, 0.3)]:
        c, chi = center_for(ky_t, kzs)
        loops.append((label, c, rho))
    # L5: circle centred at (0,0), radius 1.4, enclosing the two ky=0 projections
    loops.append(("L5", (0.0, 0.0), 1.4))

    kstar_expected = {}
    for label, c, rho in loops:
        ksum = weyl_kstar_by_sum(pts, c, rho)
        kflux = torus_flux(c, rho, N=170)
        kstar_expected[label] = ksum
        print("  V3.%s center=(%s,%s) rho=%.2f : sum_chi=%+d  direct_flux=%+.6f"
              % (label, fmt_pi(c[0]), fmt_pi(c[1]), rho, ksum, kflux))
        check(abs(kflux - ksum) < 0.05, "Weyl direct flux vs chirality sum " + label)
    check(kstar_expected == {"L1": 1, "L2": -1, "L3": 1, "L4": -1, "L5": 0},
          "Weyl k* expected values")

    # ---------------- V4 ----------------
    print("\n[V4] six massive 2+1 Dirac flavours, domain wall at x^1=0")
    massL = [a for a, b in MASSES]
    massR = [b for a, b in MASSES]
    nuL = cs_coeff(massL)
    nuR = cs_coeff(massR)
    Nedge = abs(int(nuR - nuL))
    massR_flip = [-b for a, b in MASSES]
    nuR_flip = cs_coeff(massR_flip)
    Nedge_flip = abs(int(nuR_flip - nuL))
    print("  V4.nu_L = %s, nu_R = %s, N_edge = %d" % (nuL, nuR, Nedge))
    print("  V4 flip R: nu_R^{flip} = %s, N_edge^{flip} = %d"
          % (nuR_flip, Nedge_flip))
    check(nuL == 1 and nuR == -1 and Nedge == 2, "V4 central values")
    check(nuR_flip == 1 and Nedge_flip == 0, "V4 flipped values")
    # magnitude independence: scale positive magnitudes
    massL_scaled = [sgn(a) * abs(a) * 3.0 for a, b in MASSES]
    massR_scaled = [sgn(b) * abs(b) * 3.0 for a, b in MASSES]
    check(cs_coeff(massL_scaled) == nuL and cs_coeff(massR_scaled) == nuR,
          "V4 magnitude independence")

    # ---------------- V5 ----------------
    print("\n[V5] FQH effective model with r=%d, q=%d" % (R_FQH, Q_FQH))
    charge = Fraction(Q_FQH, R_FQH)
    nu_eff = Fraction(1, R_FQH)
    # minimal number n>=0 of q-charge quasiparticles such that the total charge
    # of a spherical sample around a unit monopole is an integer
    n_min = None
    for n in range(0, 4 * R_FQH + 1):
        if (Fraction(1, R_FQH) + n * Fraction(Q_FQH, R_FQH)).denominator == 1:
            n_min = n
            break
    check(n_min is not None, "FQH n_min exists")
    # Wilson algebra representation dimension for charges s,s'
    from math import gcd
    dim21 = R_FQH // gcd(R_FQH, 2 * 1)
    dim22 = R_FQH // gcd(R_FQH, 2 * 2)
    dim11 = R_FQH // gcd(R_FQH, 1 * 1)
    print("  V5.q/r = %s" % charge)
    print("  V5.torus degeneracy = %d" % R_FQH)
    print("  V5.nu_eff (Hall coeff, e^2/h) = %s" % nu_eff)
    print("  V5.Q_mono = %s" % Fraction(1, R_FQH))
    print("  V5.n_min = %d" % n_min)
    print("  V5.Wilson dims: d(1,1)=%d, d(2,1)=%d, d(2,2)=%d"
          % (dim11, dim21, dim22))
    check(charge == Fraction(3, 8), "FQH charge")
    check(n_min == 5, "FQH n_min = 5")
    check(dim11 == 8 and dim21 == 4 and dim22 == 2, "FQH Wilson dimensions")
    check((Fraction(1, R_FQH) + n_min * charge).denominator == 1, "FQH charge integrality")
    # consistency: nu_eff = 1/r and the alpha period 2 pi r
    check(nu_eff == Fraction(1, R_FQH), "FQH effective coefficient")
    # for s=s'=1 the Wilson algebra is the torus ground-state algebra
    check(dim11 == R_FQH, "FQH Wilson algebra s=s'=1 degeneracy")

    print("\n" + "=" * 78)
    print("ALL INDEPENDENT CHECKS PASSED")
    print("=" * 78)
    return 0


def fmt_pi(x):
    """format an angle as an exact multiple of pi (ASCII, for printing)"""
    q = x / PI
    for den in range(1, 13):
        num = q * den
        if abs(num - round(num)) < 1e-8:
            n = int(round(num))
            if den == 1:
                return ("-" if n < 0 else "") + ("0" if n == 0 else ("pi" if abs(n) == 1 else "%dpi" % abs(n)))
            return ("-" if n < 0 else "") + ("pi/%d" % den if abs(n) == 1 else "%dpi/%d" % (abs(n), den))
    return "%.6f" % x


if __name__ == "__main__":
    sys.exit(main())
