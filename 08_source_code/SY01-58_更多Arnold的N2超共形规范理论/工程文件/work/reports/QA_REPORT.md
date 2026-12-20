# QA REPORT — SY01-58

## 编译

- 引擎：XeLaTeX（MiKTeX）+ ctex/Fandol；四遍（首遍生成 aux/toc，随后三遍稳定交叉引用）。
- 结果：32 页，507,440 字节，SHA-256 `2CC37E7EDB8200446FCB55584901E2501FEF5D6B4C7CD62AFD140D225A433C2F`。
- error=0；undefined reference=0；undefined citation=0；Missing character=0；font warning=0。
- overfull hbox=6；underfull hbox=5；overfull vbox=0；underfull vbox=0；float too large=1；pgf warning=0。

XeLaTeX + ctex（Fandol）四遍通过：32 页；0 error、0 undefined reference/citation、0 Missing character、0 字体警告；6 条 overfull hbox（题名 3.912pt、双模态图表 23.357pt、附录 xy 图 1.246–4.184pt）与 5 条 underfull hbox（题名 spacing 环境 1 条、参考文献 4 条），另有 1 条续表 float 高度提示 11.979pt；均为 XeTeX/作者旧式排版样式下继承或微小的版面警告，渲染页目检未见裁切/重叠。

## 结构与完整性

```text
[1110.3826/part01] PASS | lines EN/ZH 165/165 | math 60/60 | Chinese chars 819 | leftover Latin tokens 19 | suspicious Latin runs 1
  leftover runs: ['Michele Del Zotto']
[1110.3826/part02] PASS | lines EN/ZH 181/181 | math 164/164 | Chinese chars 1960 | leftover Latin tokens 23 | suspicious Latin runs 0
[1110.3826/part03] PASS | lines EN/ZH 156/156 | math 88/88 | Chinese chars 1835 | leftover Latin tokens 17 | suspicious Latin runs 0
[1110.3826/part04] PASS | lines EN/ZH 743/743 | math 117/117 | Chinese chars 1182 | leftover Latin tokens 5 | suspicious Latin runs 0
[1110.3826/part05] PASS | lines EN/ZH 577/577 | math 88/88 | Chinese chars 538 | leftover Latin tokens 2 | suspicious Latin runs 0
```

- 逐行/环境/命令/数学段/注释/引用的自动核对是结构保真检查，不等同于语义正确性证明。
- 资料卡 strict lint：两集各 12 张，hard=0、warn=0；`status=draft`。
- 插图/表格在最终渲染页目检，未发现裁切或重叠；五份分块逐行结构/公式骨架/命令/注释自动校验全部 PASS；组长用 latex_look/页图核对题名页、表 1/表 2、正文、附录及参考文献；未做独立领域专家二校。

## 已知风险

1. 作者旧式 heck/xy/matrix 样式在 XeTeX 下有条目宽度/高度与字距警告；中文版已消除字体替换警告并缩小题名字号，残余警告见上，渲染未见裁切。
2. 译文未由人类领域专家逐句认证；文中的公式标签仅翻译普通词语，算子名保留。
3. 资料卡为据原文重写的学习性摘要，全部 draft；不替代原文证明，不构成正式勘误。
