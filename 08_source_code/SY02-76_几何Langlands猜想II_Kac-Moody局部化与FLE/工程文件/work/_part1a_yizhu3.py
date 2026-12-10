# -*- coding: utf-8 -*-
"""Insert yizhu blocks after a unique anchor line."""
import io, sys

ROOT = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE\源码\chunks"

CH03 = [
(r"$$\KL(G)_\crit:=\hg\mod_\crit^{\fL^+(G)}.$$", r"""\begin{yizhu}
上标 $\fL^+(G)$ 指对弧群 $\fL^+(G)$ 的可积性，不是对有限维 $G$ 的可积性：$\fg$ 虽嵌在 $\hg_\crit$ 中，可积性只要求 $\fL^+(\fg)$ 局部幂零地作用。$G$ 的有限维表示当然给出 $\KL(G)_\crit$ 的对象，但 $\KL(G)_\crit$ 远大于 $\Rep(G)$，正因如此它才承载得起 $\Sph_G$ 的作用。误读成「$G$-可积」会让本节之后的一切陈述失真。[来源：原文 §3.1]
\end{yizhu}"""),

(r"我们用记号 $\on{crit}$ 表示相应的水平。", r"""\begin{yizhu}
临界水平取 $-\tfrac12\on{Kil}$ 而非 $-\on{Kil}$，是因为本文的 $\hg_\kappa$ 约定含半步；其可用的判据是 $\kappa|_{\fz_\fg}=0$（见 §3.3 末）。只有在这个水平上 Feigin--Frenkel 中心才足够大，$\Op^\mf_\cG$ 才可能出现；水平一旦偏离，谱侧的几何对象就换掉了。[来源：原文 §3.1、§3.3]
\end{yizhu}"""),

(r"而后者\emph{按定义}是由有限维表示构成的小范畴的 ind-完备化。", r"""\begin{yizhu}
这个单子伴随是本节全部有限性论证的入口：$\KL(G)_\kappa$ 由 $\Rep(\fL^+(G))$ 的紧对象之像紧生成。于是凡要检验 $\KL(G)_\kappa$ 上某函子是否保持紧性、是否 $t$-正合，都可沿 $\ind_{\fL^+(G)}$ 拉回成 $\Rep(\fL^+(G))$ 上的表示论问题。[来源：原文 §3.1，`e:KL Rep adj`]
\end{yizhu}"""),

(r"\left(\oblv_{\fL^+(G)}^{(\\hg,\fL^+(G))_\kappa}\right)^\vee\simeq \ind_{\fL^+(G)}^{(\\hg,\fL^+(G))_\kappa}.$$", r"""\begin{yizhu}
对偶把 $\kappa$ 送到 $\kappa'=-\kappa+2\crit$ 而非 $-\kappa$：$2\crit=-\on{Kil}$ 正是 Tate 扩张那一项，用来抵消半无限上同调带来的平移。余单位就是半无限上同调，故这一对对偶范畴只在分解层面相容，各自的 $t$-结构并不对应；后文 FLE 处理 $t$-结构时必须顾及这一落差。[来源：原文 §3.2，`sss:KM duality`]
\end{yizhu}"""),

(r"$$\fCDO(G)_{\kappa,\kappa'}\in \KL(G)_\kappa\otimes \KL(G)_{\kappa'}.$$", r"""\begin{yizhu}
对偶的单位取 $\fCDO(G)_{\kappa,\kappa'}$（$G$ 上的手性微分算子），而不是真空模 $\on{Vac}(G)$：单位要同时是 $\KL(G)_\kappa$ 与 $\KL(G)_{\kappa'}$ 的对象，而 $\kappa\neq\kappa'$ 时真空模只活在一个水平上，$\fCDO$ 才是「跨两个水平」的对象。[译者按（无外部依据）：这是对「单位为何是 $\fCDO$ 而非 $\Vac$」的解释，原文未加说明]
\end{yizhu}"""),

(r"$\chi|_{\fL(\fn)^+_{\rho(\omega_X)}}=0$ 这一事实蕴含该分解代数自然有单位。", r"""\begin{yizhu}
$\chi$ 在正部分 $\fL(\fn)^+_{\rho(\omega_X)}$ 上为零，是整条构造的枢纽：正因如此 $k_\chi$ 才不只是 $\fL(\fn)_{\rho(\omega_X)}\mod$ 的一个对象，而是其中的分解代数，$\BRST$ 才能继承分解结构、$\DS$ 才能与 $\Ran$ 上的结构相容。若 $\chi$ 在正部分非零，只能得到逐点的函子。[来源：原文 §3.3，`sss:twisted BRST`]
\end{yizhu}"""),

(r"\end{lem}", r"""\begin{yizhu}
$\DS$ 的 $t$-正合性是把 $\KL(G)_{\crit}$ 与 $\Op^\mf_\cG$ 的 $t$-结构对齐的唯一依据（FLE 所说的「$t$-正合」正是把这条逐点结论整体化）。原文把证明推给 [FG2, Theorem 3.2.2]，并指出整体情形可照搬 [Ra2, Corollary 7.2.2] 的论证；注意逐点结论不能直接升级，因为分解范畴的 $t$-结构是逐点给出的，需一致地成立。[来源：原文 §3.3，`l:DS on KL exact`]
\end{yizhu}"""),
]

def apply(ch, blocks):
    p = ROOT + "\\" + ch + ".tex"
    with io.open(p, "r", encoding="utf-8", newline="") as f:
        s = f.read()
    nl = "\r\n" if "\r\n" in s else "\n"
    lines = s.split(nl)
    for anchor, block in blocks:
        hits = [i for i, L in enumerate(lines) if anchor in L]
        if len(hits) != 1:
            print("!! %s anchor hits=%d: %s" % (ch, len(hits), anchor[:60]))
            continue
        i = hits[0]
        newlines = block.split("\n")
        lines[i+1:i+1] = [""] + newlines
        print("ok %s: inserted after line %d" % (ch, i + 1))
    with io.open(p, "w", encoding="utf-8", newline="") as f:
        f.write(nl.join(lines))

if __name__ == "__main__":
    apply("ch03", CH03)
