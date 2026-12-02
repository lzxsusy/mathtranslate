# 03-13 块报告

## 1. 基本信息

| 项 | 内容 |
| --- | --- |
| 块号 | 03-13 |
| 底本 | `C:\Users\admin\Downloads\bd_src\chunks_v2\03-13.txt`（UTF-8，540 行） |
| 原书页 | p.244–p.252（印刷页码，共 9 页） |
| PDF 页 | p.246–p.254 |
| 译文 | `源码/chapters/03-13.tex`（31,567 字节，UTF-8，无 BOM） |
| 排版测试 | `C:\Users\admin\Downloads\bd_src\_work\03-13\test.tex`（`\input{preamble}` + 本块），xelatex 编译通过，6 页，无错误、无缺字、无 Overfull hbox |

块内为 §3.9“手征微分算子”的后半部分（3.9.11–3.9.20），条首为定理/命题/引理证明与“经典对应”的收尾，条尾落在练习（3.9.21 起属下一块 03-14，未译）。

## 2. 编号段落清单（10 条）

| # | 编号 | 印刷页 | 类型 |
| --- | --- | --- | --- |
| 1 | 3.9.11. | 244 | 正文（手征包络 $U(\mathcal{L})^\flat$、PBW 定理） |
| 2 | 3.9.12. | 245 | 正文（通常李代数胚的 PBW 定理，另一个证明） |
| 3 | 3.9.13. | 246 | 正文（上述定理的证明：(a)(b)(c)） |
| 4 | 3.9.14. | 248 | 正文（3.9.11 定理的证明） |
| 5 | 3.9.15. | 248 | 正文（PBW 定理的群胚重述） |
| 6 | 3.9.16. | 248 | 正文（DG 手征李代数胚 $\mathcal{L}_\mathcal{C}$） |
| 7 | 3.9.17. | 248 | 正文（DG 手征扩张的存在唯一性 + 引理 + 证明） |
| 8 | 3.9.18. | 250 | 正文（重要例子：$DR$ 的 DG cdo） |
| 9 | 3.9.19. | 250 | 正文（$\mathcal{T}$ 与 $\mathcal{T}^\flat$ 的显式描述 + 注） |
| 10 | 3.9.20. | 251 | 正文（$\mathcal{P}^{ch}\rightsquigarrow\mathcal{PT}$ 反等价 + 命题 + 例 + 练习） |

引导词统计：定理 2（3.9.11 后、3.9.12 后）、引理 2（3.9.13 内、3.9.17 内）、命题 2(3.9.17 前、3.9.20 内)、问题 1、注 1、例 2（3.9.20 内“例”、3.9.20 末“练习”）、练习 1、证明 6。

## 3. 与任务书“编号段落数 = 11”的差异说明（已核实）

任务书写“编号段落 11 个，首 3.9.11.，末 3.9.17.”。逐行核对 `chunks_v2/03-13.txt` 后确认这 11 是**折行误计**：

- 源文第 90 行为 `3.9.12 such that the morphism L → L♭, l ↦→ 1R ⊗ l is a morphism of Lie algebras`（3.9.13(a) 段落的折行续行），行首"3.9.12"是交叉引用而非条号，被误计 1 次；
- “末 3.9.17”是陈旧边界信息：块的实际结尾为 3.9.20（p.251），而 3.9.17 位于 p.248–250。任务书里 block_end 一栏写的是“BLOCK END MARKER: 3.9.17. The following proposition can be considered as a version of 3.9.8 for L replaced by a single super symmetry:”，这是 p.248 第三段开头，不是块尾；源文 chuchk 末尾还有 3.9.18–3.9.20 与练习，若按 3.9.17 截断会丢 3 页半内容。已按用户指示以源文三节（此处仅 §3.9 一节）的编号段落为准。

以源文为准：3.9.11–3.9.20 共 **10** 个编号段落，末条为 3.9.20。

## 4. 交付内容与自检

| 检查项 | 结果 |
| --- | --- |
| `grep -c '\\srcnum'` | **10** = 源文编号段落数 10 ✅ |
| 编号与源文逐一对照 | 3.9.11–3.9.20 全部一致，无重号、无跳号 ✅ |
| 独立编号公式 | 9 个：3.9.11.1、3.9.13.1、3.9.13.2、3.9.13.3、3.9.15.1、3.9.16.1、3.9.20.1、3.9.20.2（另 (3.9.13.2) 正文引用），均用 `\begin{equation*}\tag{...}` ✅ |
| `grep -c '^% \[p\.'` | **9** = 页数 9（p.244–p.252 各一行）✅ |
| `\begin` / `\end` | 各 8，全部配对（equation* 8 组）✅ |
| 花括号 | 差值 0 ✅ |
| `$` 计数 | 1292，偶数 ✅ |
| Markdown 围栏 | 0 ✅ |
| 禁用命令 `\newcommand`/`\def`/`\label`/`\ref`/`\cite`/`\documentclass` | 0 ✅ |
| 无省略、无合并、无概括 | 9 页逐段全译，含全部 10 条脚注（编号沿用全文计数 85–91）✅ |
| 编译 | xelatex 通过，0 错误、0 缺字告警、0 Overfull hbox（Overfull 已由测试环境确认无）✅ |

