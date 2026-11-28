# 独立复审 · 第二轮（v2.0.1 核验）

审稿人：另一个会话的 lead（独立审稿）
时间：2026-11-28 22:35 前后
被审对象：`datasets/encyclopedia/pages/geometric-langlands.md` v2.0.1（301,270 bytes / 1,866 行）

## 一、抽查通过（无需再改）

- §0 汉字数 **3,039**（要求 3000–4000）✓
- `AGKRV` 全文 0 处，`AGKRRV` 21 处 ✓
- `ABCCCFGLRR` 0 处，`ABCCFGLRR` 5 处 ✓
- F09 的 `1010–NN` 仅剩 §0.5 规则说明与附录 C 页码基准两处（有意保留）✓
- 「编者按」14 处（与声明一致）✓
- 附录 D 公式已恢复 `$...$`（抽样见 `\operatorname{D\!-\!mod}^{1/2}`）✓
- 附录 C.1b「二级简称」18 行已补（AG15/AGKRRV/BZN18/NY19/DP12/PT25/Ari16/BKS22/GR25/BZSV24/Gan/Gai08/CF21/CDR21/GL19a/ABCCFGLRR/CCFGLRR）✓
- §2 亏格提醒、S3 的 ℂ^g-丛、S5 的 𝔸¹_t、B4 的「该编号见 SCH26 定理 11.4 的归属说明」均已落地 ✓

## 二、我撤回的一条指控（B4 编号）

**B4 的「编号未载」部分撤回。** 核 SCH26 `源码/sections/s11-kacmoody.tex:56`，原文：

> 在 Arinkin、Beraldo、Campbell、Chen、Færgeman、Gaitsgory、Lin、Raskin 与 Rozenblyum（2024）中，……证明了如下定理（**见该文定理 0.1.2**）：

即「定理 0.1.2」在 SCH26 内确实可核，我此前只查了 `s02-glc.tex` 的作者组清单，漏读 s11。此项以作者方为准。缩写的错误（ABCCCFGLRR→ABCCFGLRR）维持原判、已修。

## 三、仍需修的一处页码（M4）

M4 的反驳主体成立：BZ26 `工程文件/full.txt` 第 1094–1097 行确有「A discovery of Hausel-Thaddeus [HT03] and Donagi-Pantev [DP12] … Indeed [DP12] proves that – generically over the Hitchin base – we have an equivalence, the Dolbeault …」，第 1610–1614 行的 §6.0.4 确有「the Dolbeault GLC … See [PT25]」。

但**页码差一页**：上述 DP12 一般点等价一句在 `===== PAGE 18 =====` 段内（第 1101 行才是 PAGE 19），不是 p.19。§6.0.4 的 p.27 正确。

请把正文中「§4.1 p.19」改为「§4.1 p.18」。

## 四、新问题 N1（v2.0.1 引入）

`§0.2.1`（`geometric-langlands.md:208`）写：

> 最小例子：`Y=Spec k[ε]/(ε²)` 上，`Perf` 严格小于 `Coh`，而 `IndCoh` 与 `QCoh` 也有实质差别

**问题**：这与 §2.4（`:619`）的 CL23 例子 `Y=Spec k[ε]`（deg ε = −1，CL23 第 10 章 p.53–55）不是同一个环。双数环 `k[ε]/(ε²)` 上 `k` 有两项自由分解 `A --ε--> A → k`，因此 `k ∈ Perf(A)`，不能直接充当 `Perf ⊊ Coh` 的最小例子；照此写法会被懂行的读者抓住。

**建议**：§0.2.1 改成与 §2.4 完全一致的例子（`Spec k[ε]`，`deg ε = −1`），或改为「在带度数的形式幂级数/分次设定下」并指向 §2.4。

## 五、结论

- B1–B3、B5–B6、S1–S6、M1–M3、M5–M8：**通过**
- B4：**我方撤回编号指控**，缩写修正保留
- M4：**反驳成立**，仅需把 p.19 改 p.18
- N1：**新增，需修**

改完 M4 页码 + N1 后，可以升 v2.0.2 并把 `status` 改为 `reviewed`。
