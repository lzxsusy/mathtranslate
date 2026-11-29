# ch05 报告（原书 p.32–39）

## 范围与结构

- §9 D-模（p.32）
  - §9.1 超多重态与辛玻色子：(9.1)(9.2)
  - §9.2 边界规范理论：(9.3)(9.4)
- §10 局部系统模空间上的层（p.33；原文标题拼作 “Sheafs”）
  - §10.1 超多重态：(10.1)
  - §10.2 边界规范理论
- 致谢（p.33）
- 附录 A 拉格朗日子流形与生成函数（p.33–34）
  - (A.1)(A.2)；§A.1 量子化：(A.3)–(A.8)
- 附录 B \(\mathcal N=4\) 超对称量子力学的超对称 Berry 联络（p.35–39）
  - §B.1 超对称 Berry 联络：(B.1)–(B.3)
  - §B.1.1 de Rham 超对称量子力学：(B.4)–(B.7)
  - §B.1.2 Dolbeault 超对称量子力学：(B.8)–(B.10)
  - §B.1.3 从超对称量子力学到膜
  - §B.1.4 从膜到超对称量子力学
  - §B.2 超全纯 Berry 联络开头：(B.11)–(B.14)，止于 p.39 末
- p.40 的 (B.15)–(B.19) 起属 ch06（ch06.tex 已从 (B.15) 开始），本块不重复收录。

页脚页码 = PDF 索引 − 2；BRIEF 表写 p.33–40，实际为 p.32–39（§9 整页在 p.32，§10 在 p.33 页首），文件头按实际页码写。

## 公式

- (9.1)–(9.4)：辛玻色子路径积分、流 \(J=:\mu(Z):\)、边界规范场路径积分、陪集 \(\{Z_M\}/\hat G_B\)。
- (10.1)：\(V(C,G,M)=(\det H^1_{\mathrm{de Rham}}(C,G,N))^{-\frac12}\Lambda^*H^1_{\mathrm{de Rham}}(C,G,N)\)。
- (A.1)–(A.8)：\(p=\partial W/\partial q\)、拉格朗日条件、辅助变量的 \(\partial W/\partial u=0\)、\(\hat p f=\hbar\partial_q f+W_q f\)、\(\hbar\partial_u g+W_u g\)、\(\oint_U f\,e^{W/\hbar}\)。
- (B.1)–(B.14)：\(H=\{Q,Q^\dagger\}\)、Berry 联络、A 型形变、\(Q=d,d^\dagger\)、Morse–Witten、\(Q=d_A\)、组合超荷 (B.8)(B.10)、Dolbeault、\(\mathcal N=4\) 超荷与 (B.14) \(\{Q_\alpha,\bar Q_\beta\}=\epsilon_{\alpha\beta}H\)。
- 多行公式用 `gathered`；编号与原文逐式一致，`label` 统一 `eq:x.y`。

## 翻译决定（术语）

- `D-module` → D-模；`symplectic boson` → 辛玻色子；`conformal block` → 共形块；`coset` → 陪集；`WZW current algebra` → WZW 流代数；`regular singularity` → 正则奇点。
- `local system` → 局部系统；`de Rham cohomology` → de Rham 上同调；`Dolbeault cohomology` → Dolbeault 上同调；`convolution` → 卷积；`structure sheaf` → 结构层。
- `Lagrangian submanifold` → 拉格朗日子流形；`generating function` → 生成函数；`superpotential` → 超势；`symplectic quotient` → 辛商；`quantization` → 量子化。
- `supersymmetric quantum mechanics` → 超对称量子力学（SQM）；`supercharge` → 超荷；`Berry connection` → Berry 联络；`B-type / A-type deformation` → B 型/A 型形变；`Morse function` → Morse 函数；`Morse–Witten` 保留。
- `hyper-holomorphic` → 超全纯；`twistorial` → 扭量（“更‘扭量’的语言”）；`Lax connection` → Lax 联络；`Hitchin equations` → Hitchin 方程。
- 原文 `De Rahm` 统一为规范拼写 de Rham；原文 `Sheafs` 译作“层”；`So SQM` 按 to SQM 理解（ch05 内无该标题，见 ch05 后续块）。
- 期望/猜想语气保留（“我们期望”“应当给出”“一个自然的猜想是”）。

## 疑点与译注

1. **(A.1) 处复辛形式写作 \(dp\,dx\)**，而 (A.2)(A.4) 均用 \(dp\,dq\)；源文如此。译文照排，并在 `yizhu` 中说明按上下文应读作 \(dp\wedge dq\)（仅此一处，不推广）。
2. **(A.4) 分母 \(\partial^2 u\)**：源文为 `\frac{\partial^2 W}{\partial^2 u}`（按 \(\partial u^2\) 更规范），译文照排未改，属原文排印问题。
3. 附录 A 源文 “We refer to the reader” 应为 “the reader”，译文按正常语序处理，未加注。
4. §B.1.3 源文 \(\partial_y(x,y^*)=0\) 漏写 \(h\)；译文按 \(\partial_y h(x,y^*)=0\) 排印并在此登记（纯漏字，不另加译注）。
5. 源文 “an Higgs field”“From branes so SQM”（§B.1.4 标题）为笔误，译文按 a Higgs field / to SQM 处理。
6. `CP bundle`（§B.1.3）含义不明（疑为 Chan–Paton 或复射影丛），保留“CP 丛”，未强解。
7. §10 标题原文 “Sheafs” 拼写有误，译文作“局部系统模空间上的层”。

## 编译校验

- 临时 wrapper `C:/Users/admin/Downloads/sy61qa/qa.tex`（未改 main.tex/preamble.tex/ch01）：`\setcounter{section}{8}` 后接 ch05；`xelatex` 两遍。
- ch04+ch05 合计 13 页，**0 error、0 overfull、0 underfull、0 undefined**；aux 中 (9.1)–(9.4)、(10.1)、(A.1)–(A.8)、(B.1)–(B.14) 的 `newlabel` 全部正确。
- 目视核对：§9/§10 编号正确；“附录 A 拉格朗日子流形与生成函数”“A.1 量子化”“附录 B \(\mathcal N=4\) 超对称量子力学的超对称 Berry 联络”“B.1/B.1.1/B.2” 编号正确；译注 2 正常。

## 遗留

- **附录编号（重要）**：`preamble.tex:43-46` 的 `\ctexset` 把 subsection 编号硬编码为 `\arabic{section}.\arabic{subsection}`，`\appendix` 后标题会印成“A.”而小节印成“1.1”。我最后一次落盘（15:31）用的是与 ch07 一致的星号标题 + 手工编号（`\section*{附录 A\quad…}` + `\addcontentsline`、`\subsection*{A.1 …}`、`\subsubsection*{B.1.1–B.1.4}`、`\subsection*{B.2 …}`），当时编译 13 页 0 error、编号 A/A.1/B/B.1/B.1.1 全部正确。此后 15:32 lead 的全局编号改写把 ch05 恢复为普通 `\section`/`\subsection`（286 行），若采用此版，须同时在 preamble 里把 subsection 的 number 模板改为 `\thesection.\arabic{subsection}`，否则附录小节仍会印“1.1”。两种方案请勿混用。
- p.40 的 (B.15) 起由 ch06 承接；本块止于 (B.14)，衔接处不要重复。
- 未编译整本；`\Loc`、`\Bun` 等宏沿用 preamble，术语待 glossary 定稿后统一回改。
