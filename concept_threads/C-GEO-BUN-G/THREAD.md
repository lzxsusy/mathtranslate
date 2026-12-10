# C-GEO-BUN-G · $\Bun_G$：G-丛模叠、Artin 性、非拟紧性与阿代尔一致化

> 状态：**release_candidate（source_checked 6/6；KaTeX 0；B0 18/30；B2 28/30 pass，0 HF）**。第八条概念 thread；post-B2 残留已清。

## 1. 概念卡

| 项 | 内容 |
|---|---|
| 概念 | $G$-丛模叠 $\Bun_G$ |
| 一句话 | $\Bun_G$ 是 $X$ 上 $G$-丛的模叠：它是局部有限表现的 Artin 叠，通常不拟紧；在 torsor 平凡性假设下，其 $k$-点的同构类集合（$\pi_0$）由阿代尔双商 $G(\cO_X)\backslash G(\A_X)/G(K)$ 给出。 |
| 不是 | 不是概形；不必拟紧；阿代尔双商只给 $k$-点同构类（$\pi_0$），不是群胚。 |

## 2. 证据表

| ID | 类型 | 源 | 关系 | 主张 | 缺口 |
|---|---|---|---|---|---|
| E1 | definition | `ch02.tex:30-34` | definition | 设 $G/k$ 为光滑仿射代数群，$X\to S$ 射影、平坦、有限表现；$\Bun_{G,X/S}:=\Maps_S(X,B_{\mathrm{et}}G)$，$S'$-点是 $X\times_S S'$ 上的 étale $G$-torsor；$S=\Spec k$ 时记 $\Bun_G$。 | 只给定义；Artin 性需定理 2.2.1 及上述前提。 |
| E2 | theorem | `ch02.tex:35-39` | refinement | 定理 2.2.1（在 $S$ 上）：$\Bun_{G,X/S}$ 是局部有限表现的 Artin 叠，具有仿射对角；有开子叠穷竭 $U_r$ 与光滑图册。 | 源文只述不证；依赖 $G/k$ 光滑仿射、$X\to S$ 射影平坦有限表现等前提。 |
| E3 | application | `ch02.tex:40-42` | application | 若 $G/k$ 光滑且 $X\to S$ 是相对曲线，则 $\Bun_{G,X/S}\to S$ 光滑；可选光滑图册。 | 只给充分条件；源文未给“缺少相对曲线”的反例，不能反推“必不光滑”。 |
| E4 | boundary | `ch02.tex:44-48` | boundary | $G=\GL_n$ 时 $U_r$ 覆盖 $\Bun_n$；但 $\Bun_G$ 通常不拟紧。注意：不连通的是 $\Bun_{\GL_n}$，$\GL_n$ 本身连通；固定分支 $\Bun_G^\lambda$ 也未必拟紧。 | 只举 $\GL_n$ 例子；不给出一般 quasi-compactness 判据。 |
| E5 | theorem | `ch02.tex:50-55` | equivalent | 阿代尔一致化：在 torsor 平凡性假设下，$\Bun_G(k)$ 的同构类集合（$\pi_0$）等于右 torsor 双商 $G(\cO_X)\backslash G(\A_X)/G(K)$；左 torsor 为相反次序。 | 只在平凡性假设下；不是对所有群/域都无条件。 |
| E6 | boundary | `ch02.tex:56-58` | boundary | 源文把 $\SL_2$ 与 $\GL_n$ 列为“平凡性假设特别适用”的例子；但 $\GL_n$ 是连通约化群，非半单、$\pi_1=\mathbb Z$，源文此句不精确，不能把 $\GL_n$ 当单连通半单群。 | 只列充分条件；$\GL_n$ 的分类描述按标准事实修正，源文措辞不精确。 |

### 证据原文（机器可核）

**E1** `ch02.tex:30-34`
```tex
设 $G/k$ 是光滑仿射代数群（在下文几何 Langlands 的应用中为连通约化群），$p:X\to S$ 是射影、平坦且有限表现的态射。定义
\[\Bun_{G,X/S}:=\operatorname{Maps}_S(X,B_{\mathrm{et}}G).\]
对任意 $S'\to S$，
\[\Bun_{G,X/S}(S')=\Hom(X\times_S S',B_{\mathrm{et}}G)=\{X\times_S S'\text{ 上的 étale }G\text{ torsor}\}.\]
当 $S=\Spec k$ 时，简记为 $\Bun_G$。
```

**E2** `ch02.tex:35-39`
```tex
\begin{theorem}{}{2.2.1}
叠 $\Bun_{G,X/S}$ 是在 $S$ 上局部有限表现的 Artin 叠，且具有仿射对角。更明确地，
\[\Delta_{\Bun_{G,X/S}}:\Bun_{G,X/S}\longrightarrow\Bun_{G,X/S}\times_S\Bun_{G,X/S}\]
是仿射态射，且 $\Bun_{G,X/S}$ 有开子叠穷竭 $\Bun_{G,X/S}=\bigcup_r U_r$，使每个 $U_r\to\Bun_{G,X/S}$ 都是开嵌入，每个 $U_r$ 都有光滑图册 $V_r\to U_r$，且 $V_r\to S$ 有限表现。
\end{theorem}
```

**E3** `ch02.tex:40-42`
```tex
\begin{note}\numberednote{2.2.2}
若 $G/k$ 光滑且 $X\to S$ 是相对曲线，则 $\Bun_{G,X/S}\to S$ 光滑。在上述穷竭中，可以选择使 $V_r\to S$ 光滑的图册。
\end{note}
```

