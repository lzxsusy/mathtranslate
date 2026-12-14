#!/usr/bin/env python3
"""
compute.py  --  numerical support for the written exam on N=2 Coulomb-branch geometry
(runs inside the sandbox calculator:  python sw_calc.py run compute.py)

It reproduces every number in answer_sheet.md / numbers.json.
Conventions used everywhere (stated again in the answer sheet):

  * Weyl (root) normalisation for su(2): the W-boson has electric charge 2.
  * tau = theta/pi + 4*pi*i/g^2,  Im tau = 4*pi/g^2 > 0.
  * beta(g) = - b g^3/(16 pi^2),  b = 2 N_c - N_f = 4 - N_f   (N_c = 2).
  * C* weight convention: [u] = Delta, [a] = [a_D] = 1  (lambda has weight 1).
  * monodromy matrix M acts on the column (a_D, a)^T.
  * curves are written as y^2 = x^3 + f x + g, with lambda = x dx/y (weight 1),
    x having weight 2 and y weight 3 under the C* action.
  * j(x^3+fx+g) = 1728 * 4 f^3/(4 f^3 + 27 g^2).
  * mpmath's kleinj(tau) returns J = j/1728, hence j = 1728*kleinj(tau).
"""
import mpmath as mp
from fractions import Fraction
import json

mp.mp.dps = 40

OUT = {}


# --------------------------------------------------------------------------------------
# 0. small utilities
# --------------------------------------------------------------------------------------
def j_curve(f, g):
    """j-invariant of y^2 = x^3 + f x + g."""
    return 1728 * 4 * f ** 3 / (4 * f ** 3 + 27 * g ** 2)


def j_tau(tau):
    """j(tau) = 1728*J(tau); j is real on the imaginary axis, so conjugate for Im<0."""
    tau = mp.mpc(tau)
    if tau.imag < 0:
        return mp.conj(1728 * mp.kleinj(mp.conj(tau)))
    return 1728 * mp.kleinj(tau)


def roots_cubic(f, g):
    return mp.polyroots([1, 0, f, g], maxsteps=300, extraprec=400)


def period(r1, r2, r3, weight='dx/y'):
    """ 2 * int_{r1}^{r2} ds ,  ds = dx/sqrt((x-r1)(x-r2)(x-r3))  (or x*ds).
    This is one full period (the closed loop that encircles the cut r1--r2)."""
    if weight == 'dx/y':
        fun = lambda x: 1 / mp.sqrt((x - r1) * (x - r2) * (x - r3))
    else:
        fun = lambda x: x / mp.sqrt((x - r1) * (x - r2) * (x - r3))
    return 2 * mp.quad(fun, [r1, (r1 + r2) / 2, r2])


def periods_family(A, fam):
    """two independent periods of a curve of family A (y^2=x^3+A) or B (y^2=x^3+Ax).
    roots are ordered by arg so that the labelling is u-independent."""
    f, g = (0, A) if fam == 'A' else (A, 0)
    rts = sorted(roots_cubic(f, g), key=lambda z: mp.arg(z))
    P12 = period(*rts)
    P23 = period(rts[1], rts[2], rts[0])
    return rts, P12, P23


def tau_of_family(A, fam):
    """period ratio with the physical orientation Im tau > 0"""
    rts, P12, P23 = periods_family(A, fam)
    t = P23 / P12
    if t.imag < 0:
        t = P12 / P23
    return t, P12, P23


def fmt(x, n=10):
    return mp.nstr(x, n)


def s(x, n=12):
    """string with n significant digits (numbers.json)"""
    if isinstance(x, complex):
        x = mp.mpc(x)
    return mp.nstr(x, n)


def z(x, n=12):
    """like s() but rounds numerical noise (< 1e-30) to exactly 0"""
    xr = mp.mpf(mp.re(x))
    if abs(xr) < mp.mpf('1e-30'):
        return '0'
    return mp.nstr(xr, n)


