# C-GEO-AFFINE-GRASSMANNIAN · 仿射 Grassmann 形：定义、ind-结构、环路商与 Hecke 局部模型

> 状态：**release_candidate（source_checked 6/6；KaTeX 0 错；B0 19/30；B2 28/30 pass，0 HF）**。第七条概念 thread；post-B2 残留已清。
> 机器可读：`thread.json`；任务：`tasks.jsonl`；候选：`candidates.jsonl`。

## 1. 概念卡

| 项 | 内容 |
|---|---|
| 概念 | 仿射 Grassmann 形（Beilinson–Drinfeld） |
| 一句话 | $\Gr_{G,X}$ 是 Hecke 叠的局部模型：它分类“$G$-torsor 加去掉图像后的平凡化”，是 ind-局部有限型 ind-概形；相对版本 $\Gr_{G,X}\simeq LG_X/L^+G_X$，点值纤维为 $\Gr_{G,x}\simeq LG_x/L^+G_x$。 |
| 不是 | 不是有限型射影簇；不是 $\Bun_G$ 的替代；不是“$LG$ 本身”；ind-射影性是 $G$ 约化时的充分条件，不是必要条件。 |

## 2. 证据表

| ID | 类型 | 源 | 关系 | 主张 | 缺口 |
|---|---|---|---|---|---|
| E1 | definition | `ch02.tex:75-83` | definition | Beilinson–Drinfeld 仿射 Grassmann 形：$S$-点是 $(x,P,\beta)$，$P$ 为 $X\times S$ 上的 $G$-torsor，$\beta$ 是去掉图像后到平凡 torsor 的同构。 | 只给定义；不证明 representability。 |
| E6 | definition | `ch02.tex:63-74` | definition | 整体 Hecke 叠 $\Hecke_{G,X}$ 的定义：$(x,P,P',\beta)$，$\beta$ 在去掉图像 $\Gamma_x$ 后把 $P$ 与 $P'$ 等同；$\Gamma_x$ 是 $x$ 的图像。 | 只给定义；局部模型在 E4。 |
| E2 | theorem | `ch02.tex:84-86` | refinement | 定理 2.4.1：$\Gr_{G,X}$ 是 ind-局部有限型的 ind-概形；若 $G$ 约化，则它在 $X$ 上 ind-射影。 | 源文只述不证；ind-射影性是 $G$ 约化时的充分条件，不是必要条件。 |
| E3 | theorem | `ch02.tex:89-92` | equivalent | 相对版本：$D_x$ 为沿图像的形式圆盘，$D_x^\circ$ 为穿孔圆盘；$\Gr_{G,X}\simeq LG_X/L^+G_X$。点值纤维为 $\Gr_{G,x}\simeq LG_x/L^+G_x$。 | 源文只断言同构，不证明；证明需 $D_x$ 上 $G$-torsor 平凡（连通约化 $G$），点值纤维为 $LG_x/L^+G_x$。 |
| E4 | theorem | `ch02.tex:94-103` | application | 无限级丛 $\Bun_G^\infty$ 是 $X\times\Bun_G$ 上的 $L^+G_X$-torsor；$\Hecke_{G,X}\simeq\Bun_G^\infty\times^{L^+G_X}\Gr_{G,X}\simeq\Gr_{G,X}\widetilde\times\Bun_G$。 | 94-98 为正文，100-103 为译者注（引 nLab）；扭曲积解释在注中，不 pretend 是原书正文。 |
| E5 | definition | `ch02.tex:104-106` | analogue | 局部 Hecke 叠的双商：$\Hecke_{G,x}^{\mathrm{loc}}:=[L^+G_x\backslash LG_x/L^+G_x]\simeq[L^+G_x\backslash\Gr_{G,x}]$。 | 只给局部定义；几何 Satake 是下一步，不在本 thread 展开。 |

### 证据原文（机器可核）

**E1** `ch02.tex:75-83`
```tex
\section{仿射 Grassmann 形与局部模型}\label{sec:2.4}\index{仿射 Grassmann 形|hyperpage}
$X$ 上的 Beilinson–Drinfeld 仿射 Grassmann 形是 Hecke 叠的局部模型：
\[
\begin{aligned}
\Gr_{G,X}(S)=\{(x,P,\beta)\mid{}&x:S\to X,\ P\text{ 为 }X\times S\text{ 上的 }G\text{ torsor},\\
&\beta:P|_{X\times S-\Gamma_x}\xrightarrow{\sim}P^0|_{X\times S-\Gamma_x}\},
\end{aligned}
\]
其中 $P^0$ 是平凡 $G$ torsor。
```

**E6** `ch02.tex:63-74`
```tex
\begin{definition}{}{2.3.1}
叠 $\Hecke_{G,X}$ 定义为
\[
\begin{aligned}
\Hecke_{G,X}(S)=\{(x,P,P',\beta)\mid{}&x:S\to X,\ P,P'\in\Bun_G(S),\\
&\beta:P|_{X\times S-\Gamma_x}\xrightarrow{\sim}P'|_{X\times S-\Gamma_x}\},
\end{aligned}
\]
其中 $\Gamma_x\subset X\times S$ 是 $x$ 的图像。它有如下对应图：
\origdiagram{p013-diagram.pdf}{0.5146}
这里，$\overleftarrow h$ 记住 $P$，$\overrightarrow h$ 记住 $P'$，$\supp$ 记住点 $x$。
\end{definition}
```

**E2** `ch02.tex:84-86`
```tex
\begin{theorem}{}{2.4.1}
$\Gr_{G,X}$ 是 ind-局部有限型的 ind-概形。若 $G$ 约化，则 $\Gr_{G,X}$ 在 $X$ 上 ind-射影。
\end{theorem}
```

**E3** `ch02.tex:89-92`
```tex
固定 $x:S\to X$。令 $D_x=\widehat{(X\times S)}_{\Gamma_x}$ 为沿图像的形式圆盘，$D_x^\circ=D_x\setminus\Gamma_x$ 为穿孔形式圆盘。定义正环路预叠和全环路预叠：
\[L^+G_X(S)=\{(x,\gamma)\mid\gamma:D_x\to G\},\qquad LG_X(S)=\{(x,\gamma)\mid\gamma:D_x^\circ\to G\}.\]
若 $S=\Spec k$ 且 $x$ 有参数 $t$，则 $D_x=\Spec k[[t]]$，$D_x^\circ=\Spec k((t))$。分类叠 $BL^+G_X$ 和 $BLG_X$ 分别分类 $D_x$ 与 $D_x^\circ$ 上的 $G$ torsor。仿射 Grassmann 形是商
\[\Gr_{G,X}\simeq LG_X/L^+G_X.\]
```

**E4** `ch02.tex:94-103`
```tex
为了从这个局部模型过渡到整体修改，引入无限级丛
\[\Bun_G^\infty(S)=\{(x,P,\alpha)\mid x:S\to X,\ P\in\Bun_G(S),\ \alpha:P|_{D_x}\xrightarrow{\sim}P^0|_{D_x}\}.\]
它是 $X\times\Bun_G$ 上的 $L^+G_X$ torsor。因此，从直观上以及精确的商意义上都有
\[\Hecke_{G,X}\simeq\Bun_G^\infty\times^{L^+G_X}\Gr_{G,X}\simeq\Gr_{G,X}\widetilde\times\Bun_G.\]
从而 $\Hecke_{G,X}$ 是 ind-局部有限型的 ind-Artin 叠。

\begin{transnote}{含糊点拨}
「无限级」与维数无关：$\alpha$ 定义在形式圆盘 $D_x=\Spec k[[t]]$（而非某阶 $D_x^{(n)}=\Spec k[t]/(t^n)$）上，因此 $\Bun_G^\infty$ 是有限级 torsor $\Bun_G^{(n)}$ 的逆向极限，只是 ind-对象，并不对应概形。扭曲积 $\Bun_G^\infty\times^{L^+G_X}\Gr_{G,X}$ 的含义是：一点由「$L^+G_X$-torsor $\alpha$」与「$\Gr$ 的一点，即 $D_x^\circ$ 上的 $G$-丛配平凡化」组成，模去 $L^+G_X$ 的右作用后，正是「修改前的 $P$、修改后的 $P'$、以及 $D_x^\circ$ 上的同构」这三元组，也就是 $\Hecke_{G,X}$ 的定义。所以第二个同构并非巧合：$\Gr_{G,X}\widetilde\times\Bun_G$ 与扭曲积是同一叠的两种写法。
[来源：nLab "affine Grassmannian"，https://ncatlab.org/nlab/show/affine+Grassmannian（Last revised 2023-08-15；2026-11-17 访问）；并见原书 p.14 对 $D_x$ 与 $L^+G_X$ 的约定。]
\end{transnote}
```

**E5** `ch02.tex:104-106`
```tex
\section{局部 Hecke 叠与几何 Satake}\label{sec:2.5}\index{Hecke 叠!局部|hyperpage}\index{几何 Satake|hyperpage}
对固定点 $x\in X$，记 $L^+G_x=G(\cO_x)$，$LG_x=G(K_x)$。局部 Hecke 叠为
\[\Hecke_{G,x}^{\mathrm{loc}}:=[L^+G_x\backslash LG_x/L^+G_x]\simeq[L^+G_x\backslash\Gr_{G,x}].\]
```

## 3. 真正值得教给模型的差异

1. **ind- 不能省**：$\Gr_{G,X}$ 是 ind-局部有限型 ind-概形，不是有限型概形；ind-射影性还要 $G$ 约化（充分条件）。
2. **局部 ≠ 整体**：$\Gr_{G,X}$ 是 Hecke 的局部模型；$\Bun_G$ 是整体丛模空间；$\Gr$ 的点是带 off-$\Gamma_x$ 平凡化的 torsor。
3. **相对 vs 点值**：相对版本 $\Gr_{G,X}\simeq LG_X/L^+G_X$；固定 $x$ 后点值纤维才是 $\Gr_{G,x}\simeq LG_x/L^+G_x$。
4. **双商**：局部 Hecke 还要再模左侧 $L^+G$，是 $[L^+G_x\backslash LG_x/L^+G_x]$，不是 $\Gr$ 本身。
5. **扭曲积**：$\Hecke\simeq\Bun_G^\infty\times^{L^+G_X}\Gr$；解释在译注 100-103，不在正文 94-98。
6. **形式圆盘有条件**：$D_x=\Spec k[[t]]$ 只在 $S=\Spec k$ 且取参数 $t$ 时成立。

## 4. 任务

| ID | 类型 | 证据 | 题面 |
|---|---|---|---|
| T01 | notation_repair | E1, E6 | 写出 $\Gr_{G,X}$ 的 $S$-点定义，并分清 $P$、$P^0$、$\beta$、$\Gamma_x$。 |
| T02 | state_theorem | E2 | 陈述定理 2.4.1，并说明“ind-”和“$G$ 约化”各起什么作用。 |
| T03 | compare_statements | E1, E3, E6 | 为什么 $\Gr_{G,X}\simeq LG_X/L^+G_X$？这个商描述与原始 $(x,P,\beta)$ 定义是什么关系？ |
| T04 | explain_mechanism | E4, E6 | 为什么说 $\Gr_{G,X}$ 是 Hecke 叠的局部模型？$\Bun_G^\infty$ 在其中做什么？ |
| T05 | error_detection | E2 | 有人说“$\Gr_{G,X}$ 是有限型射影概形，不需要 ind-，也不需要 $G$ 约化”。指出错误。 |
| T06 | boundary | E1, E4, E6 | $\Gr_{G,X}$ 与 $\Bun_G$ 是什么关系？为什么不能把 $\Gr$ 当成 $\Bun_G$ 的替代？ |
| T07 | compare_statements | E3, E5 | 局部 Hecke 叠的双商 $[L^+G_x\backslash LG_x/L^+G_x]$ 与 $\Gr_{G,x}$ 差在哪里？ |
| T08 | notation_repair | E3 | 解释 $D_x$、$D_x^\circ$、$L^+G_X$、$LG_X$，并说明何时可写 $D_x=\Spec k[[t]]$。 |
| T09 | explain_mechanism | E1, E3, E4, E6 | 把 $\Gr$ 的三种写法（$(x,P,\beta)$、$LG/L^+G$、Hecke 局部模型）串起来，说明各自多出了什么结构。 |
| T10 | cross_source_synthesis | E1, E2, E3, E4, E5, E6 | 用不超过 5 句话说明：为什么 $\Gr$ 是 Hecke 叠的局部模型，而不是一个普通射影簇。 |

## 5. 卡级候选

| 卡 | anchor | 证据 | 说明 |
|---|---|---|---|
| `GL.C.glc.affine-grassmannian` | `ch02.tex:75-86` | E1, E2 | 核心卡；75-83 定义，84-86 定理 2.4.1。 |
| `GL.C.glc.global-hecke-stack` | `ch02.tex:63-74` | E6 | 整体 Hecke 叠定义；E6 正是该段。 |

## 6. 验收状态

- [x] 6 条源文对到 `ch02.tex` 实际行号；quote 逐字取自 TeX（作者自检）。
- [x] 任务均绑定 evidence_id（见上表）。
- [x] KaTeX 渲染：72 公式，0 错。
- [~] PDF 页码：6/6 `pdftotext -layout` 文本定位；未人工逐页核。
- [x] B0 19/30；B2 22/30→28/30 pass（r2，0 HF）；post-B2 四条非 HF 残留已清。
