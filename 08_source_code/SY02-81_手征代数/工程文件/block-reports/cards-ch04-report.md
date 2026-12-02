# cards-ch04 报告（第 4 章 整体理论：手征同调，原书 p.275–360）

日期：2026-12-02　执行：cards-ch04（子代理）

## 一、产出

| 类别 | 数量 | 目录 |
| --- | --- | --- |
| concept 卡 | 12 | `资料卡\cards\concepts\<slug>.json` |
| statement 卡 | 6 | `资料卡\cards\statements\<编号>.json` |

生成方式：`C:\Users\admin\Downloads\_mk04_lib.py`（quote 提取器：以空格分词的正则匹配原文块，`?` 通配原文连字 ﬁ/ﬂ/ﬀ；印刷页由块内 `% ===== PDF page N (printed M) =====` 标记推出，并断言 `pdf = printed + 2`）+ `_mk04_concepts.py` / `_mk04_statements.py`。校验脚本 `_check_cards_ch04.py`。

## 二、concept 卡清单

| # | slug | 标题 | pages | 源块 |
| --- | --- | --- | --- | --- |
| 1 | `cookware` | 炊具（第 4 章的技术工具箱） | 275–295 | 04-01/04-02 |
| 2 | `bv-algebra` | BV 代数与 BV 结构 | 281 | 04-02 |
| 3 | `bv-envelope` | BV 包络（Chevalley 复形） | 282–283 | 04-02 |
| 4 | `chiral-homology` | 手征同调（chiral homology） | 305–307 | 04-05 |
| 5 | `chiral-chain-complex` | 手征链复形 | 305–307 | 04-05 |
| 6 | `correlator` | 关联子（correlator） | 323–324 | 04-08 |
| 7 | `coinvariants` | 余不变量与 $H^{ch}_0$ | 327 | 04-08 |
| 8 | `rigidity` | 刚性（rigidity） | 330、332 | 04-09 |
| 9 | `flat-projective-connection` | 平坦射影联络 | 330、334、335 | 04-09 |
| 10 | `de-rham-chevalley-algebra` | de Rham–Chevalley 代数 | 348–350 | 04-11 |
| 11 | `commutative-chiral-homology` | 交换 $\mathcal{D}_X$-代数情形的手征同调 | 341–348 | 04-10 |
| 12 | `lattice-chiral-homology` | 格手征代数的手征同调 | 358–359 | 04-12 |

`pdf_pages` 一律为对应 `pages` 逐项 +2。

## 三、statement 卡清单

| 编号 | 标题 | kind | pages |
| --- | --- | --- | --- |
| 4.2.12 | 手征链复形 $C_{ch}(X,A)_{PQ}$ 与滤过拟同构 | 命题 | 306 |
| 4.3.1 | 手征链复形上的 BV 结构 | 命题 | 314 |
| 4.4.5 | 用生成 $D$-子模计算余不变量 | 命题 | 327 |
| 4.5.2 | 刚性与同伦平凡化 | 引理 | 332 |
| 4.8.1 | 手征包络的手征同调等于同伦 Lie 代数的同调 | 定理 | 354 |
| 4.9.3 | 格手征代数的手征同调与 $\mathrm{Tors}$ 上的相干上同调 | 定理 | 359 |

## 四、任务给定核心概念的覆盖映射

| 任务要求 | 落在 |
| --- | --- |
| 手征同调 | `chiral-homology`（+ 陈述 4.2.12） |
| 因子化包络 / 手征包络 | `bv-envelope`（+ 陈述 4.8.1 把 $U(L)$ 送到 $C(R\Gamma_{DR}(X,L))$） |
| BV 代数 / BV 结构 | `bv-algebra`（+ 陈述 4.3.1） |
| 关联子（任务写作 connector） | `correlator` |
| 余不变量 | `coinvariants`（+ 陈述 4.4.5） |
| 刚性 | `rigidity`（+ 陈述 4.5.2） |
| 平坦射影联络 | `flat-projective-connection` |
| de Rham–Chevalley 复形 | `de-rham-chevalley-algebra`（4.7.1 的公式写在该卡 key_points） |
| 交换 $\mathcal{D}_X$-代数情形 | `commutative-chiral-homology`（4.6.1、4.6.2、4.6.9） |
| 格手征代数的手征同调 | `lattice-chiral-homology`（+ 陈述 4.9.3） |
| 炊具（the pot） | `cookware` |
| 手征范畴 | 并入 `chiral-homology` 的 key_points：原文只出现 “a functor on the homotopy category $\mathrm{HoCA}(X)$”，并无 “chiral category” 一词 |
| $H^{ch}_0$ 与共形块 | 并入 `coinvariants`（$H^{ch}_0=(\bigotimes h(M_s))_{h(U_S,A)}$，与共形块空间对偶） |