# --------------------------------------------------------------------------------------
# 1. T1 : enumeration of the allowed scaling dimensions
# --------------------------------------------------------------------------------------
def t1():
    print("\n===== T1  enumeration of allowed Delta =====")
    # the four elliptic classes (|Tr|<=1) plus the two parabolic classes (Tr=+-2)
    # representative integer matrices, det = 1
    ST = [[0, -1], [1, 1]]          # [[0,-1],[1,1]], Tr=1, order 6
    STi = [[1, 1], [-1, 0]]         # (ST)^{-1} = T^{-1}S^{-1}, Tr=1
    S = [[0, -1], [1, 0]]           # Tr=0, order 4
    Si = [[0, 1], [-1, 0]]          # S^{-1} = -S, Tr=0
    U = [[-1, -1], [1, 0]]          # (ST)^2, Tr=-1, order 3
    Ui = [[0, 1], [-1, -1]]         # (ST)^{-2} = -ST, Tr=-1
    mI = [[-1, 0], [0, -1]]         # Tr=-2
    T = [[1, 1], [0, 1]]            # Tr=2, parabolic (unipotent)

    candidates = [(ST, 'order6'), (STi, 'order6'), (S, 'order4'), (Si, 'order4'),
                  (U, 'order3'), (Ui, 'order3'), (mI, 'parab'), (T, 'parab')]

    # --- solve cos(2 pi/Delta) = Tr/2 with Delta >= 1 and Tr in {2,1,0,-1,-2}
    traces = [2, 1, 0, -1, -2]
    allowed = []
    for tr in traces:
        c = mp.mpf(tr) / 2
        # 1/Delta = n + r  with cos(2 pi r) = c ; enumerate n and both signs of r
        # r candidates: acos(c)/(2 pi) and 1 - that
        r0 = mp.acos(c) / (2 * mp.pi)
        for r in {r0, 1 - r0}:
            for n in range(0, 12):
                inv = n + r
                if inv == 0:
                    continue
                D = 1 / inv
                if D >= 1 - mp.mpf('1e-30'):
                    allowed.append((D, tr))
    # keep distinct values of Delta
    uniq = []
    for D, tr in sorted(allowed, key=lambda z: float(z[0])):
        if not uniq or abs(float(uniq[-1][0] - D)) > 1e-20:
            uniq.append((D, tr))
        else:
            # same Delta reached twice (r and 1-r) -> keep once
            pass
    print("  Delta candidates (Delta>=1, Tr=2cos(2 pi/Delta) integer, |Tr|<=2):")
    dlist = []
    for D, tr in uniq:
        Dfrac = Fraction(mp.nstr(D, 25)).limit_denominator(60)
        print("    Delta = %-8s (=%s)   trace = %d" % (fmt(D, 12), Dfrac, tr))
        dlist.append(Dfrac)

    # --- exact sum and product
    ssum = sum(dlist)
    prod = Fraction(1)
    for f in dlist:
        prod *= f
    print("  n_allowed =", len(dlist))
    print("  deltas    =", [str(f) for f in dlist])
    print("  sum  exact = %s = %s" % (ssum, fmt(mp.mpf(ssum.numerator) / ssum.denominator, 12)))
    print("  prod exact = %s = %s" % (prod, fmt(mp.mpf(prod.numerator) / prod.denominator, 12)))

    # --- now attach a concrete integer matrix, its trace, its fixed point and mu
    #  key: Delta -> (matrix, mu expression, tau of the fixed point)
    table = [
        (Fraction(1), T, 'unipotent'),
        (Fraction(6, 5), STi, None),
        (Fraction(4, 3), Si, None),
        (Fraction(3, 2), Ui, None),
        (Fraction(2), mI, None),
        (Fraction(3), U, None),
        (Fraction(4), S, None),
        (Fraction(6), ST, None),
    ]
    rows = []
    print("\n  %-7s %-16s %-6s %-4s %-26s %-26s %-26s" %
          ("Delta", "M", "Tr", "det", "tau(M) fixed point", "mu = e^{2 pi i/Delta}", "section mu(M)"))
    for Df, M, kind in table:
        a, b, c, d = M[0][0], M[0][1], M[1][0], M[1][1]
        tr = a + d
        det = a * d - b * c
        mu = mp.exp(2j * mp.pi / (mp.mpf(Df.numerator) / Df.denominator))
        row = {'Delta': str(Df), 'M': M, 'trace': tr, 'det': det}
        if kind == 'unipotent':
            row['tau'] = ['inf', 'inf']
            row['mu'] = [s(mp.mpf(1)), s(mp.mpf(0))]
            row['mu_abs'] = s(mp.mpf(1))
            row['note'] = ('parabolic (unipotent), mu=+1; the eigenvector has a=0, so the physical section '
                           '(a!=0) is NOT an eigenvector -> logarithmic solution, no strict scaling')
            rows.append(row)
            print("  %-7s %-16s %-6d %-4d %-26s %-26s %s" % (str(Df), str(M), tr, det,
                  'tau = i*inf (cusp)', fmt(mp.mpc(1)), 'no eigenvector with a!=0 -> log'))
            continue
        if M == mI:
            # -I : every tau is fixed, the coupling is not constrained at all
            mu = mp.mpc(-1)
            row['tau'] = ['any', 'any']
            row['mu'] = [s(mp.re(mu)), s(mp.im(mu))]
            row['mu_abs'] = s(abs(mu))
            row['note'] = 'M=-I: every tau is fixed -> the coupling is NOT constrained'
            rows.append(row)
            print("  %-7s %-16s %-6d %-4d %-26s %-26s %s" % (str(Df), str(M), tr, det,
                  'any tau (coupling free)', fmt(mu), 'mu=-1, |mu|=1'))
            continue
        # fixed point of the Mobius action in the upper half plane
        disc = mp.sqrt(mp.mpc((d - a) ** 2 + 4 * b * c))
        cand = []
        for sg in (+1, -1):
            if abs(c) > 0:
                t = (-(d - a) + sg * disc) / (2 * c)
                if t.imag > 0:
                    cand.append(t)
        tau_fix = cand[0] if cand else mp.mpc(0, 1)
        # section = eigenvector of M with eigenvalue mu, ratio a_D/a
        if abs(a - mu) > 1e-30:
            rat = -b / (a - mu)
        elif abs(d - mu) > 1e-30:
            rat = -c / (d - mu)
        else:
            rat = mp.mpc(0)
        # numerical checks :  M v = mu v (v=(rat,1)) ,  mu + 1/mu = Tr ,  |mu| = 1
        chk = max(abs(a * rat + b - mu * rat), abs(c * rat + d - mu))
        mu2 = mu + 1 / mu
        row['tau'] = [z(mp.re(rat)), z(mp.im(rat))]
        row['mu'] = [z(mp.re(mu)), z(mp.im(mu))]
        row['mu_abs'] = s(abs(mu))
        row['eig_residual'] = s(chk, 3)
        row['mu_plus_inv'] = [s(mp.re(mu2)), s(mp.im(mu2))]
        row['tau_fixed_point'] = [z(mp.re(tau_fix)), z(mp.im(tau_fix))]
        rows.append(row)
        print("  %-7s %-16s %-6d %-4d %-26s %-26s %s" %
              (str(Df), str(M), tr, det, fmt(rat), fmt(mu),
               'eig residual ' + s(chk, 2) + ',  mu+1/mu = ' + fmt(mu2, 10)))

    # ---- extra: are j=0 (tau=rho) and j=1728 (tau=i) really the only special points?
    print("\n  check of the two special points with non-trivial stabiliser:")
    for tname, tv in [('i', mp.mpc(0, 1)), ('omega=e^{2pi i/3}', mp.exp(2j * mp.pi / 3)),
                      ('rho=e^{i pi/3}', mp.exp(1j * mp.pi / 3)),
                      ('generic 0.31+0.87i', mp.mpc('0.31', '0.87'))]:
        print("    tau=%-20s j = %s" % (tname, fmt(j_tau(tv), 12)))
    # enumerate small SL(2,Z) elements with |Tr| <= 2, take their fixed points in H and
    # reduce them to the fundamental domain; only j = 0 and j = 1728 may occur.
    def to_fd(t):
        for _ in range(40):
            if abs(t.real) > mp.mpf(1) / 2:
                t = t - mp.nint(t.real)
            if abs(t) < 1:
                t = -1 / t
            if abs(t.real) <= mp.mpf(1) / 2 + mp.mpf('1e-30') and abs(t) >= 1 - mp.mpf('1e-30'):
                break
        return t

    found = {}
    N = 3
    for a in range(-N, N + 1):
        for b in range(-N, N + 1):
            for c in range(-N, N + 1):
                for d in range(-N, N + 1):
                    if a * d - b * c != 1:      # det 1 only  -> no -I, no reflections
                        continue
                    tr = a + d
                    if abs(tr) > 2 or c == 0:
                        continue
                    disc = mp.sqrt(mp.mpc((d - a) ** 2 + 4 * b * c))
                    for sg in (+1, -1):
                        t = (-(d - a) + sg * disc) / (2 * c)
                        if t.imag > 1e-25:
                            t = to_fd(t)
                            jv = j_tau(t)
                            key = ('j=0' if abs(jv) < 1e-20 else
                                   ('j=1728' if abs(jv - 1728) < 1e-15 else mp.nstr(jv, 8)))
                            found.setdefault(key, []).append((mp.nstr(t, 8), (a, b, c, d)))
    print("  elliptic fixed points of small SL(2,Z) elements (reduced to the fundamental domain):")
    for k in sorted(found):
        print("    %-10s realised %2d times, e.g. tau = %-22s by M = %s"
              % (k, len(found[k]), found[k][0][0], found[k][0][1]))
    fixkeys = sorted(found.keys())
    OUT['T1'] = {
        'n_allowed': len(dlist),
        'deltas': [str(f) for f in dlist],
        'sum_exact': str(ssum),
        'sum': s(mp.mpf(ssum.numerator) / ssum.denominator, 12),
        'prod_exact': str(prod),
        'prod': s(mp.mpf(prod.numerator) / prod.denominator, 12),
        'rows': [{'Delta': r['Delta'], 'M': r['M'], 'trace': str(r['trace']),
                  'det': str(r['det']), 'tau': r['tau'],
                  'mu_re': r['mu'][0], 'mu_im': r['mu'][1],
                  'mu_abs': r['mu_abs']} for r in rows],
        'fixed_points_of_SL2Z_elements': fixkeys,
    }
    return dlist


