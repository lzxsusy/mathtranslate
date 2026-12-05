# SY02-92 · G₂ 谱曲线与 Langlands 对偶（Hitchin 2006）译注本

## 一、这是什么

Nigel Hitchin 2006 年论文 *Langlands duality and G₂ spectral curves*（arXiv:math/0611524v1 [math.AG]，33 页）的中文译注本，
附导读与译者说明，XeLaTeX 编译，成品 **30 页**。

- 底本：`arXiv:math/0611524v1`，2006-11-17，Nigel Hitchin（Mathematical Institute, Oxford）。
- 成品：`deliverable/SY02-92_G2谱曲线与Langlands对偶_译注本.pdf`（30 页）。
- 资料卡：`datasets/hit06/`（30 张：24 概念 + 6 推导，按 v1.0 规范 + 本集 SCHEMA）。
- 编号理由：沿用 BRIEF 指定的工程号 `SY02-92`；与已完成的 `SY02-57`（Kapustin，量子几何朗兰兹对偶）同一「几何 Langlands」子系列。

## 二、这篇论文在讲什么

一句话：**G₂ 的 Hitchin 纤维化在底空间上有一个对合，把每个阿贝尔簇纤维送到它的对偶纤维，而且保持自然三次形式。**

更具体地：Hitchin 用 N=4 超 Yang–Mills 的视角解释几何 Langlands——规范群 G 的 Higgs 丛模空间是可积系统，
其纤维是阿贝尔簇；Langlands 对偶 `G ↔ ^LG` 于是表现为「一个底点上的阿贝尔簇 ↔ 另一个底点上的对偶阿贝尔簇」。
对 G₂ 来说底空间是 `H⁰(K²)⊕H⁰(K⁶)` 里 `(f,q)` 的开集，对合是

```
(f, q)  ↦  (f, f³/54 − q)
```

本文第 5–6 节把这条对偶具体化：G₂ 的谱曲线 S 与它的对偶 S∨ 其实是同一条 **cameral 曲线 W** 的两张商
（`S=W/⟨s⟩`、`S∨=W/⟨r³s⟩`，D₆ 是 G₂ 的 Weyl 群），而三次形式写成 `q` 与 `q∨=f³/54−q` 两组留数之和，
对合交换两组，故不变。前半部分（§2–§4）顺带给出 Sp(2m)/SO(2m+1) 的一般对偶，并更正作者前作 [16] 中被 Thaddeus
指出的一处错误（p.108 的「相等」应为「对偶」）。

## 三、为什么这样组织

- **按原文节切块**：`ch-1`（§1）、`ch-2`（§2）、`ch-3`（§3）、`ch-4`（§4）、`ch-5a`（§5 开头+5.1–5.3）、
  `ch-5b`（§5.4–5.6）、`ch-6`（§6+参考文献）。§5 内容最重，拆成两片，切点在 5.3/5.4 之间（谱曲线→中间曲线）。
- **页锚 `\ysrc{印刷页}`**：印刷页 = 底本页脚号 = PDF 页号（偏移 0），1–33 每页恰好一个，放页边。
  页跨文件时（第 2、5、14 页）页锚落在前一文件末、正文续在后一文件——这一点在资料卡的 `anchor` 校验里显式处理。
- **术语先冻结**：`工程文件/work/术语表.tsv` 136 条，正文与 `datasets/hit06/terms.tsv` 用同一份；
  冻结后才开译，lint 用旧术语映射反查。
- **公式编号照原文**：(1)–(30) 与底本一一对应，不重排、不跳号。
- **定理编号照原文**：定理 1、定理 2、命题 3/4/5；底本没有引理与定义编号，本译注本也不自造编号。
- **补白只进译注**：正文只译作者说过的话；展开、提醒、更正说明都放在「译者注：」`\tn{}` 或独立成段的【译注】里。
- **底本笔误照录**：p.21 的三形式三项重复、p.26 缺 `x` 的条件，正文按原样排，另加译注说明——不静默「修好」。

## 四、目录