**E4** `ch02.tex:44-48`
```tex
\begin{note}\numberednote{2.2.3}\textbf{（$G=\GL_n$）}
固定 $X$ 上的丰沛线丛 $\cO(1)$。对 $r\gg0$，令 $U_r\subset\Bun_n$ 为由满足
\[\mathrm R^ip_*(\cF(r))=0\quad(i>0),\qquad p^*p_*(\cF(r))\twoheadrightarrow\cF(r)\]
的秩 $n$ 向量丛 $\cF$ 组成的开子叠。开子叠 $U_r$ 覆盖 $\Bun_n$。不过，$\Bun_G$ 通常不拟紧；对 $G=\GL_n$，它不连通，甚至一个固定的分支 $\Bun_G^\lambda$ 也未必拟紧。
\end{note}
```

**E5** `ch02.tex:50-55`
```tex
以下阿代尔描述是 $\Bun_G$ 在函数论中的体现。令 $K=k(X)$，$K_x$ 为 $x\in X$ 处的完备局部域，并置 $\A_X=\prod_x'K_x$，$\cO_X=\prod_x\cO_x$。
\begin{theorem}{$k$-点上的阿代尔一致化}{2.2.4}
假设 $\Spec K$ 上、每个 $\Spec K_x$ 上以及每个有限扩张 $k'/k$ 的 $\Spec k'$ 上的所有 $G$ torsor 都是平凡的。则采用右 torsor 的约定，自然的粘合构造将 $\Bun_G$ 的 $k$-点同构类等同于双商
\[G(\cO_X)\backslash G(\A_X)/G(K).\]
采用左 torsor 时，同一陈述写成通常的相反次序 $G(K)\backslash G(\A_X)/G(\cO_X)$。
\end{theorem}
```

**E6** `ch02.tex:56-58`
```tex
\begin{note}\numberednote{2.2.5}
当 $k$ 有限时，平凡性假设特别适用于单连通半单群，例如 $\SL_2$，以及 $\GL_n$。当 $k=\bar k$ 且特征为 $0$ 时，它适用于连通线性代数群 $G$；当 $k=\bar k$ 且特征为 $p$ 时，它适用于连通约化群 $G$。
\end{note}
```

## 3. 真正值得教给模型的差异

1. **模叠 ≠ 概形**：$\Bun_G$ 的点有自同构；Artin 性给光滑图册/仿射对角，不自动给概形性。
2. **Artin ≠ 拟紧**：$\Bun_G$ 通常不拟紧；不连通的是 $\Bun_{\GL_n}$（$\GL_n$ 本身连通），固定分支也未必拟紧。
3. **光滑有条件**：$\Bun\to S$ 光滑以“相对曲线”为充分条件；源文未给缺失时的反例。
4. **同构类 ≠ 群胚**：阿代尔双商给 $k$-点同构类（$\pi_0$），不是 $\Bun_G$ 的群胚本身。
5. **右/左 torsor**：右 torsor 双商 $G(\cO_X)\backslash G(\A_X)/G(K)$；左 torsor 次序相反。

## 4. 任务

| ID | 类型 | 证据 | 题面 |
|---|---|---|---|
| T01 | notation_repair | E1, E2 | 写出 $\Bun_{G,X/S}$ 的定义，并说明为什么它是叠而不是概形。 |
| T02 | state_theorem | E2 | 陈述定理 2.2.1 的 Artin 性、仿射对角与开子叠穷竭。 |
| T03 | boundary | E3 | $\Bun_{G,X/S}\to S$ 光滑的充分条件是什么？源文是否给了反例？ |
| T04 | error_detection | E4 | $\Bun_G$ 是否拟紧？$\Bun_{\GL_n}$ 的分支呢？$\GL_n$ 本身连通吗？ |
| T05 | state_theorem | E5 | 写出阿代尔一致化的双商，并说明右/左 torsor 约定的差别。 |
| T06 | evaluate_argument | E5, E6 | 阿代尔一致化是否无条件成立？它对 $G$ 和 $k$ 需要什么假设？ |
| T07 | compare_statements | E1, E2 | “$\Bun_G$ 是 Artin 叠”与“$\Bun_G$ 是概形”差在哪里？ |
| T08 | boundary | E1, E4 | 为什么只用 $\Bun_G(k)$ 不能描述 $\Bun_G$ 的模问题？ |
| T09 | explain_mechanism | E4 | 源文对 $\Bun_G$ 的非拟紧性断言了什么？哪些不是源文内容？ |
| T10 | cross_source_synthesis | E1, E2, E3, E4, E5, E6 | 用不超过 5 句话说明：$\Bun_G$ 是什么、定理 2.2.1 断言了什么、阿代尔描述何时成立。 |

## 5. 卡级候选

| 卡 | anchor | 证据 | 说明 |
|---|---|---|---|
| `GL.C.glc.bun-g-artin-stack` | `ch02.tex:35-39` | E2 | 核心卡；Artin 性+仿射对角。 |

## 6. 验收状态

- [x] 6 条源文对到 `ch02.tex` 实际行号；quote 逐字取自 TeX（作者自检）。
- [x] 任务均绑定 evidence_id（见上表）。
- [x] KaTeX 0 错。
- [~] PDF 页码：6/6 `pdftotext -layout` 文本定位；未人工逐页核。
- [x] B0 18/30；B2 19/30→28/30 pass（r2，0 HF）；post-B2 任务键/措辞残留已清。
