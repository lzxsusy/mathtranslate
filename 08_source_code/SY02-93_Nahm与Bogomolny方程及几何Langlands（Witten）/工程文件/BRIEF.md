# BRIEF —— SY02-93《几何 Langlands 与 Nahm、Bogomolny 方程》

## 一、项目身份

| 项 | 内容 |
|---|---|
| 编号 | SY02-93（主题域 SY02 几何朗兰兹） |
| 原名 | *Geometric Langlands and the Equations of Nahm and Bogomolny* |
| 作者 | Edward Witten（CERN / IAS） |
| 底本 | arXiv:0905.4795v2 [hep-th]，2009-11-06；据 Atiyah 80（Edinburgh, 2009-04）演讲；**37 PDF 页**，印刷页 = PDF 页（1–37） |
| 中译名 | 《几何 Langlands 与 Nahm、Bogomolny 方程》 |
| 权利状态 | arXiv 预印本（作者自存）；本库发布源码、工程文件与资料卡，成品 PDF 入库 `deliverable/` |
| 语言 | 英文 → 简体中文 |

## 二、这篇讲什么

几何 Langlands 对偶把 $G^\vee$ 的一个表示对应到对偶群 $G$ 的某个模空间的**上同调**；其中意外冒出 **主 $SL_2$ 子群**。Witten 用规范论解释它为什么出现：在带边界的四维超对称规范理论里，Nahm 方程出现在边界条件的对偶描述中，Bogomolny 方程（单极子方程）决定 Wilson 算子的谱，而主 $SL_2$ 正是特征类公式的骨架。

结构：

- **§1 引论**：1.1 对偶群（$T,T^\vee$ 的 Hom 关系）；1.2 例（$G^\vee=SU(N)$）；1.3 主 $SL_2$；1.4 规范论中的特征类（幂零提升算子与主 $SL_2$）；1.5 卷积与算子积展开。
- **§2 规范理论**：2.1 $b$-模型与边界；2.2 Wilson 与 't Hooft 算子；2.3 $M$ 的选取；2.4 带奇点的 Bogomolny 方程；2.5 物理态空间；2.6 Nahm 方程；2.7 对偶边界条件；2.8 物理态空间（$b$-模型侧）；2.9 普遍特征类；2.10 群论插曲；2.11 余下步骤；2.12 与 fusion 的相容性。
- **§3 从物理 Yang–Mills 到拓扑场论**：3.1 twisting；3.2 扭化理论中的标量场；3.3 三维中的更一般构造（紧化）；3.4 Nahm 方程解的唯一性；3.5 关于 Dirichlet 边界条件之对偶的进一步讨论（含几何 Langlands 的**普遍核**）。

**这篇的价值**：本库 GL 系列里"主 $SL_2$ 为什么出现"的**唯一完整解释**，把 Nahm 方程、Bogomolny 方程与 Hecke 算子接在一起；也是 SY02-37（Kapustin–Witten）之后物理侧 GL 的续篇。

## 三、体例硬要求

1. 节号沿用原文（`\section` 1–3，`\subsection` 1.1–1.5、2.1–2.12、3.1–3.5）；标题保留编号。
2. 公式编号沿用原文：(1.1)、(2.3) 这类**分节编号**照抄。
3. **每页至少一个 `\ysrc{印刷页}`**（印刷页 = PDF 页 = 1–37）。
4. 原文脚注以「原注：」起首；补注「译者注：」，用 `\tn{}`。
5. 定理类：原文无定理环境，斜体断言用 `\begin{claim}{编号}`。
6. 术语表 ≥70 条（Nahm equations / Bogomolny equations / 't Hooft operator / Wilson operator / principal SL2 / twisting / fusion / kernel …），冻结后落笔。
7. 参考文献照录英文原题，编号与原文一致。
8. 原文无图（确认后若有图用 tikz 重画）。
9. **旧资料集**：`datasets/ggl09`（14 张旧 GGL 卡，同篇论文）保留原样；新集 `wit09` 与之互链，口径差异写 `wit09/NOTES.md`（照 kp08 对 ggl19 的做法）。

## 四、开工顺序（纪律 §1.0）

1. 通读 `工程文件/work/底本_full.txt` 全文（37 页，一句不跳）。
2. `工程文件/work/通读笔记.md`（三句话主旨 / 论证地图 / 体裁与引用 / 阅读顺序）。
3. `工程文件/work/疑点清单.tsv`（六类三态，未解=0 才开译）。
4. `工程文件/work/术语表.tsv` 冻结。
5. 先译 §1 作样板，编译通过后推进 §2、§3。
6. 卡片在正文定稿后做。

## 五、目录与产物

```
SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）/
├── README.md / 版权与署名.md
├── 源码/{main.tex,preamble.tex,front/{preface.tex,translator.tex},chunks/ch-*.tex}
├── 工程文件/{BRIEF.md,STATUS.md,build.bat,lint.py,work/*,reports/*}
└── deliverable/SY02-93_Nahm与Bogomolny方程及几何Langlands_译注本.pdf
```

## 六、资料卡（`datasets/wit09/`）

- 结构照 `datasets/kp08`（README/MAP/NOTES/SCHEMA/cards/index.jsonl/tools）。
- 数量 **≥28 张**（概念 ≥22、推导 ≥6）。覆盖：对偶群的 Hom 关系、主 $SL_2$ 与幂零提升、特征类公式、$b$-模型的边界条件与物理态、Wilson/'t Hooft 算子、带奇点 Bogomolny 方程、Nahm 方程及其边界条件、对偶边界条件、普遍特征类、twisting、三维紧化、Nahm 解唯一性、Dirichlet 对偶、几何 Langlands 的普遍核。
- 每卡：`sources` 印刷页 + 逐字英文 quote + `anchor` 指向 `源码/chunks/xxx.tex:L行号`；`status: dev`；`rights: rewritten`；字段按 v1.0 规范。
- 校验：`python tools/card_spec_check.py --set wit09 --strict` → 0 hard error；`check_quotes.py` 引文逐字命中。

## 七、验收标准

1. xelatex 三遍 0 error / 0 undefined / 0 缺字；Overfull >3pt 入报告。
2. 成品页数与 37 页相符（±4）。
3. lint 0 问题；`\ysrc` 覆盖 1–37 每页至少一次；术语表 ≥70；疑点未解=0。
4. `wit09` 过 `--strict`；index.jsonl 行数 = 卡数。
5. 不改 `RELEASE_REGISTER.csv`、不动其他目录。

## 八、禁止

- 黑名单来源禁用；nLab/Stacks/ProofWiki 仅作 B 级交叉。
- 禁止边读边译、禁止意译压缩、禁止编造出处。
