#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Numerical support for the answer sheet on the exact solution of
N=2 pure SU(2) Seiberg-Witten theory (Lambda = 1).

Conventions (stated in the answer sheet):
  u = Tr phi^2 ,  a ~ sqrt(2u) at weak coupling,
  k^2 = 2/(u+1),  k'^2 = 1-k^2 = (u-1)/(u+1),
  a(u)   = (2 sqrt2 / pi) sqrt(u+1) E(k),
  aD(u)  = (2 sqrt2 i / pi) sqrt(u+1) [ K(k') - E(k') ],
  tau(u) = daD/da = i K(k')/K(k),
  F_1 = (i/2pi) a^2 log(a^2/Lambda^2),  q = exp(2 pi i tau) ~ (Lambda/a)^4.
mpmath convention: ellipk(m), ellipe(m) with m = k^2.
"""
import json
import mpmath as mp

mp.mp.dps = 30

pi = mp.pi
I = mp.mpc(0, 1)
S2 = mp.sqrt(2)

out = {}


def k2(u):
    return mp.mpf(2) / (u + 1)


def kp2(u):
    return 1 - k2(u)


def a(u):
    u = mp.mpc(u)
    return (2 * S2 / pi) * mp.sqrt(u + 1) * mp.ellipe(k2(u))


def aD(u):
    u = mp.mpc(u)
    return (2 * S2 * I / pi) * mp.sqrt(u + 1) * (mp.ellipk(kp2(u)) - mp.ellipe(kp2(u)))


def tau_analytic(u):
    u = mp.mpc(u)
    return I * mp.ellipk(kp2(u)) / mp.ellipk(k2(u))


def tau_fd(u, h=mp.mpf('1e-5')):
    u = mp.mpf(u)
    h = mp.mpf(h)
    return (aD(u + h) - aD(u - h)) / (a(u + h) - a(u - h))


def branch_points(u):
    A = mp.sqrt(u + 1)
    B = mp.sqrt(u - 1)
    return [-A, -B, B, A]


# ---------------------------------------------------------------- 1. values
vals = {}
for u in [mp.mpf(3), mp.mpf(100)]:
    vals['u=%s' % mp.nstr(u, 8)] = {
        'a': mp.nstr(a(u), 20),
        'aD': mp.nstr(aD(u), 20),
        'a/sqrt(2u)': mp.nstr(a(u) / mp.sqrt(2 * u), 20),
        'tau_fd': mp.nstr(tau_fd(u), 20),
        'tau_analytic': mp.nstr(tau_analytic(u), 20),
        'Im_tau_fd': mp.nstr(mp.im(tau_fd(u)), 20),
        'Im_tau_analytic': mp.nstr(mp.im(tau_analytic(u)), 20),
        'aD/a': mp.nstr(aD(u) / a(u), 20),
        '(i/pi)log(8u)': mp.nstr((I / pi) * mp.log(8 * u), 20),
    }
out['values'] = vals

a3 = a(3)
aD3 = aD(3)
a100 = a(100)
aD100 = aD(100)
out['exam_numbers'] = {
    'a(3)': mp.nstr(a3, 15),
    'aD(3)': mp.nstr(aD3, 15),
    'a(100)': mp.nstr(a100, 15),
    'aD(100)': mp.nstr(aD100, 15),
    'tau(3)_finite_difference': mp.nstr(tau_fd(3), 12),
    'tau(3)_iKp_over_K': mp.nstr(tau_analytic(3), 12),
    'Im_tau(3)': mp.nstr(mp.im(tau_fd(3)), 12),
    'a(1)': mp.nstr(a(1), 15),
    'aD(1)': mp.nstr(aD(1), 15),
}

# ------------------------------------------------- 2. derivative checks
der = {}
for u in [mp.mpf(3), mp.mpf(10), mp.mpf(100)]:
    h = mp.mpf('1e-6')
    dnum = (a(u + h) - a(u - h)) / (2 * h)
    dan = (S2 / pi) * mp.ellipk(k2(u)) / mp.sqrt(u + 1)
    dnumD = (aD(u + h) - aD(u - h)) / (2 * h)
    danD = S2 * I / pi * mp.ellipk(kp2(u)) / mp.sqrt(u + 1)
    der['u=%s' % mp.nstr(u, 6)] = {
        'da/du numeric': mp.nstr(dnum, 18),
        'da/du analytic': mp.nstr(dan, 18),
        'reldiff': mp.nstr(abs(dnum - dan) / abs(dan), 6),
        'daD/du numeric': mp.nstr(dnumD, 18),
        'daD/du analytic': mp.nstr(danD, 18),
        'reldiff_D': mp.nstr(abs(dnumD - danD) / abs(danD), 6),
    }
out['derivative_checks'] = der

# --------------------------------- 3. elliptic reduction of the cut integral
#  I_cut(u) = int_B^A dx/sqrt((A^2-x^2)(x^2-B^2)) = K(k)/A ,  k^2=2/(u+1)
cut = {}
for u in [mp.mpf(3), mp.mpf(10), mp.mpf(100)]:
    uu = mp.mpf(u)
    A = mp.sqrt(uu + 1)
    B = mp.sqrt(uu - 1)
    f = lambda x: 1 / mp.sqrt((A**2 - x**2) * (x**2 - B**2))
    num = mp.quad(f, [B, (A + B) / 2, A])
    ana = mp.ellipk(k2(uu)) / A
    cut['u=%s' % mp.nstr(uu, 6)] = {
        'I_cut numeric': mp.nstr(num, 18),
        'K(k)/A': mp.nstr(ana, 18),
        'reldiff': mp.nstr(abs(num - ana) / ana, 6),
        'A-cycle period of dx/y': mp.nstr(-2 * I * num, 18),
    }
out['cut_integral_check'] = cut

# ------------------------------------------- 4. degeneration of the curve
deg = {}
for label, u in [('u=1', mp.mpf(1)), ('u=-1', mp.mpf(-1)),
                 ('u=1+1e-8', mp.mpf(1) + mp.mpf('1e-8'))]:
    deg[label] = [mp.nstr(mp.re(z), 12) for z in branch_points(u)]
for u in [mp.mpf(10), mp.mpf(100), mp.mpf(10000)]:
    A = mp.sqrt(u + 1)
    B = mp.sqrt(u - 1)
    deg['u=%s' % mp.nstr(u, 8)] = {
        'A-B': mp.nstr(A - B, 10),
        'A-B times sqrt(u)': mp.nstr((A - B) * mp.sqrt(u), 12),
    }
out['degenerations'] = deg

# --------------------- 5. log discontinuity at u=1  (monodromy M_1 fit)
logfit = {}
eps_list = [mp.mpf('1e-3'), mp.mpf('1e-4'), mp.mpf('1e-5'), mp.mpf('1e-6')]
rows = []
for e in eps_list:
    d = (a(1 + e) - a(1)) / e
    rows.append((mp.log(e), d))
n = len(rows)
sx = sum(r[0] for r in rows)
sy = sum(r[1] for r in rows)
sxx = sum(r[0] * r[0] for r in rows)
sxy = sum(r[0] * r[1] for r in rows)
c2 = (n * sxy - sx * sy) / (n * sxx - sx * sx)
c1 = (sy - c2 * sx) / n
logfit['c1_fit'] = mp.nstr(c1, 12)
logfit['c2_fit'] = mp.nstr(c2, 12)
logfit['c2_predicted'] = mp.nstr(-4 / pi / 8, 12)
logfit['c1_predicted'] = mp.nstr(4 / pi * (1 / 8 + mp.log(32) / 8), 12)
logfit['rows'] = [(mp.nstr(mp.e**r[0], 8), mp.nstr(r[1], 12)) for r in rows]
e = mp.mpf('1e-6')
aDp = aD(1 + e)
logfit['aD(1+eps)'] = mp.nstr(aDp, 12)
logfit['aD/(i eps/2)'] = mp.nstr(aDp / (I * e / 2), 12)
logfit['delta_a'] = mp.nstr(2 * pi * I * c2 * e, 12)
logfit['delta_a/aD'] = mp.nstr(2 * pi * I * c2 * e / aDp, 12)
out['log_fit_u1'] = logfit

# ------------------------------------- 6. behaviour near u=-1
near_m1 = {}
for e in [mp.mpf('1e-2'), mp.mpf('1e-3'), mp.mpf('1e-4')]:
    u = -1 + e
    av = a(u)
    aDv = aD(u)
    near_m1['u=-1+%s' % mp.nstr(e, 6)] = {
        'a': mp.nstr(av, 12),
        'aD': mp.nstr(aDv, 12),
        'aD/a': mp.nstr(aDv / av, 12),
        'aD+a': mp.nstr(aDv + av, 12),
        'aD-a': mp.nstr(aDv - av, 12),
    }
out['near_u_minus1'] = near_m1

# ------------------------------------- 7. weak coupling asymptotics
asym = {}
for u in [mp.mpf(10), mp.mpf(100), mp.mpf(1000), mp.mpf(10000)]:
    uu = mp.mpf(u)
    au = a(uu)
    aDu = aD(uu)
    L = mp.log(8 * uu)
    asym['u=%s' % mp.nstr(uu, 8)] = {
        'a^2/(2u)': mp.nstr(au**2 / (2 * uu), 12),
        'a/sqrt(2u)': mp.nstr(au / mp.sqrt(2 * uu), 12),
        'aD/((i/pi) a log(8u))': mp.nstr(aDu / ((I / pi) * au * L), 12),
        'tau/((i/pi) log(8u))': mp.nstr(tau_analytic(uu) / ((I / pi) * L), 12),
        'u - a^2/2': mp.nstr(uu - au**2 / 2, 12),
        '(u-a^2/2)*a^2': mp.nstr((uu - au**2 / 2) * au**2, 10),
        'q = exp(2 pi i tau)': mp.nstr(mp.e**(2 * pi * I * tau_analytic(uu)), 10),
        '(Lambda/a)^4 = 1/a^4': mp.nstr(1 / au**4, 10),
        'q * a^4': mp.nstr(mp.e**(2 * pi * I * tau_analytic(uu)) * au**4, 10),
    }
out['weak_coupling'] = asym

# ------------------------------- 8. instanton expansion of u in a
inst = {}
for u in [mp.mpf(50), mp.mpf(200), mp.mpf(1000)]:
    au = a(mp.mpf(u))
    uu = mp.mpf(u)
    inst['u=%s' % mp.nstr(uu, 6)] = {
        'a': mp.nstr(au, 12),
        'c = (u-a^2/2)a^2': mp.nstr((uu - au**2 / 2) * au**2, 12),
        'next: (u-a^2/2-1/(4a^2))a^6': mp.nstr((uu - au**2 / 2 - 1 / (4 * au**2)) * au**6, 10),
    }
out['instanton_expansion'] = inst

# ---------------------------------------- 9. monodromy matrices
M1 = mp.matrix([[1, 0], [-2, 1]])
Minf = mp.matrix([[-5, -2], [8, 3]])
Mm1 = M1 ** -1 * Minf ** -1
out['monodromy'] = {
    'M_1': [[int(M1[i, j]) for j in range(2)] for i in range(2)],
    'M_(-1)': [[int(Mm1[i, j]) for j in range(2)] for i in range(2)],
    'M_inf': [[int(Minf[i, j]) for j in range(2)] for i in range(2)],
    'M1*Mm1*Minf': [[mp.nstr((M1 * Mm1 * Minf)[i, j], 6) for j in range(2)] for i in range(2)],
    'dets': [mp.nstr(M1[0, 0] * M1[1, 1] - M1[0, 1] * M1[1, 0], 6),
             mp.nstr(Mm1[0, 0] * Mm1[1, 1] - Mm1[0, 1] * Mm1[1, 0], 6),
             mp.nstr(Minf[0, 0] * Minf[1, 1] - Minf[0, 1] * Minf[1, 0], 6)],
    'traces': [mp.nstr(M1[0, 0] + M1[1, 1], 6),
               mp.nstr(Mm1[0, 0] + Mm1[1, 1], 6),
               mp.nstr(Minf[0, 0] + Minf[1, 1], 6)],
    'mod2': [[[int(M1[i, j]) % 2 for j in range(2)] for i in range(2)],
             [[int(Mm1[i, j]) % 2 for j in range(2)] for i in range(2)],
             [[int(Minf[i, j]) % 2 for j in range(2)] for i in range(2)]],
}

# ------------------------------------------------ 10. misc checks
out['misc'] = {
    'k^2(3)': mp.nstr(k2(3), 12),
    "k'^2(3)": mp.nstr(kp2(3), 12),
    'K(k) at u=3': mp.nstr(mp.ellipk(k2(3)), 12),
    "K(k') at u=3": mp.nstr(mp.ellipk(kp2(3)), 12),
    'K ratio at u=3': mp.nstr(mp.ellipk(kp2(3)) / mp.ellipk(k2(3)), 12),
    'k^2(100)': mp.nstr(k2(100), 12),
    'K(k) at u=100': mp.nstr(mp.ellipk(k2(100)), 12),
    "K(k') at u=100": mp.nstr(mp.ellipk(kp2(100)), 12),
    'K ratio at u=100': mp.nstr(mp.ellipk(kp2(100)) / mp.ellipk(k2(100)), 12),
}

with open('numbers.json', 'w') as f:
    json.dump(out, f, indent=2, ensure_ascii=False)

print(json.dumps(out, indent=2, ensure_ascii=False))

# -------------------------------- 11. B-cycle half period check
bhalf = {}
for u in [mp.mpf(3), mp.mpf(10), mp.mpf(100)]:
    uu = mp.mpf(u)
    A = mp.sqrt(uu + 1); B = mp.sqrt(uu - 1)
    f = lambda x: 1 / mp.sqrt((A**2 - x**2) * (B**2 - x**2))
    num = mp.quad(f, [0, B])
    ana = mp.ellipk(kp2(uu)) / A
    bhalf['u=%s' % mp.nstr(uu, 6)] = {'int_0^B numeric': mp.nstr(num, 15),
                                      "K(k')/A": mp.nstr(ana, 15),
                                      'reldiff': mp.nstr(abs(num - ana) / ana, 6)}
out['B_cycle_half'] = bhalf
with open('numbers.json', 'w') as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
print(json.dumps(out['B_cycle_half'], indent=2, ensure_ascii=False))
print(json.dumps(out['monodromy'], indent=2, ensure_ascii=False))

# ------------------- 12. corrected monodromy trio (cusp-fixing test)
def mob(M, tau):
    return (M[0,0]*tau + M[0,1]) / (M[1,0]*tau + M[1,1])

M1 = mp.matrix([[1, 0], [-2, 1]])
Mm1 = mp.matrix([[-1, 2], [-2, 3]])
Minf = mp.matrix([[-1, -2], [0, -1]])
prod = M1 * Mm1 * Minf
out['monodromy_v2'] = {
    'M_1': [[int(M1[i, j]) for j in range(2)] for i in range(2)],
    'M_(-1)': [[int(Mm1[i, j]) for j in range(2)] for i in range(2)],
    'M_inf': [[int(Minf[i, j]) for j in range(2)] for i in range(2)],
    'product': [[mp.nstr(prod[i, j], 8) for j in range(2)] for i in range(2)],
    'M1 fixes tau=0': mp.nstr(mob(M1, mp.mpc(0, 0)) - 0, 8),
    'M-1 fixes tau=1': mp.nstr(mob(Mm1, mp.mpc(1, 0)) - 1, 8),
    'Minf shifts tau by 2': mp.nstr(mob(Minf, mp.mpc('0.3', '0.7')) - mp.mpc('0.3', '0.7') - 2, 8),
    'Minf = -T^2': [[int(Minf[i, j]) for j in range(2)] for i in range(2)],
    'T^2': [[1, 2], [0, 1]],
    'dets': [mp.nstr(M1[0,0]*M1[1,1]-M1[0,1]*M1[1,0], 6),
             mp.nstr(Mm1[0,0]*Mm1[1,1]-Mm1[0,1]*Mm1[1,0], 6),
             mp.nstr(Minf[0,0]*Minf[1,1]-Minf[0,1]*Minf[1,0], 6)],
    'traces': [int(M1[0,0]+M1[1,1]), int(Mm1[0,0]+Mm1[1,1]), int(Minf[0,0]+Minf[1,1])],
    'mod2': [[[int(M1[i,j]) % 2 for j in range(2)] for i in range(2)],
             [[int(Mm1[i,j]) % 2 for j in range(2)] for i in range(2)],
             [[int(Minf[i,j]) % 2 for j in range(2)] for i in range(2)]],
    'fixed vectors': {
        'M_1 (tau=0)': 'a_D',
        'M_(-1) (tau=1)': 'a_D - a',
        'M_inf (i infty)': 'a',
    },
}
with open('numbers.json', 'w') as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
print(json.dumps(out['monodromy_v2'], indent=2, ensure_ascii=False))
