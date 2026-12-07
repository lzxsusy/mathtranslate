# -*- coding: utf-8 -*-
import io
p = r"C:\Users\admin\Desktop\GMN系列\01_翻译\SY01-37_算子簇与WKB近似\源码\chunks\ch06a.tex"
t = io.open(p, encoding="utf-8").read()
reps = [
 ("即由三个四次齐次多项式定义。", "即由三个 $4$ 次齐次多项式定义。"),
 ("\\footnote{在二阶情形，", "\\footnote{在 $2$ 阶情形，"),
 ("这给出一个单参数族的处于特殊位置的射影基。", "这给出处于特殊位置的射影基的一个 $1$ 参数族。"),
 ("{$3$ 重分支覆盖", "{三重分支覆盖"),
 ("它们都从 $z = 0$ 出发并回到 $z = 0$。", "它们都以 $z = 0$ 为起点和终点。"),
 ("利用 \\eqref{eq:sextic-identity} 六次，便得到所需的不变性：\\zy{此处左端为前式定义的比 $\\tr$，右端却写作 $r(\\psi)$，原文如此，疑为同一对象的两种写法。}",
  "利用六次恒等式 \\eqref{eq:sextic-identity}，便得到所需的不变性："),
]
for a, b in reps:
    assert t.count(a) == 1, (a, t.count(a))
    t = t.replace(a, b)
io.open(p, "w", encoding="utf-8").write(t)
print("ok, %d replacements" % len(reps))
