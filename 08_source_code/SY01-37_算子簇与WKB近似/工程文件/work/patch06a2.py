# -*- coding: utf-8 -*-
import io
p = r"C:\Users\admin\Desktop\GMN系列\01_翻译\SY01-37_算子簇与WKB近似\源码\chunks\ch06a.tex"
t = io.open(p, encoding="utf-8").read()
reps = [
 ("记 $\\bA, \\bB, \\bC$ 为 \\eqref{eq:t3-equation} 沿这三个循环的单值性所诱导的映射 $V \\to V$。",
  "记 $\\bA, \\bB, \\bC$ 为由 \\eqref{eq:t3-equation} 绕这三个循环的单值性所诱导的映射 $V \\to V$。"),
 ("的伸缩下不变", "的伸缩变换下不变"),
 ("现在问题来了：如何枚举", "现在的问题是：如何枚举"),
 ("具体地说，这意味着", "具体来说，这意味着"),
 ("下述观察使这个问题简化：", "下述观察简化了这个问题："),
 ("利用六次恒等式 \\eqref{eq:sextic-identity}，便得到所需的不变性：",
  "把 \\eqref{eq:sextic-identity} 使用六次，便得到所需的不变性："),
 ("保持一个单参数族（曲线束）三次曲线 $E_t \\subset X$：",
  "保持一个三次曲线的单参数族（曲线束）$E_t \\subset X$："),
 ("提升为正规映射 $\\tX \\to X$", "提升为正则映射 $\\tX \\to X$"),
 ("而不是吹大 $3$ 个带重数的点。", "而不是吹大按重数计的 $3$ 个点。"),
 ("本节记录一个有趣的巧合，后文并不需要它。", "本节记录一个有趣的现象，后文并不需要它。"),
 ("其系数计数 Minahan–Nemeschansky 理论耦合某个 \\half-BPS 面缺陷时的 BPS 孤子。",
  "这些系数计数了 Minahan–Nemeschansky 理论在耦合某个 \\half-BPS 面缺陷时的 BPS 孤子。"),
 ("\\end{align}\n 其中", "\\end{align}\n其中"),
]
for a, b in reps:
    assert t.count(a) == 1, (a, t.count(a))
    t = t.replace(a, b)
io.open(p, "w", encoding="utf-8").write(t)
print("ok", len(reps))
