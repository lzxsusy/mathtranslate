# C-GEO-WHITTAKER — Whittaker 模型

> 状态：candidate / AI 读者评测待跑。本文所有引文来自 `ch03.tex`，行号以仓库 `源码/chapters/ch03.tex` 为准。

## 1. 概念定义

局部 Whittaker 模型是 $\dot G(K_x)$ 上满足左 $(\dot N(K_x),\Psi_x)$-等变、右 $\dot G(\cO_x)$ 不变并具有指定 Hecke 特征值的函数空间；整体模型由受限乘积 $W_\sigma=\prod_x'W_{\gamma_x,x}$ 给出；几何版本是 $\operatorname{Wh}(\dot{\Gr}_{G,x})\simeq\Rep(\check G)$。

## 2. 证据链

| ID | 来源 | 行 | 角色 |
|---|---|---|---|
| E1 | ch03.tex | 51-67 | 标准非退化 Whittaker 特征标 $\Psi_x$ 的构造：$\dot N(K_x)\to\bigoplus K_x\otimes\Omega_x\to k\to\Qell^\times$；$W(ug)=\Psi_x(u)W(g)$，右 $\dot G(\cO_x)$ 不变。 |
| E2 | ch03.tex | 69-82 | 局部 Whittaker 特征函数 $W_{\gamma,x}$ 的四条刻画，Casselman–Shalika 公式，以及 $\operatorname{Perv}^{\mathrm{Wh}}(\dot{\Gr}_{G,x})\simeq\Rep(\check G)$。 |
| E3 | ch03.tex | 84-93 | 整体 Whittaker 特征标 $\Psi=\prod_x\Psi_x$（在 $\dot N(F)$ 上平凡）与受限乘积 $W_\sigma=\prod_x' W_{\gamma_x,x}$；整体 Hecke 特征值条件。 |
| E4 | ch03.tex | 95-105 | Whittaker 展开 $\varphi:C^\infty((\dot N(\A),\Psi)\backslash\dot G(\A))\xrightarrow{\sim}C^\infty(\dot Q_1(F)\backslash\dot G(\A))_{\mathrm{cusp}}$，$W\mapsto\sum_{\gamma\in\dot N(F)\backslash\dot Q_1(F)}W(\gamma g)$；Piatetski-Shapiro–Shalika 自守性。 |
| E5 | ch03.tex | 106-108 | 局部几何形式 $\operatorname{Wh}(\dot{\Gr}_{G,x})\simeq\Rep(\check G)$（源文引 [Gai18] 的断言，不是本章证明）。 |
| E6 | ch03.tex | 31-39 | $T_x^d$ 的未归一化定义，以及归一化 Satake 参数 $\gamma_x$：$\Tr(\bigwedge^d\gamma_x)=q_x^{d(n-1)/2}\Tr(\bigwedge^d\sigma(\Fr_x))$；同一特征值为 $q_x^{-d(d-1)/2}\Tr(\bigwedge^d\gamma_x)$。 |
| E7 | ch03.tex | 109-113 | 手征积分 $\int_X^{\mathrm{ch}}\operatorname{Wh}(\dot{\Gr})\simeq\int_X^{\mathrm{ch}}\Rep(\check G)$ 是“预期有”，不是已证定理；下一步接到 $\LocSys_{\check G}$ 上的拟凝聚层。 |

## 3. 关系

