#!/usr/bin/env python3
"""Local scientific calculator for the sandbox. No network.

Commands
--------
  sw_calc.py eval "<expr>"
      Evaluate an mpmath/numpy expression at 40-digit precision.
      Names: sqrt, pi, e, i, log, exp, sin, cos, tan, asin, acos, atan,
             gamma, zeta, ellipk, ellipe, jtheta, quad, mp, np, ...
  sw_calc.py int "<expr in x>" x <a> <b>
      Numerically integrate along the straight line from a to b (complex ok).
  sw_calc.py eig "[[a,b],[c,d]]"
      Eigenvalues of a (complex) matrix.
  sw_calc.py run <file.py> [args...]
      Run a python file with the calculator namespace preloaded in builtins.
  sw_calc.py help

Examples
--------
  sw_calc.py eval "sqrt(2)*pi"
  sw_calc.py int "sqrt(1-x**2)" x -1 1
  sw_calc.py eig "[[1,2],[3,4]]"
"""
import sys
import os
import runpy
import builtins


def build_ns():
    import mpmath as mp
    import numpy as np
    mp.mp.dps = 40
    ns = {}
    for k in dir(mp):
        if not k.startswith('_'):
            ns[k] = getattr(mp, k)
    ns.update({'mp': mp, 'np': np, 'math': __import__('math')})
    ns['i'] = mp.mpc(0, 1)
    ns['I'] = mp.mpc(0, 1)
    ns['pi'] = mp.pi
    ns['e'] = mp.e
    ns['inf'] = mp.inf
    return ns


def fmt(v):
    import mpmath as mp
    import numpy as np
    if isinstance(v, np.ndarray):
        return np.array2string(v, precision=15)
    try:
        return mp.nstr(v, 30)
    except Exception:
        return repr(v)


def main():
    argv = sys.argv[1:]
    if not argv or argv[0] in ('help', '-h', '--help'):
        print(__doc__)
        return
    cmd = argv[0]
    ns = build_ns()
    import mpmath as mp

    if cmd == 'eval':
        v = eval(argv[1], ns)
        print(fmt(v))
    elif cmd == 'int':
        expr, var, a, b = argv[1], argv[2], argv[3], argv[4]
        f = eval('lambda %s: (%s)' % (var, expr), ns)
        av = eval(a, ns)
        bv = eval(b, ns)
        print(fmt(mp.quad(f, [av, bv])))
    elif cmd == 'eig':
        import numpy as np
        M = eval(argv[1], ns)
        w = np.linalg.eigvals(np.array(M, dtype=complex))
        print(w)
    elif cmd == 'run':
        path = argv[1]
        sys.argv = argv[1:]
        g = dict(ns)
        g['__name__'] = '__main__'
        for k, v in g.items():
            setattr(builtins, k, v)
        runpy.run_path(path, run_name='__main__')
    else:
        print('unknown command: %s' % cmd)
        print(__doc__)


if __name__ == '__main__':
    main()
