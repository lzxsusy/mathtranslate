# -*- coding: utf-8 -*-
import io

P = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE\源码\chunks\ch05.tex"
with io.open(P, "r", encoding="utf-8", newline="") as f:
    s = f.read()
nl = "\r\n" if "\r\n" in s else "\n"
lines = s.split(nl)

W4 = r"""\begin{yizhu}
这一段是本节「分解模型」的模板，后文反复套用：先把 $\QCoh(\fL^+_\nabla(\CY))$ 认成分解代数 $\CA$ 上的分解模范畴，再把整体截面函子 $\Gamma$ 升级为取值于 $\CA\mod^{\on{fact}}$ 的函子（\secref{sss:fact alg from fact cat}）。对 $\Op^\mf$ 也照此办理：取弧空间、取结构层、再验证升级后的 $\Gamma$ 仍 $t$-正合。[来源：原文 §5.1，`sss:fact schemes ass to aff`、`sss:fact alg from fact cat`]
\end{yizhu}"""

anchor = r"\Gamma(\fL_\nabla(\CY),-)^{\on{enh}}:\QCoh_{\on{co}}(\fL_\nabla(\CY))\to \CA\mod^{\on{fact}}."
hits = [i for i, L in enumerate(lines) if anchor in L]
print("hits", len(hits))
if len(hits) == 1:
    i = hits[0]
    lines[i+1:i+1] = [""] + W4.split("\n")
    with io.open(P, "w", encoding="utf-8", newline="") as f:
        f.write(nl.join(lines))
    print("inserted after line", i + 1)
print("yizhu:", nl.join(lines).count(r"\begin{yizhu}"))
