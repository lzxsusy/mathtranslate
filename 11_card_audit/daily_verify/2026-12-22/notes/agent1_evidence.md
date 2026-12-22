# agent1 证据与定位摘录（2026-12-22，n=1–5）

所有路径以真实仓库根 `D:\数译发布\gitee_shuyi` 为基准；下载的一手 PDF/TeX 放在 `C:\Users\admin\AppData\Local\Temp\dv_20261222_1\`（均在仓库外）。以下证据摘录均来自一手 PDF 文本层或作者 arXiv e-print TeX；PDF 文本层的换行/多余空格在 JSON 中按空白归一，未改字、未改符号。


## 1 geoq/concept/quantization-condition — issue (major)

- 一手源：Si Li, *Quantum Mechanics and Geometry*, preliminary draft Dec 2025, 338 pp. 作者官网 PDF：https://sili-math.github.io/notes/Quantum_Mechanics_and_Geometry.pdf （官方 Books/Notes 页链接；下载文件 `SiLi_QM_Geometry.pdf`）。

- 页码口径：本段 PDF 页 = 印刷页 + 1。`pdftotext -f 287 -l 287` 页脚 286；`-f 288 -l 288` 页脚 287。Definition 5.4.3 在 PDF p.288；Example 5.4.5 同页。

- 定位命令：`pdftotext -f 287 -l 288 -layout SiLi_QM_Geometry.pdf -`；原始文本层 `pdftotext -f 288 -l 288 -raw ...`。

- issue `pitfalls[0]` 证据（PDF p.288 = 印刷 p.287，raw text lines 41–43）：
```text
dω = 4πA.
Thus (M, ω) is quantizable ⇐⇒ A ∈ h̄
2 Z.
```

  解释：4πA/(2π)=2A∈Z ⇒ A∈½Z；不是 A∈Z。正确条件 A∈(ħ/2)Z 见同一页最后一句 raw 文本。

- 通过要点：PDF p.287（印刷 p.286）证 `[i/(2π)F∇]=c₁(L)` 及 `(1/(2πħ))[ω]` 整性；p.288 Definition 5.4.3 / Example 5.4.4 / 5.4.5；中译 `08_source_code/SY07-03_量子力学与几何/源码/chunks/ch05b.tex:951-1007` 与该三段逐一对应。


## 2 ggl31/concept/spectral-cover-prym — issue (major)

- 一手源：arXiv:math/0205236v1（Hausel–Thaddeus, *Mirror symmetry, Langlands duality, and the Hitchin system*），本地 PDF `D:\数译发布\langlands_src\hausel-thaddeus-mirror-symmetry-hitchin-math-0205236.pdf`（pdfinfo title = arXiv:math/0205236v1，31 页）。PDF 页=印刷页（p.8 页脚 8，p.9 页脚 9）。

- 定位命令：`pdftotext -f 8 -l 8 -layout <pdf> -`；`pdftotext -f 9 -l 9 -layout <pdf> -`。

- issue `pitfalls[0]` 证据（p.8 §2 SL_r bullet，空白归一）：
```text
When G = SLr , it is P d = Nm−1 (O(dc)), the generalized Prym variety.
This is a P 0 -torsor over U .
```

  原文把 P^d 定义为完整逆像 `Nm^{-1}(O(dc))` 并称其为 P^0-torsor；没有“P^d 只取一个相关分支”的限定。卡 definition 同此，pitfall 与之冲突。

- 通过要点：p.8 式(2.1)、三 bullets（J̃^d=Pic^d C̃；P^d=Nm^{-1}(O(dc))；P̂^d=P^d/Γ）、Lemma 2.2 及证明首句；p.9 开头 “We will work over U , the Zariski open set in the range of the Hitchin map µ where the spectral cover C̃ is smooth.” 三条 source quote 的全部依据。


## 3 grassmann/concept/slope-of-effective-divisor — issue (3: major + minor + minor)

- 一手源 1（正式出版）：*Grassmannians, Moduli Spaces and Vector Bundles*, Clay Mathematics Proceedings 14, AMS/Clay (2011)，官方开放全书 PDF https://www.claymath.org/wp-content/uploads/2022/03/cmip014c.pdf （Clay 官方资源页 https://www.claymath.org/resource/grassmannians-moduli-spaces-and-vector-bundles/ 的链接；下载文件 `clay14.pdf`）。本 ch2 = M. Aprodu–G. Farkas, *Koszul cohomology and applications to moduli*, pp.25–50。

- 页码口径：英文 PDF 页 = 印刷页 + 9。PDF p.36 页眉 27、p.37 页眉 28、p.43 页眉 34。

- 一手源 2（作者稿）：arXiv:0811.3117 PDF（下载文件 `aprodu_farkas_0811.3117.pdf`，26 页）及 arXiv e-print（gzip 单 TeX，解压为 `gaits_...`/`aprodu_0811.3117.tex`）。

- issue `theorems[0].statement` 证据（arXiv e-print TeX，Theorem 3.1 环境原文）：
```tex
For integers $g, r$ and $d$ such that $\rho(g, r, d)=-1$, the locus $\cM_{g, d}^r$ is an irreducible divisor on $\cM_g$. The class of its compactification $\mm_{g, d}^r$ inside $\mm_g$ is given by the following formula:
```

  同页官方 PDF p.43 版（pdftotext -layout）：“Theorem 3.1. … the locus M^r_{g,d} is an irreducible divisor on M_g. The class of its compactification M^r_{g,d} inside M_g is given by the following formula: … ∈ Pic(M_g).”（上下标在文本层折行）。原文的类公式对象是 compactification（带 overline）。

- issue `theorems[0].source` 证据（官方 PDF p.43 = 印刷 p.34）：
```text
One has the following more precise statement due to Eisenbud and Harris [EH89]:
```

  arXiv TeX 同句：`One has the following more precise statement due to Eisenbud and Harris\n\cite{EH89}:`；中文归档 TeX 第 391 行：“人们有如下归功于 Eisenbud 与 Harris \cite{ch02:EH89} 的更精确陈述”。

- issue `sources[1].anchor` 证据（中文归档源 `Grassmannians-Chinese-LaTeX.zip!chapters/ch02.tex` 第 85 行）：
```tex
\footnotetext{译注：原书此处印作 $[C] \in \mathcal{M}_g$，结合下标 $\mathcal{K}_{10}$ 与紧接下句 $[C] \in \mathcal{M}_{10}$，应为 $[C] \in \mathcal{M}_{10}$。}
```

  该行是译者脚注。K10 定义在 83 行、乘法映射在 86–90 行、结论 `s(\overline{\mathcal K}_{10})=7<78/11` 在第 90 行。归档 zip：`D:\C-Offload\Users\admin\xwechat_files\wxid_x0ix6rgox7aq22_4797\msg\file\2026-11\Grassmannians-Chinese-LaTeX.zip`；发布仓的 `08_source_code/GRASSMANN-精读...` 按 README 第 68 行左右不收录中译源，`D:\moved\Downloads\Grassmannians-精读` 工作目录已空。

- 通过要点：官方 PDF p.36（印刷 27）斜率定义/猜想 inf/等号合数条件；p.37（印刷 28）K10 定义、W^4_12、Sym² 映射、K_{0,2}、s(K10)=7<78/11；p.43（印刷 34）Theorem 3.1 的系数 `(g+3)λ−(g+1)/6 δ0−Σ i(g−i)δi` 与后文 `s(M^r)=6+12/(g+1)`。中文源归档 lines77–90、391–404 与英文一致。中文 PDF 未在发布仓或临时归档中找到，pages_zh=32/33 未独立栅格化复核。


## 4 sy0255/concept/hecke-eigensheaf — issue (major)

- 一手源：arXiv:1302.2506v3（Dennis Gaitsgory, *Outline of the proof of the geometric Langlands conjecture for GL(2)*），ASTÉRISQUE 370 (2015) 对应作者稿。下载 `gaitsgory_1302.2506v3.pdf`（96 页，PDF 页=印刷页：p.29/30/31 页眉 29/30/31）；e-print 是 gzip 单 TeX，解压 `gaits_1302.2506v3.tex`（约 291871 字符）。本地工作副本：`D:\数译发布\wt_sy0255\08_source_code\SY02-55_几何Langlands猜想GL2证明纲要\工程文件\work\src\pdfpage\p029.txt` 等。

- 定位命令：`pdftotext -f 29 -l 31 -layout gaitsgory_1302.2506v3.pdf -`；TeX 中搜 `However, it is not clear` / `3.5.4`。

- issue `key_points[1]` 证据（arXiv e-print TeX §3.5.4 原文）：
```tex
However, it is not clear how to implement this idea in algebraic geometry, i.e., how to realize such a 
groupoid as a prestack. Instead we use a certain surrogate, whose idea
is explained in \secref{ss:idea of groupoid}. Here we will just mention that it relies on the phenomenon of 
\emph{strong approximation} for the group $N$. 

\sssec{Whittaker category via the affine Grassmannian}

