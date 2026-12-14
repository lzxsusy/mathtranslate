#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Final verification for answer_sheet_v2 (offline).

quartic  Q_u: y^2=(x^2-u)^2-1
cubic    C_u: y^2=(x^2-1)(x-u)

For each curve and u in {3,100}:
  j from the anharmonic ratio of the four branch points;
  periods of dx/y over the two cycles by direct quadrature;
  tau = P_B/P_A  and  j(tau);
  closed-form SW periods a, a_D  (cubic normalisation);
  tau_closed = i K(k')/K(k),  k^2 = 2/(u+1);
  j(tau_closed).
Also check the u-derivative identities for the cubic:
  da/du   = (sqrt2/pi) K(k)/A      ~  P_B(dx/y)/(4?)  (same constant check)
  da_D/du = i(sqrt2/pi) K(k')/A
Prints everything and writes numbers_v2.json.
"""
import json
import mpmath as mp

mp.mp.dps = 30
pi = mp.pi
I = mp.mpc(0, 1)


def j_lam(lam):
    lam = mp.mpc(lam)
    return 256 * (lam**2 - lam + 1)**3 / (lam**2 * (1 - lam)**2)


def j_tau(tau):
    q = mp.e**(pi * I * mp.mpc(tau))
    return j_lam((mp.jtheta(2, 0, q) / mp.jtheta(3, 0, q))**4)


def a(u):
    u = mp.mpc(u)
    return (2 * mp.sqrt(2) / pi) * mp.sqrt(u + 1) * mp.ellipe(2 / (u + 1))


def aD(u):
    u = mp.mpc(u)
    return (2 * mp.sqrt(2) * I / pi) * mp.sqrt(u + 1) * (
        mp.ellipk(1 - 2 / (u + 1)) - mp.ellipe(1 - 2 / (u + 1)))


out = {}

# ------------------------------------------------------------------ quartic
for u in [mp.mpf(3), mp.mpf(100)]:
    A = mp.sqrt(u + 1); B = mp.sqrt(u - 1)
    lam = (2 * B) * (2 * A) / (A + B)**2
    fA = lambda x: 1 / mp.sqrt((A**2 - x**2) * (x**2 - B**2))
    IA = mp.quad(fA, [B, (A + B) / 2, A])
    fB = lambda x: 1 / mp.sqrt((u - x**2)**2 - 1)
    IB = 2 * mp.quad(fB, [-B, 0, B])          # = 2*int_{-B}^{B}  -> the full B-cycle
    PA = -2 * I * IA
    PB = IB
    tau = PB / PA
    out.setdefault('quartic', {})['u=%s' % mp.nstr(u, 6)] = {
        'lambda_anharmonic': mp.nstr(lam, 12),
        'j_curve': mp.nstr(j_lam(lam), 10),
        'P_A(dx/y)': mp.nstr(PA, 12),
        'P_B(dx/y)': mp.nstr(PB, 12),
        'tau=P_B/P_A': mp.nstr(tau, 12),
        'j(tau)': mp.nstr(j_tau(tau), 10),
        'a_closed_form': mp.nstr(a(u), 12),
        'aD_closed_form': mp.nstr(aD(u), 12),
    }

# -------------------------------------------------------------------- cubic
for u in [mp.mpf(3), mp.mpf(100)]:
    A = mp.sqrt(u + 1)
    lam = (u - 1) / (u + 1)           # anharmonic ratio with branch point at infinity
    fA = lambda x: 1 / mp.sqrt((x**2 - 1) * (u - x))
    IA = mp.quad(fA, [1, (1 + u) / 2, u])
    fB = lambda x: 1 / mp.sqrt((1 - x**2) * (u - x))
    IB = 2 * mp.quad(fB, [-1, 0, 1])          # full B-cycle (dumbbell around [-1,1])
    PA = -2 * I * IA
    PB = IB
    tau_per = -PA / PB if abs(PB) > 0 else mp.mpc(0)   # choose orientation giving Im>0
    k2 = 2 / (u + 1)
    tau_cl = I * mp.ellipk(1 - k2) / mp.ellipk(k2)
    h = mp.mpf('1e-6')
    da = (a(u + h) - a(u - h)) / (2 * h)
    daD = (aD(u + h) - aD(u - h)) / (2 * h)
    K = mp.ellipk(k2); Kp = mp.ellipk(1 - k2)
    out.setdefault('cubic', {})['u=%s' % mp.nstr(u, 6)] = {
        'lambda_anharmonic': mp.nstr(lam, 12),
        'j_curve': mp.nstr(j_lam(lam), 10),
        'P_A(dx/y)': mp.nstr(PA, 12),
        'P_B(dx/y)': mp.nstr(PB, 12),
        'tau=P_B/P_A': mp.nstr(tau_per, 12),
        'j(tau_periods)': mp.nstr(j_tau(tau_per), 10),
        'tau_closed=iK(kp)/K(k)': mp.nstr(tau_cl, 12),
        'j(tau_closed)': mp.nstr(j_tau(tau_cl), 10),
        'a': mp.nstr(a(u), 12),
        'aD': mp.nstr(aD(u), 12),
        'a/sqrt(2u)': mp.nstr(a(u) / mp.sqrt(2 * u), 12),
        'da/du numeric': mp.nstr(da, 12),
        'da/du=(sqrt2/pi)K/A': mp.nstr((mp.sqrt(2) / pi) * K / A, 12),
        'daD/du numeric': mp.nstr(daD, 12),
        'daD/du=i(sqrt2/pi)Kp/A': mp.nstr(I * (mp.sqrt(2) / pi) * Kp / A, 12),
        'P_B/(4K/A)': mp.nstr(PB / (4 * K / A), 10),
        'P_A/(4iKp/A)': mp.nstr(PA / (4 * I * Kp / A), 10),
        'K(k)': mp.nstr(K, 12), "K(k')": mp.nstr(Kp, 12),
    }

with open('numbers_v2.json', 'w') as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
print(json.dumps(out, indent=2, ensure_ascii=False))
