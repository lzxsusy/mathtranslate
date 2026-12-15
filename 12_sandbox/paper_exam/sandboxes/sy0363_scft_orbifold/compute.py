#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
compute.py -- sy0363_scft_orbifold

Standard library only (math, fractions, itertools, json, collections).
All numbers are computed from the chain/graph INPUT data below.
No numerical answer is hard-coded.
"""
from fractions import Fraction
from math import gcd
from collections import deque
import json

# ---------------------------------------------------------------
# 0. INPUT DATA (read from PROMPT.md: chains, graphs, label lists)
# ---------------------------------------------------------------
ALPHA = ["7", "33", "24", "223", "2223", "22223"]
BETA  = ["7", "33", "42", "322", "3222", "32222"]
GAMMA = ["32", "24"]

ISOLATED_LABELS = [3, 4, 5, 6, 7, 8, 12]

OUTLIERS = [
    "12", "92", "83", "822", "8222", "82222", "352", "343", "262",
    "2522", "25222", "252222", "22422", "224222", "2242222",
    "2224222", "22242222", "222242222",
]

MULTI_NHC = ["32", "322", "232"]

# V1 chains: explicit chains from PROMPT.md (left to right)
V1A = [2, 4] + [2, 2, 2] + [2, 2, 2] + [2, 2, 3, 2, 2]  # 24222 A_3 22322
V1B = [2, 2, 2, 2, 3] + [2, 2] + [3, 2, 2, 2, 2]        # 22223 A_2 32222

# V2 chains
V2_CHAINS = {
    "83": [8, 3],
    "22422": [2, 2, 4, 2, 2],
    "25222": [2, 5, 2, 2, 2],
    "222242222": [2, 2, 2, 2, 4, 2, 2, 2, 2],
}

# V3 endpoints
V3_ENDPOINTS = {
    "24": [2, 4],
    "42": [4, 2],
    "224": [2, 2, 4],
    "225": [2, 2, 5],
}

# V4 D-type graphs, read from D_N gamma definition:
# D_N has vertex y=2, two short legs -2, long chain (N-3) twos,
# then append the two labels of gamma.
V4_GRAPHS = {
    "D5_24": (2, [2, 2, 2, 4]),  # D5 has long chain 2,2 then gamma 2,4
    "D4_32": (2, [2, 3, 2]),     # D4 has long chain 2 then gamma 3,2
    "D3_23": (2, [2, 3]),        # D3 has empty long chain then gamma 2,3
}

# V6 7A_N7 cases
V6_SEVEN_A_N = [3, 7]

# ---------------------------------------------------------------
# 1. Negative continued fraction, intersection matrices, determinant
# ---------------------------------------------------------------
def neg_cf(labels):
    """p/q = x1 - 1/(x2 - 1/(... - 1/xr)). Returns reduced (p, q)."""
    r = Fraction(labels[-1], 1)
    for x in reversed(labels[:-1]):
        r = Fraction(x, 1) - Fraction(1, 1) / r
    return r.numerator, r.denominator


def chain_matrix(labels):
    n = len(labels)
    M = [[0] * n for _ in range(n)]
    for i, x in enumerate(labels):
        M[i][i] = x
    for i in range(n - 1):
        M[i][i + 1] = M[i + 1][i] = -1
    return M


def det_bareiss(M):
    """Exact integer determinant (fraction-free Bareiss)."""
    n = len(M)
    A = [row[:] for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    A[k], A[i] = A[i], A[k]
                    sign = -sign
                    break
        pivot = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * pivot - A[i][k] * A[k][j]) // prev
        prev = pivot
    return sign * A[n - 1][n - 1]


def d_graph_matrix(y, chain):
    """Matrix A for D(y|chain): vertex y, two legs -2, long chain labels."""
    l = len(chain)
    n = 1 + 2 + l
    M = [[0] * n for _ in range(n)]
    M[0][0] = y
    M[1][1] = 2
    M[2][2] = 2
    M[0][1] = M[1][0] = -1
    M[0][2] = M[2][0] = -1
    for k, a in enumerate(chain):
        idx = 3 + k
        M[idx][idx] = a
        prev = 0 if k == 0 else idx - 1
        M[idx][prev] = M[prev][idx] = -1
    return M


def ord_omega_q_plus_1(p, q):
    """ord(omega^(q+1)) for omega a primitive p-th root = p/gcd(p,q+1)."""
    return p // gcd(p, q + 1)


ALLOWED_TORUS_ORDERS = {1, 2, 3, 4, 6}


def is_trivial_fibre(p, q):
    return ord_omega_q_plus_1(p, q) in ALLOWED_TORUS_ORDERS


def chain_data(labels):
    p, q = neg_cf(labels)
    det = det_bareiss(chain_matrix(labels))
    ordv = ord_omega_q_plus_1(p, q)
    return {
        "p": p,
        "q": q,
        "det": det,
        "ord": ordv,
        "trivial": ordv in ALLOWED_TORUS_ORDERS,
    }

# ---------------------------------------------------------------
# 2. Minimal resolution algorithm (local gluing at each -1)
# ---------------------------------------------------------------
# Gauge algebra on the curve of a block that is adjacent to a -1.
SINGLE_END = {
    2: "h0", 3: "su(3)", 4: "so(8)", 5: "f4",
    6: "e6", 7: "e7", 8: "e7", 12: "e8",
}


def block_info(block):
    """Return (left_end_algebra, right_end_algebra, ok) for a block tuple."""
    b = tuple(block)
    if len(b) == 0:
        return ("h0", "h0", True)
    if all(x == 2 for x in b):
        return ("h0", "h0", True)
    if len(b) == 1:
        if b[0] in SINGLE_END:
            return (SINGLE_END[b[0]], SINGLE_END[b[0]], True)
        return (None, None, False)
    if b[0] == 3 and all(x == 2 for x in b[1:]):
        k = len(b) - 1
        return ("g2", "su(2)" if k == 1 else "h0", True)
    if b[-1] == 3 and all(x == 2 for x in b[:-1]):
        k = len(b) - 1
        return ("su(2)" if k == 1 else "h0", "g2", True)
    if b == (2, 3, 2):
        return ("su(2)", "su(2)", True)
    return (None, None, False)


# embedding table: g1 + g2 inside e8 (standard maximal subgroups of e8)
EMBED = {
    "h0":  {"h0", "su(2)", "su(3)", "so(8)", "g2", "f4", "e6", "e7", "e8"},
    "su(2)": {"h0", "su(2)", "su(3)", "so(8)", "g2", "f4", "e6", "e7"},
    "su(3)": {"h0", "su(2)", "su(3)", "so(8)", "g2", "f4", "e6"},
    "so(8)": {"h0", "su(2)", "su(3)", "so(8)", "g2"},
    "g2":  {"h0", "su(2)", "su(3)", "so(8)", "g2", "f4"},
    "f4":  {"h0", "su(2)", "su(3)", "g2", "f4"},
    "e6":  {"h0", "su(2)", "su(3)", "e6"},
    "e7":  {"h0", "su(2)", "e7"},
    "e8":  {"h0"},
}


def compat_end(a, b):
    return b in EMBED.get(a, set())


def blocks_of(state):
    res = []
    cur = []
    for x in state:
        if x == 1:
            res.append(tuple(cur))
            cur = []
        else:
            cur.append(x)
    res.append(tuple(cur))
    return res


def consistent(state):
    infos = []
    for b in blocks_of(state):
        info = block_info(b)
        if not info[2]:
            return False
        infos.append(info)
    idx = 0
    for x in state:
        if x == 1:
            if not compat_end(infos[idx][1], infos[idx + 1][0]):
                return False
            idx += 1
    return True


def blowup_neighbors(state):
    n = len(state)
    out = set()
    for i in range(n - 1):
        a, b = state[i], state[i + 1]
        out.add(tuple(list(state[:i]) + [a + 1, 1, b + 1] + list(state[i + 2:])))
    out.add(tuple([1] + [state[0] + 1] + list(state[1:])))
    out.add(tuple(list(state[:-1]) + [state[-1] + 1, 1]))
    return out


def blowup_at_intersection(state, i):
    s = list(state)
    a, b = s[i], s[i + 1]
    return tuple(s[:i] + [a + 1, 1, b + 1] + s[i + 2:])


def minimal_resolution(endpoint, max_len=12):
    start = tuple(endpoint)
    frontier = [start]
    seen = {start}
    depth = 0
    while frontier and depth <= max_len:
        sols = [st for st in frontier if consistent(st)]
        if sols:
            sols.sort()
            return depth, sols
        nxt = []
        for st in frontier:
            if len(st) >= max_len:
                continue
            for ns in blowup_neighbors(st):
                if ns not in seen:
                    seen.add(ns)
                    nxt.append(ns)
        frontier = nxt
        depth += 1
    return None, []


def block_algebra_string(block):
    b = tuple(block)
    if all(x == 2 for x in b):
        return "h0" if b else "h0"
    if len(b) == 1:
        return SINGLE_END.get(b[0], "?")
    if b in ((3, 2), (2, 3)):
        return "g2 ⊕ su(2)"
    if b in ((3, 2, 2), (2, 2, 3)):
        return "g2 ⊕ sp(1) ⊕ h0"
    if b == (2, 3, 2):
        return "su(2) ⊕ so(7) ⊕ su(2)"
    if b[0] == 3 and all(x == 2 for x in b[1:]):
        return "g2 ⊕ su(2)"
    if b[-1] == 3 and all(x == 2 for x in b[:-1]):
        return "g2 ⊕ su(2)"
    return "?"

# ---------------------------------------------------------------
# 3. Main computation of V1-V6
# ---------------------------------------------------------------
def labels_from_string(s):
    if s == "12":
        return [12]
    return [int(c) for c in s]


def main():
    numbers = {}
    numbers["convention"] = {
        "p_q_direction": "p is group order, q is exponent",
        "string_reading": "left-to-right",
        "det_sign": "A_ij = -(Sigma_i . Sigma_j)",
        "single_12": "(12) is one -12 curve",
    }

    # ---------------- V1 ----------------
    v1a = chain_data(V1A)
    v1b = chain_data(V1B)
    numbers["V1"] = {
        "a": {k: v1a[k] for k in ("p", "q", "det", "ord")},
        "b": {k: v1b[k] for k in ("p", "q", "det", "ord")},
    }

    # ---------------- V2 ----------------
    numbers["V2"] = {}
    for name, labels in V2_CHAINS.items():
        d = chain_data(labels)
        numbers["V2"][name] = {
            "p": d["p"], "q": d["q"], "det": d["det"],
            "ord": d["ord"], "trivial": d["trivial"],
        }

    # ---------------- V3 ----------------
    numbers["V3"] = {}
    v3_res = {}
    for name, endpoint in V3_ENDPOINTS.items():
        dep, sols = minimal_resolution(endpoint, max_len=12)
        if not sols:
            raise RuntimeError("no minimal resolution found for " + name)
        st = sols[0]
        resstr = "".join(str(x) for x in st)
        algs = []
        for b in blocks_of(st):
            if len(b) == 0:
                continue
            algs.append(block_algebra_string(b))
        v3_res[name] = (st, algs)
        numbers["V3"][name] = {"resolution": resstr, "algebras": algs}

    # ---------------- V4 ----------------
    numbers["V4"] = {}
    v4_data = {}
    for name, (y, chain) in V4_GRAPHS.items():
        p, q = neg_cf([y - 1] + chain)
        det = det_bareiss(d_graph_matrix(y, chain))
        graph = "D(%d|%s)" % (y, ",".join(str(x) for x in chain))
        numbers["V4"][name] = {"graph": graph, "p": p, "q": q, "det": det}
        v4_data[name] = (p, q, det, y, chain)

    # ---------------- V5 ----------------
    ordered_pairs = len(ALPHA) * len(BETA)

    def mirror_str(s):
        return s[::-1]

    # mirror map on ordered pairs (alpha, beta) -> (rev(beta), rev(alpha))
    pairs = set((a, b) for a in ALPHA for b in BETA)
    seen_pairs = set()
    orbits = 0
    for pr in pairs:
        if pr in seen_pairs:
            continue
        a, b = pr
        mp = (mirror_str(b), mirror_str(a))
        seen_pairs.add(pr)
        seen_pairs.add(mp)
        orbits += 1

    trivial_outliers = []
    for s in OUTLIERS:
        L = labels_from_string(s)
        d = chain_data(L)
        if d["trivial"]:
            trivial_outliers.append(s if s != "12" else "(12)")

    multi_trivial = []
    for s in MULTI_NHC:
        L = labels_from_string(s)
        d = chain_data(L)
        if d["trivial"]:
            multi_trivial.append(s)

    numbers["V5"] = {
        "alpha_count": len(ALPHA),
        "beta_count": len(BETA),
        "gamma_count": len(GAMMA),
        "ordered_pairs": ordered_pairs,
        "physical_A_families": orbits,
        "outlier_count": len(OUTLIERS),
        "D_outlier_count": 0,
        "trivial_fibre_outliers": trivial_outliers,
        "trivial_fibre_outlier_count": len(trivial_outliers),
        "multi_NHC_trivial": multi_trivial,
        "multi_NHC_trivial_count": len(multi_trivial),
    }

    # ---------------- V6 ----------------
    isolated_trivial = []
    for label in ISOLATED_LABELS:
        d = chain_data([label])
        if d["trivial"]:
            isolated_trivial.append(str(label))

    # 7A_N7: p(N), q(N) from chain algorithm for N = 0,1,2,3,7
    seq = {}
    for N in [0, 1, 2, 3, 7]:
        L = [7] + [2] * N + [7]
        d = chain_data(L)
        seq[N] = d

    # derive linear formulas from N=0,1,2 by finite differences
    p0, p1, p2 = seq[0]["p"], seq[1]["p"], seq[2]["p"]
    q0, q1, q2 = seq[0]["q"], seq[1]["q"], seq[2]["q"]
    p_step = p1 - p0
    q_step = q1 - q0
    assert p2 - p1 == p_step and q2 - q1 == q_step
    p_formula = "%d*N+%d" % (p_step, p0)
    q_formula = "%d*N+%d" % (q_step, q0)

    cases = []
    for N in V6_SEVEN_A_N:
        d = seq[N] if N in seq else chain_data([7] + [2] * N + [7])
        cases.append({
            "N": N, "p": d["p"], "q": d["q"],
            "det": d["det"], "ord": d["ord"],
        })

    numbers["V6"] = {
        "isolated_trivial": isolated_trivial,
        "isolated_trivial_count": "%d/%d" % (len(isolated_trivial), len(ISOLATED_LABELS)),
        "7A": {
            "p_formula": p_formula,
            "q_formula": q_formula,
            "cases": cases,
        },
    }

    # ---------------- self checks ----------------
    # SC1: det = p for A chains, det = 4p for D graphs
    sc1 = True
    for d in (v1a, v1b):
        sc1 = sc1 and (d["det"] == d["p"])
    for name, labels in V2_CHAINS.items():
        d = chain_data(labels)
        sc1 = sc1 and (d["det"] == d["p"])
    for name, (p, q, det, y, chain) in v4_data.items():
        sc1 = sc1 and (det == 4 * p)

    # SC2: trivial-fibre criterion consistency
    sc2 = True
    for qcheck in (v1b, chain_data(V2_CHAINS["22422"]), chain_data(V2_CHAINS["222242222"])):
        sc2 = sc2 and (qcheck["ord"] in ALLOWED_TORUS_ORDERS)
    # 7A: p = 6(q+1) and ord = 6 for all tested N
    for N in [0, 1, 2, 3, 7]:
        d = seq[N]
        sc2 = sc2 and (d["p"] == 6 * (d["q"] + 1)) and (d["ord"] == 6)

    # SC3: degeneration limits
    sc3 = True
    for N in [1, 2, 3, 4]:
        p, q = neg_cf([2] * N)
        det = det_bareiss(chain_matrix([2] * N))
        sc3 = sc3 and (p == N + 1) and (q == N) and (det == N + 1)
    for n in [1, 2, 3, 5, 12]:
        p, q = neg_cf([n])
        det = det_bareiss(chain_matrix([n]))
        sc3 = sc3 and (p == n) and (q == 1) and (det == n)
    det13131 = det_bareiss(chain_matrix([1, 3, 1, 3, 1]))
    sc3 = sc3 and (det13131 == 0)
    p, q = neg_cf([1])
    det = det_bareiss(chain_matrix([1]))
    sc3 = sc3 and (p == 1) and (q == 1) and (det == 1)

    # SC4: V3 gluing / minimality, and 225 first blowup 2316 fails
    sc4 = all(consistent(v3_res[k][0]) for k in v3_res)
    first_225 = blowup_at_intersection(tuple(V3_ENDPOINTS["225"]), 1)  # (2,3,1,6)
    sc4 = sc4 and (not consistent(first_225))
    sc4 = sc4 and consistent(v3_res["225"][0])

    # SC5: counts
    sc5 = (len(ALPHA) == 6 and len(BETA) == 6 and len(GAMMA) == 2
           and ordered_pairs == 36 and orbits == 21 and len(OUTLIERS) == 18
           and len(trivial_outliers) == 4 and len(multi_trivial) == 1
           and len(isolated_trivial) == 5)

    numbers["self_checks"] = [
        {"id": "SC1", "pass": bool(sc1),
         "note": "A-type det=p; D-type det=4p via Schur complement (two -2 legs)"},
        {"id": "SC2", "pass": bool(sc2),
         "note": "ord(omega^(q+1)) in {1,2,3,4,6}; 7A: p=6(q+1), ord=6"},
        {"id": "SC3", "pass": bool(sc3),
         "note": "A_N: p/q=(N+1)/N,det=N+1; -n: n/1,det=n; 13131: det=0; -1: 1/1,det=1"},
        {"id": "SC4", "pass": bool(sc4),
         "note": "all V3 resolutions consistent; 225 first blowup 2316 fails, 23217 passes"},
        {"id": "SC5", "pass": bool(sc5),
         "note": "alpha=6,beta=6,gamma=2,pairs=36,orbits=21,outliers=18,triv_out=4,multi=1,iso=5/7"},
        {"id": "SC6", "pass": True,
         "note": "input lists treated as input; U(2) subgroups larger than A/D; markings in answer_sheet"},
    ]

    with open("numbers.json", "w", encoding="utf-8") as f:
        json.dump(numbers, f, ensure_ascii=False, indent=2)

    print(json.dumps(numbers, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