12 张卡正好用满名额，故“手征范畴”与“$H^{ch}_0$/共形块”各自不单独立卡（内容已写入相应卡的定义/key_points，并在报告中点名），其余十项均有专卡。

## 五、需要 lead 知道的三处原文事实（与任务措辞不符）

1. **connector 在第 4 章原文不存在**。4.4 节用的是 **correlator**（术语表亦作“关联子”）。顾沿用 `correlator`，并在卡中 pitfall 明确说明，避免后续译者误加 “connector” 术语。
2. **“chiral category” 原文不存在**。4.2.11 只说 $C_{ch}$ 是 $\mathrm{HoCA}(X)$ 上的函子；卡中如实引用，未生造术语。
3. **“the pot” 原文不存在**。4.1 节标题是 **The cookware**（炊具），导言为 “This section collects some utensils and implements needed for the construction of chiral homology. A sensible reader should skip it”。卡标题取“炊具”。

## 六、与既有卡的关系（重要）

`资料卡\cards\concepts\chiral-homology.json` **原为 ch00 批的“只作定位”短卡**（`pages: [7]`，definition 自述“完整构造在第 4 章”）。本批**原地升级**为第 4 章的正式卡：id `SY02-81.concept.chiral-homology` 不变（故既有 `depends_on` 引用不失效），字段结构、pages、quote 全部按第 4 章重写。若需保留旧的 ch0 定位信息，可由 lead 决定是否另建 `chiral-homology-ch0` 之类别名卡；本批未擅自增建。

其余 11 张 concept、6 张 statement 均为新文件，未覆盖任何既有卡。

## 七、校验结果

```
checked 12 concepts and 6 statements
BAD: 0
```

校验项（脚本断言）：

- 每张卡 JSON 合法、UTF-8 **无 BOM**、`id`/`status`(未复核)/`rights`(rewritten) 正确；
- `quote` 逐字取自 `C:\Users\admin\Downloads\bd_src\chunks_v2\04-*.txt`，长度 20–200 字符，且在全文**唯一**出现；
- `pdf_pages = pages + 2` 逐项成立，页号与 quote 所在页一致；
- 无控制字符、无 Latin-1 不可见字符；
- 所有 `depends_on` 指向真实存在的卡 id（既有 46 张 concept + 18 张 statement 与本批新卡合并后校验）；
- concept 14 个必备键、statement 16 个必备键齐全。

## 八、遗留与建议

1. **4.7.1** 未单独立 statement 卡（4.7/4.8 在本批只有一个名额，4.8.1 是 Theorem，优先）。其同构 $C_{ch}(X,C_R(L))\xrightarrow{\sim}C_{C_{ch}(X,R)}(C_{ch}(X,R,L))$（4.7.1.1）已完整写入 `de-rham-chevalley-algebra` 的 key_points；若后续要补 statement，建议补 4.7.1（命题）与 4.4.4（$H^{ch}_0$ 作为余不变量，含 4.4.4.1）两张。
2. 4.6.1（定理）、4.6.9（定理）、4.3.6（张量积）、4.8.5（cdo 有限性）都够格单独成 statement 卡，本批因名额限制并入 concept 卡 key_points。
3. `bv-envelope` 的 pages 含 282 与 283：4.1.8 标题在 282 末、引文与正文起于 283，故两页都列。
4. 术语表未收 `connector`、`the cookware`，建议补 `cookware 炊具`、`correlator 关联子`（已有）并确认 `chiral category` 不入表。
