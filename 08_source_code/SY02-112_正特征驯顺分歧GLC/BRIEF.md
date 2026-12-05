# BRIEF — SY02-112 正特征驯顺分歧的几何朗兰兹对应

## 一、工程目标

把 Shiyu Shen 的 *Tamely ramified geometric Langlands correspondence in positive characteristic*（arXiv:1810.12491v3，37 页）从英文底本完整译为中文，保留全部数学内容与编号，产出可编译、可校对、可长期维护的 LaTeX 源码与 PDF，并按「数译」规范登记资料卡与投稿信息。

- 底本：`source/main.pdf`（37 页）；原生 LaTeX 源 `source/main_orig.tex`（1397 行，amsart）。
- 成品：`成品/SY02-112_正特征驯顺分歧的几何朗兰兹对应.pdf`。
- 工程根：`08_source_code/SY02-112_正特征驯顺分歧GLC/`。

## 二、底本内容与体裁

这是正特征几何朗兰兹纲领的研究论文，五个技术节：

1. §1 引言：主定理（Fourier–Mukai 等价）与 Hecke 特征性；三条情形假设。
2. §2 抛物 Higgs 丛的谱数据：Hitchin 底 $B_P$、开稠密子集 $B_P^0$、谱曲线正规化、$\mathcal{H}iggs^0_{n,P}\cong\operatorname{Pic}(\widetilde\Sigma/B_P^0)$。
3. §3 正特征晶体微分算子的 Azumaya 性、分裂 gerbe 与张量结构。
4. §4 正则奇点平坦联络与 Frobenius 扭转上 Higgs 丛的非阿贝尔 Hodge 对应（NAH），含 $h'$ 满射性与光滑性。
5. §5 主定理：$\mathcal{D}_{\operatorname{Bun}_{n,P}}$ 的局部化、$\mathcal{L}oc^0_{n,P}$ 的挠子结构、群叠上的 Fourier–Mukai、Hecke 特征性。

体裁为纯理论数学论文：定义—引理—命题—定理—证明的密集链条，交换图用 `xy`/`xymatrix`，无插图。译文以「读懂即译」为原则：术语统一、句子拆短、证明步骤的因果与指代必须清楚，不加原文没有的数学判断。

## 三、流程与当前状态

七步：交接 → 底本 → 通读 → 术语 → 分块译 → 质检 → 回填。

| 步骤 | 状态 | 产物 |
| --- | --- | --- |
| 交接 | 完成 | 本 BRIEF、`HANDOFF.md`（收尾时补） |
| 底本 | 完成 | `source/main.pdf`、`source/main_orig.tex`、`main_orig.tex` 解压自 arXiv e-print |
| 通读 | 完成 | `工程文件/work/通读笔记.md`（主旨/论证/体裁/阅读顺序） |
| 术语 | 完成 | `glossary.tsv`（约 95 条）、`definitions.tsv`（20 条）、`疑点清单.tsv`（13 条，均已解） |
| 分块译 | 进行中 | `工程文件/work/src_chunks/ch01–ch10.tex` → `源码/chunks/ch01–ch10.tex` |
| 质检 | 待做 | `check_chunk.py` 逐块、`xelatex` 三遍、gate/check |
| 回填 | 待做 | 资料卡五件套、版权与署名、投稿信息、HANDOFF |

## 四、目录结构

```
SY02-112_正特征驯顺分歧GLC/
├── BRIEF.md
├── HANDOFF.md                     （收尾）
├── source/                        main.pdf、main_orig.tex、src.tar.gz
├── 源码/
│   ├── main.tex                   主控（前导区 + 中文标题 + \input 各块）
│   └── chunks/                    ch01–ch10.tex、refs.tex
├── 工程文件/work/
│   ├── 通读笔记.md
│   ├── 疑点清单.tsv  glossary.tsv  definitions.tsv  chunks.json
│   ├── src_chunks/                英文源块（只读，勿改）
│   ├── contracts/ch01–ch10.md     译前契约（状态: 已审）
│   ├── pages/  fulltext.txt       底本逐页文本
│   ├── check_chunk.py             逐块自检
│   └── split_src.py  gen_contracts.py
├── 成品/
├── 资料卡/                        00–04 五件套
└── 版权与署名.md
```

## 五、术语与风格

- 译名以 `工程文件/work/glossary.tsv` 为唯一依据；定义接口见 `definitions.tsv`。
- 中文书面语，长句拆分，避免逐词硬译与「的的」；人名保留原文（Hitchin、Beilinson–Drinfeld、Laumon、Ngô、Yun、Chen–Zhu）。
- 汉字之间用全角标点（，。；：！？（）），数学与英文内部的半角标点保持原样。
- 定理引导词中文化：Theorem 定理、Lemma 引理、Proposition 命题、Corollary 推论、Definition 定义、Remark 注、Example 例；环境名与 `\label` 一律不动。
- 译注用 `\zhnote{[来源：原文 §x p y]…}` 或 `\zhnote{[译者按：…]}`，每块 2–3 条，随文就近放置，不堆文末。

## 六、质量闸门

1. 逐块 `check_chunk.py`：数学片段多重集、环境计数、label/ref/cite 序列、定界符计数、汉字间标点、残留标记、译注条数与来源，全部一致才 PASS。
2. `gate`：通读笔记 ≥300 字符且四节齐全；疑点「未解」=0；glossary ≥3 行；definitions ≥6 行且来源填充 ≥60%；contracts 每块含断言清单、`状态: 已审`、`审阅:` ≥3 字；通读笔记 mtime 早于 chunks。
3. `check`：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记、定理环境密度合理。
4. 编译：xelatex 三遍，0 error、0 Overfull \hbox、0 Overfull \vbox、0 Missing character、0 未定义引用。

## 七、已知风险

- 原文参考文献 `\bibitem[100]{Hitchin}` 是作者笔误，PDF 第 37 页真的印成 [100]；译文按原文保留，在资料卡勘误中记录。
- `\label{eq: hecke}` 在摘要后与文末各出现一次，重复；保留原样并在疑点清单记录。
- 10 处 `xymatrix` 交换图需按原宽排版，编译时若 Overfull 用 `\xymatrix@C-18pt@R-6pt` 压缩列距，不改内容。
- §4.3 的小节标题内嵌 `\ref` 且与证明正文同段，译文须保持结构，不得拆成独立标题。

## 八、交付清单

1. `成品/SY02-112_正特征驯顺分歧的几何朗兰兹对应.pdf`
2. `源码/main.tex` + `源码/chunks/*.tex`（含 `refs.tex`）
3. `工程文件/work/`：通读笔记、疑点清单、glossary、definitions、chunks.json、contracts
4. `BRIEF.md`、`HANDOFF.md`
5. `资料卡/`：00-速览、01-概念（≥10）、02-命题（≥8）、03-条款索引、04-术语文献勘误
6. `版权与署名.md`
7. `03_translations_meta/SY02-112/投稿信息.md`
