# 校订报告 02-09（2.6 Coisson 代数 · 2.7 Tate 扩张）

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 范围：原书 p.113–120（PDF p.115–122）；源文 `bd_src/chunks_v2/02-09.txt`（481 行）
- 译稿：`源码/chapters/02-09.tex`（180 行；`% [p.113]` 2.6.1 起，2.7.2 末 $\mu=\mu_\mathcal{G}$ 止）
- 对照材料：`bd_src/pages/p115.png`–`p122.png`（八页全部读图）；`工程文件/术语表.tsv`；`工程文件/STYLE_GUIDE.md`

## 结论

**通过（已修 7 处：P1 1 处，P2 6 处）。** 逐段、逐式对照原书页面图核对：10 个编号段落（2.6.1–2.6.8、2.7.1、2.7.2）与 25 个无编号小节（命题 4、引理 6、证明 7、注 8）全部对应，编号无错位；4 个带号公式（2.6.8.1、2.6.8.2、2.7.2.1、2.7.2.2）的符号、上下标、正负号、方向逐一核对无误；$\boxtimes$ 与 $\otimes$ 用法与原书一致（2.7.2 起句 $V\boxtimes V'$、$\pi$ 的像 $v\otimes v'(dt)^{-1}$、$\Delta_*(V\otimes V')$，未混用）；14 条脚注（73–86）齐备（87 属下一块）。数学内容方面只有 1 处 P1：2.6.6 证明中的配对符号在底本中脱排（原书 p.115），译文照录后句子不成句。改后 xelatex 编译通过：6 页（A4 单章版式），0 错误。

## P1 修改清单（1 处）

### P1-1　原书 p.115（PDF p.117）　2.6.6 命题证明：配对符号脱排

- 原文（底本此处亦无配对符号，系排版脱漏）：
```
Thus we have a non-degenerate skew-symmetric pairing ∈P^*_2({Cone(τ), Cone(τ)}, R) which yields a tensor symmetric
pairing g^{ℓ⊗2}_{{ }} → R^ℓ.
```
- 原译（行 47）：
```
于是我们有一个非退化斜对称配对 $\in P^*_2(\{\operatorname{Cone}(\tau),\operatorname{Cone}(\tau)\},R)$，它给出张量对称配对 $\mathfrak{g}^{\ell\otimes2}_{\{\ \}}\to R^\ell$。
```
- 改后（行 47）：
```
于是我们有一个非退化斜对称配对 $\langle\ ,\ \rangle\in P^*_2(\{\operatorname{Cone}(\tau),\operatorname{Cone}(\tau)\},R)$，它给出张量对称配对 $\mathfrak{g}^{\ell\otimes2}_{\{\ \}}\to R^\ell$。
```
- 依据：与本批 02-04 块的 2.2.17 同类（原书脱排、译文照录后“配对 ∈ $P^*_2$”不成句）。本块 2.7.2 起句给出了同一类配对的写法 $\langle\ \rangle\in P^*_2(\{V,V'\},\omega_X)$（行 166），故按 $\langle\ ,\ \rangle$ 补出。补符号不改变数学内容：命题中 $\mathfrak{g}$ 上的型仍记 $(\ ,\ )$（行 45），此处 $\operatorname{Cone}(\tau)$ 上的斜对称配对是另一个对象，不冲突；$\tag$ 与后续文字不受影响。

## P2 修改（6 处）

| # | 页码 | 原文 | 原译 | 改后 |
|---|---|---|---|---|
| 1 | p.113 2.6.2 | its complement | 是其补 | 是补开嵌入 |
| 2 | p.113 2.6.3 | We define the bracket on $A^{as}_x$ extending the bracket on $h_x(j_{x*}A)$ by continuity | 我们通过连续性定义 $A^{as}_x$ 上延拓 $h_x(j_{x*}A)$ 上括号的括号 | 我们用连续性把 $h_x(j_{x*}A)$ 上的括号延拓为 $A^{as}_x$ 上的括号 |
| 3 | p.114 2.6.3 末 | the topology at x on $j_{x*}A$ formed by all $A_\xi\in\Xi^{as}_x$ which are coisson subalgebras of $j_{x*}A$ | 记 $\Xi^{cois}_x$ 为 $j_{x*}A$ 上由所有是 $j_{x*}A$ 的 Coisson 子代数的 $A_\xi\in\Xi^{as}_x$ 在 $x$ 处生成的拓扑 | ……为 $j_{x*}A$ 上在 $x$ 处由所有作为 $j_{x*}A$ 的 Coisson 子代数的 $A_\xi\in\Xi^{as}_x$ 生成的拓扑 |
| 4 | p.115 2.6.6 命题 | non-degenerate ad- and $\Omega_R$-invariant symmetric bilinear form | $\mathfrak{g}$ 带有自然的非退化、ad- 与 $\Omega_R$-不变的对称双线性型 | $\mathfrak{g}$ 带有自然的非退化的、$\operatorname{ad}$-不变的且 $\Omega_R$-不变的对称双线性型 |
| 5 | p.117 2.7 导语 | (metaplectic representation) | （变位表示（metaplectic representation）） | （变位表示，metaplectic representation） |
| 6 | p.120 脚注 86 | its sections have finite supports | 它的截面具有有限支柱 | 它的截面具有有限支集 |

- 第 1 条（行 10）：“complement”此处指补开嵌入；2.6.5 同句式已译“补开嵌入”（行 36），与之统一。
- 第 2 条（行 20）：原句“定义 $A^{as}_x$ 上延拓……的括号”动宾套叠、主客颠倒（被延拓的是 $h_x(j_{x*}A)$ 上的括号），改为“把……延拓为……”。
- 第 3 条（行 26）：“在 $x$ 处”原挂在“生成”之后，离中心词“拓扑”过远，“是……子代数的”连读有歧义；调整语序，语义不变。
- 第 4 条（行 45）：并列成分“ad-”以连字符悬垂、在中文句中断开；改为完整并列，ad 用正体算子记号（$\operatorname{ad}$）与全书一致。
- 第 5 条（行 96）：双层括号不合体例；改为单层括注，括注内容不变（术语本身见“遗留疑点”第 5 条）。
- 第 6 条（行 180）：术语表与全书各章均用“支集”（02-02、02-03、02-04、03-03、03-09、03-16、04-04），本块是全项目唯一一处“支柱”。

## 遗留疑点（6 处）

1. **P1-1 的 $\langle\ ,\ \rangle$ 是校订补出的**（原书 p.115 脱排）。若编委会坚持“严格照录底本”，可回退该处；建议保留补正，并在勘误表登记“原书 p.115 2.6.6 证明漏排配对符号”。
2. **$\Delta_\bullet(V\otimes V')$（行 178，原书 p.120）**：底本下标印刷近“·”，扫描件无法断定是 $\Delta_\bullet$ 还是 $\Delta_{(\cdot)}$；译文按 `\Delta_\bullet` 照录。统稿时可核原书他处用法后统一。
3. **2.6.8(c) 的 $\mathfrak{F}_G^A$（行 83，原书 p.116）**：上标 $A$ 位置反常（2.6.7 未出现该记号，上下文只有 $\mathfrak{F}_G$、$\mathfrak{F}_B$、$\mathfrak{g}(\mathfrak{F})^\kappa$），疑为 $\mathfrak{F}_G|_A$ 或 $\mathfrak{F}_{G,A}$ 的排版变体；页面图确为 $\mathfrak{F}_G^A$，照录未改。
4. **2.7.1(iv) 的 $z^\natural\in h(A)$（行 155，原书 p.119）**：同句紧接着写 $z:=\pi(z^\natural)\in h(A)$，但从 $\partial_{z^\natural}:A\to A^\natural_0$ 及“$z$ 是 $A^\natural$-中心元”看，第二处应为 $h(A^\natural)$（否则 $z\notin h(A^\natural)$，$\partial_{z^\natural}$ 无从定义）。底本如此，照录未改。
5. **“变位表示”（行 96）**：metaplectic representation 的通行中译待定，术语表无此条、全书他处未见；本块只统一了括号形式。若统稿定名，需全书替换。
6. **“Coisson 代数（coisson algebra）”首现括注重复（行 6）**：同章上一块 `02-08.tex:170`（2.6 节导语）已作首现括注。按“按块计”合规，按全书计属重复；统稿时可删一处。

## 覆盖率

- 编号段落：**10/10**（2.6.1、2.6.2、2.6.3、2.6.4、2.6.5、2.6.6、2.6.7、2.6.8、2.7.1、2.7.2），`\srcnum` 编号与原文一一对应，无错位。
- 无编号小节：**25/25**（命题 4、引理 6、证明 7、注 8；含 2.7.1 的 (i)–(iv) 四组）。
- 页标记：**8/8**（`% [p.113]`–`% [p.120]`；p.116 落在 2.6.8(a) 句中、p.119 落在 2.7.1(iii) 句中，分页位置与原书一致）。
- 脚注：**14/14**（73–86；87 属 02-10 块）。
- 带号公式：**4/4**（2.6.8.1、2.6.8.2、2.7.2.1、2.7.2.2），`\tag` 与原文一致。
- 额外核对的行间/行内公式：2.6.1 定义式（两个 $p_1^*$、左 $p_1^*A^\ell$-模结构）；2.6.3 的 $\hat h^A_x(\Omega_A)=\varprojlim\Omega_{A^\ell_{\xi x}}$ 与 $\hat\Omega_{A^{as}_x}$；2.6.5 的 $\widehat{\bigotimes}_{s\in S}$ 与 $\prod_{s\in S}\operatorname{Spf}A^{as}_s$；2.6.6 的 $\tau^\circ=\tau$、$\Theta_R=\Omega_R^\circ$、$\Omega_R=\Theta_R^\circ$、$\mathfrak{g}^{\ell\otimes2}_{\{\ \}}$；2.6.7 的三条同构链（$A^\ell\otimes\mathfrak{g}(\mathfrak{F})_{\mathcal{D}}\xrightarrow{\sim}\Omega_A$ 等）；2.6.8 的 $c(\nabla)=\nabla\bmod\mathfrak{b}(\mathfrak{F}_B)\in R^\ell\otimes\omega_X\otimes(\mathfrak{g}/\mathfrak{b})(\mathfrak{F}_B)$、$\mathfrak{n}^\perp/\mathfrak{b}\xrightarrow{\sim}\prod k_\gamma$、$\operatorname{Ker}(\mathcal{J}Aut(\mathfrak{F}_B)\to\mathcal{J}Aut(\mathfrak{F}_T))$、$\mathcal{L}^\circ\to\Theta^\ell_{W^\kappa_c}$；2.7.1(i)–(iv) 全部公式（$P_2$ 无星号、$L^\flat/s_d(L_d)$、$-\operatorname{tr}$、$(1^\natural a,b1^\natural)=ab1^\natural-1^\natural ab$）；2.7.2 的两个正合列及 $\pi$ 的显式公式。

## 核对记录

- 方法：先以文本层逐段对齐（`bd_src/chunks_v2/02-09.txt` ↔ `源码/chapters/02-09.tex`），再对 p.115–p.122 八页全部读页面图，逐式核对符号、上下标、正负号、左右方向及 $\boxtimes/\otimes$；脚注与正文逐条比对。
- 核对中曾误记脚注 84 的 $fb:=fl_a$，读图（p.121）确认为 $fb:=fl_b$，译文正确，未改。
- 底本边界：02-09.txt 止于 $\mu=\mu_\mathcal{G}$；2.7.2 末段（pro-$\mathcal{D}_X$-模、命题与证明）及脚注 87 属 02-10.txt，未误收（02-10 与本块在 PDF p.122 重叠系分块所致）。
- 编译：新建临时包装 `源码/_t0209.tex`（`\input{preamble}` + `\chapter{手征代数}` + `\input{chapters/02-09}`），`xelatex -interaction=nonstopmode -halt-on-error` 退出码 0，输出 `_t0209.pdf`（6 页），无错误；`latex_look` 复核 P1 所在页（page 2，源行 47）定位正常。临时文件已清理。
- 未改动 `\srcnum` 体系，未新增 `\label/\ref`，未改 `\section` 层级（2.7 节标题仍在行 93）。