| from | to | 关系 | 说明 |
|---|---|---|---|
| E1 | E2 | refinement | 局部特征标 $\Psi_x$ 加上 Hecke 特征值条件，细化成唯一归一化的 $W_{\gamma,x}$。 |
| E2 | E3 | input | 把每个位置的局部 Whittaker 函数取受限乘积，得到整体 $W_\sigma$。 |
| E3 | E4 | application | 整体 Whittaker 函数经 mirabolic 展开得到尖点自守函数。 |
| E4 | E5 | boundary | E5 是几何预览，不是从 E4 的函数论展开直接推导；几何化展开在 ch03.146-147，未收入本 thread。 |
| E2 | E5 | refinement | 局部 Whittaker 形式的范畴化是几何 Satake 的 Whittaker 实现。 |
| E1 | E3 | input | 整体特征标是局部特征标的乘积。 |
| E6 | E2 | input | 归一化 Satake 参数 $\gamma_x$ 把局部 $q^{-d(d-1)/2}\Tr(\gamma)$ 与整体 $q^{d(n-d)/2}\Tr(\sigma)$ 对齐为同一特征值。 |
| E5 | E7 | refinement | 局部 Whittaker 等价的手征积分化是 E7 的“预期”，不是已证定理。 |

## 4. 任务

### T01 (notation_repair, medium)

写出标准非退化 Whittaker 特征标 $\Psi_x$ 的构造，并说明 $W(ug)=\Psi_x(u)W(g)$ 中 $\Psi_x$ 作用在哪个群上。

期望要点：
- $\dot N(K_x)\to(\dot N/[\dot N,\dot N])(K_x)\simeq\bigoplus_{\alpha\in\Delta}K_x\otimes\Omega_x$。
- 经留数 $\mathrm{Res}$、迹 $\Tr_{k(x)/k}\circ\Sigma$、$\psi$ 到 $\Qell^\times$。
- $\Psi_x:\dot N(K_x)\to\Qell^\times$ 是乘性特征标；$W$ 定义在 $\dot G(K_x)$ 上，满足左 $\dot N$-等变。
- 上点表示 $\rho$ 移位；不要把它当成 $\GL_n$ 的普通矩阵坐标。

### T02 (state_theorem, hard)

列出 $W_{\gamma,x}$ 的四条刻画，并说明源文如何断言唯一性。

期望要点：
- $W_{\gamma,x}(1)=1$。
- 右 $\dot G(\cO_x)$ 不变。
- 左 $(\dot N,\Psi_x)$-等变。
- Hecke 特征值 $T_x^dW_{\gamma,x}=q_x^{-d(d-1)/2}\Tr(\bigwedge^d\gamma)W_{\gamma,x}$，$0\le d\le n$。
- 四条合起来是在 $\dot N(K_x)\backslash\dot G(K_x)/\dot G(\cO_x)$ 上的归一化特征函数；源文只断言存在唯一，未给唯一性证明，不能把外部球向量论证算作 E2。

### T03 (state_theorem, medium)

写出 Casselman–Shalika 公式，并说明源文对 $\lambda$ 非优势时只给了什么。

期望要点：
- $W_{\gamma,x}(t_x^\lambda)=q_x^{-\sum_i(i-1)\lambda_i}\Tr(\gamma,V^\lambda)$，$\lambda$ 优势。
- 非优势 $\lambda$ 时 $W_{\gamma,x}(t_x^\lambda)=0$。
- $V^\lambda$ 是最高权 $\lambda$ 的不可约 $\check G$-表示。
- 源文只给非优势时 $W=0$，没有解释原因；标准解释（Whittaker 函数支撑/几何 Satake）需外部，不能算 E2。

### T04 (compare_statements, hard)

说明 $\operatorname{Perv}^{\mathrm{Wh}}(\dot{\Gr}_{G,x})\simeq\Rep(\check G)$ 与背景中的几何 Satake 等价 $\operatorname{Perv}_{G(\cO)}(\dot{\Gr}_{G,x})\simeq\Rep(\check G)$ 的区别（后者是背景对照，不是 E2 的引文）。