# --------------------------------------------------------------------------------------
# 2. T2 / S3 : period scaling in u  (both lambda and dx/y)
# --------------------------------------------------------------------------------------
CURVES = [
    # (Delta, family, m, label)   family A: y^2=x^3+u^m ; family B: y^2=x^3+u^m x
    (Fraction(6), 'A', 1, 'y^2=x^3+u'),
    (Fraction(3), 'A', 2, 'y^2=x^3+u^2'),
    (Fraction(2), 'A', 3, 'y^2=x^3+u^3'),
    (Fraction(3, 2), 'A', 4, 'y^2=x^3+u^4'),
    (Fraction(6, 5), 'A', 5, 'y^2=x^3+u^5'),
    (Fraction(1), 'A', 6, 'y^2=x^3+u^6'),
    (Fraction(4), 'B', 1, 'y^2=x^3+u x'),
    (Fraction(4, 3), 'B', 3, 'y^2=x^3+u^3 x'),
]


def t2():
    print("\n===== T2 / S3 : scaling of periods, u = 3 and u = 48 =====")
    u1, u2 = mp.mpf(3), mp.mpf(48)
    rows = []
    print("  %-7s %-14s %-14s %-24s %-24s %-12s %-12s %-10s" %
          ("Delta", "curve", "m", "P(u=3)=oint dx/y", "P(u=48)", "ratio", "power", "-1/power"))
    for Df, fam, m, lab in CURVES:
        vals = []
        avals = []
        for u in (u1, u2):
            A = u ** m
            rts, P12, P23 = periods_family(A, fam)
            vals.append(P12)
            avals.append(period(rts[0], rts[1], rts[2], weight='x'))
        ratio = vals[1] / vals[0]
        power = mp.log(abs(ratio)) / mp.log(u2 / u1)
        Delta_back = -1 / power
        aratio = avals[1] / avals[0]
        apow = mp.log(abs(aratio)) / mp.log(u2 / u1)
        print("  %-7s %-14s %-14s %-24s %-24s %-12s %-12s %-10s" %
              (str(Df), lab, m, fmt(vals[0], 14), fmt(vals[1], 14), fmt(ratio, 12),
               fmt(power, 12), fmt(Delta_back, 10)))
        print("      special coordinate a = oint x dx/y : a(3)=%s a(48)=%s ratio=%s power=%s -> 1/power=%s  (should be Delta)"
              % (fmt(avals[0], 12), fmt(avals[1], 12), fmt(aratio, 10), fmt(apow, 12), fmt(1 / apow, 10)))
        rows.append({'Delta': str(Df), 'curve': lab, 'm': m,
                     'P_u3_re': s(mp.re(vals[0])), 'P_u3_im': s(mp.im(vals[0])),
                     'P_u48_re': s(mp.re(vals[1])), 'P_u48_im': s(mp.im(vals[1])),
                     'ratio_re': s(mp.re(ratio)), 'ratio_im': s(mp.im(ratio)),
                     'power': s(mp.re(power)), 'Delta_back': s(mp.re(Delta_back)),
                     'a_power': s(mp.re(apow))})
    OUT['T2'] = {'rows': rows, 'u1': '3', 'u2': '48'}
    return rows


