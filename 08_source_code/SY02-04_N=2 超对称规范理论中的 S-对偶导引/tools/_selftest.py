#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""自检：两种号差各喂一段，看审计器是否判得对。

跑法：python tools/_selftest.py
它不读写仓库里的任何文件，只在临时目录里造两个片段。
"""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE / "signature_audit.py"

MINUS = r"""
\documentclass{article}\begin{document}
我们使用号差 $\{ +,-,-,-\}$ 的 Minkowski 度规 $\eta$。
标量场的动能项是 $\frac12(\partial_0\phi)^2-\frac12(\partial_i\phi)^2$。
传播子为 $\frac{i}{p^2-m^2}$，其中 $p^2=p_0^2-\vec p^2$。
\end{document}
"""

PLUS = r"""
\documentclass{article}\begin{document}
采用平直度规 $\eta_{\mu\nu}={\rm diag}(-1,1,1,1)$，$\varepsilon^{0123}=+1$。
标量场的动能项是 $-\frac12(\partial_0\phi)^2+\frac12(\partial_i\phi)^2$。
传播子分母为 $-p_0^2+\vec p^2-m^2$。
\end{document}
"""

MIXED = r"""
\documentclass{article}\begin{document}
第 1 章：$\eta_{\mu\nu}={\rm diag}(1,-1,-1,-1)$。
第 2 章：$\eta_{\mu\nu}={\rm diag}(-1,1,1,1)$。
\end{document}
"""


def run(text: str, expect: str) -> bool:
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / "t.tex"
        f.write_text(text, encoding="utf-8")
        r = subprocess.run([sys.executable, str(TOOL), "audit", str(f)],
                           capture_output=True, text=True, encoding="utf-8")
        ok = (expect in r.stdout)
        print(f"  {'OK ' if ok else 'FAIL'}  期望 {expect:<6} 实际 "
              f"{'MIXED' if '判定：MIXED' in r.stdout else ('MINUS' if '判定：MINUS' in r.stdout else ('PLUS' if '判定：PLUS' in r.stdout else 'NONE'))}")
        if not ok:
            print(r.stdout)
        return ok


def main() -> int:
    print("号差指纹器自检")
    ok = all([
        run(MINUS, "判定：MINUS"),
        run(PLUS, "判定：PLUS"),
        run(MIXED, "判定：MIXED"),
    ])
    print("全部通过" if ok else "有失败项")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