期望要点：
- 背景几何 Satake 是 $G(\cO)$-等变反常层 $\operatorname{Perv}_{G(\cO)}(\dot{\Gr})\simeq\Rep(\check G)$；E2 只给 Whittaker 形式 $\operatorname{Perv}^{\mathrm{Wh}}\simeq\Rep(\check G)$。
- $\operatorname{Perv}^{\mathrm{Wh}}$ 是 Whittaker 等变版本，不是把整个 $\operatorname{Perv}$ 再命名一次，也不是把 $\operatorname{Perv}$ 商掉。
- 导出层面是 $D^{\mathrm{Wh}}(\dot{\Gr})\simeq D^b(\Rep(\check G))$，不是整个 $D(\dot{\Gr})$。
- 不要声称 $\operatorname{Perv}^{\mathrm{Wh}}$ 与 $\operatorname{Perv}$ 作为范畴相同。

### T05 (state_theorem, hard)

写出整体 Whittaker 函数 $W_\sigma$ 的定义与整体 Hecke 特征值条件；局部与整体的显示指数看起来不同，源文如何说明它们其实是同一特征值？

期望要点：
- $\Psi=\prod_x\Psi_x:\dot N(\A)\to\Qell^\times$，在 $\dot N(F)$ 上平凡。
- $W_\sigma=\prod_x' W_{\gamma_x,x}$ 是受限乘积。
- 整体条件：右 $\dot G(\cO)$ 不变、左 $(\dot N(\A),\Psi)$-等变、$T_x^dW=q_x^{d(n-d)/2}\Tr(\bigwedge^d\sigma(\Fr_x))W$。
- 源文 E6 用 $\Tr(\bigwedge^d\gamma_x)=q_x^{d(n-1)/2}\Tr(\bigwedge^d\sigma(\Fr_x))$ 定义归一化 Satake 参数；代入局部式得 $q_x^{-d(d-1)/2}\Tr(\bigwedge^d\gamma_x)=q_x^{d(n-d)/2}\Tr(\bigwedge^d\sigma(\Fr_x))$，所以两者是同一特征值。
- 不要只看两个显示指数就说“不同/不能等同”；差异被 $\gamma_x$ 的 $q^{d(n-1)/2}$ 吸收。

### T06 (state_theorem, hard)

陈述 Whittaker 展开映射 $\varphi$ 与 Piatetski-Shapiro–Shalika 自守性定理。

期望要点：
- $\varphi:C^\infty((\dot N(\A),\Psi)\backslash\dot G(\A))\to C^\infty(\dot Q_1(F)\backslash\dot G(\A))_{\mathrm{cusp}}$。
- $\varphi(W)(g)=\sum_{\gamma\in\dot N(F)\backslash\dot Q_1(F)}W(\gamma g)$。
- PSS 定理：对归一化 Hecke 特征函数 $W_\sigma$，$\varphi(W_\sigma)$ 实际左 $\dot G(F)$ 不变，得到尖点 Hecke 特征函数 $f_\sigma$。
- 这是 $\GL_n$ 的 mirabolic 形式；不要把 $Q_1$ 换成 $G$ 或把 $\varphi$ 说成到全 $L^2$ 的等距。

### T07 (boundary, medium)

$Q_1$ 是什么？为什么 Whittaker 展开的求和跑在 $\dot N(F)\backslash\dot Q_1(F)$ 上，而不是 $\dot N(F)\backslash\dot G(F)$？

期望要点：
- $Q_1=\begin{pmatrix}\GL_{n-1}&V_{n-1}\\0&1\end{pmatrix}$ 是 mirabolic 子群。
- $N\subset Q_1$；展开先到 mirabolic 商，再利用 PSS 自守性提升到 $G(F)$-不变。
- E4 只给求和形式；尖点收敛性在 ch03:125 另有陈述，不在 E4 的 95-105 范围，需另引。
- 不能把 $Q_1$ 说成 Borel 或 $\GL_n$ 本身。

### T08 (compare_statements, hard)

几何 Whittaker 范畴 $\operatorname{Wh}(\dot{\Gr})$ 与手征积分 $\int_X^{\mathrm{ch}}\operatorname{Wh}(\dot{\Gr})$ 各自是什么？源文哪一步用了“预期”？

