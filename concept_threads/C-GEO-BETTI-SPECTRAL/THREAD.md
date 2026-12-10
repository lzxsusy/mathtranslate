# Betti 谱叠与局部到整体定理：从 $\LocSys(Y)$ 到因子化 Hecke 作用

## 0. 一句话
Betti 谱叠 $\operatorname{Maps}(Y,B\check G)$ 的 $\operatorname{Perf}$ 作用由一族与有限集合映射相容的幺半函子 $\Rep(\check G)^{\otimes I}\to\End(\mathcal C)\otimes\LocSys(Y^I)$ 编码；Hecke 光滑/幂零支撑给出这个作用的可用性。

## 1. 源与范围
- 源：`08_source_code/SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版/源码/chapters/ch12.tex:10-78`。
- 8 条证据逐字 quote（quote 文本见同目录 `thread.json`）；覆盖 §12.1-§12.4。

## 2. 定义与约定
- $\LocSys(Y)=\{Y\text{ 上局部系统}\}\simeq\operatorname{Fun}(Y,\operatorname{Vect})$。这里 $\operatorname{Vect}$ 取 DG/稳定 $\infty$-范畴，函子看 $Y$ 的整个同伦型，不只 $\pi_1$（E1/E2）；若取普通 1-范畴，局部系统确实只依赖 $\pi_1$，这是常见混淆点。
- Betti 谱叠 $\operatorname{Maps}(Y,B\check G)$：$S$-点 $=\operatorname{Maps}(S\times Y,B\check G)$，等价于对称幺半函子 $\Rep(\check G)\to\QCoh(S)\otimes\LocSys(Y)$（E3）。层理论有相应结构时，还须满足右正合/右 $t$-正合条件。
- $\Perf(\operatorname{Maps}(Y,B\check G))$ 在 $\mathcal C$ 上的作用：一个幺半 DG 范畴作用，即幺半函子 $\Perf(\cdots)\to\End(\mathcal C)$（等价地 $\Perf(\cdots)\otimes\mathcal C\to\mathcal C$ 的模结构）；这里不展开模型。
- $H_I(V_I,\cF)$：沿有限集合 $I$ 的迭代 Hecke 变换，$V_I\in\Rep(\check G)^{\otimes I}$；Hecke 光滑：所有迭代 Hecke 变换落在 $\Shv^{\mathrm{all}}(\Bun_G)\otimes\LocSys(X^I)$（写 $X(\mathbb C)^I$ 亦可），即沿 $X^I$ 局部常值（E6）。
- $\Rep(\check G)_{\mathrm{Ran}}$ 指 Ran 空间上的因子化 $\Rep(\check G)$-模；$\LocSys^{\mathrm{dR}}_{\check G}$ 指 de Rham 局部系统谱叠。两者只按源文使用，不额外展开。

## 3. 主定理
**Betti 局部到整体定理（E4）**：$\operatorname{Perf}(\operatorname{Maps}(Y,B\check G))$ 在可对偶 DG 范畴 $\mathcal C$ 上的作用——或在允许相应完备化时，它的可呈示 $\QCoh$-完备化的作用——由每个有限 $I$ 的幺半函子
$$\Rep(\check G)^{\otimes I}\longrightarrow\End(\mathcal C)\otimes\LocSys(Y^I),$$
以及与有限集合映射相容的数据**编码**；$I\to J$ 时由对角映射 $\Delta:Y^J\to Y^I$ 给相容性方块。源文正文只说“由……编码”，没有给出可形式化的函子定义，也没有把“编码”加强为等价/全忠实；E4 所引图 p061-square.pdf 标出相容方块为 $Id\otimes\Delta^*$，但正文未把图内容写成文字定理。本 thread 不把图内容改写为文字定理。

**谱作用（E7）**：$\Shv^{\mathrm{all}}_{\mathrm{Nilp}}(\Bun_G)\simeq\Shv^{\mathrm{all}}(\Bun_G)_{\mathrm{Hecke-lisse}}$，故 $\operatorname{Perf}(\LocSys^{\mathrm{Betti}}_{\check G})\curvearrowright\Shv^{\mathrm{all}}_{\mathrm{Nilp}}(\Bun_G)$。

## 4. 与 de Rham 比较
- de Rham：$\Rep(\check G)_{\mathrm{Ran}}\to\QCoh(\LocSys^{\mathrm{dR}}_{\check G})$，核很大，是消失猜想的来源（E5）。
- Betti 侧：$\Delta_!:\LocSys(Y^J)\to\LocSys(Y^I)$ 一般非幺半；源文用 $\mathrm{pt}\to S^1$ 说明会出现无限 Jordan 块，不能朴素取余极限（E8）。
- **例子范围警告**：E4 写的是 $\Delta:Y^J\to Y^I$（$I\to J$）；E8 的 $\mathrm{pt}\to S^1$ 不属于同一 $Y$ 的这个对角族（$J=\varnothing$、$I=\{\mathrm{pt}\}$ 时无 $\{\mathrm{pt}\}\to\varnothing$），所以它不是 E4 中同一个 $\Delta$ 的形式化反例。E8 与 E4 的记号同为 $\Delta:Y^J\to Y^I$；引用时只保留“$\Delta_!$ 一般非幺半”的结论。
- **为什么不是只看 $\pi_1$**：$\LocSys(Y)=\operatorname{Fun}(Y,\operatorname{Vect})$ 是 $\infty$-函子，测试对象 $S$ 的 $S$-点看 $S\times Y$ 的同伦型；只有把 $\operatorname{Vect}$ 降为普通 1-范畴时，才退化为 $\pi_1$ 表示。源文没有给具体连通反例，本 thread 也不强行造一个；如 $K(\pi,1)$ 情形，$\LocSys$ 退化为 $\pi_1$ 表示，这是解释性补充。

