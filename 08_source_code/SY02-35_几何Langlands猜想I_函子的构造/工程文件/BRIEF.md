# SY02-35 工程简介（BRIEF）

> 本文件是工程的总入口：开工前读它，交付后核对它。写法照 `SY02-34` 体例。

## 一、原文表

| 项 | 内容 |
|---|---|
| 原题 | *Proof of the Geometric Langlands Conjecture I: Construction of the Functor* |
| 作者 | Dennis Gaitsgory, Sam Raskin |
| 版本 | arXiv:2405.03599v3 [math.AG]，2025 年 9 月 30 日提交，正文印 date 为 Oct 2, 2025 |
| 规模 | 43 页；正文约 99.5 K 字符；无图（全部交换图为版面矩阵） |
| 结构 | Introduction（§0.1–0.6）／§1 de Rham 构造／§2 证 Thm 1.6.2／§3 Betti 构造／§4 证 Thm 3.4.4／§5 受限与全体／§6 Hecke 特征层／References |
| 文件名 | `04_Gaitsgory-Raskin_GLC-I_Construction-of-the-Functor_2405.03599v3_43p.pdf` |
| 底本位置 | 不入库。来源见 `工程文件/work/原文/来源.txt`；逐页文本在 `工程文件/work/pages/`（`**/pages/` 已被 .gitignore 忽略，不随仓发布） |

## 二、原文性质

研究论文（research article），是"证明几何 Langlands 猜想"五篇系列的第一篇。整个项目由 D. Arinkin、D. Beraldo、L. Chen、J. Faergeman、D. Gaitsgory、K. Lin、S. Raskin、N. Rozenblyum 合作完成，五篇各由其中若干人署名。本篇**不证明** GLC 本身，而是完成三件事：(一) 无条件造出 Langlands 函子的一侧并给出唯一性刻画；(二) 证明猜想的四个版本互相等价；(三) 在 GLC 成立的假设下给出 Hecke 特征层的结构定理。属于原创预印本，不是讲义、不是综述，必须逐条翻译。

## 三、一句话主旨

对特征 0 的曲线 $X$ 与连通约化群 $G$，用真空 Poincaré 层造出从自守侧 $D\text{-}mod^{1/2}(\mathrm{Bun}_G)$ 到谱侧 $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LS}_{{}^LG})$ 的 Langlands 函子 $L_G$ 的粗化版本，证明它落在正确的有界性区间内，从而得到 $L_G$ 与唯一性刻画；再用 Betti 侧与受限版本把猜想诸形态归约为同一个等价命题。

## 四、五步逻辑链

1. **定两侧范畴。** 自守侧 $D\text{-}mod^{1/2}(\mathrm{Bun}_G)$ 是半步扭曲的 D 模范畴（§1.1）；谱侧 $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LS}_{{}^LG})$ 是奇异支撑落在幂零锥内的归纳凝聚层范畴（§1.1）。Hecke 函子的全体作用给出 $\mathrm{QCoh}(\mathrm{LS}_{{}^LG})$ 在自守侧的幺半作用，即"谱作用"（§1.2）。
2. **造粗化函子。** 用真空 Poincaré 层 $\mathrm{Poinc}^{\mathrm{Vac},glob}_{G,!}$（§1.3，其关键点是某条线丛有典范平方根，Prop 1.3.3），得到 $\mathrm{QCoh}(\mathrm{LS}_{{}^LG})$ 线性函子的右伴随 $L_{G,\mathrm{coarse}}$（§1.4），并用两条性质把它刻画死。
3. **拿到主定理。** Thm 1.6.2 断言 $L_{G,\mathrm{coarse}}$ 把紧对象送到最终余连通对象；于是 $L_G$ 落在 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 内且被唯一刻画（Cor 1.6.5），GLC 就是"$L_G$ 是等价"（Conj 1.6.7）。证明归结为两条有界性：紧对象下方有界（Prop 2.1.1）与左有界振幅（Thm 2.1.2）。
4. **平移到 Betti 侧并做版本比较。** §3 用平行构造得到 $L^{\mathrm{Betti}}_G$ 与 Betti GLC（Conj 3.4.7）；Thm 3.5.2 由 de Rham 情形推出 Betti 情形，Thm 3.5.6 证明四个版本（de Rham／受限 de Rham／Betti／受限 Betti）的等价性互相等价。§5 再用缓增子范畴与 Eisenstein 生成性把"受限与全体"也归约掉。
5. **用 GLC 换结构定理。** §6 在 $L_G$ 为等价的假设下，证明 Hecke 特征层 $F_\sigma$ 正则奇异、奇异支撑在幂零锥、落在心内、半单，并且（新结论）当 $g\ge 2$、$Z_G$ 连通时特征闭链恰为 $[\mathrm{Nilp}]$。