One could also approach the definition of $\Whit(G)$ slightly differently (and the same applies to 
the degenerate, extended and parabolic versions). Namely, instead of the prestack $\CQ_G$, we can realize our category as a full
subcategory of $\Dmod(\Gr_{G,\Ran(X)})$, where $\Gr_{G,\Ran(X)}$ is the
Ran version of the affine Grassmannian. The point is that $\CQ_G$ is isomorphic to the quotient of $\Gr_{G,\Ran(X)}$
by the action of the group-prestack $\bMaps(X,N)^{\on{gen}}$ of generically defined maps $X\to N$. 

\medskip

This way of realizing
$\CQ_G$ gives rise to a more straightforward way of imposing the equivariance condition needed for the definition
of $\Whit(G)$. \footnote{The price that one has to pay if one uses only this approach in the case of
the parabolic category $\on{I}(G,P)$ is that the definition of the functors of \emph{enhanced Eisenstein series} and 
\emph{constant term} becomes more cumbersome.}  

\medskip

In any 
case, having this other approach to $\Whit(G)$ (and its degenerate, extended and parabolic versions) is necessary in order
to prove its description in spectral terms. 

\sssec{Spectral description of the Whittaker category}  \hfill

\medskip

The spectral description of $\Whit(G)$, given by Quasi-Theorem \ref{t:Cass Shal}, says that it is equivalent to the \emph{unital} version
of the category $\Rep(\cG)_{\Ran(X)}$, denoted $\Rep(\cG)^{\on{unital}}_{\Ran(X)}$. 
This is the first of the quasi-theorems in this paper, and it is expected to follow rather easily from the already known results. 

\medskip

We note that Quasi-Theorem \ref{t:Cass Shal} 
is a geometric version of the Casselman-Shalika formula that describes the unramified Whittaker model in terms of
Satake parameters. 

\ssec{The parabolic category}

In \secref{s:parabolic} we discuss the parabolic category, denoted $\on{I}(G,P)$, for a given parabolic subgroup
$P\subset G$ with Levi quotient $M$. 

\sssec{The idea of the parabolic category}

In terms of the function-theoretic analogy, the category $\on{I}(G,P)$ corresponds to the space of functions on the double quotient
$$M(K)\cdot N(P)(\BA)\backslash G(\BA)/G(\BO).$$

The actual defintion of $\on{I}(G,P)$ uses the prestack $\Bun_G^{P\on{-gen}}$ of $G$-bundles equipped with a generic
reduction to $P$. We define $\on{I}(G,P)$ to be the category of D-modules on $\Bun_G^{P\on{-gen}}$ that are equivariant
with respect to the appropriately defined groupoid. The idea of this groupoid, denoted $\bNP$, is similar to that of 
$\bN$, mentioned in \secref{sss:idea Whit}. As in the case of $\Whit(G)$, we can alternatively define $\on{I}(G,P)$
using the Ran version of the affine Grassmannian. 

\medskip

The forgetful functor 
$$\on{I}(G,P)\to \Dmod(\Bun_G^{P\on{-gen}})$$
is actually fully faithful due to a unipotence property of the groupoid $\bNP$.

\medskip

We note that in addition to the prestack $\Bun_G^{P\on{-gen}}$, we have the usual algebraic stack $\Bun_P$ classifying 
$P$-bundles on $X$. There exists a naturally defined map
$$\imath_P:\Bun_P\to \Bun_G^{P\on{-gen}},$$
which defines a bijection at the level of $k$-points. We can think of $\Bun_G^{P\on{-gen}}$ as decomposed into locally
closed sub-prestacks, with $\Bun_P$ being the disjoint union of the strata. Accordingly, we have a conservative
restriction functor
$$\imath_P^\dagger:\Dmod(\Bun_G^{P\on{-gen}})\to \Dmod(\Bun_P),$$
and we can think of $\Dmod(\Bun_G^{P\on{-gen}})$ as glued from $\Dmod(\Bun_P)$ on the various connected components
of $\Bun_P$ in a highly non-trivial way. For the above restriction functor we have a commutative diagram
\begin{equation} \label{e:parabolic and naive}
\CD
\on{I}(G,P)   @>>>  \Dmod(\Bun_M) \\
@VVV    @VVV    \\
\Dmod(\Bun_G^{P\on{-gen}})   @>{\imath_P^\dagger}>>  \Dmod(\Bun_P),
\endCD
\end{equation}
with fully faithful vertical arrows, which is moreover a \emph{pull-back diagram}. Here the right vertical arrow is the functor of 
pull-back along the projection $\sfq_P:\Bun_P\to \Bun_M$; it is fully faithful, since the map $\sfq_P$ is smooth with contractible
fibers. 

\sssec{Eisenstein and constant term functors}

The category $\on{I}(G,P)$ is related to the category $\Dmod(\Bun_G)$ by a pair of adjoint functors
$$\Eis^{\on{enh}}_P:\on{I}(G,P)\rightleftarrows \Dmod(\Bun_G):\on{CT}^{\on{enh}}_P,$$
that we refer to as \emph{enhanced Eisenstein series and constant term} functors.

\medskip

These functors are closely related (but carry significantly more information) than the corresponding ``usual"
Eisenstein and constant term functors
$$\Eis_P:\on{I}(G,P)\rightleftarrows \Dmod(\Bun_G):\on{CT}_P,$$
defined by pull-push along the diagram
$$
\xy
(-15,0)*+{\Bun_G}="X";
(15,0)*+{\Bun_M.}="Y";
(0,15)*+{\Bun_P}="Z";
{\ar@{->}_{\sfp_P} "Z";"X"};
{\ar@{->}^{\sfq_P}  "Z";"Y"};
\endxy
$$

For example, the functor $\on{CT}_P$ is the composition of the functor $\on{CT}^{\on{enh}}_P$, followed by
the restriction functor (the top horizontal arrow in the diagram \eqref{e:parabolic and naive}).

\sssec{Parabolic category on the spectral side}

We now discuss the spectral counterpart of the above picture. For the ``usual" Eisenstein series functor, the picture
is what one would naively expect. We consider the diagram
$$
\xy
(-15,0)*+{\LocSys_\cG}="X";
(15,0)*+{\LocSys_\cM.}="Y";
(0,15)*+{\LocSys_\cP}="Z";
{\ar@{->}_{\sfp_{\cP,\on{spec}}} "Z";"X"};
{\ar@{->}^{\sfq_{\cP,\on{spec}}}  "Z";"Y"};
\endxy
$$
and the corresponding pull-push functor
$$\Eis_{\cP,\on{spec}}:\IndCoh_{\on{Nilp}^{\on{glob}}_\cM}(\LocSys_\cM)\to \IndCoh_{\on{Nilp}^{\on{glob}}_\cG}(\LocSys_\cG).$$

The geometric Langlands equivalence is supposed to make the following diagram commute:
$$
\CD
\IndCoh_{\on{Nilp}^{\on{glob}}_\cG}(\LocSys_\cG)  @>{\BL_G}>>  \Dmod(\Bun_G)  \\
@A{\Eis_{\cP,\on{spec}}}AA    @AA{\Eis_P}A   \\
\IndCoh_{\on{Nilp}^{\on{glob}}_\cM}(\LocSys_\cM)  @>{\BL_M}>>  \Dmod(\Bun_M), 
\endCD
$$
up to a twist by a (specific) line bundle on $\LocSys_\cM$.

\medskip

The situation with enhanced Eisenstein series is more involved and more interesting. First, we need to give a spectral
description of the category $\on{I}(G,P)$. As is natural to expect, for the latter we need to assume the validity of the
Langlands conjecture for the group $M$. 

\medskip

First, we consider the appropriate modification of $\QCoh(\LocSys_\cP)$ given by the singular support condition.
We denote the resulting category by $\IndCoh_{\on{Nilp}^{\on{glob}}_\cP}(\LocSys_\cP)$. Next, we consider the 
map 
$$\sfp_{\cP,\on{spec}}:\LocSys_\cP\to \LocSys_\cG,$$
and we consider the category of objects of $\IndCoh_{\on{Nilp}^{\on{glob}}_\cP}(\LocSys_\cP)$, endowed with a 
\emph{right action of vector fields on $\LocSys_\cP$ along the (derived) fibers of the map $\sfp_{\cP,\on{spec}}$.}
We denote this category by
$$\sF_\cP\mod(\IndCoh_{\on{Nilp}^{\on{glob}}_\cP}(\LocSys_\cP))$$
(the notation $\sF_\cP$ stands for the monad induced by the action of the vector fields mentioned above). 
We have a naturally defined functor, denoted, and given by pushforward:
$$\Eis^{\on{enh}}_{P,\on{spec}}:\sF_\cP\mod(\IndCoh_{\on{Nilp}^{\on{glob}}_\cP}(\LocSys_\cP))\to 
\IndCoh_{\on{Nilp}^{\on{glob}}_\cG}(\LocSys_\cG).$$

\sssec{Geometric Langlands equivalence for parabolic categories}  \hfill

\medskip