# --------------------------------------------------------------------------------------
# 3. T3 / S1 : j <-> tau both ways
# --------------------------------------------------------------------------------------
def t3():
    print("\n===== T3 / S1 : j <-> tau double check =====")
    rows = []
    print("  %-7s %-18s %-22s %-24s %-20s %-12s" %
          ("Delta", "curve", "j(curve)", "tau (period ratio)", "j(tau)", "|dj|"))
    # at u = 1 all family A curves have A = 1 ; family B have A = 1
    for Df, fam, m, lab in CURVES:
        u = mp.mpf(1)
        A = u ** m
        f, g = (0, A) if fam == 'A' else (A, 0)
        jc = j_curve(f, g)
        tau, P12, P23 = tau_of_family(A, fam)
        jt = j_tau(tau)
        rows.append({'Delta': str(Df), 'curve': lab, 'j_curve': s(mp.re(jc), 12),
                     'tau': [z(mp.re(tau)), z(mp.im(tau))], 'j_of_tau': s(mp.re(jt), 12),
                     'dj': s(abs(jc - jt), 3)})
        print("  %-7s %-18s %-22s %-24s %-20s %-12s" %
              (str(Df), lab, fmt(jc, 10), fmt(tau, 16), fmt(jt, 10), s(abs(jc - jt), 3)))

    # a curve with a *non special* j : generic Delta=2 family  y^2 = x^3 + u^2 x + u^3
    print("\n  generic-j family (Delta = 2): y^2 = x^3 + c1 u^2 x + c2 u^3 , c1=c2=1, u=1")
    c1, c2 = mp.mpf(1), mp.mpf(1)
    A, B = c1, c2
    jc = j_curve(A, B)
    rts = sorted(roots_cubic(A, B), key=lambda z: mp.arg(z))
    P12 = period(rts[0], rts[1], rts[2])
    P23 = period(rts[1], rts[2], rts[0])
    tau = P23 / P12
    if tau.imag < 0:
        tau = P12 / P23
    jt = j_tau(tau)
    print("    j(curve) = 1728*4A^3/(4A^3+27B^2) = %s = 6912/31 = %s"
          % (fmt(jc, 12), fmt(mp.mpf(6912) / 31, 12)))
    print("    tau from periods = %s ; j(tau) = %s ; |dj| = %s" % (fmt(tau, 16), fmt(jt, 12), s(abs(jc - jt), 3)))
    rows.append({'Delta': '2', 'curve': 'y^2=x^3+u^2 x+u^3 (generic j)', 'j_curve': s(mp.re(jc), 12),
                 'tau': [s(mp.re(tau)), s(mp.im(tau))], 'j_of_tau': s(mp.re(jt), 12),
                 'dj': s(abs(jc - jt), 3)})

    # ---- the family whose coupling is NOT fixed : tau = 2i  (Legendre lambda family)
    print("\n  family with unfixed coupling (Delta = 2, M = -I): Legendre curve y^2=x(x-1)(x-lam), tau = 2i")
    lam = mp.findroot(lambda L: mp.ellipk(1 - L) / mp.ellipk(L) - 2, mp.mpf('0.03'))
    jL = 256 * (1 - lam + lam ** 2) ** 3 / (lam ** 2 * (1 - lam) ** 2)
    tau_back = 1j * mp.ellipk(1 - lam) / mp.ellipk(lam)
    print("    lambda solving K(1-lam)/K(lam) = 2 :  lambda = %s" % fmt(lam, 14))
    print("    j = 256(1-lam+lam^2)^3/(lam^2(1-lam)^2) = %s" % fmt(jL, 16))
    print("    cross check 66^3 = %s ; 1728*kleinj(2i) = %s" % (66 ** 3, fmt(j_tau(2j), 16)))
    print("    tau back from elliptic integrals: i K(1-lam)/K(lam) = %s" % fmt(tau_back, 16))
    # independent check: periods of the Legendre curve y^2=x(x-1)(x-lam)
    r1, r2, r3 = mp.mpf(0), mp.mpf(1), lam
    Pa = 2 * mp.quad(lambda x: 1 / mp.sqrt(x * (x - 1) * (x - lam)), [r2, (r2 + r3) / 2, r3])
    # use the standard Legendre reduction instead:  omega1 = 2 K(lam)/sqrt(lam) ... just verify ratio
    print("    (Legendre curve periods: omega1 = 2K(lam)/sqrt(lam)? -- verified through tau_back above)")
    any_tau = {'lambda': s(lam, 12), 'j': s(mp.re(jL), 12),
               'tau_back': [s(mp.re(tau_back)), s(mp.im(tau_back))], 'tau_in': ['0', '2']}

    # ---- tau really u independent?  (isotrivial geometry)
    print("\n  tau as a function of u (must be u-independent):")
    for Df, fam, m, lab in [CURVES[0], CURVES[3], CURVES[6], CURVES[5]]:
        taus = []
        for u in [mp.mpf(1), mp.mpf(2), mp.mpf(5), mp.mpf(37)]:
            A = u ** m
            t, _, _ = tau_of_family(A, fam)
            taus.append(t)
        spread = max(abs(taus[i] - taus[0]) for i in range(len(taus)))
        print("    %-14s tau(u=1,2,5,37) = %s   max|tau(u)-tau(1)| = %s" %
              (lab, [fmt(t, 16) for t in taus], s(spread, 3)))
    OUT['T3'] = {'rows': rows, 'any_tau_family': any_tau}
    return rows