中文字数（汉字字符数，不计标点与西文）：**3724**。

## 5. 记号与术语处理

- 李代数胚一律 `\mathcal{L}`/`\mathcal{L}^\flat`（3.9.11 及 3.9.13(a) 之后），李代数用斜体 `L`；3.9.12 起源文本身切换为斜体 `L`/`L^\flat`（李代数胚），已如实照录，与 03-12 的 `\mathcal{L}` 约定一致。
- `\mathcal{T}=\mathcal{T}(\mathcal{L}):=\mathcal{L}^0_\mathcal{C}`、`\mathcal{T}^\flat:=\mathcal{L}^{\flat0}_\mathcal{C}`、`\iota=\iota^0`、`\iota^\flat=\iota^{\flat0}`（源文上标 0，非下标）。
- de Rham–Chevalley 荷用 `\eth`（源文 ð），`\mathcal{C}_\mathcal{C}` 型双下标按源文排：`\mathcal{L}_\mathcal{C}`、`\mathcal{L}^\flat_\mathcal{C}`、`\mathcal{C}=\mathcal{C}_R(\mathcal{L})`。
- 首现术语（中文（English））：手征包络（chiral envelope）、Poincaré–Birkhoff–Witt 滤过、PBW 态射、手征 $R$-代数、刚性化 $B$-扩张、扭张量积（twisted tensor product）、de Rham–Chevalley 复形、de Rham–Chevalley 荷（de Rham–Chevalley charge）、Kodaira–Spencer 映射、切代数胚（tangent algebroid）、Tate 扩张、Baer 和/Baer 差、主齐性空间（torsor）、弱 $G$-等变、Miura oper、jet 概形。固定不译词（operad、Coisson、Ran、BRST 等）按 STYLE_GUIDE 保留拉丁原文，未改动术语表任何条目。

## 6. 存疑与处理（源文自身小疵，均按上下文译出）

1. **p.246，3.9.13(a)**：“the trivial R-module extension $\mathcal{L}^\flat:=B\oplus R\otimes L$”与“the adjoint action of $\mathcal{L}\subset\mathcal{L}^\flat$ on $A\subset\mathcal{L}^\flat$”中的 `A` 应为 `B`（$\mathcal{L}^\flat$ 是 $B$-扩张），已按 `B` 译，语义不受影响。
2. **p.246，3.9.13(b)**：原文“$\mathcal{V}^0=U(B,L)\to U(B,L)^\flat$”中 $\mathcal{V}^0$ 未加下标，照录。
3. **p.244**：源文 $\phi^\flat$ 与 $\varphi$ 字形混用（$\phi^\flat:\mathcal{L}^\flat\to A$、$\varphi:=\phi^\flat|_B$、p.245 的 $\phi:\mathcal{L}\to\gr_1U(\mathcal{L})^\flat$）。译文统一为 `\varphi^\flat`（外部手征态射）、`\varphi`（$B\to A$ 及 3.9.13 的 $\varphi,\varphi_L,\varphi^\flat$）、`\phi`（$\mathcal{L}\to\gr_1$ 与 p.250 的 $R^\ell[\mathcal{D}_X]$-线性态射），不改变数学内容。
4. **p.252 练习**：原文“$H^0_{BRST}(L.A)$”的点号按逗号 $H^0_{BRST}(\mathcal{L},A)$ 处理。
5. **p.247**：“$K[1]\oplus\mathcal{L}_R$”中的 $\mathcal{L}_R$ 即 $R\otimes\mathcal{L}$，沿用源文记号未改写。
6. **p.250**：$\mathfrak{gl}(\mathcal{L})$ 在源文为花体 $\mathcal{L}$（同一对象的两种排法），已按页照录。

## 7. 图表与跳过内容

- 图：**无**。表：**无**。tikz-cd 未使用。
- 块内无任何省略；未翻译 3.9.21（属 03-14）、未翻译 p.244 上方页眉/页码（非正文）。
- 脚注 82–84 属 3.9.10（03-12 已译），本块未重复；本块新译脚注 85–91 共 7 条（源文脚注编号连续 85、86、87、88、89、90、91），全部保留。

## 8. 结论

块 03-13 译文完整（p.244–252，9 页，10 个编号段落，9 个编号公式，7 条新脚注），与源文编号、页码、公式逐一对应；`\srcnum` 与页标记计数、括号配对、编译检查全部通过；与任务书“11 段/末 3.9.17”的差异已在第 3 节说明。