One of the central quasi-theorems in this paper, namely Quasi-Theorem \ref{t:principal series}, says that we have 
a canonically defined equivalence:
$$\BL_P:\sF_\cP\mod(\IndCoh_{\on{Nilp}^{\on{glob}}_\cP}(\LocSys_\cP))\to \on{I}(G,P).$$

\medskip

It is supposed to be related to the geometric Langlands equivalence for $G$ via the following 
commutative diagram
$$
\CD
\IndCoh_{\on{Nilp}^{\on{glob}}_\cG}(\LocSys_\cG)  @>{\BL_G}>>  \Dmod(\Bun_G)  \\
@A{\Eis^{\on{enh}}_{\cP,\on{spec}}}AA    @AA{\Eis^{\on{enh}}_P}A   \\
\sF_\cP\mod(\IndCoh_{\on{Nilp}^{\on{glob}}_\cP}(\LocSys_\cP))  @>{\BL_P}>>  \on{I}(G,P).
\endCD
$$

\ssec{Degenerate and extended Whittaker categories}

\sssec{}

\secref{s:deg Whit} deals with the degenerate Whittaker category, denoted $\Whit(G,P)$, and 
\secref{s:ext Whit} with the extended Whittaker category, denoted $\Whit^{\on{ext}}(G,G)$. The function-theoretic
analogues of these categories were explained in \secref{sss:explain ext Whit}.

\medskip

The relevance of the categories $\Whit(G,P)$ (as $P$ runs through the set of conjugacy classes
of parabolics) is that they constitute buliding blocks of the category $\Whit^{\on{ext}}(G,G)$. The 
category $\Whit^{\on{ext}}(G,G)$ plays a crucial role, being the recipient of the functor
$$\on{coeff}(G,G)^{\on{ext}}:\Dmod(\Bun_G)\to \Whit^{\on{ext}}(G,G).$$

As was mentioned earlier, a crucial conjecture (which is a quasi-theorem for $GL_n$) says that 
the functor $\on{coeff}(G,G)^{\on{ext}}$ is fully faithful. This statement is at the heart of our 
approach to proving the geometric Langlands equivalence.

\medskip

We omit a detailed discussion of the contents of these two sections
as the ideas involved essentially combine those from Sects. \ref{s:Whit} and \ref{s:parabolic}, except 
for the following:

\medskip

Recall the set $\fch(K)$ mentioned in \secref{sss:explain ext Whit}. The definition as given in {\it loc.cit.}
is correct only when $G$ has a connected center. In general, the definition needs to be modified,
see \secref{ss:ch}, and involves a certain canonically defined toric variety acted on by $T$, such
that the stabilizer of each point is the \emph {connected} center of the corresponding Levi subgroup.

\sssec{}

The goal of \secref{s:gluing} is to provide a spectral description of the category $\Whit^{\on{ext}}(G,G)$.
As was explained in \secref{ss:strategy}, this is another crucial step in our approach to proving the
geometric Langlands conjecture. 

\medskip

First, we recall the general pattern of gluing of DG categories, mimicking the procedure of describing
the category of sheaves on a topological space from the knowledge of the corresponding categories
on strata of a given stratification.

\medskip

We observe that, more or less tautologically, the category $\Whit^{\on{ext}}(G,G)$ is glued from the
categories $\Whit(G,P)$. 

\medskip

Next, we explicitly construct the glued category on the spectral side, by taking as building blocks the
categories  
$$\sF_\cP\mod(\QCoh(\LocSys_\cP)).$$

We now arrive at a crucial assertion, Quasi-Theorem \ref{t:glued equiv} that says that the glued category
on the spectral side embeds fully faithfully into $\Whit^{\on{ext}}(G,G)$. 

\medskip

So far, this Quasi-Theorem has
been verified in a particular case (assuming Quasi-Theorem \ref{t:principal series} for $P=B$),
when we want to glue the open stratum (corresponding to $P=G$)
to the closed stratum (corresponding to $P=B$); this case, however, suffices for the group $G=GL_2$. 
The proof of Quasi-Theorem \ref{t:glued equiv} in the above case is a rather illuminating explicit calculation,
which we unfortunately have to omit for reasons of length of this paper. 

\ssec{Kac-Moody localization}

\sssec{}

\secref{s:opers} deals with a construction of objects of $\Dmod(\Bun_G)$ of a nature totally different from
one discussed in Sects. \ref{s:Whit}-\ref{s:gluing}.  

\medskip

The previous sections approach D-modules on $\Bun_G$
geometrically, i.e., by considering various spaces that map to $\Bun_G$ and appying functors of direct
and inverse image. In particular, these constructions make sense not just in the category of D-modules,
but also in that of $\ell$-adic sheaves (modulo the technical issue of the existence of the formalism of $\ell$-adic 
sheaves as a functor of $\infty$-categories).

\medskip

By contrast,  in \secref{s:opers} we construct D-modules on $\Bun_G$ ``by generators and relations." In particular,
we (implicitly) use the forgetful functor $\Dmod(\Bun_G)\to \QCoh(\Bun_G)$ (or, rather, its left adjoint). 
More precisely, the construction that
we use is that of \emph{localization} of modules over the Kac-Moody algebra (at a given level).

\medskip

This construction is needed in order to create the commutative diagram \eqref{e:pentagon}, which is another
crucial ingredient in the proof of the geometric Langands conjecture. 

\sssec{}

