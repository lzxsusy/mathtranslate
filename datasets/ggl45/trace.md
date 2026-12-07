# 第 45 篇 · 判断轨迹

> 12 条判断点，按发生顺序排列。⚠ 标记的是真实弯路：先写错、后被证据推翻、再改正；弯路里的“错误结论”保留原样，不做事后美化。

| # | 判断点 | 依据 | 结论与理由 | 事后确认 |
|---|---|---|---|---|
| 1 | 页码用印刷页还是 PDF 页 | `META.json` pages=62；`txt/45/p003.txt` 页脚为 3、`p062.txt` 末尾为 62 | 两者一致，卡与注记一律写 `p.N`，不引入偏移量 | `verify_pages.py --strict` 0 问题；`audit_locators.py` OK |
| 2 | ⚠ (3.9)(3.10) 是否差一个因子 2 | $\theta^{1/2}=\Ql[-1](-1/2)$ 的权为 $1$，故 $\theta^{(n-1)/2-k}$ 的权为 $(n-1)/2-k$；$L$ 函数的变元应取 $s-$权 | 最初按“$L$ 函数用 $s/2$”的惯性以为 (3.10) 少了 $2$ 倍；逐项列出 $k=0..n-1$ 的权后确认 $\prod_k\zeta(s+k-\frac{n-1}{2})=\prod_j\zeta(s-j)$，原文正确 | 撤回“笔误”判断，未写 errata；该条复算写进 `ramanujan-part-decomposition` 的 pitfalls |
| 3 | ⚠ 印刷文本里的 $\Delta_*\Delta^*$ 是不是原文笔误 | v2 TeX 源 `external/src/v2/geom-trace-replaced.tex` 中 (5.5)(6.9)(6.10)(6.15)(6.16)(6.17) 均作 `\Delta^*\Delta_*`；`\Delta^*\Delta_*(V)=V\otimes\Omega^\bullet(M)` 与 Koszul 分辨率自洽 | 起初把它当成“下标/上标颠倒”的排版错误、拟写 errata；读源码后判定是 OCR 提取顺序错乱（`_` 与 `^` 的相对位置），原文无误，**不写 errata** | 卡片统一写 `Δ^*Δ_*`；`notes.md` 的「未记为 errata」段留痕 |
| 4 | ⚠ p.36 的 `b_2 = 12D` | TeX 源作 `b_2=\mathbf 1_{2D}`；谱曲线方程 $t^2-b_1t+b_2=0$ 要求 $b_2$ 是 $2D$ 的示性截面 | 一度判为“12 倍除子”的笔误；核对源码后确认是 OCR 把 `\mathbf 1` 读成 `12`，属提取层错误 | 不写 errata；在 `codim-strata-discriminant` 的 pitfalls 提醒 |
| 5 | E1（p.18 的 $\F_2$）置信度定级 | ①同句 `\F_{\rho_H}=\F_0\oplus\F_1` 只有两项却定义 $\F_2$；②(2.13) 只给 $\Hc_0,\Hc_1$ 两个分支；③p.39 (4.11) 与 §4.5 把 $\rho_H$ 分成两族；④BD §5.2 的环面 Hecke 栈按分量分类，恰两个分量 | 起初按“拼写级”只给 low；补上 ②③ 后构成“两处独立冲突 + 本篇内部不自洽”，升为 high，卡片按订正写（$\F_0=\Ql|_{\Hc_0}$、$\F_1=\Ql|_{\Hc_1}$）并加 `corrections: E1` | `lint_cards.py` 校验 `corrections.id` 在 errata 中存在，通过；`errata.tsv` 状态 fixed |
| 6 | ⚠ errata 的“影响卡片”不涉及任何卡时怎么填 | `tools/lint_cards.py` 对第 8 列的每个逗号分隔项都要求是本包 card id | 先填 `-`，lint 报「errata E2 的影响卡片 - 不存在」；改成空串后才通过 | 重跑 lint 后 0 error；模板里的“无影响写 -”在本工具下不成立，按空串处理 |
| 7 | (2.29) 的页码 | 对 62 页正文建式号→页索引，实测 (2.29) 出现在 p.18，p.19 是 §2.9 的 (2.32) | 起初按“§2.8 起于 p18、式号应在 p19”的直觉想写 p.19；以实测为准写 p.18 | `audit_locators.py` 校验 `A p.18 eq (2.29)` 的式号在 p18 出现，OK |
| 8 | (2.26) 挂在哪一节 | 实测 (2.26) 在 p.17，属 §2.6 末（函数层写法），不是 §2.8 的积分变换 | `averaging-operator-kdr` 的 source 写 `A p.17 eq (2.26)`，正文说明它是“先取函数层再平均”的接口 | `verify_pages.py` 通过 |
| 9 | Lemma 2.2 的 `proof.status` 写 complete 还是 gap | 原文只有一句“由 [MV] 的分层 small 性”，无步骤；[MV] 是外部定理 | 写 `gap` + `gap_note` 指向 [MV]，不伪造步骤 | lint 通过（gap 不要求 steps） |
| 10 | Conjecture 6.1 能否写成定理 | 原文标题即 `Conjecture`，且其证明被设想为 (6.2) 范畴等价的推论，而 (6.2) 未证 | 写 `gap`；(6.12) 单独作为 sketch，因为它依赖已证的 [T,NS,HS] | 卡片 `theorems[0].proof.status=gap`；notes §3 表格“状态”列标“猜想” |
| 11 | (7.23) 的 $q$ 幂是否自洽 | 三处：$q^{-(g-1)}$、$\tilde\zeta(1)^{-1}=q^{g-1}(q-1)/\prod(1-\alpha_i)$、$\#\{\sigma\}=\prod(1-\alpha_i)$ | 三者相乘恰为 $q-1$，与原文结论一致；差别只在 $\tilde\zeta$ 的归一化约定（原文脚注声明忽略 $q$ 的精确幂） | 复算写进 `gl1-twisted-trace-check` 的 steps 与 gaps |
| 12 | 卡片标题会不会撞库内旧卡 | `term_index.py` 对 title/aliases 做归一化完全匹配（去 `$…$`、空白、`·-—–_`、括号书名号、转小写） | 逐条改标题：用「平均算子 $K_{d,\rho}$：沿 $X_d$ 平均的 Hecke 函子」「几何迹公式（Frenkel–Ngô 猜想 6.1）」这类带限定语的写法，避开 bdh 的「Hecke 特征层」「Hecke 栈与 Hecke 函子」 | `term_index.py check` 结果见交付回报；未删任何卡、未改旧卡 |
