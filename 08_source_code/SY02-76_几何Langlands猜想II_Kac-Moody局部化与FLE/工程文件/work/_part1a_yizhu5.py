# -*- coding: utf-8 -*-
"""ch05: insert 7 yizhu."""
import io

P = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE\源码\chunks\ch05.tex"
with io.open(P, "r", encoding="utf-8", newline="") as f:
    s = f.read()
nl = "\r\n" if "\r\n" in s else "\n"
lines = s.split(nl)

W1 = r"""\begin{yizhu}
这里的「重正规化」正是本节一切「几乎」的来源：把 $\IndCoh^*(\Op^\mf)$ 实现为 $R_{\cG,\Op}$-分解模时，两边只在\emph{终余连接}子范畴上等价（\thmref{t:from QCoh star to fact}、\propref{p:IndCoh Op via fact almost}），被模掉的正是\emph{无下界}的对象。这类对象的同调是逆向极限，收敛性依赖整条塔的一致性，而 $\CA\mod^{\on{fact}}$ 只是左完备的，给不出这种一致性。所以「模去同调收敛性问题」= 只保留有下界的部分，其中每个对象可被有限层逼近。[来源：原文 §5 导言、§5.3，`t:from QCoh star to fact`]
\end{yizhu}"""

W2 = r"""\begin{yizhu}
「不知道是否紧生成」是这条路线付出的真代价：若能紧生成，同调代数可完全由紧对象与余极限控制；而这里连 $\CA\mod^{\on{fact}}_{\ul{x}}$ 里有没有足够的正合列都不清楚。原文的应对不是去证明紧生成，而是改用「终余连接部分 + 归约到 $\Rep(\cG)$ 上的有限性」绕开，这也是后文一切命题都只谈终余连接子范畴的原因。[来源：原文 §5.1；对照 §3 的 `e:KL Rep adj`]
\end{yizhu}"""

W3 = r"""\begin{yizhu}
左完备与「无有界投射维数对象」是一件事的两面：在左完备的 $t$-结构中，紧对象必须有有界的投射维数，否则 $\CHom(\bc,-)$ 的幅度无界、不能与极限交换。因此这里根本不可能紧生成。与 §3 的 $\KL(G)_\crit$ 紧生成恰成对照——那正是 FLE 能把两侧对起来的技术前提。[来源：原文 §5.1 的 Remark]
\end{yizhu}"""

W4 = r"""\begin{yizhu}
这一段是本节「分解模型」的模板，后文反复套用：先把 $\QCoh(\fL^+_\nabla(\CY))$ 认成分解代数 $\CA$ 上的分解模范畴，再把整体截面函子 $\Gamma$ 升级为取值于 $\CA\mod^{\on{fact}}$ 的函子（\secref{sss:fact alg from fact cat}）。对 $\Op^\mf$ 也是如此：取弧空间、取结构层、再验证 $\Gamma$ 升级后仍 $t$-正合。[来源：原文 §5.1，`sss:fact schemes ass to aff`、`sss:fact alg from fact cat`]
\end{yizhu}"""

W5 = r"""\begin{yizhu}
$R_{\cG,\Op}$ 就是 $\Op^\reg_\cG$ 的坐标环沿 $\fr^\reg$ 推到 $\Rep(\cG)$ 的像，可读作「opers 的函数环，附带 $\cG$-作用」。它是谱侧唯一显式给出的分解代数，$R_{\cG,\Op}\mod^{\on{fact}}(\Rep(\cG))$ 因而成为 $\IndCoh^*(\Op^\mf)$ 的模型。注意 $\CO_{\Op^\reg}$ 需先经 $\Psi$ 再经 $(\iota^{+,\mf})^\IndCoh_*$ 才能搬进 $\IndCoh^*(\Op^\mf)$——这条搬移就是「模型」与原范畴之间唯一的缝。[来源：原文 §5.2，`e:R G Op`、`sss:R G Op`]
\end{yizhu}"""

W6 = r"""\begin{yizhu}
两个障碍分得很清楚：(i) 同调代数——要在一个只在终余连接部分成立的等价上「取逆」，所以必须先把自己限制到有下界的对象；(ii) 同伦代数——把逐次定义的余作用粘成同伦连贯的结合律，原文用后文的「装置」（device）处理。读本节时应把 (i) 与 (ii) 分开看，否则会觉得作者在同一处反复绕圈。[来源：原文 §5.4，`sss:define coaction 1`]
\end{yizhu}"""

W7 = r"""\begin{yizhu}
``$\Spec$" 上的引号不是排版疏忽：按原文 §5.2，$\Spec(\fz_\fg)$ 是（分解）概形，而 ``$\Spec$"($\fZ_\fg$) 只是分解 ind-概形，其各点取值须理解为 pro-系统。引号标记的正是「这不是通常意义的 $\Spec$」，删去引号会把 ind-概形误当成概形，进而误以为 $\IndCoh^*$ 可按概形上的定义直接取。[来源：原文 §5.2，`sss:fact sch z`、\thmref{t:FF}]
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

insert(r"而相应的\emph{终余连接}子范畴则精确地等价。", W1)
insert(r"特别地，我们不知道它是否紧生成。", W2)
insert(r"范畴 $\CA\mod^{\on{fact}}_{\ul{x}}$ 不含任何有界投射维数的对象。", W3)
insert(r"$$\Gamma(\fL_\nabla(\CY),-)^{\on{enh}}:\QCoh_{\on{co}}(\fL_\nabla(\CY))\to \CA\mod^{\on{fact}}.$$", W4)
insert(r"这自然是 $\Rep(\cG)$ 中的一个交换分解代数。", W5)
insert(r'''$\hg\mod_\crit$ 上的余作用。为此须克服两个障碍：''', W6)
insert(r'''记相应的分解概形与 ind-概形，见 \secref{ss:com fact}。''', W7)

with io.open(P, "w", encoding="utf-8", newline="") as f:
    f.write(nl.join(lines))
print("yizhu:", nl.join(lines).count(r"\begin{yizhu}"))
