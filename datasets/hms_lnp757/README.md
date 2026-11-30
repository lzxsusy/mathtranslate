# hms_lnp757：HMS（LNP 757）中文概念卡

底本：**A. Kapustin, M. Kreuzer, K.-G. Schlesinger (eds.), *Homological Mirror Symmetry: New Developments and Perspectives*, Lecture Notes in Physics 757, Springer, 2009, 281 pp.**（ESI Vienna 2006 workshop 讲义集）

本数据集把这本书里**承重的概念、定理与例子**重写成中文卡，一卡一 JSON。它们不是译文；卡片是内部摘要，单处引文 ≤60 字。

## 为什么做这一本

- 它是 HMS 从「物理直觉」走向「数学陈述」的过渡层：Kontsevich 的原始猜想、Fukaya 范畴的构造、Kapustin 的规范理论进路、Sharpe 的导出范畴/叠进路都在同一本里。
- 它是几何 Langlands 主线的**上游工具书**：Kapustin 一章正是 KW 把 GL 看成 S-对偶的数学版本；A-膜 ↔ D-模的对应在 Ch.4 §5。
- 中译已完成第 3 轮复核（251/273 页，待补 259–280 页），本数据集与译稿互为索引。

## 结构

```
datasets/hms_lnp757/
  SCHEMA.md            卡片规范
  README.md            本文件
  cards/{m,f,d,p,x}/   一卡一 JSON
  index.jsonl          索引（id/type/track/title/summary/path）
  verification.jsonl   每卡的核验状态
  tools/lint_hms.py    质量闸门（0 error 才入库）
  tools/build_index.py 生成 index.jsonl
  tools/build_core_cards.py / build_more_cards.py  十张核心卡的生成脚本
```

track：`M` HMS 陈述与 A/B 模型；`F` Fukaya/A∞；`D` 导出范畴/相干层/非交换/叠；`P` 物理背景；`X` 例子与计算。

## 用法

```bash
cd datasets/hms_lnp757
python tools/lint_hms.py      # 0 error
python tools/build_index.py
```

## 与其它数据集

- `datasets/benzvi_glc`：Ben-Zvi 2026 综述的 42 张卡（GL 侧）。
- `datasets/glc`：陈麟讲义 154 张卡（有外部核验）。
- 本数据集补的是 **GL 的上游**：HMS、Fukaya、导出范畴、规范理论。读 GL 卡遇到「A-膜/导出范畴/相干层」时回这里。

## 核验状态

首轮全部 `source-only`：逐条对齐原书对应页，未做外部（nLab / Stacks / 原论文）逐条核验。引用前请回原书页核对。

## 版权

原书版权归 Springer。卡片是中文重写摘要，不含译文长段；仓库不对外发布译文。
