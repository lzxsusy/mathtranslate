# -*- coding: utf-8 -*-
"""术语/文风扫描：在译稿中查禁用或易错译法，输出命中行供人工复核。
用法: python tools/term_check.py [--strict]
退出码：--strict 且命中数 > 0 时返回 1。
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHUNKS = os.path.join(ROOT, "源码", "chunks")

RULES = [
    (r"惠特克", "Whittaker 不译「惠特克」"),
    (r"过滤", "filtration 用「滤过」，不写「过滤」"),
    (r"会聚", "convergence 用「收敛」，不写「会聚」"),
    (r"不变式", "invariants 用「不变量」"),
    (r"余不变式", "coinvariants 用「余不变量」"),
    (r"守恒函子", "conservative 用「保守函子」"),
    (r"归纳概形", "indscheme 用「ind-概形」"),
    (r"青年 Whittaker", "adolescent 用「青春期」"),
    (r"正规中心化子", "regular centralizer 用「正则中心化子」"),
    (r"李代数", "Lie 代数（不写「李代数」）"),
    (r"⑽|〇", "异体字/圈号"),
    (r"幂零锥体", "nilpotent cone 用「幂零锥」"),
    (r"半单李代数", "semisimple Lie algebra，正文用「半单 Lie 代数」"),
]

hits = 0
for p in sorted(glob.glob(os.path.join(CHUNKS, "c*.tex"))):
    if not re.match(r"c\d+\.tex$", os.path.basename(p)):
        continue
    for i, ln in enumerate(open(p, encoding="utf-8", errors="replace"), 1):
        for pat, why in RULES:
            if re.search(pat, ln):
                print("%s:%d  [%s]  %s" % (os.path.basename(p), i, why, ln.strip()[:90]))
                hits += 1
print("命中 %d 处" % hits)
sys.exit(1 if (hits and "--strict" in sys.argv) else 0)
