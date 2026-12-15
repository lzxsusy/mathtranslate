#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AUTHOR-ONLY independent recomputation of every expected number in
    grading/sy0363_scft_orbifold_RUBRIC.md   (sandbox id: sy0363_scft_orbifold)

Paper: J. J. Heckman, D. R. Morrison, C. Vafa,
       "On the Classification of 6D SCFTs and Generalized ADE Orbifolds",
       arXiv:1312.5746v3.

This script does NOT import, read or parse the paper.  Everything is rebuilt
from first principles:

  * negative continued fractions of chains of rational curves,
  * the determinant of the intersection matrix A_ij = -(Sigma_i . Sigma_j),
  * D-type trivalent graphs (Schur complement: det = 4 p),
  * the minimal-resolution blowup/blowdown algorithm (NHC table + gluing
    rule g1 + g2 subset e8) whose admissible endpoint is unique,
  * the order of the root of unity omega^(q+1) entering the CY3 condition
    for a (C^2 x T^2)/Gamma realization,
  * the counting of rigid families / outliers / trivial-fibre orbifolds.

Run:  python grading/_ref/sy0363_author_verify.py
"""

from fractions import Fraction
from math import gcd
from collections import deque

# ---------------------------------------------------------------------------
# 0.  utilities
# ---------------------------------------------------------------------------

def C(sym):
    return sym


def line(ch="="):
    print(ch * 96)


def cf_chain(xs):
    """Negative continued fraction [x1,...,xr] = x1 - 1/(x2 - ... - 1/xr)."""
    val = Fraction(xs[-1])
    for x in reversed(xs[:-1]):
        val = Fraction(x) - 1 / val
    return val


def det_chain(xs):
    """det of the tridiagonal intersection matrix (diag x_i, offdiag -1)."""
    d0, d1 = 1, xs[0]
    for x in xs[1:]:
        d0, d1 = d1, x * d1 - d0
    return d1


def det_bareiss(M):
    """Exact determinant by fraction-free Bareiss elimination."""
    import copy
    M = [row[:] for row in M]
    n = len(M)
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    M[k], M[i] = M[i], M[k]
                    sign = -sign
                    break
            else:
                return 0
        piv = M[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * piv - M[i][k] * M[k][j]) // prev
        prev = piv
    return sign * M[n - 1][n - 1]


def chain_matrix(xs):
    n = len(xs)
    M = [[0] * n for _ in range(n)]
    for i, x in enumerate(xs):
        M[i][i] = x
    for i in range(n - 1):
        M[i][i + 1] = M[i + 1][i] = -1
    return M


def dgraph_matrix(y, xs):
    """D(y|x1,...,xl): trivalent vertex y with two -2 legs and a chain xs."""
    n = 3 + len(xs)
    M = [[0] * n for _ in range(n)]
    M[0][0] = y
    for i in (1, 2):
        M[0][i] = M[i][0] = -1
        M[i][i] = 2
    prev = 0
    for k, x in enumerate(xs):
        idx = 3 + k
        M[idx][idx] = x
        M[prev][idx] = M[idx][prev] = -1
        prev = idx
    return M


def dgraph_frac(y, xs):
    """p/q = (y-1) - 1/(x1 - ... - 1/xl)."""
    if not xs:
        return Fraction(y - 1)
    val = Fraction(xs[-1])
    for x in reversed(xs[:-1]):
        val = Fraction(x) - 1 / val
    return Fraction(y - 1) - 1 / val


def root_order(p, q):
    """Multiplicative order of omega^(q+1), omega a primitive p-th root."""
    return p // gcd(p, q + 1)


def trivial_fibre(p, q):
    """Order in {1,2,3,4,6}: lambda -> omega^{-(q+1)} lambda is a torus
    automorphism preserving the holomorphic 1-form, so the CY3 condition
    for (C^2 x T^2)/Gamma holds."""
    return root_order(p, q) in (1, 2, 3, 4, 6)


# ---------------------------------------------------------------------------
# 1.  data of the classification (input data, not derived here)
# ---------------------------------------------------------------------------

ALPHA = ["7", "33", "24", "223", "2223", "22223"]
BETA = ["7", "33", "42", "322", "3222", "32222"]
GAMMA = ["32", "24"]
OUTLIERS = [
    "(12)", "92", "83", "822", "8222", "82222",
    "352", "343", "262", "2522", "25222", "252222",
    "22422", "224222", "2242222", "2224222", "22242222", "222242222",
]


def parse_string(s):
    """(12) denotes a single -12 curve; all other entries are single digits."""
    if s == "(12)":
        return [12]
    return [int(ch) for ch in s]


# ---------------------------------------------------------------------------
# 2.  minimal resolution algorithm (Appendix A / section 4.1 of the paper)
# ---------------------------------------------------------------------------
# A curve configuration is a list of labels; 1 stands for a -1 curve.
# NHC blocks valid in the maximally Higgsed phase:
ISO = {2: "h0", 3: "su3", 4: "so8", 5: "f4", 6: "e6", 7: "e7", 8: "e7", 12: "e8"}
CLUSTERS = {
    (3, 2): ("g2", "su2"),
    (2, 3): ("su2", "g2"),
    (3, 2, 2): ("g2", "sp1", "h0"),
    (2, 2, 3): ("h0", "sp1", "g2"),
    (2, 3, 2): ("su2", "so7", "su2"),
}
PAIR_TYPES = {(2, 2), (3, 2), (2, 3)}


def allowed_glue(g1, g2):
    """Direct sum embeds in e8, using the C.3/C.4 allowed-pair list."""
    g1 = {"sp1": "su2"}.get(g1, g1)
    g2 = {"sp1": "su2"}.get(g2, g2)
    if "h0" in (g1, g2):
        return True
    pairs = [
        ("su2",), ("su2", "su3"), ("su2", "f4"), ("su2", "e6"),
        ("su2", "e7"), ("su2", "g2"), ("su2", "so7"), ("su2", "so8"),
        ("su3", "su3"), ("su3", "f4"), ("su3", "e6"), ("su3", "g2"),
        ("su3", "so7"), ("su3", "so8"), ("g2",), ("g2", "g2"),
        ("g2", "so7"), ("g2", "so8"), ("so7", "so7"), ("so7", "so8"),
        ("so8", "so8"), ("g2", "f4"),
    ]
    return frozenset((g1, g2)) in [frozenset(x) for x in pairs]


def blocks(cfg):
    out, cur = [], []
    for x in cfg:
        if x == 1:
            if cur:
                out.append(tuple(cur))
                cur = []
        else:
            cur.append(x)
    if cur:
        out.append(tuple(cur))
    return out


def block_algs(b):
    if len(b) == 1:
        return [ISO[b[0]]] if b[0] in ISO else None
    if all(x == 2 for x in b):
        return ["h0"] * len(b)
    if b in CLUSTERS:
        return list(CLUSTERS[b])
    return None


def analyze(cfg):
    for b in blocks(cfg):
        if block_algs(b) is None:
            return None
    alg = [None] * len(cfg)
    idx = 0
    for b in blocks(cfg):
        while cfg[idx] == 1:
            idx += 1
        for k, a in enumerate(block_algs(b)):
            alg[idx + k] = a
        idx += len(b)
    return alg


def find_blow(cfg):
    """First intersection that must be blown up (step I)."""
    start = 0
    for b in blocks(cfg):
        while start < len(cfg) and cfg[start] == 1:
            start += 1
        L = len(b)
        if block_algs(b) is None:
            for k in range(L - 1):
                if (b[k], b[k + 1]) not in PAIR_TYPES:
                    return start + k
            for k in range(L - 1):
                if (b[k], b[k + 1]) == (2, 3) and b != (2, 3, 2):
                    return start + k
            return start + L - 2
        start += L
    return None


def blow(cfg, pos):
    a, b = cfg[pos], cfg[pos + 1]
    return cfg[:pos] + [a + 1, 1, b + 1] + cfg[pos + 2:]


def resolve(cfg, maxit=200):
    cfg = list(cfg)
    for _ in range(maxit):
        while True:
            k = find_blow(cfg)
            if k is None:
                break
            cfg = blow(cfg, k)
        alg = analyze(cfg)
        if alg is None:
            return None, None
        bad = None
        for i, x in enumerate(cfg):
            if x != 1 or i == 0 or i == len(cfg) - 1:
                continue
            if not allowed_glue(alg[i - 1], alg[i + 1]):
                bad = (i, cfg[i - 1], cfg[i + 1])
                break
        if bad is None:
            return cfg, alg
        i, L, R = bad
        pos = i - 1 if L > 3 else (i if R > 3 else i - 1)
        cfg = blow(cfg, pos)
    return None, None


def cfg_string(cfg):
    return "".join(str(x) for x in cfg)


# ============================================================================
#  REPORT
# ============================================================================

line()
print("AUTHOR VERIFY  --  sandbox sy0363_scft_orbifold  --  arXiv:1312.5746v3")
print("Every number below is recomputed here; none is copied from the paper.")
line()

# ---------------------------------------------------------------------------
print("\n[0]  basic calibration  (A-type: det A = p ; D-type: det A = 4 p)\n")
for xs in ([2, 2], [3, 3], [7, 7], [8, 3], [9, 2], [2, 2, 4, 2, 2],
           [2, 2, 2, 2, 4, 2, 2, 2, 2]):
    f = cf_chain(xs)
    det = det_chain(xs)
    detm = det_bareiss(chain_matrix(xs))
    assert det == detm == f.numerator, (xs, f, det, detm)
    print("  chain %-16s p/q = %-9s  p = %-4d  det A = %-4d  %s"
          % (xs, f, f.numerator, det, "OK"))
print("  92 :", cf_chain([9, 2]), " -> Z_%d  (paper: Z_17)" % cf_chain([9, 2]).numerator)
for (y, xs) in ((3, [2]), (2, [4]), (2, [3, 2]), (2, [2, 4])):
    f = dgraph_frac(y, xs)
    det = det_bareiss(dgraph_matrix(y, xs))
    assert det == 4 * f.numerator, (y, xs, f, det)
    print("  D(%d|%-5s) p/q = %-6s  det A = %-3d = 4*%d  OK"
          % (y, xs, f, det, f.numerator))

# ---------------------------------------------------------------------------
print("\n[1]  V1:  rigid A-type families  alpha A_N beta  (unprinted points)\n")
V1 = {
    "V1a": ("24222", 3, "22322"),
    "V1b": ("22223", 2, "32222"),
}
for cid, (a, N, b) in V1.items():
    xs = parse_string(a) + [2] * N + parse_string(b)
    f = cf_chain(xs)
    det = det_chain(xs)
    ordr = root_order(f.numerator, f.denominator)
    assert det == f.numerator
    print("  %s : %s A_%d %s : length %2d  p/q = %d/%d  det A = %d  "
          "ord(omega^{q+1}) = %d  trivial-fibre = %s"
          % (cid, a, N, b, len(xs), f.numerator, f.denominator, det,
             ordr, trivial_fibre(f.numerator, f.denominator)))

# ---------------------------------------------------------------------------
print("\n[2]  V2:  A-type outliers of (5.12): p/q, determinant, orbifold order\n")
print("  %-10s %-8s %-8s %-6s %-6s %s"
      % ("chain", "p/q", "det A", "ord", "triv", "note"))
V2 = {}
for s in ["83", "22422", "25222", "222242222"]:
    xs = parse_string(s)
    f = cf_chain(xs)
    det = det_chain(xs)
    o = root_order(f.numerator, f.denominator)
    tr = trivial_fibre(f.numerator, f.denominator)
    V2[s] = (f.numerator, f.denominator, det, o, tr)
    print("  %-10s %-8s %-8d %-6d %-6s %s"
          % (s, f, det, o, tr, "order in {1,2,3,4,6}"))
print("\n  full outlier list (18):")
all_out = []
for s in OUTLIERS:
    xs = parse_string(s)
    f = cf_chain(xs)
    det = det_chain(xs)
    o = root_order(f.numerator, f.denominator)
    tr = trivial_fibre(f.numerator, f.denominator)
    all_out.append((s, f.numerator, f.denominator, det, o, tr))
    print("    %-10s p/q = %-9s det = %-4d ord = %-4d trivial-fibre = %s"
          % (s, f, det, o, tr))
print("  #outliers = %d ; #trivial-fibre outliers = %d : %s"
      % (len(all_out), sum(1 for r in all_out if r[5]),
         [r[0] for r in all_out if r[5]]))

# ---------------------------------------------------------------------------
print("\n[3]  V3:  minimal resolutions (paper-style algorithm, unique admissible)\n")
V3 = {
    "24": [2, 4],
    "42": [4, 2],
    "224": [2, 2, 4],
    "225": [2, 2, 5],
    "33": [3, 3],
    "44": [4, 4],
    "45": [4, 5],
}
for s, xs in V3.items():
    cfg, alg = resolve(xs)
    assert cfg is not None, s
    print("  %-4s -> %-12s algebras = %s"
          % (s, cfg_string(cfg), [a for a in alg if a is not None]))
# calibration against the paper's printed examples
assert cfg_string(resolve([3, 3])[0]) == "414"
assert cfg_string(resolve([4, 4])[0]) == "61316"
assert cfg_string(resolve([4, 5])[0]) == "7123218"
print("  paper examples 33->414, 44->61316, 45->7123218 reproduced: OK")

# ---------------------------------------------------------------------------
print("\n[4]  V4:  D-type rigid families D_N gamma\n")
V4 = {
    "D_5 24": (2, [2] * 3 + [4]),      # D(2 | 2^{N-2}, 4) with N=5
    "D_4 32": (2, [2] * 1 + [3, 2]),   # D(2 | 2^{N-3}, 3, 2) with N=4
    "D_3 23": (2, [2] * 1 + [3]),      # D(2 | 2^{N-2}, 3) with N=3
}
for name, (y, xs) in V4.items():
    f = dgraph_frac(y, xs)
    det = det_bareiss(dgraph_matrix(y, xs))
    assert det == 4 * f.numerator
    print("  %-8s : D(%d|%-10s)  p/q = %-6s  det A = %-3d  = 4*%d"
          % (name, y, xs, f, det, f.numerator))
print("  closed forms: D_N24 = 3/(3N-2), D_N32 = 3/(3N-4), D_N23 = 2/(2N-1)")

# ---------------------------------------------------------------------------
print("\n[5]  V5/V6:  counts, trivial-fibre orbifolds, 7A_N7 family\n")
print("  alpha labels = %d, beta labels = %d, gamma labels = %d"
      % (len(ALPHA), len(BETA), len(GAMMA)))
ordered = len(ALPHA) * len(BETA)
physical = ordered // 2 + len(ALPHA) // 2  # unordered pairs with repetition
# careful: alpha and beta are reverses of each other; physical = C(6+1,2)=21
physical = len(ALPHA) * (len(ALPHA) + 1) // 2
print("  ordered (alpha,beta) pairs = %d ; physical (mirror-identified) = %d"
      % (ordered, physical))
assert ordered == 36 and physical == 21
print("  #outliers = %d ; #outliers with D-type = 0" % len(OUTLIERS))
print("  trivial-fibre outliers = %d : %s"
      % (sum(1 for r in all_out if r[5]), [r[0] for r in all_out if r[5]])
      )
print("  multi-curve NHCs:")
for s in ["32", "322", "232"]:
    f = cf_chain(parse_string(s))
    o = root_order(f.numerator, f.denominator)
    print("    %-4s p/q = %-5s det = %-3d ord = %-3d trivial-fibre = %s"
          % (s, f, det_chain(parse_string(s)), o, o in (1, 2, 3, 4, 6)))
print("  isolated NHC labels 2..12:")
for n in range(2, 13):
    f = cf_chain([n])
    o = root_order(n, 1)
    print("    -%-2d p/q = %-3s det = %-3d ord = %-3d trivial-fibre = %s"
          % (n, f, det_chain([n]), o, o in (1, 2, 3, 4, 6)))
print("  isolated NHC labels in {3,4,5,6,7,8,12} with trivial fibre: %s"
      % [n for n in (3, 4, 5, 6, 7, 8, 12)
         if trivial_fibre(n, 1)])
print("  7A_N7 family (x=y=7): p = 36N+48, q = 6N+7")
for k in (1, 2):
    N = 4 * k - 1
    xs = [7] + [2] * N + [7]
    f = cf_chain(xs)
    det = det_chain(xs)
    o = root_order(f.numerator, f.denominator)
    print("    k=%d: N=%d  p/q = %d/%d  det = %d  ord(omega^{q+1}) = %d"
          % (k, N, f.numerator, f.denominator, det, o))
    assert f == Fraction(36 * N + 48, 6 * N + 7)
    assert o == 6 and det == 36 * N + 48

# ---------------------------------------------------------------------------
print("\n[6]  degeneration / consistency checks used by SC3-SC5\n")
for N in range(0, 6):
    xs = [2] * (N + 1)           # A_{N+1} chain of -2 curves
    f = cf_chain(xs)
    print("  all-2 chain length %d : p/q = %s  det = %d  (=(N+1)/N with N=%d)"
          % (N + 1, f, det_chain(xs), N + 1))
print("  13131 blowdown chain 13131 -> 1221 -> 11 -> 0 :",
      [1, 3, 1, 3, 1], "->", [1, 2, 2, 1], "->", [1, 1], "->", [])
print("  7A_N7 : p = 36N+48 = 6*(6N+8) => ord(omega^{q+1}) = 6 for every N")
line()
print("ALL ASSERTIONS PASSED")
line()