## 五、分块表

分块由 `04_playbook/tools/translate_kit.py prep` 生成（`--pages-per-chunk 6`，实际按节调成 9 块），见 `工程文件/work/chunks.json`。

| 块 | 原文范围 | PDF 页 | 原文文件 | 目标文件 | 状态 |
|---|---|---|---|---|---|
| ch01 | 封面、目录、Introduction 开头、§0.1（de Rham 情形） | 1–5 | `pages/p001–p005.txt` | `源码/chunks/ch01.tex` | 待译 |
| ch02 | §0.2（Betti 情形）起、§0.3（各版本比较）、§0.4、§0.5、§0.6、§1.1 | 6–10 | `pages/p006–p010.txt` | `源码/chunks/ch02.tex` | 待译 |
| ch03 | §1.2（谱作用）、§1.3（真空 Poincaré 层）、§1.4（粗化版本） | 11–15 | `pages/p011–p015.txt` | `源码/chunks/ch03.tex` | 待译 |
| ch04 | §1.5（$G=T$）、§1.6（主结果）、§1.7、§1.8 | 16–20 | `pages/p016–p020.txt` | `源码/chunks/ch04.tex` | 待译 |
| ch05 | §2 开头、§2.1（策略）、§2.2、§2.3 | 21–25 | `pages/p021–p025.txt` | `源码/chunks/ch05.tex` | 待译 |
| ch06 | §2.4、§2.5、§3 开头、§3.1（Betti 自守范畴） | 26–30 | `pages/p026–p030.txt` | `源码/chunks/ch06.tex` | 待译 |
| ch07 | §3.2–§3.5（Betti Hecke 作用、真空层、构造、比较） | 31–35 | `pages/p031–p035.txt` | `源码/chunks/ch07.tex` | 待译 |
| ch08 | §4 开头–§5.1（证 Thm 3.4.4、受限 vs 全体的 de Rham 侧） | 36–40 | `pages/p036–p040.txt` | `源码/chunks/ch08.tex` | 待译 |
| ch09 | §5.2–§5.5、§6（含 References） | 41–43 | `pages/p041–p043.txt` | `源码/chunks/ch09.tex` | 待译 |

> 注：块边界按 PDF 页切，允许一节跨两块。跨块的节由后一块在开头补一句衔接（`work/handoff/` 里交接），不重复译。

## 六、完稿对账

- 原文 43 页／9 块；译本实际 59 页（封面 + 摘要 + 译者说明 + 2 页目录 + 正文 51 页 + 参考文献 2 页），37 条译注。
- 原文无图，因此本工程不需要 `源码/figures/`；若确有需裁图核对的地方，用 `04_playbook/tools/crop.py` 只裁局部。
- 定理类条目（Theorem/Lemma/Proposition/Corollary/Definition/Conjecture/Remark/Example/Claim/Notation）译文数量须落在原文的 0.6–1.6 倍之内（`kit check` 自动核）。
- 参考文献 21 条（`[AG]`…`[Ra]`），译文照排，缩写不改。
- 目录只有两级（节／小节），不设三级。

## 七、施工流程（每块六步）

1. 读契约卡 `工程文件/work/contracts/chNN.md`，不读别的块。
2. 读本块原文 `pages/`（整块读完再动笔，不许边读边译）。
3. 对着 `work/glossary.tsv` 与 `work/definitions.tsv` 定术语；新概念先登记再落笔。
4. 写 `源码/chunks/chNN.tex`：保留原文编号（公式 `(n.m)`、条目 `n.m.k`），译注用 `yizhu` 环境并带 `[来源：…]`。
5. 收尾三件：`work/handoff/chNN.md`（≤200 字交接）、`work/reports/chNN.md`（5 行）、`work/cost_log.tsv` 追加一行。
6. 回填契约卡状态，交给下一块。

## 八、质量标准

