# 翻译简报：D-branes, Quivers, and ALE Instantons

## 基本信息
- **论文**: D-branes, Quivers, and ALE Instantons (hep-th/9603167)
- **作者**: Michael R. Douglas, Gregory Moore
- **篇幅**: 约42页（含附录）
- **完成日期**: 2026-12-15

## 难度评估
- **整体难度**: ★★★★☆（高）
- **主要难点**:
  1. 弦论物理与代数几何的深度交叉，需同时理解D-膜世界体理论、轨形CFT、超Kähler商、瞬子模空间等多个领域
  2. 大量Chan-Paton因子的一致性条件推导，涉及群上循环和射影表示的微妙之处
  3. Kronheimer-Nakajima定理的物理诠释需要精确对应拓扑数据$(c_1, ch_2, \rho)$与箭图参数$(\vec{v}, \vec{w})$
  4. 无挠层(torsion free sheaves)的概念对物理读者较陌生，需在译注中补充解释

## 术语处理
- **已建立译法**: D-膜、箭图、ALE空间、瞬子、McKay对应、Fayet-Iliopoulos项、超Kähler商、轨形、扭曲扇区等均有termbase.jsonl中的标准译法
- **保留英文**: Chan-Paton因子、Born-Infeld作用量、ADHM构造、Green-Schwarz机制等专有名词保留英文
- **新增术语**: 箭图流形(quiver manifold)、线性超多重态(linear hypermultiplet)等在本译文中首次确立中文译法

## 译文结构
- **source/main.tex**: 主文件，XeLaTeX + ctexart
- **source/preamble.tex**: 宏包与自定义命令
- **source/chunks/ch01-ch10.tex**: 按章节拆分的译文（§1-§10）
- **source/chunks/appA.tex**: 附录A（世界面计算）
- **cards/**: 速览卡、概念表、命题表、论证链
- **work/glossary.tsv**: 术语对照表（40+条）

## 疑点与处理
1. **§3.2 DN扇区的群扩张**: 原文指出$\IZ_2$取向群在DN扇区被扩张为$\IZ_4$，这一微妙之处的物理解释较简略。译注中补充了Gimon-Polchinski的原始论证线索。
2. **§9.3 无挠层的物理意义**: 原文提到Nakajima发现的无穷维代数与此相关，但未展开。译注中标记为后续研究方向的入口。
3. **公式编号**: 原文公式编号为(2.1)等形式，译文完整保留。部分提取文本中公式有乱码，已回原PDF图像逐符号核对。
4. **图1-11**: 箭图示意图在PDF中为矢量图，译文中以文字描述替代，建议后续制作中文版矢量图。

## 质量说明
- 译文遵循《数学文献翻译纪律v2.1》：先通读全文建立整体图景，再逐章翻译
- 关键定义/定理使用`\begin{definition}`/`\begin{theorem}`环境
- 译者注用`\footnote`标注，标明依据来源
- 公式完整保留，未遗漏

## 建议后续工作
1. **制作中文版箭图**: 图1-11的矢量化重绘，标注中文术语
2. **补充Nakajima讲义对照**: §9与Nakajima 1994年讲义的详细对应关系
3. **扩展无挠层译注**: 补充Hilbert概形与D-膜束缚态计数的联系
4. **T-对偶章节深化**: §10.1的Fourier-Nahm-Mukai变换可作为独立专题卡片
5. **与后续论文联动**: Denef (hep-th/0206072)、Cecotti等人的BPS箭图工作可作为下游翻译任务

## 耗时统计
- 通读与疑点清单: ~2小时
- 术语查证与冻结: ~1小时
- 逐章翻译: ~8小时
- 资料卡制作: ~2小时
- 校对与整理: ~1小时
- **总计**: ~14小时
