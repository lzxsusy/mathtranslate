# C-GEO-SATAKE · 几何 Satake 对应

> 状态：**candidate（G5 passed）**（源文已核、AI 读者 B2=30/30；PDF 页码/KaTeX 渲染/Owner 终审未完成）
> 概念层第一号 thread；不是发布稿。
> 机器可读：`thread.json`；候选池：`candidates.jsonl`；任务：`tasks.jsonl`。

## 1. 概念卡

| 项 | 内容 |
|---|---|
| 规范名 | 几何 Satake 对应 / geometric Satake equivalence |
| 别名 | 几何 Satake 定理、geometric Satake theorem、Satake equivalence |
| 一句话 | 仿射 Grassmann 形上的等变反常层范畴（卷积）≃ Langlands 对偶群的有限维表示范畴（张量积）。 |
| 底域/群 | $G$ 是域 $k$ 上的约化群；$K=k((t))$，$O=k[[t]]$ |
| 几何侧 | $\mathrm{Gr}_G=G(K)/G(O)$ 上 $G(O)$-等变反常层，卷积为张量积 |
| 代数侧 | $\mathrm{Rep}^{\mathrm{fd}}(G^\vee)$，张量积 |
| 纤维函子 | $H^\bullet(-)$ ↔ 遗忘函子 |
| 可信度 | 0.9；7 条源文已核，PDF 未逐页核 |

## 2. 证据链（7 条）

| ID | 来源 | 关系 | 这条证据在 thread 里的作用 | 已知缺口 |
|---|---|---|---|---|
| E1 | `SY02-49/源码/sections/s01-overview.tex:10-14` | **equivalent（规范）** | 最完整的定理陈述：域 $k$、$G(O)$-等变、有限维、纤维函子 | 脚注“任意系数环 $R$”未逐条核 |
| E2 | `SY02-10/源码/chunks/ch3.tex:53-59` | **equivalent（Tannaka/谱语言）** | 用 $\mathrm{Sph}_G\simeq\mathrm{Rep}(G^\vee)$ 解释“为什么为真” | 写“阿贝尔范畴”，未提系数环；宏名已规范化 |
| E3 | `SY01-07/源码/Frenkel-Witten_..._0710.5939.tex:3074` | **equivalent（应用）** | 用于 Hecke 特征层；强调张量 + 交换 + 结合约束 | 只给固定点 Hecke 函子；PDF 页码未核 |
| E4 | `SY02-15/源码/chunks/ch05.tex:178` | **weaker（后果）** | 说明它让 $H_G$ 半单，是“桥”的概述 | 丢失系数/纤维函子/导出层级，不能当定理 |
| E5 | `SY02-07/源码/kapustin.tex:946-948` | **application（物理检验）** | MO 对偶的检验：Schubert 胞腔 $L^2$ 上同调 | 依赖 $L^2=\mathrm{IH}$ 假设；**不是证明** |
| E6 | `SY02-49/源码/sections/s13-physics.tex:88` | **boundary（失效）** | 球谱上只剩 $E_3$，一般失效 | 精确失效条件/替代陈述未给；原文“E3 的”指 **$E_3$ 结构**，不是本表证据编号 E3 |
| E7 | `SY02-49/源码/sections/s13-physics.tex:131-135` | **stronger（导出）** | 导出几何 Satake：$D^b_{L^+G}(\mathrm{Gr}_G)\simeq\mathrm{QCoh}(\mathfrak g^{\vee*}[2]/G^\vee)$ | 与 E1 不同层级，不可混用 |

### 关系图

```text
E1 规范定理
 ├─ equivalent ─ E2（Tannaka/谱）
 ├─ equivalent ─ E3（Hecke 特征层应用）
 ├─ weaker     ─ E4（半单/桥的概述）
 ├─ application─ E5（物理 MO 检验，条件性）
 ├─ boundary   ─ E6（球谱失效）
 └─ stronger   ─ E7（导出 Satake）
```

## 3. 真正值得教给模型的差异

