# hit06 NOTES —— 选卡逻辑、与正文的对应、待核项

## 1. 这 30 张卡是怎么选的

三条标准，按优先级：

1. **主线节点**：没有这张卡，读者会断线的地方。例如 `spectral-curve`（§2.1 的谱对应）、`prym-variety`（§2.2 的对偶语言）、`g2-spectral-curve`（§5.3 的六次方程）、`fq-involution`（全文主定理）。
2. **计算节点**：文中「读者最可能算不出来」的步骤单独出推导卡。6 张推导卡全部是这种：
   - `spectral-curve-exact-sequence`：正合列 (1) 与 `deg U` 的 GRR 计算；
   - `prym-norm-map`：Nm 的定义、连通性、对偶为商；
   - `sp-so-spectral-correspondence`：`L₀=U⊗p*K^{−m+1/2}` 的指数为什么是 `−m+1/2`；
   - `g2-two-coverings`：`S→C→Σ` 的覆盖链与 (19)；
   - `cameral-quotient`：W 的两个商给出 S 与 S∨；
   - `cubic-invariance`：(29)(30) 到 p.31 最终公式的局部计算。
3. **易混概念**：两两成对、初学者容易混的，各出一张并互相 `related`：
   - 谱曲线 vs cameral 曲线（`spectral-curve` ↔ `cameral-curve`）；
   - 对偶阿贝尔簇 vs Jacobian 自对偶（`dual-abelian-variety` ↔ `jacobian-self-duality`）；
   - Prym vs 两个 Prym 之交（`prym-variety` ↔ `intersection-of-pryms`）；
   - Thaddeus 指出的错误 vs 本文的更正（`so-duality-theorem` ↔ `thaddeus-correction`）。

**没有单独出卡的**：§1 引言（其内容进入 `hitchin-fibration`、`jacobian-self-duality`、`fq-involution` 的 summary）；参考文献；致谢；§5.2 的 Lie 代数细节（并入 `g2-spectral-curve` 的公式）；§6.4 的切空间分解（并入 `d6-action`）。

## 2. 卡与正文的对应

每张卡的 `sources[0].anchor` 直接指向正文 chunk 的行号，`quote` 是同一页上的逐字英文。对应关系可用 `MAP.md` 反查。几个关键锚：

| 卡 | 正文位置 | 页 |
| --- | --- | --- |
| `concept/spectral-curve` | `ch-2.tex:9-19` | 3 |
| `deriv/spectral-curve-exact-sequence` | `ch-2.tex:15-19` | 3 |
| `concept/prym-variety` | `ch-2.tex:43-49` | 4 |
| `concept/g2-spectral-curve` | `ch-5a.tex:71-79` | 16 |
| `deriv/g2-two-coverings` | `ch-5b.tex:55-73` | 18 |
| `concept/cameral-curve` | `ch-6.tex:90-91` | 25 |
| `deriv/cubic-invariance` | `ch-6.tex:227-250` | 30 |

## 3. 底本笔误与处理

核查时发现三处底本自身的问题。卡片与正文都**如实保留原文**，另加说明，不静默改正：

1. **p.21**（§5.5 末）：三形式表达式把同一项 `ω(Φ′K_Ωv₁,v₂)s₃` 连写三次，按上下文应为 `s₃ / s₁ / s₂` 的循环置换。已核对 PDF 原图（`工程文件/work/png/p21.png`），确认是排印错误而非 OCR 问题。处理：正文照录 + 【译注】。
2. **p.26**（§6.4）：条件印作 `(1+r²+r⁴)+s(1+r²+r⁴)x=0`，第一项缺被作用的向量 `x`；按上下文应为 `(1+r²+r⁴)x+s(1+r²+r⁴)x=0`。处理：正文照录 + 【译注】。
3. **p.18**（§5.4）：文中用 `Λ³(W⁺)*` 而 (17) 写 `Λ³W⁺`，指数符号一正一负；两者在不同扭化约定下相容（`Λ³(W⁺)*=Λ³W⁺⊗p_C*K^{−9}` 的量级），正文按原样保留，卡片 `intermediate-curve` 的 pitfalls 提示了这一点。

## 4. 待核项

- **文献信息**：[25] M. Thaddeus, (private communication) August 20th (2001) 无法核；[10]（cameral 曲线的出处）、[16]（作者自己的前作）只按底本照录，未核实具体页码（[16] p.108 是底本自己引的，已照录）。
- **§4.3 的计数**：`2^{4m(g−1)}` 与 `2^{4m(g−1)−1}` 的推导依赖「每个 D 点选 ±e」的独立性与「±1 作用自由」两点，文中只给结论，卡片按原文转述，未补证。
- **命题 5 的引用**：底本说「The result follows from the more general results of Carocca et al [7]」，未展开，卡片照录并注明「未重证」。
- **摘要中的公式**：摘要给的是 `(f, 1/54 f³ − q)`，与 §6.5 的 `q∨=f³/54−q` 一致；§1 正文亦同。无冲突。

## 5. 与 kp08 的差异

- 结构、工具、index/MAP 生成方式完全照 kp08。
- **新增 `terms.tsv`**：kp08 没有术语表，本集按 BRIEF 要求加入 136 条，与译注本正文的《术语表》逐条一致（同一份文件复制）。
- `check_quotes.py` 按本工程的页标记（`===== PDF PAGE n =====`）分页，并处理了「页界跨 chunk 文件」的情形（第 2、5、14 页）——kp08 的底本是 `\f` 分页、无此问题，这一处是本集特有改动。

## 6. 写作纪律

- 卡片只写底本说了什么，以及底本公式的直接展开；不写「作者大概想说什么」。
- 每张卡的 `pitfalls` 至少一条，且必须是**有依据**的坑（来自正文的脚注、上下文的限定、或公式的直接对比），不编造。
- `related` 只连语义相关的卡，不做「同节就互连」的机械连接。