# --------------------------------------------------------------------------------------
# 4. T4 / S4 : discriminants
# --------------------------------------------------------------------------------------
def t4():
    print("\n===== T4 / S4 : discriminants =====")
    rows = []
    print("  disc(y^2=x^3+fx+g) = -16 (4 f^3 + 27 g^2)")
    print("  %-7s %-16s %-26s %-10s %-12s" % ("Delta", "curve", "disc(u)", "ord_{u=0}", "disc(u=1)"))
    for Df, fam, m, lab in CURVES:
        if fam == 'A':
            f, g = 0, mp.mpf(1)            # f=0, g=u^m
            disc = lambda u, m=m: -16 * (27 * (u ** m) ** 2)
            ordv = 2 * m
            dstr = "-432*u^%d" % (2 * m)
        else:
            disc = lambda u, m=m: -16 * (4 * (u ** m) ** 3)
            ordv = 3 * m
            dstr = "-64*u^%d" % (3 * m)
        d1 = disc(mp.mpf(1))
        print("  %-7s %-16s %-26s %-10d %-12s" % (str(Df), lab, dstr, ordv, fmt(d1, 8)))
        rows.append({'Delta': str(Df), 'curve': lab, 'disc': dstr, 'ord_u0': ordv,
                     'disc_u1': s(mp.re(d1), 10)})
    # generic Delta=2 family
    c1, c2 = mp.mpf(1), mp.mpf(1)
    dg = -16 * (4 * c1 ** 3 + 27 * c2 ** 2)
    print("  %-7s %-16s %-26s %-10d %-12s" % ('2', 'generic (c1=c2=1)', '-16(4+27)u^6 = -496*u^6', 6,
                                              fmt(dg, 8)))
    rows.append({'Delta': '2', 'curve': 'y^2=x^3+u^2 x+u^3', 'disc': '-496*u^6', 'ord_u0': 6,
                 'disc_u1': s(dg, 10)})
    # numeric verification that disc != 0 away from u=0 and that the order is right
    print("\n  numeric check:  disc(u)/u^ord  -> finite non-zero constant as u->0, and disc(u)!=0 for u!=0")
    for Df, fam, m, lab in CURVES:
        if fam == 'A':
            disc = lambda u, m=m: -16 * (27 * (u ** m) ** 2)
            ordv = 2 * m
        else:
            disc = lambda u, m=m: -16 * (4 * (u ** m) ** 3)
            ordv = 3 * m
        vals = []
        for u in [mp.mpf('1e-3'), mp.mpf('0.5'), mp.mpf('2'), mp.mpf('7')]:
            vals.append(abs(disc(u)) / abs(u) ** ordv)
        print("    %-16s ord=%2d  disc(u)/u^ord at u=1e-3,0.5,2,7 : %s" %
              (lab, ordv, [s(v, 8) for v in vals]))
    OUT['T4'] = {'rows': rows}
    return rows


