# -*- coding: utf-8 -*-
import io

ROOT = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE\源码\chunks"
p = ROOT + r"\ch03.tex"
with io.open(p, "r", encoding="utf-8", newline="") as f:
    s = f.read()
nl = "\r\n" if "\r\n" in s else "\n"
lines = s.split(nl)

anchor = r"\left(\oblv_{\fL^+(G)}^{(\hg,\fL^+(G))_\kappa}\right)^\vee\simeq \ind_{\fL^+(G)}^{(\hg,\fL^+(G))_\kappa}.$$"
block = r"""\begin{yizhu}
对偶把 $\kappa$ 送到 $\kappa'=-\kappa+2\crit$ 而非 $-\kappa$：$2\crit=-\on{Kil}$ 正是 Tate 扩张那一项，用来抵消半无限上同调带来的平移。余单位就是半无限上同调，故这一对对偶范畴只在分解层面相容，各自的 $t$-结构并不对应；后文 FLE 处理 $t$-结构时必须顾及这一落差。[来源：原文 §3.2，`sss:KM duality`]
\end{yizhu}"""

hits = [i for i, L in enumerate(lines) if anchor in L]
print("hits:", len(hits))
if len(hits) == 1:
    i = hits[0]
    lines[i+1:i+1] = [""] + block.split("\n")
    with io.open(p, "w", encoding="utf-8", newline="") as f:
        f.write(nl.join(lines))
    print("inserted after line", i + 1)