## 5. 常见误读
1. $\LocSys(Y)$ 只看 $\pi_1$——在 DG/稳定约定下错；依赖整个同伦型。普通 1-范畴读法下才会只看 $\pi_1$，不要把两种约定混用。
2. Betti 局部到整体 = $\operatorname{Perf}$ 作用等于 $\QCoh$ 作用——错；定理以 Perf 作用为主，$\QCoh$-完备化是同一结论的替代形式：不能说两者相同，也不能说两者无关/另一个定理。
3. 所有 $\Delta_!$ 都幺半——错；$\mathrm{pt}\to S^1$ 已产生无限 Jordan 块。注意该映射不属于 E4 的 $I\to J$ 对角族，只作直观说明。
4. 幂零支撑与 Hecke 光滑只是单向——源文说 AGKRRV 加强为等价；AGKRRV/NY19 是二手转述，不作为逐字 quote。

## 6. 证据表
| 证据 | 源 | 页 | 关系 | 作用 |
|---|---|---|---|---|
| E1 | `ch12.tex:10-16` | [60] | definition | 定义 LocSys(Y) 为 Y 上局部系统范畴，等价于 Fun(Y,Vect) / 常值图表的极限。 |
| E2 | `ch12.tex:17-19` | [60] | boundary | 注：LocSys(Y) 依赖同伦型而非只依赖 pi_1(Y)，即使 Y 连通。 |
| E3 | `ch12.tex:26-32` | [60] | definition | Betti 谱叠 Maps(Y,B\check G) 的点函子：S-点 = Maps(S×Y,B\check G)，等价于对称幺半函子 Rep(check G)→QCoh(S)⊗LocSys(Y)。 |
| E4 | `ch12.tex:33-40` | [60, 61] | mechanism | Betti 局部到整体定理：Perf(Maps(Y,B\check G)) 的作用由每个有限 I 的幺半函子 Rep(check G)^{⊗I}→End(C)⊗LocSys(Y^I) 及对角相容性编码。 |
| E5 | `ch12.tex:46-55` | [61] | boundary | de Rham Ran 比较中因子化数据与 QCoh 作用的比较；Δ_! 技术说明在 E8。 |
| E6 | `ch12.tex:62-70` | [61] | definition | Hecke 光滑的定义（迭代 Hecke 变换落在 Shv^all(Bun_G)⊗LocSys(X^I)）；为 T05/T06 提供定义基础。 |
| E7 | `ch12.tex:73-78` | [61, 62] | mechanism | 幂零支撑 ⇒ Hecke 光滑（AGKRRV 加强为等价，源文转引），故得到 Perf(LocSys^Betti_checkG) 对 Shv_Nilp^all(Bun_G) 的谱作用。 |
| E8 | `ch12.tex:57-59` | [61] | boundary | Δ_! 一般并非幺半函子；pt→S^1 产生无限 Jordan 块；不能把 Hecke 数据朴素取余极限成单个幺半范畴。 |

## 7. 任务
| 任务 | 类型 | 证据 | 要求 |
|---|---|---|---|
| T01 | state_theorem | E1,E3 | 写出 $\LocSys(Y)$ 的定义与 Betti 谱叠 $\operatorname{Maps}(Y,B\check G)$ 的点函子描述。 |
| T02 | explain_mechanism | E1,E2,E3 | 解释为什么 $\LocSys(Y)$ 不能只由 $\pi_1(Y)$ 决定；说明在什么范畴约定下成立，以及普通 1-范畴读法为何会退化到 $\pi_1$。 |
| T03 | state_theorem | E4 | 陈述 Betti 局部到整体定理的因子化数据，并说明相容性方块由什么映射给出（正文与图分别说了什么）。 |
| T04 | explain_mechanism | E4,E8 | 解释为什么不能把 Betti 侧的 Hecke 数据朴素地取余极限，得到一个幺半范畴；$\Delta_!$ 的问题在哪里？ |
| T05 | state_theorem | E6 | 写出 Hecke 光滑层 $\cF\in\Shv^{\mathrm{all}}(\Bun_G)$ 的定义（用迭代 Hecke 变换与 $\LocSys(X^I)$）。 |
| T06 | explain_mechanism | E4,E6,E7,E8 | 把「幂零奇异支撑 → Hecke 光滑 → 谱作用」写成一条链，并说明 AGKRRV 把哪一步加强为等价。 |
| T07 | compare_statements | E4,E5,E8 | 比较 Betti 局部到整体定理与 de Rham Ran 构造：各自的对象、核/困难、以及为什么 de Rham 侧出现消失猜想。 |
| T08 | error_detection | E2,E4,E8 | 下面三种说法错在哪里：(a)「$\LocSys(Y)$ 只依赖 $\pi_1(Y)$」；(b)「Betti 局部到整体定理说 $\operatorname{Perf}$ 作用等于 $\QCoh$ 作用」；(c)「所有 $\Delta_!$ 都是幺半函子，所以可以放心取余极限」。 |

## 8. 质量与缺口
- 源文：`ch12.tex:10-78`；8 条证据逐行 quote（quote 在 `thread.json`）；未做 PDF 逐页人工核。
- 公式：KaTeX 65 个公式 0 错；`pdf_checked=false`、`human_reviewed=false`。
- 验收：B0 27/30 PASS；B2 28/30 PASS、0 HF。`pdf_checked=false`、`human_reviewed=false` 仍记录。
