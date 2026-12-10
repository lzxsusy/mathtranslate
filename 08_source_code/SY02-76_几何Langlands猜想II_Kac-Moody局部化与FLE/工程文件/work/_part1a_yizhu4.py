# -*- coding: utf-8 -*-
"""ch04: 粗糙化 -> 粗化 ; insert 7 yizhu."""
import io

P = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE\源码\chunks\ch04.tex"
with io.open(P, "r", encoding="utf-8", newline="") as f:
    s = f.read()
nl = "\r\n" if "\r\n" in s else "\n"
print("粗糙化 ->", s.count("粗糙化"))
s = s.replace("粗糙化", "粗化")
lines = s.split(nl)

Z1 = r"""\begin{yizhu}
placid（本书保留英文，汉译暂作「平性」）与「平坦」（flat）无关：它不是关于模的平坦性，而是关于预叠能否被光滑对象逼近的技术条件，正是它保证归纳凝聚层的粘合以及 $\IndCoh^*$ 与 $\IndCoh^!$ 的对偶性成立。$\Op^\reg_{\cG,\ul{x}}$ 因是光滑概形（过渡映射光滑）的极限而是 placid；$\Op^\mer$、$\Op^\mf$ 则是 ind-placid，即 placid 对象之余极限。[来源：原文 §4 开篇、§4.2，`sss:Op placid`；定义见附录 §21]
\end{yizhu}"""

Z2 = r"""\begin{yizhu}
「无限型」在本文不是无关紧要的瑕疵：$\Op^\reg$ 是沿 $\fL^+(\fa(\cg)_{\omega_X})$ 的格 $\bL$ 取极限，而这些格本身不有限型，故不能直接套用有限型概形上的 $\IndCoh$。本节的办法是先把 $\Op^\mf$ 显式写成 placid 概形的滤过余极限（\secref{sss:Op mon-free expl}，\eqref{e:mon-free leq n bis}），再逐层验证极限相容。这解释了为何本节大半篇幅在讲 placid 而非在讲 oper。[来源：原文 §4.2，`sss:Op pro-smooth`、`sss:Op mon-free expl`]
\end{yizhu}"""

Z3 = r"""\begin{yizhu}
$\IndCoh^*$ 与 $\IndCoh^!$ 不是同一范畴的两个记号，而是按两种方向粘合出的两个版本：$\IndCoh^*$ 配有粗化函子 $\Psi:\IndCoh^*\to\QCoh$（$\omega_\CY\mapsto\CO_\CY$），$\IndCoh^!$ 配有 $\Upsilon:\QCoh\to\IndCoh^!$（$\CO_\CY\mapsto\omega_\CY$）；对 placid 对象二者都成为等价，且彼此对偶（\pref{p:Op duality mon-free Opers} 即此）。在非 placid 的对象上二者会不同，这正是本节要费力处理的地方。[来源：原文 §4.2，`sss:Op placid`；附录 §21]
\end{yizhu}"""

Z4 = r"""\begin{yizhu}
原文此处写作 $\IndCoh_*$（原文笔误，出处：§4.2，`sss:Op placid`），应为 $\IndCoh^*$：本节通篇以 $\IndCoh^*$ 与 $\IndCoh^!$ 成对使用，`p:Op duality mon-free Opers` 说的正是这一对对偶。译文本照录原文笔误，读者请按 $\IndCoh^*$ 理解。[译者按（无外部依据）：对原文下标的判断]
\end{yizhu}"""

Z5 = r"""\begin{yizhu}
这里的三个性质缺一不可：$t$-正合、保持紧性、保守性。合起来才使「先在 $\Op^\mer$（pro-光滑，$\IndCoh^*\simeq\QCoh$）上算，再沿 $\iota^\mf$ 拉回 $\Op^\mf$」成为合法的证明策略；没有保守性，$\Op^\mf$ 上的陈述无法由 $\Op^\mer$ 上的对应物推出，FLE 两侧也就无从比较。[来源：原文 §4.3，`p:mon-free to all`、`e:mon-free to all cons`]
\end{yizhu}"""

Z6 = r"""\begin{yizhu}
inherited placidity 全靠两个条件：「局部几乎有限表示的 ind-闭嵌入」保证 $\IndCoh$-推前保持紧性、并在极限下与 $\IndCoh$ 的粘合交换。$\iota^\mf$ 是本节唯一的把手——$\Op^\mf$ 本身既非概形也非有限型，一切性质都是沿着它从 $\Op^\mer$ 搬过来的。[来源：原文 §4.2，`c:placid inherited`；附录 §21]
\end{yizhu}"""

Z7 = r"""\begin{yizhu}
作者的 $\omega^{*,\on{fake}}$ 不是该空间的对偶化层：$\Op^\mer_{\cG,\ul{x}}$ 既非局部 QCA、也无通常意义的对偶化层可用，于是取相对对偶化层 $\omega_{\Op^\mer/\fL^+(\fa)}$ 沿 pro-光滑投影拉回，作为「在 $\IndCoh^*$ 中充当对偶化层」的替代品。名字里的 fake 就是提醒读者：它只在对偶配对中扮演 $\omega$ 的角色，不要当作几何对象来用。[译者按（无外部依据）：对「fake」含义的解释，原文未展开]
\end{yizhu}"""

def insert(anchor, block):
    global lines
    hits = [i for i, L in enumerate(lines) if anchor in L]
    if len(hits) != 1:
        print("!! anchor hits=%d: %s" % (len(hits), anchor[:70]))
        return
    i = hits[0]
    lines[i+1:i+1] = [""] + block.split("\n")
    print("ok after line %d : %s" % (i + 1, anchor[:45]))

insert(r"性质良好的范畴 $\IndCoh^*(-)$ 与 $\IndCoh^!(-)$。", Z1)
insert(r"这使 $\Op^\reg_{\cG,\ul{x}}$ 表现为光滑概形（过渡映射光滑）的极限。", Z2)
insert(r"（Ran 空间版本在第 \ref{sss:IndCoh ! Ran} 节与第 \ref{sss:IndCoh * Ran} 节中讨论）。", Z3)
insert(r"$$\IndCoh_*(\Op^\reg_{\cG,\ul{x}}) \text{ 与 } \IndCoh^!(\Op^\reg_{\cG,\ul{x}})$$", Z4)
insert(r"函子 $(\iota^\mf)^\IndCoh_*$ 关于自然的 t-结构是 t-正合的。", Z5)
insert(r"（见 \corref{c:placid inherited}）。", Z6)
insert(r"$$\omega^{*,\on{fake}}_{\Op^\mer_{\cG,\ul{x}}}\in \IndCoh^*(\Op^\mer_{\cG,\ul{x}}),$$", Z7)

with io.open(P, "w", encoding="utf-8", newline="") as f:
    f.write(nl.join(lines))
print("yizhu:", nl.join(lines).count(r"\begin{yizhu}"))