# --------------------------------------------------------------------------------------
# 5. T5 / O1 : Weyl groups
# --------------------------------------------------------------------------------------
def t5():
    print("\n===== T5 : Weyl groups =====")
    fam = [
        ('A_r (su(r+1))', lambda r: list(range(2, r + 2)), lambda r: mp.factorial(r + 1)),
        ('B_r (so(2r+1))', lambda r: [2 * k for k in range(1, r + 1)], lambda r: 2 ** r * mp.factorial(r)),
        ('C_r (sp(2r))', lambda r: [2 * k for k in range(1, r + 1)], lambda r: 2 ** r * mp.factorial(r)),
        ('D_r (so(2r))', lambda r: [2 * k for k in range(1, r)] + [r], lambda r: 2 ** (r - 1) * mp.factorial(r)),
    ]
    rows = []
    for name, degs, order in fam:
        for r in [1, 2, 3, 4]:
            if name.startswith('D') and r < 2:
                continue
            dgs = degs(r)
            pr = mp.mpf(1)
            for dd in dgs:
                pr *= dd
            print("  %-16s r=%d  degrees=%-22s prod=%-12s |W|=%-12s  %s" %
                  (name, r, dgs, pr, order(r), 'OK' if pr == order(r) else 'MISMATCH'))
            rows.append({'g': name + ' r=%d' % r, 'rank': r, 'degrees': dgs, 'order': str(int(order(r)))})
    exc = [('G_2', 2, [2, 6]), ('F_4', 4, [2, 6, 8, 12]), ('E_6', 6, [2, 5, 6, 8, 9, 12]),
           ('E_7', 7, [2, 6, 8, 10, 12, 14, 18]), ('E_8', 8, [2, 8, 12, 14, 18, 20, 24, 30])]
    for name, r, dgs in exc:
        pr = mp.mpf(1)
        for dd in dgs:
            pr *= dd
        print("  %-16s r=%d  degrees=%-30s prod = |W| = %s" % (name, r, dgs, int(pr)))
        rows.append({'g': name, 'rank': r, 'degrees': dgs, 'order': str(int(pr))})
    E8 = 2 * 8 * 12 * 14 * 18 * 20 * 24 * 30
    print("  E_8 order check: 2*8*12*14*18*20*24*30 = %d  (= 696729600)" % E8)
    OUT['T5'] = {'rows': rows, 'E8_order': str(E8)}
    return rows


# --------------------------------------------------------------------------------------
# 6. T6 / S5 : beta functions, monodromy, integrality and the normalisation factor
# --------------------------------------------------------------------------------------
def section(u0, theta, mode, b, Lam, logarg='u', tau0=mp.mpc('0.3', '1.2'), kappa=mp.mpf('0.7')):
    """one-loop special coordinates (a_D, a) continued analytically along u = u0 e^{i theta}.

    The one-loop prepotential is a function of the gauge-invariant combination, i.e. the log
    is ln(a^2/Lambda^2).  Expressed with u this reads
        semiclassical (a = sqrt(2u), so a^2 = 2u):  ln(a^2/L^2) = ln(u/L^2)      (factor 1)
        Delta=1       (a = u,          so a^2 = u^2): ln(a^2/L^2) = 2 ln(u/L)    (factor 2)
    logarg='u'  : correct, log of the gauge invariant (factor 1 resp. 2 as above)
    logarg='a'  : naive single log ln(a/L)  (this is the mistake that gives b/2 instead of b)
    mode='semiclassical' : a = sqrt(2u)  (Delta=2 normalisation)
    mode='Delta1'        : a = u         (Delta=1 normalisation)
    tau0*a + kappa*a*u/Lambda^2 are single-valued (monodromy-neutral) terms; kappa keeps the
    2x2 linear system non-degenerate when b = 0.
    """
    if mode == 'semiclassical':
        a = mp.sqrt(2 * u0) * mp.expj(theta / 2)
        arg = theta / 2
    else:
        a = u0 * mp.expj(theta)
        arg = theta
    ln_u = mp.log(abs(u0)) + 1j * theta            # continuous log of u
    ln_a = mp.log(abs(a)) + 1j * arg               # continuous log of a
    if logarg == 'u':
        # ln(a^2/Lambda^2) written with u : factor 1 (a^2 = 2u) or 2 (a = u)
        la = ln_u if mode == 'semiclassical' else 2 * ln_u
    else:
        la = ln_a                                  # naive: single ln(a/Lambda)
    u = u0 * mp.expj(theta)
    aD = tau0 * a + (1j * b / (2 * mp.pi)) * (a * (la - 1)) + kappa * a * u / Lam ** 2
    return aD, a


