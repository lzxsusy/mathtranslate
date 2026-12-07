# -*- coding: utf-8 -*-
import sys
p = r'C:\Users\admin\Desktop\GMN系列\01_翻译\SY01-37_算子簇与WKB近似\源码\chunks\ch02.tex'
s = open(p, encoding='utf-8').read()
reps = [
 ("$\\cX_\\gamma^\\vartheta$ 当 $\\hbar$ 在 $\\bbH_\\vartheta$ 中趋于 $0$ 时具有完全的渐近展开",
  "$\\cX_\\gamma^\\vartheta$ 在 $\\bbH_\\vartheta$ 中当 $\\hbar \\to 0$ 时具有完全的渐近展开"),
 ("的渐近展开应在 $\\hbar$ 于半平面 $\\bbH_\\vartheta$ 中趋于 $0$ 时成立",
  "的渐近展开应在半平面 $\\bbH_\\vartheta$ 中当 $\\hbar \\to 0$ 时成立"),
]
for a, b in reps:
    if s.count(a) != 1:
        print("BAD", s.count(a)); sys.exit(1)
    s = s.replace(a, b, 1)
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print("ok")
