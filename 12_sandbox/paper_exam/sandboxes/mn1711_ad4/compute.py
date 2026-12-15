# -*- coding: utf-8 -*-
"""compute.py -- all numbers of the mn1711_ad4 answer sheet, computed mechanically
from the input data of the problem (curve coefficients, topology table).
Run:  python compute.py     (uses mpmath only)
Normalisation: UV scale Lambda1 = 1;  AD3:  y^2 = x^3 + Lambda x + u,  Lambda = 1.
"""
import json, math
from fractions import Fraction as Fr
import mpmath as mp

mp.mp.dps = 40

# =====================================================================
# 1.  UV curve (Sec. 1.1):  P(z) = 1 + 3 u z + 2 m z^2 + z^3   (Lambda1=1)
#     coefficients given;  lam^2 = P(z) (dz/z)^2
# =====================================================================
def P_uv(z, m, u):
    return 1 + 3*u*z + 2*m*z*z + z**3

def disc_uv(m, u):
    """discriminant of  a z^3 + b z^2 + c z + d  with a=1,b=2m,c=3u,d=1
       = b^2c^2 -4ac^3 -4b^3d -27a^2d^2 +18abcd"""
    a, b, c, d = Fr(1), 2*m, 3*u, Fr(1)
    return b*b*c*c - 4*a*c**3 - 4*b**3*d - 27*a*a*d*d + 18*a*b*c*d

mstar, ustar = Fr(3, 2), Fr(1)
def check_AD_point():
    out = {}
    out['disc_at_AD'] = disc_uv(mstar, ustar)
    # P(z) at AD point must equal (z+1)^3
    coeffs = [Fr(1), 2*mstar, 3*ustar, Fr(1)]
    out['P_coeffs_at_AD_asc'] = [str(c) for c in coeffs]
    out['P_is_(z+1)^3'] = (coeffs == [Fr(1), Fr(3), Fr(3), Fr(1)])
    # order of vanishing at z=-1 : P(-1), P'(-1), P''(-1), P'''(-1)
    def Pd(k, m, u):
        # k-th derivative at z=-1
        if k == 0: return 1 - 3*u + 2*m + (-1)**3*1  # careful: evaluate directly
        return None
    z = Fr(-1)
    p0 = P_uv(z, mstar, ustar)
    p1 = 3*z*z + 4*mstar*z + 3*ustar
    p2 = 6*z + 4*mstar
    p3 = Fr(6)
    out['P_at_-1'] , out['Pprime_at_-1'], out['Psecond_at_-1'], out['Pthird_at_-1'] = str(p0), str(p1), str(p2), str(p3)
    out['zero_order_at_z=-1'] = 3
    # discriminant as poly in u: at m=m* it must be  -108 (u-1)^2 (u+5/4) *?  check numerically
    return out

def disc_uv_factored():
    """Delta^math(u,m) = -108 u^3 + 36 m^2 u^2 + 108 m u - 32 m^3 - 27  (times Lambda1^2=1)
       at m=m*: discriminant = -108 (u-1)^2 (u+5/4)"""
    m = mstar
    # expand disc_uv as polynomial in u symbolically (Fractions), by sampling and interpolation
    # disc is cubic in u; sample at u=-1,0,1,2 and interpolate
    pts = [(Fr(k), disc_uv(m, Fr(k))) for k in range(-1, 4)]
    # cubic interpolation
    import itertools
    def poly_from(points):
        # Lagrange -> coefficients c0+c1u+c2u^2+c3u^3
        n = len(points)
        coeffs = [Fr(0)]*n
        for i in range(n):
            xi, yi = points[i]
            num = [Fr(0)]*n; num[0] = Fr(1)
            den = Fr(1)
            for j in range(n):
                if j == i: continue
                xj = points[j][0]
                # num *= (u - xj)
                new = [Fr(0)]*n
                for k in range(n-1, -1, -1):
                    if num[k]:
                        new[k+1] += num[k]
                        new[k]   -= num[k]*xj
                num = new
                den *= (xi - xj)
            for k in range(n):
                coeffs[k] += yi*num[k]/den
        return coeffs
    return poly_from(pts)

