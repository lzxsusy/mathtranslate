# 六维 SCFT 完备性猜想

- **id**：`sy0363/conjecture/completeness`
- **类型**：conjecture
- **节**：§8
- **问题**：本文的分类是否已经证明穷尽了所有六维超共形场论？

> 猜想：本文由 F-理论奇异极限构造的极小理论加 E-弦与装饰，给出全部六维 SCFT；作者明确说这仍是猜想。

## 猜想

猜想（原文 §8）：所有六维超共形场论都可由 F-理论在非紧底 $\mathbb{C}^{2}/\Gamma$（$\Gamma\subset U(2)$ 离散子群）上的奇异极限得到；更一般地，极小理论加若干 E-弦理论与曲线装饰生成全部 6D SCFT。作者在摘要与结论中都把它写成猜想：摘要作 “we conjecture that our construction provides a full list”，结论作 “it is tempting to conjecture that our method generates the full list of 6D SCFTs”。

## 关键点

- 已证明的是极小 6D SCFT 的分类（§4 的排除论证 + §5 的穷举）；非极小理论只给出构造方法（§6），没有分类定理。
- 作者列举的已知六维 SCFT 例子都被包含，作者据此说“值得猜想”方法完整（p.36）。
- 猜想本身未被证明；作者原话是“看看这是否成立会很有意思”（p.36），不是断言。
- 大 $N$ 极限、紧化到低维、模空间各分支的完整刻画都被列为未来方向（p.36）。

## 定理/猜想陈述

- **猜想（完备性；原文 §8 未编号）**：所有六维超共形场论都可由 F-理论在非紧底 $\mathbb{C}^{2}/\Gamma$（$\Gamma\subset U(2)$ 离散子群）上的奇异极限得到；极小理论加 E-弦理论与曲线装饰生成完整列表。（证明状态：`none`；§8 p.36（PDF p.37）；摘要与 §1 亦作 conjecture）

## 常见错误

- 把猜想当定理：原文用 “tempting to conjecture”，不是“已证明完整”；BRIEF §6 的交付说明也要求标为猜想。
- 把“极小理论已分类”当成“全部 6D SCFT 已分类”：非极小情形只给了构造，且作者说完整相容条件尚待给出（p.30）。
- 把摘要的 “we conjecture” 译成“我们证明”：摘要原句只承诺构造给出完整列表是一个猜想。

## 出处

- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §8 结论（印刷页 36；PDF 页 37）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_10.tex:65-82`
  - 引文：Based on this, it is tempting to conjecture that our method generates the full list of 6D SCFTs.
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §1 引言（完备性表述）（印刷页 3；PDF 页 4）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_01.tex:48-48`
  - 引文：In fact in this way we obtain all the known 6D SCFTs that we are aware of and we conjecture that this construction leads to the full list.

加工说明：据底本 §8、§1 与摘要重写；类型按规范取 conjecture，proof.status=none，避免把猜想升格为定理。

---
权利：`rewritten`；状态：`dev`；核验：`source-verified`。
