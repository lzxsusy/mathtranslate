# -*- coding: utf-8 -*-
import sys
p = r'C:\Users\admin\Desktop\GMN系列\01_翻译\SY01-37_算子簇与WKB近似\源码\chunks\ch02.tex'
s = open(p, encoding='utf-8').read()

reps = [
 ("于是存在二重歧义，靠选取 $-p$ 的两个平方根之一来消除。",
  "于是出现二重歧义，它由选取 $-p$ 的两个平方根之一来消除。"),
 ("$\\Sigma$ 是 $C$ 的分支二重覆盖。",
  "$\\Sigma$ 是 $C$ 的二重分支覆盖。"),
 ("线丛 $\\cL$ 并不活在底空间 $C$ 上，而是活在二重覆盖 $\\Sigma$ 上",
  "线丛 $\\cL$ 并非定义在底空间 $C$ 上，而是定义在二重覆盖 $\\Sigma$ 上"),
 ("这不过是把二阶方程换成一阶方程、其系数为 $2 \\times 2$ 矩阵的标准手法",
  "这不过是把一个二阶方程换成 $2 \\times 2$ 矩阵系数的一阶方程这一标准手法"),
 ("有点值得注意的是，WKB 方法自动为",
  "颇为值得注意的是，WKB 方法自动为"),
 ("$\\cX_\\gamma^\\vartheta$ 当 $\\hbar \\to 0$ 于 $\\bbH_\\vartheta$ 中时具有完全的渐近展开",
  "$\\cX_\\gamma^\\vartheta$ 当 $\\hbar$ 在 $\\bbH_\\vartheta$ 中趋于 $0$ 时具有完全的渐近展开"),
 ("的渐近展开应在 $\\hbar \\to 0$ 于半平面 $\\bbH_\\vartheta$ 中时成立",
  "的渐近展开应在 $\\hbar$ 于半平面 $\\bbH_\\vartheta$ 中趋于 $0$ 时成立"),
 ("是对每个 $\\hbar$ 用以相位 $\\vartheta = \\arg \\hbar$ 为基准的斯托克斯图作 WKB 分析而得到的",
  "是对每个 $\\hbar$，用适配于相位 $\\vartheta = \\arg \\hbar$ 的斯托克斯图作 WKB 分析而得到的"),
]
for a, b in reps:
    n = s.count(a)
    if n != 1:
        print("BAD COUNT", n, repr(a[:40])); sys.exit(1)
    s = s.replace(a, b, 1)
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print("applied", len(reps), "edits")