期望要点：
- 源文 E5 没有定义 $\operatorname{Wh}$；$\operatorname{Wh}(\dot{\Gr}_{G,x})=\DMod(\dot{\Gr}_{G,x})^{N(K_x),\psi}$ 是标准解释/外部，回答时应标 `needs_source`。
- 局部等价 $\operatorname{Wh}(\dot{\Gr})\simeq\Rep(\check G)$ 是几何 Satake 的 Whittaker 形式。
- E7 的手征积分 $\int_X^{\mathrm{ch}}\operatorname{Wh}\simeq\int_X^{\mathrm{ch}}\Rep(\check G)$ 源文说“预期有”，不是已证定理。
- 它是局部到整体的桥梁：左边替代阿代尔 Whittaker 商，右边是 $\LocSys_{\check G}$ 上的拟凝聚层。

### T09 (compare_statements, hard)

有人把 $\operatorname{Wh}(\dot{\Gr})\simeq\Rep(\check G)$ 直接当成“局部几何 Langlands 等价”。源文 E5 实际支持到什么程度？（$\DMod$ 等价是背景对照，不是 E5）

期望要点：
- E5 只给局部 $\operatorname{Wh}\simeq\Rep(\check G)$；E7 只给手征积分的“预期”；两者都没有给 $\DMod(G(K))$ 与 $\LocSys_{\check G}$ 的等价。
- $\operatorname{Wh}$ 是 Whittaker 等变的局部实现，不是整个 $G(K)$-表示范畴。
- 不能从 E5 推出局部几何 Langlands 全等价。
- 若要谈 $\DMod$ 等价，需另引 ch13.tex:50 / 外部文献；它是背景，不能算 E5/E7。

### T10 (cross_source_synthesis, medium)

用一句话说明 Whittaker 模型在几何 Langlands 中的位置，并给出一个它不能单独证明的命题（外部背景命题）。

期望要点：
- Whittaker 模型把局部 Whittaker 特征标/函数与几何 Satake 的 $\Rep(\check G)$ 连接，并通过整体受限乘积/展开连接自守形式。
- 它是局部到整体的桥梁之一，不是几何 Langlands 全等价的证明。
- 不能单独证明 $\DMod(\Bun_G)$ 与 $\IndCoh_{\mathrm{Nilp}}(\LocSys_{\check G})$ 的全局等价（ch09.tex:20 是外部背景）；不能算 E5/E7。
- 不能把“预期”的手征积分等式当成定理。

## 5. 风险与边界

- E2 的 Casselman–Shalika 公式按 $\GL_n$ 写；一般约化群要换 $\sum_i(i-1)\lambda_i$ 的 $\rho$-移位表述。
- E7 的手征积分等式源文用“预期有”，只能作为几何 Langlands 的预测/框架，不是已证定理。
- Whittaker 模型不是局部几何 Langlands 全等价；后者是 $\DMod(G(K))$-模与 $\LocSys_{\check G}$ 的层范畴。
- 局部与整体的显示指数分别是 $q^{-d(d-1)/2}$ 与 $q^{d(n-d)/2}$，但 E6 的归一化 $\gamma_x$ 吸收 $q^{d(n-1)/2}$，两者是同一特征值；不要只说“不同”而漏掉归一化。
- $T_x^d$、$\operatorname{Perv}^{\mathrm{Wh}}$、$\operatorname{Wh}$ 是源文记号；E6 只给 $T_x^d$ 的积分定义，$\operatorname{Perv}^{\mathrm{Wh}}/\operatorname{Wh}$ 在 ch03 没有严格定义，本 thread 不把 $\operatorname{Wh}$ 等同于整个 $\operatorname{Perv}$ 或 $D$。
- `Perv^Wh` 是 perverse heart，`Wh`/`D^Wh` 是 DG/导出版本；三者不是同一个对象，ch03 未给严格字典，本 thread 只按源文记号使用。

## 6. AI 读者使用方式

先读 §1–§3，再逐题回答 §4；若任一题只能靠外部知识补全，标记 `needs_source`，不要用常识填空。