Historically, the pattern of localization originated form \cite{BB}. In \cite{BD2} it was extended to the following
situation: if we have a group $H$ acting on a scheme $Y$, and $H'\subset H$ is a subgroup, then we have
a canonical functor of localization
$$(\fh,H')\mod\to \Dmod(H'\backslash Y),$$
where $(\fh,H')\mod$ is the DG category of $H'$-equivariant objects in the DG category $\fh\mod$ 
of $\fh$-modules (also known as the DG category of modules over the Harish-Chandra pair $(\fh,H')$).

\medskip

If one looks at what this construction does in down-to-earth terms, it associates to a $(\fh,H')$-module
a certain quotient of the free D-module, where relations are given by the action of vector fields in $Y$
induced by the action of elements of $\fh$. 

\sssec{}

In \cite{BD2}, this construction was applied to $H$ being the (critical central extension of the) loop group ind-scheme
$\fL(G)=G\ppart$, and $H'$ being the group of arcs $\fL^+(G):=G\qqart$. The corresponding category of
Harish-Chandra modules is denoted $\on{KL}(G,\on{crit})$. 
\footnote{``KL" stands for Kazhdan-Lusztig, who were the first to systematically study this category in the 
negative level case.}

\medskip

The scheme $Y$ in question is
$\Bun_{G,x}$, the moduli space of $G$-bundles on $X$ with a full level structure at a point $x$. Here we
think of $k\qqart$ as the completed local ring of $X$ at $x$. 
We do not review this construction in this paper, but rather refer the reader to \cite{BD2}; we should note, however, 
that modern technology allows to rewrite this construction in a more concise way.

\medskip

In fact, we need an extension of the above construction to the situation, when instead of a fixed point $x\in X$
we have a finite number of points that are allowed to move along $X$. Ultimately, we obtain a functor
$$\on{Loc}_{G,\Ran(X)}:\on{KL}(G,\on{crit})_{\Ran(X)}\to \Dmod(\Bun_G).$$

A  crucial property of the functor $\on{Loc}_G$ is that ``almost all D-modules on $\Bun_G$ lie in its essential image."
The word \emph{almost} is important here. We refer the reader to \propref{p:loc surj} for a precise formulation.

\medskip

We also remark that the functor $\on{Loc}_G$ should be thought of as a \emph{quantum} case of the functor
$$\on{Loc}_{G,\on{spec}}:\Rep(G)_{\Ran(X)}\to \QCoh(\LocSys_G),$$
mentioned earlier. In fact, the two are the special cases of a family whose intermediate values correspond
to the situation of quantum geometric Langlands. 

\sssec{}

In the rest of \secref{s:opers} we review the connection between the category $\on{KL}(G,\on{crit})_{\Ran(X)}$
and the scheme of \emph{local opers}. The key input is a generalization of the result of \cite{BD2} that relates the 
functor $\on{Loc}_G$ to the scheme of \emph{global opers}. All of this is needed in order to form the diagram 
\eqref{e:pentagon}. 

\sssec{}

Finally, in \secref{s:proof}, we assemble the ingredients developed in the previous sections in order to
prove the geometric Langlands conjecture, modulo Conjectures \ref{c:Whit ext ff} and \ref{c:Op gen},
and the Quasi-Theorems.

\medskip

The proof proceeds along the lines indicated in \secref{ss:strategy}, modulo the fact that the last step of the proof,
namely, one described in \secref{sss:comparing images}, is a bit of an oversimplification. For the actual proof,
we break the category $\Dmod(\Bun_G)$ into ``cuspidal" and "Eisenstein" parts, and deal with each separately.  

\section{The theory of singular support}  \label{s:sing supp}

\ssec{Derived locally complete intersections}

The contents of this subsection are a brief review of \cite[Sect. 2]{AG}. We refer the reader to {\it loc.cit.}
for the proofs. 

\medskip

We remind that throughout the paper we will be working with an algebraically closed field $k$ of characteristic $0$. 

\sssec{}

The theory of singular support for coherent sheaves makes substantial use of
derived algebraic geometry. We cannot afford to make a thorough review here,
but let us mention the following few facts, which is all we will need for this paper:

\medskip

\noindent(1) Let $A$ be a CDGA (commutative differential graded algebra) over
$k$, which lives in cohomological degrees $\leq 0$. To $A$ one attaches
the affine DG scheme $\Spec(A)$. If $A\to A'$ is a quasi-isomorphism, then
the corresponding map $\Spec(A')\to \Spec(A)$ is, by definition, an isomorphism
of DG schemes. The underlying topological space of $\Spec(A)$
is the same as that of the classical scheme $\Spec(H^0(A))$. The basic affine
opens of $\Spec(A)$ are of the form $\Spec(A_f)$, where $f\in H^0(A)$
(more generally, it makes sense to take localizations of $A$ with respect to multiplicative
subsets of $H^0(A)$). 

\medskip

\noindent(1') Arbitrary DG schemes are glued from affines in the same sense
as in classical algebraic geometry. 

\medskip

\noindent(2) There exists a fully faithful functor $\Sch\to \dgSch$ from
classical schemes to derived schemes. This functor admits a right adjoint,
which we will refer to as \emph{taking the underlying classical scheme}
and denote by $Y\mapsto {}^{cl}Y$. 
For affine DG schemes the latter functor corresponds to sending $A$ to
$H^0(A)$. In general, it is convenient to have the following analogy in mind
``classical schemes to derived schemes are what reduced classical schemes
are to all schemes."

\medskip

\noindent(3) The DG category of quasi-coherent sheaves on a DG scheme is defined 
so that $$\QCoh(\Spec(A))=A\mod,$$
the latter being the DG category of all $A$-modules 
(i.e., no finiteness assumptions). 

\medskip

\noindent(4) The category of DG schemes admits fiber products: for 
$\Spec(A_1)\to \Spec(A)\leftarrow \Spec(A_2)$, we have
$$\Spec(A_1)\underset{\Spec(A)}\times \Spec(A_2)=\Spec(A_1\underset{A}\otimes A_2),$$
where the tensor product $A_1\underset{A}\otimes A_2$ is understood in the derived sense
(in particular, $A_1\underset{A}\otimes A_2$ may be derived even if $A$, $A_1$ and $A_2$
are classical). 

\medskip

\noindent(4') A basic non-trivial example of a DG scheme is 
$$\on{pt}\underset{V}\times \on{pt},$$
where $V$ is a finite-dimensional vector space (considered as a scheme). The above DG scheme is by definition
$\Spec(\on{Sym}(V^*[1]))$.  Here $\on{pt}:=\Spec(k)$. 

\medskip

\noindent(5) Let 
$$
\CD
Y'_1  @>{g_1}>>  Y_1 \\
@V{f'}VV   @VV{f}V  \\
Y'_2  @>{g_2}>>  Y_2
\endCD
$$
be a Cartesian square of DG schemes with the vertical morphisms quasi-compact
and quasi-separated. Then the base change natural transformation
$$g_2^*\circ f_*\to f'_*\circ g_1^*$$
is an isomorphism. (Note that the corresponding fact is \emph{false} in classical
algebraic geometry: i.e., even if $Y_1$, $Y_2$ and $Y'_2$ are classical, we
need to understand $Y'_1$ is the derived sense.)

\medskip

\noindent(6) One word of warning is necessary: the category $\dgSch$ is not an ordinary
category, but an $\infty$-category, i.e., maps between objects no longer form sets,
but rather $\infty$-groupoids (in the various models of the theory of $\infty$-categories
the latter can be realized as simplicial sets, topological spaces, etc.).

\sssec{}

We shall now define what it means for a DG scheme $Y$ to be a \emph{derived locally complete intersection},
a.k.a. \emph{quasi-smooth}. 

\medskip

The condition is Zariski-local, so we can assume that $Y$ is affine. 

\begin{defn}
We shall say that $Y$ is quasi-smooth if it can be realized as a derived fiber product
\begin{equation} \label{e:q-smooth as fiber product}
\CD
Y @>>>  \CU  \\
@VVV   @VV{f}V   \\
\on{pt}  @>{v}>>  \CV,
\endCD
\end{equation}
where $\CU$ and $\CV$ are smooth classical schemes. 
\end{defn}

More invariantly, one can phrase this definition as follows:

\begin{defn} A DG scheme $Y$ is quasi-smooth if 
it is locally \emph{almost of finite type}\footnote{This means that the underlying classical scheme $^{cl}Y$
is locally of finite type over $k$, and the cohomology sheaves $H^i(\CO_Y)$ are finitely generated over
$H^0(\CO_Y)=\CO_{^{cl}\!Y}$.} and for each $k$-point $y\in Y$, the derived cotangent space
$T^*_y(Y)$ has cohomologies only in degrees $0$ and $-1$. 
\end{defn}

In fact, for $Y$ written as in \eqref{e:q-smooth as fiber product}, the derived cotangent space at $y\in Y$
is canonically isomorphic to the complex
$$T^*_{f(y)}(\CV)\to T^*_y(\CU).$$

\sssec{}

It follows easily from the definitions that a classical scheme which is a locally complete intersection in the
classical sense is such in the derived sense, i.e., quasi-smooth as a derived scheme. 

\ssec{The $\Sing$ space of a quasi-smooth scheme}

\sssec{}

Let $Y$ be a quasi-smooth derived scheme. We are going to attach to it a classical scheme
$\Sing(Y)$ that measures the extent to which $Y$ fails to be smooth.

\medskip

Suppose that $Y$ is locally written as a fiber product \eqref{e:q-smooth as fiber product}. 
Consider the vector bundles $T^*(\CU)|_{^{cl}Y}$ and $T^*(\CV)|_{^{cl}Y}$, considered as 
schemes over $^{cl}Y$. 

\medskip

The differential of $f$ defines a map of classical schemes 
\begin{equation} \label{e:co-differential}
T^*(\CV)|_{^{cl}Y}\to T^*(\CU)|_{^{cl}Y}.
\end{equation}

\medskip

We let $\Sing(Y)$ be the pre-image under the map \eqref{e:co-differential} of the 
zero-section $^{cl}Y\to T^*(\CU)|_{^{cl}Y}$.

\medskip

The scheme $\Sing(Y)$ carries a natural action of the group $\BG_m$ inherited
from one on $T^*(\CV)|_{^{cl}Y}$. 

\sssec{}

Explicitly, one can describe $k$-points if $\Sing(Y)$ as follows. These are pairs 
$(y,\xi)$, where $y$ is a $k$-point of $Y$, and $\xi$ is an element in
$$\on{ker}\left(df:T^*_{v}(\CV)\to T^*_y(\CU)\right).$$

In particular, $f$ is smooth (which is equivalent to $Y$ being a smooth classical scheme) 
if and only if the projection $\Sing(Y)\to Y$ is an isomorphism, i.e., if $\Sing(Y)$ 
consists of the zero-section. 

\sssec{}   \label{sss:Sing via cotang}

More invariantly, one can think of $\xi$ as an element in the vector space
$$H^{-1}(T^*_y(Y)).$$

This implies that  $\Sing(Y)$ is well-defined in the sense that it is independent 
of the presentation of $Y$ as a fiber product as in \eqref{e:q-smooth as fiber product}. 
In particular, we can define $\Sing(Y)$ for $Y$ not necessarily affine.

\ssec{Cohomological operations}

\sssec{}

Let $Y$ be a quasi-smooth DG scheme written as  in \eqref{e:q-smooth as fiber product}. 
Let us denote by $V$ the tangent space of $\CV$ at the point $v$, and let $V^*$ be its
dual, i.e., the cotangent space. 

\medskip

We claim that for every $\CF\in \QCoh(Y)$ there is a canonically define map
of graded algebras
\begin{equation} \label{e:map of exts}
\on{Sym}(V)\to \underset{i}\oplus\, \Hom_{\QCoh(Y)}(\CF,\CF[i]),
\end{equation}
where we set $\on{deg}(V)=2$. 

\medskip

We shall define \eqref{e:map of exts} in the framework of the following geometric construction.

\sssec{}

First, we consider the derived fiber product
$$\on{pt}\underset{\CV}\times \on{pt}.$$

This is a groupoid over $\on{pt}$, i.e., a derived group-scheme (a group object in the category
of derived schemes). 

\medskip

In particular, the category
$$\QCoh(\on{pt}\underset{\CV}\times \on{pt})$$
acquires a monoidal structure given by convolution.

\medskip

The unit in this category is $k_{\on{pt}}$, the direct image of $k\in \QCoh(\on{pt})$ 
under the diagonal morphism
$$\on{pt}\to \on{pt}\underset{\CV}\times \on{pt}.$$

\sssec{}

We claim that the derived group-scheme $\on{pt}\underset{\CV}\times \on{pt}$ canonically acts
on $Y$. This follows from the next diagram
$$
\xy
(-25,0)*+{Y}="X";
(25,0)*+{Y}="Y";
(0,15)*+{Y\underset{\CU}\times Y}="Z";
(-25,-20)*+{\on{pt}}="X_1";
(25,-20)*+{\on{pt}.}="Y_1";
(0,-5)*+{\on{pt}\underset{\CV}\times \on{pt}}="Z_1";
{\ar@{->}"Z";"X"};
{\ar@{->}"Z";"Y"};
{\ar@{->}"Z_1";"X_1"};
{\ar@{->}"Z_1";"Y_1"};
{\ar@{->}"Z";"Z_1"};
{\ar@{->}"X";"X_1"};
{\ar@{->}"Y";"Y_1"};
\endxy
$$
in which both squares are Cartesian. 

\sssec{}

In particular, we obtain that the category $\QCoh(Y)$ acquires an action of the 
monoidal category $\QCoh(\on{pt}\underset{\CV}\times \on{pt})$.

\medskip

Hence, every $\CF\in \QCoh(Y)$ acquires an action of the algebra of the endomorphisms of the unit
object of $\QCoh(\on{pt}\underset{\CV}\times \on{pt})$, i.e., 
we have a canonical map of graded algebras
$$\underset{i}\oplus\, \Hom_{\QCoh(\on{pt}\underset{\CV}\times \on{pt})}(k_{\on{pt}},k_{\on{pt}}[i])\to 
\underset{i}\oplus\, \Hom_{}(\CF,\CF[i]).$$
 
\sssec{}

Finally, to construct the map \eqref{e:map of exts} we notice we have a canonical isomorphism
of graded algebras
$$\on{Sym}(V)\to \underset{i}\oplus\, \Hom_{\QCoh(\on{pt}\underset{\CV}\times \on{pt})}(k_{\on{pt}},k_{\on{pt}}[i]).$$

\ssec{The singular support of a coherent sheaf}

The material of this subsection corresponds the approach to singular support in \cite[Sects. 5.3]{AG}. We refer
the reader to {\it loc.cit.} for the proofs of the statements quoted here. 

\sssec{}

We continue to assume that $Y$ is a quasi-smooth DG shceme written as  \eqref{e:q-smooth as fiber product}. 
Note that by construction, $\Sing(Y)$ is a conical Zariski-closed (=$\BG_m$-invariant) closed subset in
$^{cl}Y\times V^*$. 

\medskip

From \eqref{e:map of exts}, we obtain that for $\CF\in \QCoh(Y)$ we have a map of graded commutative algebras
\begin{equation} \label{e:map from extended Hoch}
\Gamma({}^{cl}Y\times V^*,\CO_{^{cl}Y\times V^*})\simeq 
\Gamma(Y,\CO_{^{cl}Y})\otimes \on{Sym}(V)\to  \underset{i}\oplus\, \Hom_{\QCoh(Y)}(\CF,\CF[i]).
\end{equation}

\medskip

We have the following assertion: 

\begin{lem} \label{l:sing supp matters}
Let $f\in  \Gamma({}^{cl}Y\times V^*,\CO_{^{cl}Y\times V^*})$ be a homogeneous element
that vanishes when restricted to $\Sing(Y)$. Then some power of $f$ belongs to the kernel
of the map \eqref{e:map from extended Hoch}.
\end{lem}

The above lemma allows to define the notion of singular support of coherent sheaves. 

\sssec{}

Let $\Coh(Y)\subset \QCoh(Y)$ be the full subcategory that consists of \emph{coherent} sheaves. I.e.,
these are objects that have only finitely many non-zero cohomologies, and such that each cohomology
is finitely generated over $\CO_{^{cl}Y}$.

\medskip

\begin{defn}  \label{defn:sing supp}
The singular support of $\CF\in \Coh(Y)$ is the conical 
Zariski-closed subset $$\on{sing.supp.}(\CF)\subset {}^{cl}Y\times V^*,$$ corresponding to the ideal,
given by the kernel of the map \eqref{e:map from extended Hoch}.
\end{defn} 

Note that by \lemref{l:sing supp matters}, we automatically have
$$\on{sing.supp.}(\CF)\subset \Sing(Y),$$
as Zariski-closed subsets of $^{cl}Y\times V^*$.

\sssec{}

Dually, given a conical Zarsiki-closed subset $\CN\subset \Sing(Y)$, we let
$$\Coh_{\CN}(Y)\subset \Coh(Y)$$
be the full subcategory, consisting of objects whose singular support is contained 
in $\CN$.

\medskip

By definition, for $\CF\in \Coh(Y)$, we have $\CF\in \Coh_{\CN}(Y)$ if and only if for every
homogeneous element $f\in \Gamma({}^{cl}Y\times V^*,\CO_{^{cl}Y\times V^*})$ such that
$f|_{\CN}=0$, some power of $f$ lies in the kernel of \eqref{e:map from extended Hoch}.

\sssec{}

We have the following assertion:

\begin{prop}
For $\CF\in \Coh(Y)$, the subset $\on{sing.supp.}(\CF)\subset \Sing(Y)$ is independent 
of the choice of presentation of $Y$ as in \eqref{e:q-smooth as fiber product}. 
\end{prop}

Thus, the notion of singular support of an object of $\Coh(Y)$ and the category 
$\Coh_{\CN}(Y)$ make sense for any quasi-smooth DG scheme (not necessarily affine).

\medskip

In addition, we have:

\begin{prop}  \label{p:perfect}
For $\CF\in \Coh(Y)$, its singular support is the zero-section $\{0\}\subset \Sing(Y)$
if and only if $\CF$ is \emph{perfect}.
\end{prop}

\ssec{Ind-coherent sheaves}

The material in this subsection is a summary of \cite[Sect. 1]{Ga3}.

\sssec{}  

Let $Y$ be a quasi-compact DG scheme almost of finite type. We consider the DG category $\IndCoh(Y)$ to be
the ind-completion of $\Coh(Y)$.

\medskip

I.e., this is a cocomplete DG category, equipped with a functor $\Coh(Y)\to \IndCoh(Y)$,
which is universal in the following sense: for a cocomplete DG category $\bC$, a functor 
$$\Coh(Y)\to \bC$$ uniquely extends to a \emph{continuous} functor 
$\IndCoh(Y)\to \bC$. 

\medskip

One shows that the functor $\Coh(Y)\to \IndCoh(Y)$ is fully faithful and that its essential image
compactly generates $\IndCoh(Y)$.

\medskip

By the universal property of $\IndCoh(Y)$, the tautological embedding $\Coh(Y)\hookrightarrow \QCoh(Y)$
canonically extends to a continuous functor
\begin{equation} \label{e:functor Psi}
\Psi_Y:\IndCoh(Y)\to \QCoh(Y). 
\end{equation}
Note however, that the functor \eqref{e:functor Psi} is \emph{no longer} fully faithful.

\medskip

Another crucial piece of structure on $\IndCoh(Y)$ is that we have a canonical action of
$\QCoh(Y)$, regarded as a monoidal category, on $\IndCoh(Y)$. It is obtained by ind-extending
the action of $\QCoh(Y)^{\on{perf}}$ on $\Coh(Y)$ be tensor products. 

\sssec{}

Suppose now that $Y$ is eventually coconnective, which means that its structure
sheaf has finitely many non-zero cohomologies. For example, any quasi-smooth DG
scheme has this property.

\medskip

In this case we have an inclusion $\QCoh(Y)^{\on{perf}}\subset \Coh(Y)$ as full subcategories
of $\QCoh(Y)$. 

\medskip

By the functoriality of the construction of forming the ind-completion, we have a naturally
defined functor
\begin{equation} \label{e:pre functor Xi}
\on{Ind}(\QCoh(Y)^{\on{perf}})\to \IndCoh(Y).
\end{equation}

Note, however, that by the Thomason-Trobaugh theorem (see, e.g., \cite{Ne}),
the natural functor
$$\on{Ind}(\QCoh(Y)^{\on{perf}})\to \QCoh(Y)$$
is an equivalence.

\medskip

Hence, from \eqref{e:pre functor Xi} we obtain a functor
\begin{equation} \label{e:functor Xi}
\Xi_Y:\QCoh(Y)\to \IndCoh(Y). 
\end{equation}

It follows from the construction, that the functor \eqref{e:functor Xi} is fully faithful
and provides a left adjoint of the functor \eqref{e:functor Psi}. 

\medskip

Thus, we obtain that $\QCoh(Y)$ is a \emph{co-localization} of $\IndCoh(Y)$. I.e., 
$\IndCoh(Y)$ is a ``refinenement" of $\QCoh(Y)$. 

\medskip

Of course, if $Y$ is a smooth classical scheme, there is no difference between  
$\QCoh(Y)^{\on{perf}}$ and $\Coh(Y)$, and the functors \eqref{e:functor Psi}
and \eqref{e:functor Xi} are mutually inverse equivalences. 

\ssec{Ind-coherent sheaves with prescribed support}

The material of this subsection corresponds to \cite[Sect. 4.1-4.3]{AG}. 

\sssec{}  \label{sss:varying N}

Assume now that $Y$ is quasi-smooth. In a similar way to the definition of $\IndCoh(Y)$, 
starting from $\Coh_{\CN}(Y)$, we construct the category $\IndCoh_{\CN}(Y)$.

\medskip

As in the case of $\IndCoh(Y)$, we have a canonical monoidal action of $\QCoh(Y)$ 
on $\IndCoh_{\CN}(Y)$. 

\medskip

We recover all of $\IndCoh(Y)$ by setting $\CN=\Sing(Y)$. 

\sssec{}   \label{sss:varying N bis}

Note that by \propref{p:perfect}, for $\CN$ being the zero-section $\{0\}\subset Y$ we have
$$\Coh_{\{0\}}(Y)=\QCoh(Y)^{\on{perf}},$$ so
$$\IndCoh_{\{0\}}(Y)\simeq \on{Ind}(\QCoh(Y)^{\on{perf}})\simeq \QCoh(Y),$$
and we have tautologically defined fully faithful functors
$$\QCoh(Y)\simeq \IndCoh_{\{0\}}(Y)\hookrightarrow \IndCoh_\CN(Y)\hookrightarrow \IndCoh(Y),$$
whose composition is the functor \eqref{e:functor Xi}. 

\medskip

We shall denote the above functor $\QCoh(Y)\to \IndCoh_\CN(Y)$ by $\Xi_{Y,\CN}$, and its right adjoint
(tautologically given by $\Psi_Y|_{\IndCoh_\CN(Y)}$) by $\Psi_{Y,\CN}$. 

\sssec{}

The category $\IndCoh_\CN(Y)$ will be the principal actor on the spectral side of the geometric
Langlands conjecture.

\ssec{$\QCoh$ and $\IndCoh$ on stacks}

This subsection makes a brief review of the material of \cite[Sects. 1.1, 1.2, 2.1 and 5.1]{QCoh} and \cite[Sects. 11]{Ga3} 
relevant for this paper. 

\sssec{}  \label{sss:prestack}

For later use we give the following definition. Let $\CY$ be a prestack, i.e., an arbitrary
functor
$$(\affdgSch)^{\on{op}}\to \inftygroup.$$

We define the category $\QCoh(\CY)$ as
$$\underset{S\to \CY}{\underset{\longleftarrow}{lim}}\, \QCoh(S),$$
where the inverse limit is taken over the category of affine DG schemes over $\CY$.

\medskip

I.e., informally, an object $\CF\in \IndCoh_\CN(\CY)$ is an assignment for every map $S\to \CY$ of an object
$$\CF_S\in  \QCoh(S),$$
and for map $f:S_1\to S_2$ over $\CY$ of an isomorphism
$$f^*(\CF_{S_2})\simeq \CF_{S_1},$$
where these isomorphisms must be equipped with a data of homotopy-coherence for higher
order compositions. 

\medskip

For a map of prestacks $f:\CY_1\to \CY_2$ we have a tautologically defined functor 
$$f^*:\QCoh(\CY_2)\to \QCoh(\CY_1).$$

\medskip

If $f$ is schematic quasi-compact and quasi-separated 
(i.e., its base change by a DG scheme yields a quasi-compact and quasi-separated DG scheme), the functor $f^*$
admits a continuous right adjoint, denoted $f_*$. 

\sssec{}  \label{sss:classical prestacks}

A prestack $\CY$ is said to be \emph{classical} if in the category $\affdgSch_{/\CY}$
of affine DG schemes mapping to $\CY$ the full subcategory $\affSch_{/\CY}$ is cofinal. 
I.e., if any map $S\to \CY$, where $S\in \affdgSch$ can be factored as
$$S\to S'\to \CY,$$
where $S'$ is classical, and the category of such factorizations is \emph{contractible}.

\medskip

If $\CY$ is classical, then the category $\QCoh(\CY)$ can be recovered just from the
knowledge of $\QCoh(S)$ for classical schemes $S$ over $\CY$. Precisely,
the restriction functor
$$\QCoh(\CY):=\underset{S\in (\affdgSch_{/\CY})^{\on{op}}}{\underset{\longleftarrow}{lim}}\, \QCoh(S)\to
\underset{S\in (\affSch_{/\CY})^{\on{op}}}{\underset{\longleftarrow}{lim}}\, \QCoh(S)$$
is an equivalence. 

\sssec{}

Let now $\CY$ be a (derived) algebraic stack (see \cite[Sect. 1.1]{DrGa1} for our conventions regarding algebraic stacks).
In this case, one can rewrite the definition of $\QCoh(\CY)$ as follows:

\medskip

Instead of taking the limit over the category of all affine DG schemes over $\CY$, we can replace
it by a full subcategory 
$$(\affdgSch)_{/\CY,\on{smooth}},$$
where we restrict objects to those $y:S\to \CY$ for which the map $y$ is smooth,
and morphisms to those maps $f:S_1\to S_2$ over $\CY$ for which $f$ is smooth. 

\sssec{}  \label{sss:indcoh on stack}

Suppose that $\CY$ is a (derived) algebraic stack \emph{locally almost of finite type} (i.e., it admits a smooth atlas 
consisting of DG schemes that are almost of finite type). In this case one can define $\IndCoh(\CY)$
as
$$\underset{S\in ((\affdgSch)_{/\CY,\on{smooth}})^{\on{op}}}{\underset{\longleftarrow}{lim}}\, \IndCoh(\CY).$$

\medskip

Informally, an object $\CF\in \IndCoh(\CY)$ is an assignment for every smooth map $S\to \CY$ of an object
$$\CF_S\in  \IndCoh(S),$$
and for every smooth map $f:S_1\to S_2$ over $\CY$ of an isomorphism
$$f^*(\CF_{S_2})\simeq \CF_{S_1},$$
where these isomorphisms must be equipped with a data of homotopy-coherence for higher
order compositions. 

\sssec{}  \label{sss:! pull-back}

If $f:\CY_1\to \CY_2$ is a schematic quasi-compact map of algebraic DG stacks (both assumed 
locally almost of finite type), we have a naturally defined continuous pushforward functor
$$f^{\IndCoh}_*:\IndCoh(\CY_1)\to \IndCoh(\CY_2).$$

In addition, if $f$ is an \emph{arbitrary} map between algebraic DG stacks, there exists a well-defined functor
$$f^!:\IndCoh(\CY_2)\to \IndCoh(\CY_1).$$

\medskip

The functor $f^!$ is the \emph{right adjoint} of $f^{\IndCoh}_*$ if $f$ is schematic and proper, and is the 
\emph{left adjoint} of $f^{\IndCoh}_*$ if $f$ is an open embedding.

\medskip

The functors of pushforward and !-pull-back satisfy a base change property: for a Cartesian square
of algebraic DG stacks almost of finite type
$$
\CD
\CY'_1  @>{g_1}>>  \CY_1  \\
@V{f'}VV    @VV{f}V    \\
\CY'_2  @>{g_2}>>  \CY_2,
\endCD
$$
with the vertical maps being schematic and quasi-compact, 
there is a \emph{canonically defined} isomorphism of functors
\begin{equation} \label{e:base cange}
g_2^!\circ f^{\IndCoh}_*\simeq (f')^{\IndCoh}_*\circ g_1^!.
\end{equation}

Note, however, that unless $f$ is proper or open, there is a priori no map in either
direction in \eqref{e:base cange}.

\medskip

Finally, if $f$ is locally of finite Tor-dimension, we also have a functor
$$f^{\IndCoh,*}:\IndCoh(\CY_2)\to \IndCoh(\CY_1).$$
If $f$ is schematic and quasi-compact then $f^{\IndCoh,*}$ is the left-adjoint of $f^\IndCoh_*$. 
If $f$ is smooth (or more generally, Gorenstein), then the functors $f^!$ and $f^{\IndCoh,*}$
differ by a twist by the relative dualizing line bundle. 

\ssec{Singular support on algebraic stacks}

The material of this subsection corresponds to \cite[Sect. 8]{AG}.

\sssec{}

Let $\CY$ be a (derived) algebraic stack. We shall say that $\CY$ is quasi-smooth if for any DG scheme 
and a smooth map $Y\to \CY$, the DG scheme $Y$ is quasi-smooth. 

\medskip

Equivalently, $\CY$ is quasi-smooth if it admits a smooth atlas consisting of 
quasi-smooth DG schemes.

\medskip

One can also express this in terms of the cotangent complex of $\CY$. Namely, $\CY$ is quasi-smooth
if and only if it is locally almost of finite type, and for any $k$-point $y\in Y$, the derived cotangent space $T^*_y(\CY)$ 
lives in degrees $[-1,1]$.  
(The cohomology in degree $1$ is responsible for the Lie algebra of the algebraic group of automorphisms
of $y$.)

\sssec{}

For a quasi-smooth derived algebraic stack $\CY$, one defines the classical algebraic stack
$$\Sing(\CY)\to \CY$$ using descent:

\medskip

\noindent For a smooth map $Y\to \CY$, where $Y$ is a DG scheme, we have
$$Y\underset{\CY}\times \Sing(\CY)\simeq \Sing(Y).$$

The fact that this is well-defined relies in the following lemma:

\begin{lem}
For a smooth map of quasi-smooth DG schemes $Y_1\to Y_2$, the natural map
$$Y_1\underset{Y_2}\times \Sing(Y_2)\to \Sing(Y_1)$$
is an isomorphism.
\end{lem}

More invariantly, $\Sing(Y)$ consists of pairs $(y,\xi)$, where $y\in \CY$, and $\xi\in H^{-1}(T^*_x(\CY))$. 

\sssec{}  \label{sss:category on stack}

Let $\CN\subset \Sing(\CY)$ be a conical Zariski-closed subset. We define the category
$\IndCoh_\CN(\CY)$ to be the full subcategory of $\IndCoh(\CY)$ introduced in \secref{sss:indcoh on stack}
defined by the following condition:

\medskip

An object $\CF\in \IndCoh(\CY)$ belongs to $\IndCoh_\CN(\CY)$ if for every $Y\in \affdgSch$ equipped
with a smooth map $Y\to \CY$  (equivalently, for some atlas of such $Y$'s), the corresponding object
$\CF_Y\in \IndCoh(Y)$ belongs to
$$\IndCoh_{Y\underset{\CY}\times \CN}(Y)\subset \IndCoh(Y).$$

\sssec{}  \label{sss:Xi Psi stacks}

By construction, we have a canonically defined action of the monoidal category $\QCoh(\CY)$ on $\IndCoh_{\CN}(\CY)$. 

\medskip

By \secref{sss:varying N bis} we have an adjoint pair of continuous functors
$$\Xi_{\CY,\CN}:\QCoh(\CY)\rightleftarrows \IndCoh_{\CN}(\CY):\Psi_{\CY,\CN}$$
with $\Xi_{\CY,\CN}$ fully faithful. 

\section{Statement of the categorical geometric Langlands conjecture}  \label{s:statement}

For the rest of the paper, we fix $X$ to be a smooth and complete curve over $k$. 

\ssec{The de Rham functor}

\sssec{}

The following general construction will be useful in the sequel. Ley $\CY$ be an arbitrary prestack,
see \secref{sss:prestack}.

\medskip

We define a new prestack $\CY_\dr$ by 
$$\Maps(S,\CY_\dr)=\Maps(({}^{cl}\!S)_{red},\CY),\quad S\in \affdgSch.$$

In the above formula $({}^{cl}\!S)_{red}$ denotes the reduced classical scheme underlying $S$.

\sssec{}  \label{sss:crystals}

For what follows we define the DG category $\Dmod(\CY)$ of D-modules on $\CY$ by 
$$\Dmod(\CY):=\QCoh(\CY_\dr).$$

We refer the reader to \cite{GR}, where this point of view on the theory of D-modules is developed.

\medskip

If $f:\CY_1\to \CY_2$ is a map of prestacks, we shall denote by
$f^\dagger$ the resulting pull-back functor 
$$f^\dagger:\Dmod(\CY_2)\to \Dmod(\CY_1).$$
I.e., $f^\dagger:=(f_\dr)^*$, where $f_\dr:(\CY_1)_\dr\to (\CY_2)_\dr$. 

\sssec{}  \label{sss:no derived}

The following observation makes life somewhat easier:

\medskip

Let $\CY$ be a prestack, which is \emph{locally almost of finite type} 
(see \cite[Sect. 1.3.9]{Stacks} for the definition\footnote{This is a techincal condition satisfied for the prestacks
of interest to us.}).  In this case we have (see \cite[Proposition 1.3.3]{GR}):

\begin{lem}
The prestack $\CY_\dr$ is classical (see \secref{sss:classical prestacks} for what this means)
and locally of finite type.
\end{lem}

The upshot of this lemma is that in order to ``know'' the category $\Dmod(\CY):=\QCoh(\CY_\dr)$,
it is sufficient to consider maps $({}^{cl}\!S)_{red}\to \CY$, where $S$ is classical and of finite type.
In particular, \emph{we do not need derived algebraic geometry} when we study D-modules.

\ssec{The stack of local systems}

The contents of this subsection are a brief digest of \cite[Sect. 10]{AG}. We refer the reader to {\it loc.cit.}
for the proofs of the statements that we quote. 

\sssec{}

Let $G$ be an algebraic group. 
We let $\on{pt}/G$ be the algebraic stack that classifies $G$-torsors. We define the prestacks
$\Bun_G(X)$ and $\LocSys_G(X)$ by
$$\Maps(S,\Bun_G(X))=\Maps(S\times X,\on{pt}/G)$$ and 
$$\Maps(S,\LocSys_G(X))=\Maps(S\times X_\dr,\on{pt}/G).$$

\medskip

Note that we have a natural forgetful map $\LocSys_G(X)\to \Bun_G(X)$
corresponding to the tautological map $X\to X_\dr$. 

\medskip

One shows that $\Bun_G(X)$ is in fact a smooth classical algebraic stack, and that $\LocSys_G(X)$
is a derived algebraic stack. 

\medskip

As $X$ is fixed, we will simply write $\Bun_G$ and $\LocSys_G$, omitting $X$ from the notation. 

%\begin{rem}  \label{r:loc sys danger}
%The problem with freely manipulating $\LocSys_G$ is that, for example, the usual operation of
%adding a $1$-form to a connection (as is any operation defined not functorially but by explicit 
%formulas) is not easy to make sense of in derived algebraic geometry.
%\end{rem}

\sssec{}

We claim that $\LocSys_G$ is in fact quasi-smooth. Indeed, the cotangent space 
at a point $\sigma\in \LocSys_G$ is canonically isomorphic to
$$\Gamma_\dr(X,\fg^*_\sigma)[1],$$
where $\fg^*_\sigma$ is the local system of vector spaces corresponding to $\sigma$ and the
co-adjoint representation of $G$. 

\medskip

In particular, the complex $\Gamma_\dr(X,\fg^*_\sigma)[1]$ has cohomologies in degrees $[-1,1]$,
as required. 

\sssec{}

The same computation provides a description of the stack $\Sing(\LocSys_G)$:

\begin{cor} \label{c:Arth}
The (classical) stack $\Sing(\LocSys_G)$ is the moduli space of pairs $(\sigma,A)$
where $\sigma\in \LocSys_G$, and $A$ is a horizontal section of the local system
$\fg^*_\sigma$, associated with the co-adjoint representation of $G$.
\end{cor}

\sssec{}

The following property of $\LocSys_G$ is shared by any quasi-smooth algebraic stack which
can be globally written as a complete intersection, see \cite[Corollary 9.2.7 and Sect. 10.6]{AG}:

\begin{lem}  %\label{l:comp gen LocSys}
For any conical Zariski-closed subset $\CN\subset \Sing(\LocSys_G)$, the category
$\IndCoh_\CN(\LocSys_G)$ is compactly generated by its subcategory 
$\Coh_\CN(\LocSys_G)$.
\end{lem}

\ssec{The spectral side of geometric Langlands}

From now on we will assume that $G$ is a connected reductive group.
We let $\cG$ denote the Langlands dual of $G$.

\sssec{}

Consider the stack $\Sing(\LocSys_\cG)$. We will also denote it by $\on{Arth}_\cG$.
This is the stack of Arthur parameters.

\medskip

Let $\on{Nilp}^{\on{glob}}_\cG$ be the conical Zariski-lcosed subset of $\on{Arth}_\cG$
corresponding to those pairs $(\sigma,A)$ (see \corref{c:Arth}) for which $A$
is \emph{nilpotent}, i.e., its value at any (equivalently, some) point of $X$
lies in the cone of nilpotent elements of $\cg^*$. 

\sssec{}  \label{sss:define spectral side}

According to \secref{sss:category on stack}, we have a well-defined DG category
$$\IndCoh_{\on{Nilp}^{\on{glob}}_\cG}(\LocSys_\cG).$$

This is the category that we propose as the spectral (i.e., Galois) side of the
categorical geometric Langlands conjecture. 

\sssec{}

By \secref{sss:Xi Psi stacks}, we have an adjoint pair of functors
\begin{equation} \label{e:embedding QCoh}
\Xi_\cG:\QCoh(\LocSys_\cG)\rightleftarrows \IndCoh_{\on{Nilp}^{\on{glob}}_\cG}(\LocSys_\cG):\Psi_\cG
\end{equation}
with $\Xi_\cG$ fully faithful (we use the subscript ``$\cG$" as a shorthand for ``$\LocSys_\cG,\on{Nilp}^{\on{glob}}_\cG$"). 

\medskip

In other words, the category $\IndCoh_{\on{Nilp}^{\on{glob}}_\cG}(\LocSys_\cG)$ is a modification
of $\QCoh(\LocSys_\cG)$ that has to do with the fact that the derived algebraic stack $\LocSys_\cG$
is not smooth, but only quasi-smooth. 

\medskip

In particular, the functor $\Xi_\cG$ becomes an equivalence 
once we restrict to the open substack of $\LocSys_\cG$ that consists of irreducible local
systems (i.e., ones that do not admit a reduction to a proper parabolic). In fact, the
equivalence takes place over a larger open substack; namely, one corresponding to those local
systems that do not admit a unipotent subgroup of automorphisms. 

\sssec{}

Finally, note that if $G$ (and hence $\cG$) is a torus, then $\on{Nilp}^{\on{glob}}_\cG$ is the zero-section
of $\on{Arth}_\cG$. So, for tori, the spectral side of geometric Langlands is the usual category
$\QCoh(\LocSys_\cG)$. 

\ssec{The geometric side}

\sssec{}

We consider the algebraic stack $\Bun_G$ and the corresponding category $\Dmod(\Bun_G)$
as defined in \secref{sss:crystals}.

\medskip

The categorical geometric Langlands conjecture says:

\begin{conj} \label{c:GL}   \hfill

\smallskip

\noindent{\em(a)}
There exists a uniquely defined equivalence of categories
$$\IndCoh_{\on{Nilp}^{\on{glob}}_\cG}(\LocSys_\cG)\overset{\BL_G}
\longrightarrow \Dmod(\Bun_G),$$
satisfying Property $\on{Wh}^{\on{ext}}$ stated in \secref{sss:cond W ext}.

\smallskip

\noindent{\em(b)} 
The functor $\BL_G$ satisfies Properties $\on{He}^{\on{naive}}$, $\on{Ei}^{\on{enh}}$ and $\on{Km}^{\on{prel}}$, 
stated in Sects. \ref{sss:cond H}, \ref{sss:cond E rat},  and \ref{sss:cond O prel}, respectively.

\end{conj}

\sssec{}

In the rest of the paper we will show that \conjref{c:GL} can be deduced, modulo a number of 
more tractable results that we call ``quasi-theorems", from two more conjectures, namely 
Conjectures \ref{c:Whit ext ff} and \ref{c:Op gen}, the former pertaining
exclusively to $\Dmod(\Bun_G)$, and the latter exclusively to $\IndCoh_{\on{Nilp}^{\on{glob}}_\cG}(\LocSys_\cG)$. 

\medskip

The ``quasi-theorems" referred to above are very close to being theorems for $G=GL_2$ (and we hope will be soon turned
into ones for general $G$). In addition, Conjectures \ref{c:Whit ext ff} and \ref{c:Op gen} are
also are theorems for $G=GL_n$. So, we obtain that \conjref{c:GL} is 
very close to be a theorem for $GL_2$, and is within reach for $GL_n$. 

\medskip

The case of an arbitrary $G$ remains wide open.  

\ssec{The tempered subcategory}

In this subsection we will assume the validity of \conjref{c:GL}. 

\sssec{}

Recall the fully faithful embedding $\Xi_\cG$ of \eqref{e:embedding QCoh}. We obtain that the DG category $\Dmod(\Bun_G)$
contains a full subcategory that under the equivalence of  \conjref{c:GL} corresponds to
$$\QCoh(\LocSys_\cG)\overset{\Xi_\cG}\hookrightarrow \IndCoh_{\on{Nilp}^{\on{glob}}_\cG}(\LocSys_\cG).$$

We denote this subcategory $\Dmod(\Bun_G)_{\on{temp}}$. We regard it as a geometric analog of
the subspace of automorphic functions corresponding to tempered ones.  

\sssec{}  \label{sss:intrinsic}

It is a natural question to ask whether one can define the subcategory 
$$\Dmod(\Bun_G)_{\on{temp}}\subset \Dmod(\Bun_G)$$
intrinsically, i.e., without appealing to the spectral side of Langlands correspondence.

\medskip

This is indeed possible, using the \emph{derived Satake equivalence}, see \cite[Sect. 12.8]{AG} for a 
precise statement (see also \secref{sss:derived Satake temp} below).

\sssec{}

The equivalence
$$\QCoh(\LocSys_\cG)\simeq \Dmod(\Bun_G)_{\on{temp}}$$
implies, in particular, that to every $k$-point $\sigma\in \LocSys_G$ one can
attach an object $\CM_\sigma\in \Dmod(\Bun_G)_{\on{temp}}$; moreover
$\CM_\sigma$ is acted on by the group of automorphisms of $\sigma$. 

\sssec{}

However, it is not clear (and perhaps not true) that the assignment
$$\sigma\rightsquigarrow \CM_\sigma$$
can be extended to points of $\on{Nilp}^{\on{glob}}_\cG$. Indeed, there is no
obvious way to assign to points of $\on{Nilp}^{\on{glob}}_\cG$ objects of
$\IndCoh_{\on{Nilp}^{\on{glob}}_\cG}$.
```

  官方 PDF p.31 对应英文：“However, it is not clear (and perhaps not true) that the assignment σ⇝Mσ can be extended to points of Nilp^glob_Ĝ. Indeed, there is no obvious way to assign to points of Nilp^glob_Ĝ objects of IndCoh_{Nilp^glob_Ĝ}. I.e., at the moment we see no reason that there should be a way of assigning objects of D-mod(Bun_G) to Arthur parameters.” 卡 key_points[1] 写“明确指出不能延拓”，把开放问题变为否定定理。

- 通过要点：PDF p.30 Conjecture 3.4.2(a)(b) 与 p.31 §3.5.1–3.5.4；三条 source quote 逐字（p.29 §3.2 句、p.30 §3.4.2(b) 句、p.31 §3.5.3 句）。全文检索 eigensheaf（大小写不敏感）只 1 次，在 PDF p.95 References：
```text
[BD2] A. Beilinson and V. Drinfeld, Quantization of Hitchins integrable system and Hecke eigensheaves
```

  故 summary “§3 整节不出现 eigensheaf、只在参考文献 [BD2]” 正确；verification 未见陈旧。


## 5 sy32/deriv/poisson-to-theta — pass (high)

- 一手源：E. Frenkel, R. Langlands, Ngô Bao Châu, *Formule des traces et fonctorialité : le début d’un programme*, arXiv:1003.4578v2（法文，54 页）。本地 PDF `D:\数译发布\_dv_work\2026-12-13\src\fln_1003.4578v2.pdf` 与项目 `08_source_code/SY02-32_迹公式与函子性_一个纲领的开端/工程文件/work/src/p041.txt`。PDF 页=印刷页（页眉 41）。

- 通过要点 1（p.36 页眉 36，式(3.32)，`pdftotext -f 36 -l 36 -layout`）：
```text
(3.32) θv (a; s) = Lv (s, σT /G )|∆(t)|v Orb(tst , fv ),   s ≥ 1,   c(t) = a,
```
  与卡 setup[1] 逐符号一致；p.37 明说 θ(a;s)=∏_v θ_v(a;s)，γ∈T(F) 正则时 ∏_v|Δ(γ)|=1，非正则时为 0。

- 通过要点 2（p.41 页眉 41，式(4.4) 与 source quote）：
```text
les classes singulières sont mises à part pour être traitées plus tard
```
  以及 p.41 原文链条：`Σγ L(1,σ_{T/G}) ∏v Orb(γst,fv) = lim_{sց1} Σ L(s,σ_{T/G}) ∏v Orb(γst,fv). Puisque |∆(γ)| = ∏v |∆(γ)|v = 1 pour les classes semi-simples et régulières, cette expression est égale à (4.4) lim_{sց1} Σ θ(c(γst);s).`（本地 `p041.txt`；PDF 文本层符号折行但内容相同）。卡 goal/result 的左端 L(1,·) 与右端 θ(c(γ_st);s) 都正确。

- 通过要点 3（p.41 开头，有限性）：`Grâce au lemme 4.1, pour une fonction f = ⊗ fv, où les fv sont lisses et à support compact, le produit ∏v Orb(γst,fv) est 0 sauf pour un nombre fini de classes de conjugaison stables et régulières.` 与卡 steps[2] 一致；Lemme 4.1 在 p.39。

- 通过要点 4（p.33，非椭圆类）：`Toutefois, lorsque s 7→1, la limite n’existe pas si la classe n’est pas elliptique.` 及随后“总是使用多个带不同符号的公式相加…相反符号…抵消”的说明，支撑 pitfalls[2]；p.41 明说 missing 的是 γ_st non elliptiques。

- 定位命令：`pdftotext -f 33 -l 33 -layout fln_1003.4578v2.pdf -`（(3.25) 与极限句）、`-f 36`（(3.32)）、`-f 41`（(4.4)）；项目 `工程文件/work/src/p041.txt` 可直接 grep。fulltext.txt 中可 grep `(3.32)`、`non elliptiques`、`plusieurs avec des signes`。

