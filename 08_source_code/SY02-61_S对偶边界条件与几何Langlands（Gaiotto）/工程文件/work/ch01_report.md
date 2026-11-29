# ch01 报告（原书 p.1–8）

## 范围与结构

- §1 引言与结论
- §1.1 半 BPS 边界条件的扭化紧化
- §1.1.1 Hitchin 方程
- §1.1.2 BBB 膜
- §1.1.3 BAA 膜
- §1.1.4 扭化紧化
- §1.1.5 对称性与背景场
- §1.2 一般策略
- §1.3 未解问题与未来方向

## 公式

- (1.1) Hitchin 方程：`\bar\partial_A\Phi=0`、`F_A+[\Phi,\bar\Phi]=0`。
- (1.2) Higgs 丛条件：`\bar\partial_A\Phi=0`。
- (1.3) Lax 联络：`D_\zeta=\partial_A+\zeta^{-1}\Phi`、`\bar D_\zeta=\bar\partial_A+\zeta\bar\Phi`。

## 翻译决定

- `S-duality` → “S-对偶”；`half-BPS` → “半 BPS”；`brane` → “膜”；`BAA/BBB` 保留缩写，首次出现给中文解释。
- `Langlands dual group` 统一记 `{}^L G`；初稿中误写成 `\LG D` / `\LG B` / `\LG F_p` 的地方已改为 `{}^L D` / `{}^L B` / `{}^L F_p`。
- `V(C,{}^L G,{}^L B)` 的第二个参数是 Langlands 对偶群，不是 `{}^L G` 的某个丛。
- 原文 `[n]` 引用保留为纯文本方括号，未改用 `\cite`，避免临时文献表缺项。
- 原文的 “we expect / should / can be thought of” 保留为“我们预期 / 应当 / 可以看作”，不提升为定理。

## 编译

- 命令：`xelatex -interaction=nonstopmode -halt-on-error main.tex`（两遍）。
- 结果：`main.pdf` 8 页，0 error，0 missing character，1 处 Underfull hbox（译者说明 lines 33–34，可后续微调）。
- 已修复：正文“伴侶” → “伴侣”；main.tex 文本层说明里的 `∨` 字符已替换为文字描述，避免 lmroman 缺字。

## 遗留

- 译文说明中的 Underfull hbox 不影响阅读，终稿前可调整断行。
- 原文若干交换图/示意图只以文字描述，未重画；待全篇校对时统一决定是否用 TikZ 重排。
- 术语以 `reader` 的 glossary 为准；若 glossary 与本章用词冲突，以 glossary 定稿后再统一回改。
