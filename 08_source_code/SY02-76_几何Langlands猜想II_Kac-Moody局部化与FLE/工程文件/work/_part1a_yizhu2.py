# -*- coding: utf-8 -*-
"""ch02: Remark -> 注 ; insert 7 yizhu."""
import io

P = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE\源码\chunks\ch02.tex"
with io.open(P, "r", encoding="utf-8", newline="") as f:
    s = f.read()
nl = "\r\n" if "\r\n" in s else "\n"

n = s.count(r"Remark \ref{")
s = s.replace(r"Remark \ref{", r"注 \ref{")
print("Remark\\ref -> 注\\ref :", n)

lines = s.split(nl)

Y1 = r"""\begin{yizhu}
原文第一部分导言（§0）说得很明确：在「$G$ 取临界水平、$\cG$ 取水平 $\infty$」的前提下，联系 $G$ 与 $\cG$ 的结果\emph{恰有两个来源}——几何 CS 公式（\thmref{t:geom CS}）与 Feigin--Frenkel 同构（\thmref{t:FF}），两者的相容性由 \thmref{t:birth} 表达。所以本节真正搭的是 CS 公式这座桥；几何 Satake 是造桥的工具（朴素 Satake 再与真空模卷积，见 \remref{r:CS again}）。把「两条桥」记成「几何 Satake 与 CS 公式」是常见的误记。[来源：原文 §0，Part I 导言]
\end{yizhu}"""

Y2 = r"""\begin{yizhu}
这四条不是技术枝节，而是第一部分的四条主线：第 1 条迫使全文用 $\IndCoh^*$ 而非 $\QCoh$；第 2 条使一切范畴必须带半步扭转；第 3 条是 $\rho(\omega_X)$-扭转，即几何侧的 $\rho$-平移；第 4 条（$\sigma$ 与 Chevalley 对合的纠缠）最终导致 FLE 只有在 $\cG$-侧补上 $\tau$ 之后才与几何 Satake 相容。后文可按这四条索引。[来源：原文 §2 开篇列举]
\end{yizhu}"""

Y3 = r"""\begin{yizhu}
半步扭转 $\det^{1/2}_{\Gr_G}$ 的几何含义是 $\rho$-平移：它把 $\fL(G)$-作用按 $2\rho$ 平移，是有限维里 $V\mapsto V\otimes\det^{1/2}$ 的整体版本。$\omega_X^{1/2}$ 的选取确实能平凡化这个 gerbe，但如 \remref{r:Pfaff bis} 所言该平凡化与分解不相容，于是全文只能带着扭转走。这正是 $\Dmod_{1/2}$ 与 $\Dmod_\crit$ 两个记号并存、且不可互换的原因。[来源：原文 §2.1，`r:Pfaff`、`r:1/2 vs crit`]
\end{yizhu}"""

Y4 = r"""\begin{yizhu}
$\Whit^!$ 取 $(\fL(N)_{\rho(\omega_X)},\chi)$-\emph{等变}对象，$\Whit_*$ 取\emph{余等变}对象，二者互为对偶（\eqref{e:dual Whit}，相差 $\chi_0\mapsto\chi_0^{-1}$）。注意 $\chi$ 由 $N$ 的非退化特征标经 $\rho(\omega_X)$-扭转而来，因此 $\Whit$ 只在临界水平才有定义：换一个水平，$\fL(N)_{\rho(\omega_X)}$ 这个群本身就换了。[来源：原文 §2.2，`sss:can char`]
\end{yizhu}"""

Y5 = r"""\begin{yizhu}
所谓 CS 公式的「Whittaker 泛性质」，准确含义是：$\Whit^!$ 是「沿 $(\fL(N),\chi)$ 取等变」这一操作的自由接收者，而它与 $\Rep(\cG)$ 典范同构；等价地，\remref{r:CS again} 指出复合 $\Rep(\cG)\xrightarrow{\Sat^{\on{nv}}}\Sph_G\xrightarrow{-\star\Vac}\Whit^!(G)$ 就是 $\on{CS}_G^{-1}$。经典 CS 公式（取值于环面上的 Whittaker 函数）是这条范畴等价的函数域影子。[译者按（无外部依据）：后半句为译者对经典/几何两版关系的概括]
\end{yizhu}"""

Y6 = r"""\begin{yizhu}
「导出」二字不可省：$\Sph_G$ 是 $\fL^+(G)$-等变 D-模的导出范畴，不是反常层构成的 abelian 范畴；朴素 Satake $\Sat^{\on{nv}}$ 只在 $t$-结构层面（$\on{IC}^\lambda\mapsto V^\lambda$）给出对应，而且方向与几何 Langlands 的约定相反（由表示造层）。把它当成等价，会得出「$\Sph_G$ 的半单性」之类错误结论。[来源：原文 §2.4，`sss:naive Sat`；§2.3 的 Example]
\end{yizhu}"""

Y7 = r"""\begin{yizhu}
「诅咒」的实质是归一化不能混用：$\Sat_G$ 与 $\Sat_{G,\tau}$ 相差一个 Chevalley 对合，于是「对 $\Sat_G$ 线性」与「对 $\Sat_{G,\tau}$ 线性」的两族范畴不能随手作 $\Sph$-张量积。\eqref{e:curse} 里 $F_1$ 用的是 $\Sat_G$、$F_2$ 用的是 $\Sat_{G,\tau}$；不追踪这一差别是本节最常见的出错点。\corref{c:geom Sat tau} 之所以要在 $\cG$-侧补 $\tau$，也是同一个原因。[来源：原文 §2.5，`sss:curse`、`sss:curse duality`]
\end{yizhu}"""

def insert(mode, anchor, block, uniq=True):
    global lines
    hits = [i for i, L in enumerate(lines) if anchor in L]
    if len(hits) != 1:
        print("!! anchor(%s) hits=%d: %s" % (mode, len(hits), anchor[:60]))
        return
    i = hits[0]
    body = [""] + block.split("\n")
    if mode == "after":
        lines[i+1:i+1] = body
    else:
        lines[i:i] = body + [""]
    print("ok %s: %s line %d" % (mode, anchor[:40], i + 1))

insert("before", r"处理这些对象时，有一个大麻烦和三个", Y1)
insert("before", r"\ssec{临界扭转}", Y2)
insert("before", r"\sssec{} \label{sss:crit}", Y3)
insert("before", r"其中我们要求关于", Y4)
insert("after", r"（上式中 $t$ 表示 $\cD$ 上的一致化子。）", Y5)
insert("after", r"$$\Rep(\cG)\overset{\on{nv}}\to \Sph_\cG^{\on{spec}} \overset{\Sat^{-1}}\to \Sph_G.$$", Y6)
insert("before", r"\sssec{警告} \label{sss:curse duality}", Y7)

with io.open(P, "w", encoding="utf-8", newline="") as f:
    f.write(nl.join(lines))
print("yizhu:", nl.join(lines).count(r"\begin{yizhu}"))