```
SY02-92_G2谱曲线与Langlands对偶（Hitchin）/
├── README.md                    本文件
├── 版权与署名.md                 底本/生成层权利与署名（手工版）
├── 源码/
│   ├── main.tex                 主文件（扉页、frontmatter、七片正文）
│   ├── preamble.tex             ctexbook + 定理环境 + \\ysrc 页锚宏
│   ├── front/preface.tex        导读（为什么译、六节主线、与 SY02-36/57 的衔接、读法）
│   ├── front/translator.tex     译者说明（底本、页锚、术语、公式、疑点索引）
│   └── chunks/
│       ├── ch-1.tex             §1 引言（含摘要块）
│       ├── ch-2.tex             §2 一般线性群（2.1 谱曲线、2.2 Prym）
│       ├── ch-3.tex             §3 Sp(2m)
│       ├── ch-4.tex             §4 SO(2m+1)（定理 1 及证明）
│       ├── ch-5a.tex            §5 开头、5.1 G₂ 几何、5.2 Lie 代数、5.3 谱曲线
│       ├── ch-5b.tex            §5.4 中间曲线、5.5 重构丛（定理 2）、5.6 阿贝尔簇（命题 3）
│       └── ch-6.tex             §6 对偶（命题 4/5、三次形式、参考文献）
├── 工程文件/
│   ├── BRIEF.md                 工程规格（委派方提供）
│   ├── STATUS.md                状态与校验记录、与 BRIEF 的偏差、遗留待核
│   ├── build.bat                编译脚本（三遍 + 复制到 deliverable）
│   ├── lint.py                  译稿 lint（禁用句式、旧术语、环境配平、页锚覆盖）
│   ├── work/                    通读笔记、疑点清单、术语表、底本文本与页图
│   └── reports/                 编译报告、lint 报告
└── deliverable/
    └── SY02-92_G2谱曲线与Langlands对偶_译注本.pdf
```

## 五、编译

```bat
cd 源码
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex
```

或直接跑 `工程文件\build.bat`（会顺带把成品复制到 `deliverable/`）。需要 XeLaTeX + ctex（fontset=windows）。

## 六、校验

```bash
python 工程文件/lint.py                                   # 期望 0 issues / 33 ysrc
python tools/card_spec_check.py --set hit06 --strict       # 期望 hard=0 warn=0
python datasets/hit06/tools/check_quotes.py --pdf-text "08_source_code/SY02-92_G2谱曲线与Langlands对偶（Hitchin）/工程文件/work/底本_full.txt"
python datasets/hit06/tools/gen_index.py --check
python datasets/hit06/tools/gen_map.py --check
```

当前结果：编译 0 error / 0 undefined / 0 缺字 / 0 Overfull；lint 0 issues；卡 30 张 hard=0 warn=0；引文 30 条 failures=0。
详见 `工程文件/STATUS.md` 与 `工程文件/reports/`。

## 七、资料卡集

`datasets/hit06/`：30 张（概念 24、推导 6），每张带页码（1–33）、逐字英文引文、指向本工程 `源码/chunks/*.tex` 的行号锚点。
入口见 `datasets/hit06/README.md`；页→卡对照见 `MAP.md`；选卡逻辑与底本笔误处理见 `NOTES.md`。

## 八、未决项

- 参考文献 [25] 是 Thaddeus 的私人通信，无出版信息；[10]（cameral 曲线出处）按底本照录未核页码。
- 底本为 arXiv 预印本，正式期刊信息待核。
- 完整「特殊 Kähler 等距」猜想未证：本文只验证了三次形式不变这一项。

## 九、先读哪一篇

- 想要物理动机与整体图景：先读 `SY02-57`（Kapustin），再读本译注本 §1。
- 想要几何 Langlands 的算术面：`SY02-36`（Heinloth–Ngô–Yun, Kloosterman sheaves）是另一条线，可在导读 §4 看到衔接说明。
- 只关心 G₂ 的曲面几何：直接跳 §5.1–5.3 与 §6.2–6.5，再由 `datasets/hit06` 的 `cameral-curve`、`fq-involution`、`cubic-form` 三张卡回看。
