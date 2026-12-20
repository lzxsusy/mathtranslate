# QA REPORT — SY01-57

## 编译

- 引擎：XeLaTeX（MiKTeX）+ ctex/Fandol；四遍（首遍生成 aux/toc，随后三遍稳定交叉引用）。
- 结果：27 页，665,101 字节，SHA-256 `35939CC6869C8D4CAC57880D6C69385F6CE5E10FA2DA1C3326A2B031EA919082`。
- error=0；undefined reference=0；undefined citation=0；Missing character=0；font warning=0。
- overfull hbox=0；underfull hbox=0；overfull vbox=0；underfull vbox=0；float too large=0；pgf warning=1。

XeLaTeX + ctex（Fandol）四遍通过：27 页；0 error、0 undefined reference/citation、0 Missing character、0 字体警告、0 overfull/underfull hbox 或 vbox；1 条来自原稿 TikZ 的 pgf 兼容性提示（Snakes superseded by decorations）。

## 结构与完整性

```text
[2303.05538/part01] PASS | lines EN/ZH 195/195 | math 44/44 | Chinese chars 2543 | leftover Latin tokens 42 | suspicious Latin runs 0
[2303.05538/part02] PASS | lines EN/ZH 296/296 | math 53/53 | Chinese chars 1394 | leftover Latin tokens 9 | suspicious Latin runs 0
[2303.05538/part03] PASS | lines EN/ZH 207/207 | math 142/142 | Chinese chars 2191 | leftover Latin tokens 23 | suspicious Latin runs 1
  leftover runs: ['a la Berline-Vergne']
[2303.05538/part04] PASS | lines EN/ZH 151/151 | math 71/71 | Chinese chars 2336 | leftover Latin tokens 35 | suspicious Latin runs 0
[2303.05538/part05] PASS | lines EN/ZH 200/200 | math 107/107 | Chinese chars 2422 | leftover Latin tokens 23 | suspicious Latin runs 0
[2303.05538/part06] PASS | lines EN/ZH 328/328 | math 63/63 | Chinese chars 1103 | leftover Latin tokens 15 | suspicious Latin runs 0
[2303.05538/part07] PASS | lines EN/ZH 460/460 | math 65/65 | Chinese chars 1202 | leftover Latin tokens 8 | suspicious Latin runs 0
[2303.05538/part08] PASS | lines EN/ZH 219/219 | math 70/70 | Chinese chars 1419 | leftover Latin tokens 24 | suspicious Latin runs 0
```

- 逐行/环境/命令/数学段/注释/引用的自动核对是结构保真检查，不等同于语义正确性证明。
- 资料卡 strict lint：两集各 12 张，hard=0、warn=0；`status=draft`。
- 插图/表格在最终渲染页目检，未发现裁切或重叠；八份分块逐行结构/公式骨架/命令/注释自动校验全部 PASS；组长检查中文成品页、目录、含 TikZ 图的 §4 页面与参考文献；未做独立领域专家二校。

## 已知风险

1. 作者 biblio.bib 有重复条目；构建直接载入作者预生成 bbl，不修改原始 bib。
2. 译文未由人类领域专家逐句认证；文中的公式标签仅翻译普通词语，算子名保留。
3. 资料卡为据原文重写的学习性摘要，全部 draft；不替代原文证明，不构成正式勘误。