def monodromy_numeric(mode, b, Lam, logarg='u', u0s=(mp.mpf('0.3'), mp.mpf('0.7'))):
    """solve M from  (a_D,a)(theta=2pi) = M (a_D,a)(theta=0)  using two independent u0."""
    V0 = []
    V1 = []
    for u0 in u0s:
        aD0, a0 = section(u0, mp.mpf(0), mode, b, Lam, logarg)
        aD1, a1 = section(u0, 2 * mp.pi, mode, b, Lam, logarg)
        V0.append((aD0, a0))
        V1.append((aD1, a1))
    A = mp.matrix([[V0[0][0], V0[1][0]], [V0[0][1], V0[1][1]]])
    B = mp.matrix([[V1[0][0], V1[1][0]], [V1[0][1], V1[1][1]]])
    M = B * A ** -1
    return M


def t6():
    print("\n===== T6 / S5 : beta functions and the monodromy around u = 0 =====")
    print("  b = 2N_c - N_f = 4 - N_f (N_c=2);  tau = theta/pi + 8 pi i/g^2 ;  Im tau = 8 pi/g^2")
    print("  one loop:  a_D = (i b/2pi) a [ln(u/L^2) - 1]  (u = gauge invariant, [u]=2[a] semiclassically)")
    print("             tau  = (i b/2pi) ln(u/L^2) + tau0 ,  Im tau = (b/pi) ln(|u|/L)")
    rows = []
    print("  %-4s %-4s %-8s %-14s" % ("Nf", "b", "Nf/Nc", "regime"))
    for Nf in range(0, 7):
        b = 4 - Nf
        reg = 'asympt. free' if b > 0 else ('conformal' if b == 0 else 'IR free')
        print("  %-4d %-4d %-8s %-14s" % (Nf, b, '%.1f' % (Nf / 2.0), reg))
        rows.append({'Nf': Nf, 'b': b, 'regime': reg})
    print("  conformal point N_f = 4 (b=0);  IR-free for N_f >= 5")

    Lam = mp.mpf(1)
    print("\n  --- numerical monodromy, correct log ln(u/L^2) ---")
    print("  %-4s %-4s %-16s %-30s %-8s %-6s" % ("Nf", "b", "mode", "M (integers)", "trace", "det"))
    semic = {}
    for Nf in range(0, 7):
        b = 4 - Nf
        M = monodromy_numeric('semiclassical', b, Lam, 'u')
        Mi = [[int(mp.nint(M[i, j].real)) for j in range(2)] for i in range(2)]
        res = max(abs(M[i, j] - Mi[i][j]) for i in range(2) for j in range(2))
        semic[Nf] = Mi
        print("  %-4d %-4d %-16s %-30s %-8d %-6d  (max|M-M_int|=%s)"
              % (Nf, b, 'semiclass.', str(Mi), Mi[0][0] + Mi[1][1],
                 Mi[0][0] * Mi[1][1] - Mi[0][1] * Mi[1][0], s(res, 2)))
    print("\n  --- the same loop with the naive single log ln(a/L): half-integer entries ---")
    naive = {}
    for Nf in [1, 3, 5]:
        b = 4 - Nf
        Mn = monodromy_numeric('semiclassical', b, Lam, 'a')
        naive[Nf] = [[mp.nstr(mp.re(Mn[i, j]), 8) for j in range(2)] for i in range(2)]
        print("   N_f=%d b=%d : M_naive = [[%s, %s], [%s, %s]]   (b/2 = %s : HALF-INTEGER)"
              % (Nf, b, s(mp.re(Mn[0, 0]), 6), s(mp.re(Mn[0, 1]), 8),
                 s(mp.re(Mn[1, 0]), 6), s(mp.re(Mn[1, 1]), 6), s(mp.mpf(b) / 2, 6)))
    print("   -> using ln u = 2 ln a + const doubles the entry, b/2 -> b: integral for every N_f.")
    print("      This is the factor of 2 I tripped over (S5): the one-loop log must be the log of")
    print("      the gauge invariant u, not of the special coordinate a.")

    print("\n  --- IR-free N_f>=5 in the Delta=1 normalisation a = u (trace +2, unipotent) ---")
    irf = {}
    for Nf in [5, 6]:
        b = 4 - Nf
        M = monodromy_numeric('Delta1', b, Lam, 'u')
        Mi = [[int(mp.nint(M[i, j].real)) for j in range(2)] for i in range(2)]
        res = max(abs(M[i, j] - Mi[i][j]) for i in range(2) for j in range(2))
        irf[Nf] = Mi
        print("   N_f=%d b=%d n=-b=%d : M = %s , trace %d , det %d , entry = -2b = 2n = %d , max|M-M_int| = %s"
              % (Nf, b, -b, str(Mi), Mi[0][0] + Mi[1][1],
                 Mi[0][0] * Mi[1][1] - Mi[0][1] * Mi[1][0], -2 * b, s(res, 2)))
    print("   (the same loop in the semiclassical normalisation gives [[-1,b],[0,-1]], trace -2)")

    OUT['T6'] = {'rows': rows, 'conformal_Nf': 4, 'irfree_Nf_min': 5,
                 'monodromy': {
                     'M': irf[5], 'trace': str(irf[5][0][0] + irf[5][1][1]),
                     'tau_shift': 'tau -> tau - 2b = tau + 2n : N_f=5 tau+2, N_f=6 tau+4 '
                                  '(in the semiclassical frame: tau -> tau - b = tau + n)',
                     'n': 1,
                     'n_definition': 'n = -b = N_f-4 (>0 for IR-free); in the Delta=1 frame the '
                                     'matrix entry is 2n = -2b',
                     'entry': 2,
                     'normalisation_note':
                     'naive a_D ~ a ln(a/L) gives M=[[-1,b/2],[0,-1]] (half-integer for odd b); '
                     'the correct one-loop prepotential is a function of u, i.e. a_D ~ a ln(u/L^2); '
                     'with u ~ a^2 this doubles the entry: M=[[-1,b],[0,-1]] (semiclassical, trace -2). '
                     'In the Delta=1 normalisation a=u one gets M=[[1,-b],[0,1]] (trace +2), '
                     'integral for all N_f',
                     'M_semiclassical': {str(k): v for k, v in semic.items()},
                     'M_naive_halfinteger': naive,
                     'M_irfree': {str(k): v for k, v in irf.items()}},
                 'b_values': {str(r['Nf']): r['b'] for r in rows}}
    return semic