1. **E1 vs E2**：不是两个定理，而是两种语言。E1 把“纤维函子”写进陈述；E2 用 Tannaka 谱语言。把 E2 的“阿贝尔范畴”当成 E1 的完整条件，会丢系数环与导出层级。
2. **E1 vs E4**：E4 是“后果式概述”。它说“$H_G$ 半单”，但没有说清是在哪一层（abelian heart？导出？系数？）。这是典型的“读起来对、拿来训练会错”的句子。
3. **E5 不是证明**：原文明确写“假设 $L^2$ 上同调 = 交上同调”；逻辑方向是“在假设下，MO 预言化为已知定理”，所以它检验 MO，不是证明 Satake。把这段当证明是 P0 错误。
4. **E6 是边界，不是八卦**：球谱上 Satake 范畴只是 $E_3$，不是完全对称幺半；这正是“定理依赖对称幺半”的反例。概念 thread 必须保留这种边界，否则模型会以为定理无条件成立。
5. **E7 是加强，不是替代**：E1 是 abelian heart；E7 是导出范畴等价。任务里必须问“在哪一层”，不能把两个公式混着用。

## 4. 记号冲突

| 冲突 | 说明 |
|---|---|
| $G(O)$ vs $L^+G$ | 同一类群的不同记号；E1 用前者，E7 用后者。 |
| $\mathrm{Sph}_G$ vs $H_G$ | 球面 Hecke 范畴的两种写法；E4 用 $H_G$。 |
| $G^\vee$ vs $\check G$ vs ${}^L G$ | Langlands 对偶群/对偶群的不同排版；不能因为排版不同就当成不同对象。 |
| $\mathrm{Rep}$ vs $\mathrm{Rep}^{\mathrm{fd}}$ | E1 明确有限维；E2/E4 省略 fd，不能据此允许无限维。 |
| $\mathrm{Gr}$ vs $\mathrm{Gr}_G$ | 仿射 Grassmann 形；同一对象的不同写法。 |
| 证据编号 `E3` vs $E_3$ 结构 | **严重歧义**：E6 原文“只是 E3 的”指 $E_3$ 结构，不是本表证据 E3；引用时必须写 `E_3` 或“E3 结构”。 |

## 5. 任务样本（10 条，均为 candidate）

| ID | 类型 | 任务 | 难度 |
|---|---|---|---|
| T01 | 陈述定理 | 仅据 E1 写出完整定理，标出底域/等变层/卷积/纤维函子/对偶群/有限维 | 中 |
| T02 | 比较陈述 | E1 与 E2 是否同一？逐项说语言、范畴层级、系数环差异 | 难 |
| T03 | 解释机制 | 为什么“纤维函子 + 交换约束”能重构 $G^\vee$？只给结合为什么不够？ | 难 |
| T04 | 解释机制 | 用因子化/两点 Hecke 修改解释卷积交换性，及它为何是 Satake 前提 | 难 |
| T05 | 评估论证 | E5 是否证明 Satake？逻辑方向、额外假设、检验对象 | 中 |
| T06 | 边界 | 球谱上为什么一般失效？为什么 E3 的对称幺半不能直接搬 | 难 |
| T07 | 比较陈述 | E7 与 E1 什么关系？写出导出版本，说明为何不能替代 | 难 |
| T08 | 记号修复 | 修正“Sph_G ≃ Rep(G^∨)，G(O) 等变层”这句话 | 中 |
| T09 | 跨源综合 | 用 E3/E4 解释“桥”和“H_G 半单”，各丢了什么条件 | 中 |
| T10 | 错误检测 | 找出旧语料剥掉 `\mathrm{Rep}` 的错误，并回源修复 | 中 |

完整 `prompt / source_refs / expected_points` 在 `tasks.jsonl`。

## 6. 验收状态

- [x] 7 条证据回到源 TeX 行号
- [x] 关系标签逐条写理由
- [x] 记号冲突列出
- [ ] PDF 页码核对
- [ ] KaTeX 渲染
- [x] 至少 5 条 AI 读者题（B0/B2 对照；B0=13.5，B2=30）
- [ ] Owner 终审（lead 已复核 reader-b2 的 E5/E6 关键结论，待 PDF/KaTeX 后签字）

**结论：这是“可审的候选”，不是“可发布语料”。** 下一步先把它跑通 AI 读者评测，再复制到第二个概念；不先扩量。