- 术语一律用 `glossary.tsv` 的定译；新术语进 `definitions.tsv` 并给依据等级。
- 译注密度 ≤3 条／千字；每条必须带 `[来源：…]`（A/B/I 级之一）或 `[译者按（无外部依据）…]`。
- 来源黑名单（`01_数学文献翻译纪律.md` §3）：知乎、百度百科、CSDN、简书、博客园、公众号、视频课笔记——不看不引。
- 公式必须回页面图逐符号核对；PDF 文本层把上下标拆行（见"已知坑"），直接照抄必错。
- 中文之间不用半角标点；定理名首次出现给英文原名。（`kit check` 自动核）

## 九、交付物

1. `源码/`：`main.tex`、`preamble.tex`、`chunks/ch01–ch09.tex`。
2. `成品/SY02-35_几何Langlands猜想I_函子的构造_v1.0.pdf`（xelatex 编译）+ `成品/投稿信息.md`。
3. `工程文件/`：BRIEF（本文件）、`work/通读笔记.md`、`疑点清单.tsv`、`glossary.tsv`、`definitions.tsv`、`contracts/`、`handoff/`、`reports/`、`cost_log.tsv`。
4. 资料卡：`datasets/sy0235/`（格式照 `datasets/glc/SCHEMA.md`）。

## 十、已知坑

1. **PDF 文本层上下标拆行**：`D-mod 1` / `2 (BunG)` 其实是 $D\text{-}mod^{1/2}(\mathrm{Bun}_G)$；`LS ˇ` / `G` 是 $\mathrm{LS}_{{}^LG}$。凡带上下标处必须回页面图。
2. **括号错码**：文本层里 `\u0010` `\u0011` 是 `(` `)` 的错码，不是原文内容。
3. **对偶群记法**：原文写 $\check G$、$\mathrm{LS}_{\check G}$，本译本统一 `${}^LG$`、`\mathrm{LS}_{{}^LG}`（`\LG`、`\LS`）。
4. **页眉笔误**：原文页眉印作 "PROOF OF THE **THE** GEOMETRIC LANGLANDS CONJECTURE I"，属排印重复，不译、不改，也不作译注。
5. **目录页码单独成行**：文本层把目录条目与页码拆成两行，做目录时按 TOC 顺序人工配对，不要按行号机械取。
6. **文献缩写**：`[AG]`、`[AGKRRV]`、`[FR]`、`[Be1]` 等是作者自定义缩写，与参考文献条目一一对应，**不翻译、不展开**，仅在参考文献处保留原名。
7. **原文的 "Sect." 与 "§"** 混用，译本统一作"§"。
8. **半步 twist**：$D\text{-}mod^{1/2}$ 的 $1/2$ 是 twist 的半步归一化（扭转一个线丛的平方根），不是"半个 D 模"，首次出现处已加译注。
9. **`sample.tex` 不编译**：`工程文件/work/sample.tex` 是文风样板（译自 p.2），供译手对齐语感，不 `\input` 进 `main.tex`，也不参与 `kit check` 的定理计数。

## 十一、状态（2026-11-25 完成 v1.0）

- [x] 通读（43 页全读）、通读笔记、疑点清单（未解 0）、glossary（39 条）、definitions（15 条）
- [x] 样板段（`work/sample.tex`）
- [x] 契约 9 张 → `kit gate` ✓
- [x] ch01–ch09 译文（9 块全部落地，约 104.5 K 字符）
- [x] `kit check` ✓（9 chunk / 104,366 字符；定理类 62 : 60；译注 37 条、缺来源 0；黑名单 0；无残留）
- [x] xelatex 编译（3 遍，0 error、0 Overfull，59 页）
- [x] 成品：`成品/SY02-35_几何Langlands猜想I_函子的构造_v1.0.pdf`、`成品/投稿信息.md`、`成品/译注汇总.md`
- [x] 资料卡：`datasets/glc1/`（11 张，lint error 0）

### v1.0 遗留（v1.1 可做）

1. 原文 §0.4 与 §6.3 的重复引用式条目未单独成环境，故定理类条目数 60 略少于原文的 62（比值 0.97，在闸门区间内）。
2. `
outenote` 未使用（本工程为单篇论文，无跨章前置定义需求）。
3. 资料卡 `nilpotent-cone` 与 `spectral-stack` 依赖 [AG] §11.1.5 与 [AGKRRV] §4.1 的外部定义，底本内只能给「两句刻画 + 引用」。