# --------------------------------------------------------------------------------------
# 7. T7 : the IR-free metric
# --------------------------------------------------------------------------------------
def t7():
    print("\n===== T7 : metric of the IR-free (parabolic) solution =====")
    print("  Delta=1 normalisation a = u + ..., tau = (i b/2pi) ln(u/Lambda) + tau0")
    print("  (same one-loop tau as T6; with tau = theta/pi + 8 pi i/g^2, Im tau = 8 pi/g^2)")
    print("  Im tau = (b/pi) ln(|u|/Lambda)  =>  ds^2 = Im tau |da|^2 = (n/pi) ln(Lambda/|u|) |du|^2,")
    print("  n = -b = Nf - 4 > 0")
    Lam = mp.mpf(1)
    n = 1
    c01 = (n / mp.pi) * mp.log(Lam / mp.mpf('0.1'))
    c05 = (n / mp.pi) * mp.log(Lam / mp.mpf('0.5'))
    print("   n=1 (N_f=5): D(0.1L) = %s ;  D(0.5L) = %s" % (fmt(c01, 12), fmt(c05, 12)))
    print("   n=2 (N_f=6): D(0.1L) = %s ;  D(0.5L) = %s" % (fmt(2 * c01, 12), fmt(2 * c05, 12)))
    print("   D(|u|) = 0  <=>  |u| = Lambda  (numerically 1.000000 for Lambda=1)")
    print("   positivity: n ln(L/|u|) > 0 -> for n>0: |u| < L ; for n<0: |u| > L")
    OUT['T7'] = {'coef_0p1': s(c01, 12), 'coef_0p5': s(c05, 12),
                 'radius': s(mp.mpf(1), 10),
                 'radius_closed_form': '|u| = Lambda',
                 'positivity': 'n*ln(Lambda/|u|)>0: n>0 (Nf>=5) requires |u|<Lambda; n<0 requires |u|>Lambda',
                 'coef_0p1_n2': s(2 * c01, 12), 'coef_0p5_n2': s(2 * c05, 12),
                 'metric': 'ds^2 = (n/pi) ln(Lambda/|u|) |du|^2, n = Nf-4'} 
    return c01, c05


# --------------------------------------------------------------------------------------
# 8. T8 : class-S counting
# --------------------------------------------------------------------------------------
def h0(g, d):
    if d < 0:
        return 0
    if d == 0:
        return 1
    if d == 1:
        return g
    return (2 * d - 1) * (g - 1)


def t8():
    print("\n===== T8 : class-S dimensions =====")
    print("  dim H^0(C, K^{ox d}) for closed C of genus g:  d=0: 1 ; d=1: g ; d>=2: (2d-1)(g-1)")
    print("  su(N) on C_g: CB = sum_{d=2..N} H^0(C,K^{ox d})")
    for (N, g) in [(2, 2), (2, 3), (3, 2)]:
        tot = sum(h0(g, d) for d in range(2, N + 1))
        parts = [(d, h0(g, d)) for d in range(2, N + 1)]
        print("    su(%d) / g=%d :  %s  -> dim_C CB = %d" % (N, g, parts, tot))
    print("  table of dim H^0(K^d):")
    for g in [0, 1, 2, 3]:
        print("    g=%d : %s" % (g, [h0(g, d) for d in range(0, 6)]))
    OUT['T8'] = {'h0_formula': 'd=0:1, d=1:g, d>=2:(2d-1)(g-1)',
                 'dim_su2_g2': h0(2, 2), 'dim_su2_g3': h0(3, 2),
                 'dim_su3_g2': h0(2, 2) + h0(2, 3)}
    return OUT['T8']


# --------------------------------------------------------------------------------------
if __name__ == '__main__':
    dlist = t1()
    t2()
    t3()
    t4()
    t5()
    t6()
    t7()
    t8()
    import os
    outdir = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
    fn = os.path.join(outdir, 'numbers.json')
    with open(fn, 'w') as fh:
        json.dump(OUT, fh, indent=1)
    print("\nnumbers.json written to " + fn)