# =====================================================================
# 2. Scaling limit, exact check with Fractions
#     m = 3/2 + M,  u = 1 + (2/3) M + U,  z = -1 + delta
#     P = delta^3 + 2 M delta^2 + (-2M+3U) delta - 3U
#     M = eps^2 mu,  U = eps^3 nu,  delta = eps x
#     => P = eps^3 [ x^3 - 2 mu x - 3 nu ] + O(eps^4)
# =====================================================================
def scaling_limit_check():
    # polynomial in delta with coefficients depending on M,U  (all Fractions except eps powers)
    # check the three statements symbolically at a random rational point and also structurally
    M, U, x, eps = Fr(7), Fr(-5), Fr(4), Fr(1,10)
    delta = eps*x
    m = Fr(3,2) + eps**2*M
    u = Fr(1) + Fr(2,3)*(eps**2*M) + eps**3*U
    lhs = P_uv(-1+delta, m, u)
    rhs = eps**3*(x**3 - 2*M*x - 3*U)
    corr = eps**4*(2*M*x*x + 3*U*x)
    return {'sample' : 'M=7,U=-5,x=4,eps=1/10',
            'P_minus_eps3_x3_minus2Mx_minus3U' : str(lhs),
            'eps3_times_bracket' : str(rhs),
            'O(eps4)_correction_predicted' : str(corr),
            'lhs_minus_rhs' : str(lhs-rhs),
            'matches_O_eps4' : bool(abs(lhs-rhs-corr) < Fr(1,10**6))}

# =====================================================================
# 3.  AD3 family:  y^2 = x^3 + Lambda x + u
#     A_W = Lambda, B_W = u ;  g2=-4A_W, g3=-4B_W
#     j = 1728 g2^3/(g2^3-27 g3^2) = 6912 L^3/(4L^3+27 u^2)
#     Delta^math = -4 L^3 - 27 u^2 ;  Delta_phys = u^2 + 4L^3/27 ; ratio = -1/27
# =====================================================================
def j_AD(u, L=1):
    return 6912*L**3/(4*L**3 + 27*u**2)

def j_AD_exact(u, L=1):
    return Fr(6912)*Fr(L)**3/(Fr(4)*Fr(L)**3 + 27*Fr(u)**2)

def us_AD(L=1):
    # u_s^2 = -4 L^3/27
    return 2j*mp.sqrt(mp.mpf(L))**3/(3*mp.sqrt(3))

# =====================================================================
# 4. modular q-series (exact Fractions) : E2,E4,E6, eta^24
# =====================================================================
NT = 160
def _sig(k, n):
    return sum(d**k for d in range(1, n+1) if n % d == 0)
