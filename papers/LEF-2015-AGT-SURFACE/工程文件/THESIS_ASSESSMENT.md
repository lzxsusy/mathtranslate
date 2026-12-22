# Le Floch 博士论文：底本评估与长程施工方案

日期：2026-12-22　状态：**已立项评估，正式通读/分章翻译待续**

## 一、底本

- Bruno Le Floch, *AGT correspondence for surface operators*
  (*Correspondance AGT pour les opérateurs de surface*), 博士论文，École Normale Supérieure，
  2015-06-04 答辩；导师 Constantin Bachas；评审 Vasily Pestun、Jörg Teschner 等。
- 用户提供 PDF：**314 页**，2,834,795 字节，SHA-256
  `71a437678ae3d049884e68170d48ad1df117d5d2168aa7da13a9f933533ea69d`。
  PDF 元数据 Author Bruno Le Floch，Title AGT correspondence for surface operators，
  Creator LaTeX with hyperref，Producer pdfTeX-1.40.15；数字文本可提取，无需 OCR。
- HAL 记录：`tel-01592919`（theses.hal.science），2017-09 提交存档；与用户文件相符。
- 原稿 PDF 不入库（L4）；本目录目前只存评估文档，正式译文与源码后续落盘。

## 二、结构与页范围（PDF 物理页）

| PDF 页 | 内容 | 印刷页/章 |
|---|---|---|
| 1--8 | 法文封面、法/英摘要、致谢 | 前置 |
| 9--10 | 目录 Contents | 前置 |
| 11--48 | **法文工作总结** 1F *Présentation des travaux*（五节：4d N=2、Toda CFT、S² 局部化、AGT/扩展算子、2d N=(2,2) 对偶） | i--xxxvi 左右 |
| 49--82 | **Chapter 1 Introduction and summary**（1.1--1.5） | p.1--34 |
| 83--146 | **Chapter 2 Two-dimensional N=(2,2) gauge theories**（2.1--2.8、附录 2.A--2.H） | p.35--98 |
| 147--200 | **Chapter 3 AGT for surface operators**（3.1--3.6） | p.99--152 |
| 201--240 | **Chapter 4 Two-dimensional gauge theory dualities**（4.1--4.4、附录 4.A--4.B） | p.153--192 |
| 241--300 | **Chapter 5 Toda conformal field theory**（5.1--5.6） | p.193--252 |
| 301--314 | **Bibliography**（作者按字母序，约 250 条） | 后置 |

## 三、内容摘要

论文用二维四点超对称规范理论在 $S^2$ 上的精确局部化计算，研究插入四维 $\mathcal N=2$
理论中的半 BPS 曲面算子如何对应二维 Toda 共形场论中的特定退化顶点算子。由此：
（i）Toda 关联函数的对称性给出二维规范理论中 Seiberg、Kutasov–Schwimmer 对偶的类比；
（ii）规范理论精确结果给出 Toda 理论的新数据，尤其提出两半退化顶点算子的 Toda
编织核（braiding kernel）的具体公式，并联系到四维 S 对偶。

## 四、底本难点

1. **超长**：314 页，其中英文正文 252 页＋法文总结 38 页；约为 Hosomichi 32 页章的 8--10 倍。
2. **只有 PDF，无公开 LaTeX 源**：HAL 只提供 PDF 下载；本机用户 PDF 内嵌大量数学字体，
   文本提取能保留单词但公式上下标/分式需逐页对照原图，不能像 Hosomichi 那样直接对原 TeX 搬运。
3. **法文部分**：前 38 页为法文总结；需决定是否作为“原文的工作总结”全译（建议全译，保持全本）。
4. **大量图、表、编号公式、脚注与附录**：Ch2 有多个附录 A--H，Ch4 有附录 A--B；
   需要逐章分治、图重绘/引用说明、公式逐式核原 PDF 页图。
5. **版权**：论文版权归作者；只译不重发原文 PDF。

## 五、施工方案（待续）

1. **阶段 0（已完成）**：文件核验、哈希、元数据、页范围、目录、难点评估。
2. **阶段 1 通读/建库**：抽取 314 页文本到仓库外工作区；建立概念/符号/术语表；
   逐章登记页→节映射、公式号、图表清单、脚注；完成阅读笔记与疑点清单。
3. **阶段 2 分章翻译**：建议优先级
   - 先 1（导论）＋2（二维规范理论，工具章）；
   - 再 3（曲面算子＝论文主结果）；
   - 再 4（对偶）和 5（Toda）及附录；法文总结 1F 可放在最后与英文第 1 章对照处理。
   每章拆多个节块，逐块先抄录公式（对照 PDF 图）再译，保持 LaTeX 公式标签与编号。
4. **阶段 3 审校**：每章独立审校（数学/物理、公式、术语）、跨章一致性检查、自动对账。
5. **阶段 4 成果**：独立 XeLaTeX 成品（预计 300+ 中文页）、README/术语表/疑点清单/审计；
   若单轮不能完成，按章交付阶段性 PDF 与状态表，不把半成品标成完成。

## 六、当前限制

- 本轮优先完成了用户指定的短篇 Hosomichi（已交付 v1.0）。Le Floch 论文刚完成立项评估，
  **尚未开始正式翻译，不得声称已译**。后续需长程多轮推进；每轮产出按章累积并保留可复核源。