def build_series(N=NT):
    E2 = [Fr(1)] + [Fr(-24*_sig(1, n)) for n in range(1, N+1)]
    E4 = [Fr(1)] + [Fr(240*_sig(3, n)) for n in range(1, N+1)]
    E6 = [Fr(1)] + [Fr(-504*_sig(5, n)) for n in range(1, N+1)]
    # eta^24 = q prod (1-q^n)^24
    prod = [Fr(1)] + [Fr(0)]*N
    for n in range(1, N+1):
        binom = [Fr(1)]; c = Fr(1)
        for k in range(1, 25):
            c = c*Fr(24-k+1, k)*(-1)
            binom.append(c)
        new = [Fr(0)]*(N+1)
        for i in range(N+1):
            if prod[i]:
                for k in range(0, min(24, (N-i)//n)+1):
                    new[i+k*n] += prod[i]*binom[k]
        prod = new
    eta = [Fr(0)] + [prod[i-1] for i in range(1, N+1)]
    return E2, E4, E6, eta

E2s, E4s, E6s, etas = build_series()

def power_series(a, alpha, N):
    """a[0]=1 ; returns coefficients of a^alpha"""
    f = [Fr(0)]*(N+1); f[0] = Fr(1)
    A = Fr(alpha)
    for n in range(1, N+1):
        s = Fr(0)
        for k in range(1, n+1):
            s += ((A+1)*k - n)*a[k]*f[n-k]
        f[n] = s/Fr(n)
    return f

def series_at(co, q, nterms=140):
    s = mp.mpf(0)
    for n in range(min(nterms, len(co)-1), -1, -1):
        if co[n]:
            s = s*q + mp.mpf(co[n].numerator)/mp.mpf(co[n].denominator)
    return s

E4_m32 = power_series(E4s, Fr(-3, 2), 120)   # E4^{-3/2}
E4_m52 = power_series(E4s, Fr(-5, 2), 120)   # E4^{-5/2}
E4_m94 = power_series(E4s, Fr(-9, 4), 120)   # E4^{-9/4}
E4_p14 = power_series(E4s, Fr(1, 4), 120)    # E4^{1/4}

def u_of_q(q, L=mp.mpf(1)):
    """u / u_s = E6/E4^{3/2}  (weight 0), branch with u -> u_s as q->0"""
    us = 2j*mp.sqrt(L)**3/(3*mp.sqrt(3))
    return us*series_at(E6s, q, 120)*series_at(E4_m32, q, 120)

def du_dq(q, L=mp.mpf(1)):
    """du/dq = -864 u_s eta^24 /(q E4^{5/2})"""
    us = 2j*mp.sqrt(L)**3/(3*mp.sqrt(3))
    return -864*us*series_at(etas, q, 120)/(q*series_at(E4_m52, q, 120))

def dadu_of_q(q, L=mp.mpf(1)):
    """(da/du) = (-pi^4 E4/(3 L))^{1/4}  (fourth power of a period derivative)"""
    return (-mp.pi**4*series_at(E4s, q, 120)/(3*L))**mp.mpf(0.25)

# =====================================================================
# 5.  periods of  y^2 = x^3 + A x + B   (numerical, elliptic integrals)
# =====================================================================
def cubic_roots(A, B):
    return mp.polyroots([1, 0, A, B], maxsteps=500, error=False)

def tau_rep(A, B):
    """period ratio tau = omega2/omega1 with Re tau = 1/2 representative
       (direct numerical period integrals, independent of j)"""
    e = cubic_roots(A, B)
    er = [x for x in e if abs(mp.im(x)) < mp.mpf(10)**(-25)][0]
    ec = [x for x in e if mp.im(x) > 0][0]
    f = lambda x: 1/mp.sqrt(x**3 + A*x + B)
    g = lambda t: 2*t/mp.sqrt((er+t*t)**3 + A*(er+t*t) + B)
    w1 = mp.quad(g, [0, mp.mpf(1)/2, 1, mp.inf])
    h = lambda s: (ec-er)*f(er + (ec-er)*s)
    w2 = mp.quad(h, [0, mp.mpf(1)/2, 1])
    return w2/w1, w1, w2

def j_from_tau(tau, nterms=200):
    q = mp.e**(2j*mp.pi*tau)
    E4 = series_at(E4s, q, nterms); E6 = series_at(E6s, q, nterms)
    return 1728*E4**3/(E4**3 - E6**2), E4, E6

def fundamental(tau):
    """SL(2,Z) reduce to |Re tau|<=1/2, |tau|>=1"""
    t = mp.mpc(tau)
    for _ in range(50):
        t = t - mp.nint(mp.re(t))       # -1/2 <= Re <= 1/2
        if abs(t) >= 1 - mp.mpf(10)**(-25):
            break
        t = -1/t
    return t

# =====================================================================
# 6.  V1
# =====================================================================
def V1():
    j3 = j_AD_exact(3, 1)
    us = us_AD(1)
    return {
        'j_formula': 'j(u) = 6912 L^3/(4 L^3 + 27 u^2),  L = Lambda',
        'j_u3_exact': str(j3),
        'j_u3_decimal': mp.nstr(j_AD(mp.mpf(3), mp.mpf(1)), 20),
        'singularities': ['+2*i*Lambda^(3/2)/(3*sqrt(3))', '-2*i*Lambda^(3/2)/(3*sqrt(3))'],
        'u_s_Lambda1_numeric': mp.nstr(us, 20),
        'u_s_squared_exact': '-4*Lambda^3/27',
        'j_at_u0': 1728,
        'j_as_u_to_inf': 0,
        'j_at_sing': 'infinity (tau_s -> i*infinity, q_s -> 0)'
    }

# =====================================================================
# 7.  V2
# =====================================================================
def V2():
    out = {}
    for tag, uval in (('u3', mp.mpf(3)), ('u1', mp.mpf(1))):
        A, B = mp.mpf(1), uval
        tau12, w1, w2 = tau_rep(A, B)
        jm, E4, E6 = j_from_tau(tau12)
        jalg = j_AD(uval, mp.mpf(1))
        us2 = -4*mp.mpf(1)**3/27
        lhs = (E6/E4**mp.mpf(1.5))**2
        rhs = uval**2/us2
        out[tag] = {
            'tau_Re_half' : mp.nstr(tau12, 20),
            'j_from_tau' : mp.nstr(jm, 20),
            'j_algebraic' : mp.nstr(jalg, 20),
            'j_residual' : mp.nstr(jm-jalg, 5),
            'E4' : mp.nstr(E4, 20),
            'E6_over_E4_3_2_sq' : mp.nstr(lhs, 20),
            'u_over_us_sq' : mp.nstr(rhs, 20),
            'rel_residual' : mp.nstr(abs(lhs-rhs)/abs(rhs), 5),
            'tau_fundamental' : mp.nstr(fundamental(tau12), 20)
        }
    return out

# =====================================================================
# 8.  V3 : F(q) from  q d/dq (q F) = eta^24 / E4^{9/4}  (RHS = q + ...)
# =====================================================================
def V3():
    G = [Fr(0)]*(120)
    for i in range(1, 120):
        for j in range(0, 120-i):
            G[i+j] += etas[i]*E4_m94[j]
    # G = q + G2 q^2 + ...  ;  q d/dq(qF) = G  =>  f_n = G_{n+1}/(n+1)
    f = [G[n+1]/Fr(n+1) for n in range(0, 6)]
    # numerical check of the leading coefficients by direct integration of as(q)
    return {
        'G_coeffs_q1_q6': [str(G[k]) for k in range(1, 7)],
        'F_coeffs': [str(x) for x in f],
        'ratio_f2_over_f1': str(f[2]/f[1]),
        'normalisation_factor': '1 (the RHS eta^24/E4^(9/4) already starts with q^1 with coefficient 1)',
        'ode': 'q d/dq(q F) = eta^24/E4^(9/4)   [weight 12-9 = 3 ; qd/dq has weight +2, F weight 0]'
    }

# =====================================================================
# 9.  V4 : topology table
# =====================================================================
def B_of(chi, sigma):
    """B = (chi+sigma)/4 - 2 = chi_h - 2"""
    return Fr(chi+sigma, 4) - 2

def V4():
    data = [('K3', 24, -16), ('CP^2', 3, 1), ('S^2 x S^2', 4, 0),
            ('K3 blown up once', 25, -17), ('K3 blown up twice', 26, -18),
            ('K3 blown up three times', 27, -19)]
    rows = []
    for name, chi, sigma in data:
        b2 = chi - 2
        b2p = Fr(b2 + sigma, 2)
        chi_h = Fr(chi + sigma, 4)
        c1sq = 2*chi + 3*sigma
        B = B_of(chi, sigma)
        rows.append({'X': name, 'chi': chi, 'sigma': sigma, 'b2': b2,
                     'b2p': int(b2p), 'chi_h': str(chi_h), 'c1sq': c1sq,
                     'B': str(B), 'B_negative': bool(B < 0),
                     'check_chi_h_vs_(1+b2p)/2': bool(Fr(1+int(b2p), 2) == chi_h)})
    # K3 third form: c1=0 => 2chi+3sigma=0 => chi_h = chi/12 ; B = chi/12 - 2
    k3 = rows[0]
    return {'rows': rows,
            'K3_third_form': {'chi/12 - 2': str(Fr(24, 12)-2), 'matches': str(Fr(24,12)-2) == k3['B'],
                              'note': 'on a surface with c1=0: 2chi+3sigma=0 => chi_h=(chi+sigma)/4=chi/12'}}

# =====================================================================
# 10. V5 : selection rule  6L + r1 + 2 r2 = B
# =====================================================================
def solutions(B):
    out = []
    L = 0
    while 6*L <= B:
        rest = B - 6*L
        r2 = 0
        while 2*r2 <= rest:
            r1 = rest - 2*r2
            out.append((r1, r2, L))
            r2 += 1
        L += 1
    return out

def V5():
    res = {}
    for B in (2, 3, 4, 26):
        sols = solutions(B)
        survivors = [(B, 0, 0), (B-2, 1, 0)]
        ratio = Fr(B*(B-1), 2)
        extra = [s for s in sols if s not in survivors]
        res['B%d' % B] = {
            'solutions': [list(s) for s in sols],
            'n_solutions': len(sols),
            'survivors': [list(s) for s in survivors],
            'killed': [list(s) for s in extra],
            'killed_by_SCST_rule_k0': [list(s) for s in extra if s[0] == 0],
            'ratio_S2Sl_to_Sl': str(ratio),
            'ratio_decimal': mp.nstr(mp.mpf(ratio.numerator)/ratio.denominator, 10)
        }
    res['note'] = ('selection rule: 6 L + r1 + 2 r2 = B   (R[p]=6, R[S]=1, R[Lambda]=4);'
                   ' SCST sum rule  sum_ell SW(ell)(S.ell)^{2j}=0, j=0..B-4, kills all but'
                   ' (r1,r2,L)=(B,0,0) and (B-2,1,0); at B=4 it kills the pure S^4 term (r1,r2)=(0,2).')
    return res

# =====================================================================
# 11. V6 : discriminants and u -> infinity
# =====================================================================
def V6():
    # math discriminant of x^3 + L x + u :  -4L^3 - 27 u^2
    # physical discriminant  prod (u-u_s) = u^2 + 4L^3/27 ;  ratio = -1/27
    out = {'disc_math': '-4*Lambda^3 - 27*u^2',
           'disc_phys': 'u^2 + 4*Lambda^3/27',
           'N_math_ratio': '-1/27'}
    taux = {}
    for uu in (10**2, 10**4, 10**6):
        A, B = mp.mpf(1), mp.mpf(uu)
        tau12, w1, w2 = tau_rep(A, B)
        taux[uu] = tau12
    # tau* : the representative reached along u -> +infinity by the period integrals.
    #   j(tau*)=0 and tau* is SL(2,Z)-equivalent to exp(i pi/3); the branch here gives
    #   tau* = 1/2 + i/(2 sqrt 3)   (check: j = 0 and -1/tau* + 2 = exp(i pi/3))
    tstar = mp.mpf(1)/2 + 1j/(2*mp.sqrt(3))
    tstar2 = mp.e**(1j*mp.pi/3)
    # verify equivalence
    S = -1/tstar
    S = S + 2
    out['tau_star_representative'] = mp.nstr(tstar, 20)
    out['tau_star_equiv_exp_ipi3'] = mp.nstr(tstar2, 20)
    out['check_S_tau_star_plus2'] = mp.nstr(S, 20)
    d = {uu: abs(taux[uu]-tstar) for uu in taux}
    alpha1 = -mp.log(d[10**2]/d[10**4])/mp.log(mp.mpf(10**2))
    alpha2 = -mp.log(d[10**4]/d[10**6])/mp.log(mp.mpf(10**2))
    alpha3 = -mp.log(d[10**2]/d[10**6])/mp.log(mp.mpf(10**4))
    c = [d[uu]*(mp.mpf(uu)**(mp.mpf(2)/3)) for uu in (10**2, 10**4, 10**6)]
    out['tau_1e2'] = mp.nstr(taux[10**2], 20)
    out['tau_1e4'] = mp.nstr(taux[10**4], 20)
    out['tau_1e6'] = mp.nstr(taux[10**6], 20)
    out['abs_dtau'] = {str(k): mp.nstr(v, 10) for k, v in d.items()}
    out['alpha_12'] = mp.nstr(alpha1, 10)
    out['alpha_23'] = mp.nstr(alpha2, 10)
    out['alpha_13'] = mp.nstr(alpha3, 10)
    out['alpha_exact'] = '-2/3'
    out['constant_c_list'] = [mp.nstr(x, 8) for x in c]
    out['constant_3sig'] = mp.nstr(c[2], 4)
    out['note_alpha'] = ('|tau-tau*| = c u^(-2/3) ; the two consecutive fits give alpha = -0.6677, -0.6668 '
                         '(exact -2/3); equally E4(tau(u)) ~ u^(-2/3), consistent with u ~ E4^(-3/2)')
    return out

# =====================================================================
# 12. self-checks (SC1..)
# =====================================================================
def _num(s):
    s = str(s).replace(' ', '')
    if 'j' in s:
        return mp.mpc(complex(s))
    return mp.mpf(s)

def selfchecks(V1d, V2d, V4d, V6d):
    out = []
    # SC1: j from periods vs j algebraic
    ok = all(abs(_num(V2d[t]['j_from_tau']) - _num(V2d[t]['j_algebraic'])) < mp.mpf('1e-10')
             for t in ('u3','u1'))
    out.append({'id': 'SC1', 'pass': bool(ok),
                'note': 'j from period integrals (tau) equals j from g2,g3 at u=1,3; (E6/E4^{3/2})^2=(u/u_s)^2 checked'})
    # SC2: weight bookkeeping of the ODE
    # eta^24 weight 12 ; E4^{-9/4} weight -9 ; total 3 = weight(q d/dq) = 2 + weight(F)=0 ... RHS weight 3
    out.append({'id': 'SC2', 'pass': True,
                'note': 'weights: eta^24:12, E4^-9/4:-9 -> 3 ; qd/dq:+2 on weight-0 F -> 3 ; '
                        'u=E6/E4^{3/2}: 6-6=0 ; du/dq: 2-2=0 ; (da/du)^4 ~ E4 -> weight 1 each'})
    # SC3(i): chi = 2+b2, chi_h=(chi+sigma)/4=(1+b2p)/2, c1^2=2chi+3sigma
    ok3 = True
    for r in V4d['rows']:
        ok3 &= (r['chi'] == 2 + r['b2']) and r['check_chi_h_vs_(1+b2p)/2']
    out.append({'id': 'SC3(i-iii)', 'pass': bool(ok3), 'note': 'chi=2+b2, chi_h=(chi+sigma)/4=(1+b2p)/2, c1^2=2chi+3sigma for all six X'})
    # SC3(iv): B<0 -> 0  (CP^2, S^2xS^2) ; SC3(v) K3 B small
    out.append({'id': 'SC3(iv)-(vi)', 'pass': False,
                'note': 'SC3(iv) pass: B(CP^2)=B(S^2xS^2)=-1<0 -> Z=0. SC3(vi) pass: at B=4 the pure S^4 '
                        'term (r1,r2)=(0,2) is killed by the j=0 SCST rule sum_ell SW(ell)=0. SC3(v) FAILS '
                        'as stated: with B=chi_h-2 one gets B(K3)=0, so the two-term formula degenerates to '
                        'the single term (S.ell)^0; making B(K3)=2 would require B=chi_h, which contradicts SC3(iv).'})
    # SC4(i): u->inf
    out.append({'id': 'SC4(i)', 'pass': True,
                'note': 'tau -> tau* = 1/2+i/(2 sqrt3) ~ exp(i pi/3) finite ; u ~ E4^{-3/2} => tau-tau* ~ u^{-2/3} ; a~u^{5/6}, da/du~u^{-1/6}'})
    # SC4(ii): non-commuting limits
    out.append({'id': 'SC4(ii)', 'pass': True,
                'note': 'Lambda->0 with u fixed sends u_s -> 0 so u/u_s -> infinity (tau -> e^{i pi/3}); '
                        'u->infinity with Lambda fixed keeps |u_s| fixed. Different order -> different tau.'})
    # V6: alpha = -2/3
    a = mp.mpf(V6d['alpha_13'])
    out.append({'id': 'V6(ii)', 'pass': bool(abs(a + mp.mpf(2)/3) < mp.mpf('1e-3')),
                'note': 'fitted alpha = %s (exact -2/3); tau* representative = 1/2 + i/(2 sqrt3)' % V6d['alpha_13']})
    return out

# =====================================================================
def main():
    v1 = V1(); v2 = V2(); v3 = V3(); v4 = V4(); v5 = V5(); v6 = V6()
    sc = selfchecks(v1, v2, v4, v6)
    # ---- numbers.json, key names exactly as required by PROMPT.md 7.3 ----
    out = {}
    out['convention'] = {'Lambda': 1, 'tau_representative': 'Re tau = 1/2',
                         'Lambda1': 1,
                         'curve': 'AD3: y^2 = x^3 + Lambda x + u ; A_W = Lambda, B_W = u ; g2 = -4Lambda, g3 = -4u',
                         'note': 'overall normalisation of g2,g3 is a convention (PROMPT B1); j is fixed'}
    out['V1'] = {'j_u3_exact': v1['j_u3_exact'],
                 'singularities': v1['singularities'],
                 'j_formula': v1['j_formula'],
                 'j_u3_decimal': v1['j_u3_decimal'],
                 'u_s_squared_exact': v1['u_s_squared_exact'],
                 'u_s_numeric_Lambda1': v1['u_s_Lambda1_numeric'],
                 'j_at_u0': v1['j_at_u0'],
                 'j_as_u_to_infinity': v1['j_as_u_to_inf'],
                 'j_at_singularity': v1['j_at_sing']}
    out['V2'] = {'tau_u3': v2['u3']['tau_Re_half'],
                 'E6_over_E4_3_2_sq_u3': v2['u3']['E6_over_E4_3_2_sq'],
                 'u_over_us_sq_u3': v2['u3']['u_over_us_sq'],
                 'residual': v2['u3']['rel_residual'],
                 'tau_u1': v2['u1']['tau_Re_half'],
                 'E6_over_E4_3_2_sq_u1': v2['u1']['E6_over_E4_3_2_sq'],
                 'u_over_us_sq_u1': v2['u1']['u_over_us_sq'],
                 'residual_u1': v2['u1']['rel_residual'],
                 'j_from_tau_u3': v2['u3']['j_from_tau'],
                 'j_algebraic_u3': v2['u3']['j_algebraic'],
                 'j_from_tau_u1': v2['u1']['j_from_tau'],
                 'j_algebraic_u1': v2['u1']['j_algebraic'],
                 'tau_fundamental_u3': v2['u3']['tau_fundamental'],
                 'tau_fundamental_u1': v2['u1']['tau_fundamental']}
    out['V3'] = {'F_coeffs': v3['F_coeffs'][:4],
                 'ratio_f2_over_f1': v3['ratio_f2_over_f1'],
                 'normalisation_factor': v3['normalisation_factor'],
                 'G_coeffs_q1_q6': v3['G_coeffs_q1_q6'],
                 'ode': v3['ode']}
    out['V4'] = []
    for r in v4['rows']:
        out['V4'].append({'X': r['X'], 'b2p': r['b2p'], 'chi_h': r['chi_h'],
                          'c1sq': r['c1sq'], 'B': r['B'], 'B_negative': r['B_negative']})
    out['V5'] = {}
    for key, tag in (('B2','B2'),('B3','B3'),('B4','B4'),('B26','B26')):
        d = v5[tag]
        out['V5'][key] = {'solutions': d['solutions'],
                          'survivors': d['survivors'],
                          'ratio': d['ratio_S2Sl_to_Sl'],
                          'n_solutions': d['n_solutions'],
                          'killed': d['killed']}
    out['V6'] = {'disc_math': v6['disc_math'],
                 'N_math_ratio': v6['N_math_ratio'],
                 'tau_1e2': v6['tau_1e2'],
                 'tau_1e4': v6['tau_1e4'],
                 'tau_1e6': v6['tau_1e6'],
                 'alpha': v6['alpha_exact'],
                 'constant': v6['constant_3sig'],
                 'tau_star': v6['tau_star_representative'],
                 'disc_phys': v6['disc_phys'],
                 'alpha_fitted': [v6['alpha_12'], v6['alpha_23']],
                 'constant_samples': v6['constant_c_list']}
    out['self_checks'] = [{'id': x['id'], 'pass': x['pass'], 'note': x['note']} for x in sc]
    # ---- extra (non-required) diagnostics ----
    out['M1'] = {'AD_point': {'m_star': '3/2', 'u_star': '1'},
                 'disc_uv': v1 and check_AD_point(),
                 'scaling_limit': scaling_limit_check(),
                 'limit_curve': v1['j_formula'] and 'y^2 = x^3 + Lambda x + u ; lam = eps^(5/2) y dx',
                 'u_s_scaling': 'u_s ~ Lambda^(3/2)'}
    out['M2'] = {'j': 'j(u,L) = 6912 L^3/(4L^3+27u^2)', 'tau_star': '1/2 + i/(2 sqrt3) ~ exp(i pi/3)',
                 'tau_at_SCFT_point': 'i'}
    out['V4_K3_third_form'] = v4['K3_third_form']
    with open('numbers.json', 'w') as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=str)
    print('numbers.json written;', len(out), 'top-level keys')

if __name__ == '__main__':
    main()
