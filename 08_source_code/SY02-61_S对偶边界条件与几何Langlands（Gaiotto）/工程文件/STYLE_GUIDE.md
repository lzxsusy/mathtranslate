# STYLE_GUIDE —— SY02-61《边界条件的 S-对偶与几何 Langlands 纲领》译稿约定

> 本文件是给译手（含 subagent）的硬性约定，与 `工程文件/BRIEF.md`、`工程文件/work/glossary.tsv` 配合使用。
> 底本：D. Gaiotto, *S-duality of boundary conditions and the Geometric Langlands program*, arXiv:1609.09030v2 [hep-th], 57 页。

## 0. 一件事都不要自作主张

- **不补写、不改写、不合并、不调整顺序。** 原文的段落、编号、条目、公式位置一律照搬。
- 原文是物理研究论文，不是数学教材；不要把 `we expect` / `should` / `it is natural to` 改成“可以证明”。
- 原文缺定义、缺证明、自相矛盾的地方，**不许替作者补**；写成 `yizhu` 译注说明「原文未交代」并给可核的出处。
- 拿不准的读法，宁可写 `[译者按（无外部依据）：…]`。
- 物理术语的“度”：S-对偶、镜像对称、膜、扭化在物理中有精细含义；原文只作启发式使用。译文保留英文缩写，首次出现给中文解释，不展开成物理教材。

## 1. 文件与流程

- 每个 chunk 一个文件：`源码/chunks/chNN.tex`，只写正文，**不要**写 `\documentclass`、`\begin{document}`、`\input`。
- 只用已有的宏与定理环境（见 §3）。**不要**改 `main.tex` / `preamble.tex`；确实缺宏就先在文件头用 `% NEEDMACRO: \foo` 注明，正文里照常用 `\foo`。
- 写完必须编译一遍：`cd 源码 && xelatex -interaction=nonstopmode main.tex`。要求 **0 error / 0 Missing character / 0 Overfull**。报错就自己修到干净。
- 每块结束写 `work/handoff/chNN.md`（给下一块的接口）与 `work/reports/chNN.md`（本块实际做了什么、卡在哪里、译注几条、公式核对结果）。

## 2. 语言与标点

- 一句一逻辑重心，长句拆到 **60–70 汉字以内**。避免“的的不休”。
- 全角标点（，。；：！？「」（）），英文术语与汉字之间留**半角空格**（如 `Hitchin 模空间`、`D-模`、`A-模型`）。
- 术语按 `glossary.tsv` 与 `01_corpus_zh/数语规范/TERMS.tsv`；首次出现可加英文原文于括号内，之后不再加。
- 人名用通行中文译名：Gaiotto、Witten、Kapustin、Hitchin、Nahm、Chan–Paton、Del Zotto、Bhardwaj、Ngô、Langlands、Drinfeld、Beilinson；首次出现不必括注英文。
- 研究论文体用“我们”“下面说明”“物理上期望”等；不要用“笔者”“本文作者”。
- 不写“众所周知”“显然”这类原文没有的词；原文的 `clearly` 译“容易看出”，`it is natural` 译“自然”。

## 3. 已有的宏（直接用，别重定义）

| 宏 | 输出 | 宏 | 输出 |
|---|---|---|---|
| `\LG` | \({}^L G\) | `\Lg` | \({}^L\mathfrak g\) |
| `\LT` `\LB` `\LH` | \({}^L T\) / \({}^L B\) / \({}^L H\) | `\LGc` | \({}^L G_c\) |
| `\Bun` | \(\mathrm{Bun}\) | `\Loc` | \(\mathrm{Loc}\) |
| `\Rep` | \(\mathrm{Rep}\) | `\Dmod` | \(\mathrm{D}\text{-}\mathrm{mod}\) |
| `\Coh` `\QCoh` | \(\mathrm{Coh}\) / \(\mathrm{QCoh}\) | `\Spec` | \(\operatorname{Spec}\) |
| `\MH` | \(M_H\) | `\Y` | \(Y\) |
| `\cN` | \(\mathcal N\) | `\SL` `\PGL` `\GL` | \(\mathrm{SL}\) 等 |
| `\Hitchin` | \(\mathrm{Hitchin}\) | `\Bun_G` | \(\mathrm{Bun}_G\) |
| `\rank` `\tr` | \(\operatorname{rank}\) / \(\operatorname{tr}\) | `\Aut` `\Hom` `\End` | \(\operatorname{Aut}\) 等 |
| `\U` `\SU` `\PSU` `\PSL` | \(\mathrm{U}\) 等 | `\SO` `\Sp` `\Spin` | \(\mathrm{SO}\) 等 |
| `\cO` `\cL` `\cE` `\cF` `\cG` `\cH` `\cM` | \(\mathcal O\) 等 | `\cT` `\cV` `\cW` `\cX` `\cY` `\cZ` | \(\mathcal T\) 等 |
| `\fgg` `\frg` | \(\mathfrak g\) | `\frsu` `\frsl` `\frso` `\frsp` | \(\mathfrak{su}\) 等 |

**Langlands 对偶的前缀**：LaTeX 里写 `\LG`、`{}^{L}\Lambda`、`{}^{L}P`。**绝不能写 `\L `（会变成波兰字母 Ł）**。

## 4. 定理环境（编号手写，因原文编号不连续）

原文是研究论文，定理类环境很少；若出现 “Theorem/Lemma/Proposition”，用：

```latex
\begin{thm}[2.1] … \end{thm}
\begin{lem}[2.2] … \end{lem}
\begin{prop}[2.3] … \end{prop}
\begin{cor}[2.4] … \end{cor}
\begin{defn}[2.5] … \end{defn}
\begin{rem}[2.6] … \end{rem}
```

- 可选参数写原文编号的纯数字形式（如 `[2.1]`），环境头会印成“定理 2.1.”。
- **不要**给环境加 `\label` 之外的自动编号；原文没有编号的，就不要加可选参数。
- 证明用 `\begin{proof}…\end{proof}`。

## 5. 公式

- 原文**有编号**的公式用 `\begin{equation}…\tag{2.1}\label{eq:2.1}\end{equation}`；编号由 `\tag` 手写，**不要**依赖自动计数器。
- 原文**无编号**的公式用 `\[ … \]` 或 `align*`。
- 分式、大算子优先 `\begin{gathered}`/`aligned` 断行，避免 Overfull。
- 可交换图：小图用 `array`；结构复杂的用 `tikz`/`tikz-cd`（preamble 已加载）。
- 原文的 `\pm`/`\mp`、上下标、箭头方向必须逐字核对；文本层经常把 `\to` 与 `\leftarrow` 弄反。
- **笔误留痕**：在对应行末加
  `% [Tutor Note: 原文 "xxx"，译文照原文保留，已在 reports/chNN.md 登记。]`

## 6. 译注（只写在会误解处，每处 ≤120 字）

```latex
\begin{yizhu}
……[来源：原文 §2；或 arXiv:hep-th/0604151, §3]
\end{yizhu}
```
- 译注头「译注 N：」由环境自动生成，**正文里不要再写**。
- 没有外部依据时写：`[译者按（无外部依据）：…]`（不要编文献）。
- 来源分级：A = 原著/原始论文/经典教材；B = nLab / Stacks Project / ProofWiki（单用要标「待核」）；I = 本库既有译注。**禁用**知乎/百度/CSDN/博客/AI 摘要。

## 7. 与底本对读的方法（重要）

PDF 文本层**会丢重音、连字、上下标**：

1. 先读 `工程文件/work/pages/pNNN.txt` 摸清结构；
2. 凡遇到 **重音 / 上下标 / 黑体花体区分 / 交换图 / 容易读错的符号**，必须开 `工程文件/work/pages/pNNN.png` 核对；
3. 170 dpi 看不清时用 PyMuPDF 局部高倍裁切：
   ```
   python.exe -c "import pymupdf; d=pymupdf.open('...'); p=d[N]; pix=p.get_pixmap(clip=pymupdf.Rect(x0,y0,x1,y1), dpi=900); pix.save('out.png')"
   ```
   页面坐标单位是 PDF 点，A4 页面 595×842。
4. 本工程的已知重音/连字/上下标坑见 BRIEF §8。

## 8. 环境

- Python：`C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe`
- 编译：`C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe`
- Windows 控制台是 GBK：**不要把含中文的字符串 `print` 出来**，写到 UTF-8 文件再用文件工具读。
- 工程根：`C:/Users/admin/Desktop/数译发布/gitee_shuyi/08_source_code/SY02-61_S对偶边界条件与几何Langlands（Gaiotto）/`

## 9. 本工程特殊约定

- 标题：*S-duality of boundary conditions and the Geometric Langlands program* → 《边界条件的 S-对偶与几何 Langlands 纲领》。
- 作者：Davide Gaiotto → 达维德·盖奥托（正文首次出现可括注 Davide Gaiotto；之后用“Gaiotto”）。
- `S-duality` → S-对偶；`T-duality` → T-对偶；`mirror symmetry` → 镜像对称。
- `half-BPS` → 半 BPS；`quarter-BPS` → 四分之一 BPS；`supersymmetry` → 超对称。
- `boundary condition` → 边界条件；`interface` → 界面；`domain wall` → 畴壁；`defect` → 缺陷。
- `brane` → 膜；`BAA brane` / `BBB brane` 保留字母缩写，首次出现写“BAA 型膜（保留 Higgs 丛复结构的膜）”“BBB 型膜（保留局部系统复结构的膜）”。
- `Hitchin equations` → Hitchin 方程；`Hitchin moduli space` → Hitchin 模空间；`Hitchin fibration` → Hitchin 纤维化。
- `Higgs bundle` → Higgs 丛；`Higgs field` → Higgs 场；`spectral curve` → 谱曲线；`ramification` → 分歧。
- `local system` → 局部系统；`flat connection` → 平坦联络；`flat bundle` → 平坦丛。
- `D-module` → D-模；`coherent sheaf` → 凝聚层；`complex of sheaves` → 层复形。
- `Hecke eigensheaf` → Hecke 特征层；`Hecke operator` → Hecke 算子；`Hecke correspondence` → Hecke 对应。
- `oper` 保留英文；`shtuka` 保留英文；`gerbe` 保留英文。
- `Nahm pole` → Nahm 极点；`Slodowy slice` → Slodowy 切片；`Dirichlet` → Dirichlet；`Neumann` → Neumann。
- `Chan–Paton bundle` → Chan–Paton 丛；`canonical coisotropic brane` → 典范余各向同性膜。
- `twisted compactification` → 扭化紧化；`topological twist` → 拓扑扭化；`topologically twisted` → 拓扑扭化的。
- `hypermultiplet` → 超多重态；`vector multiplet` → 向量多重态；`tensor multiplet` → 张量多重态。
- `tri-fundamental` → tri-fundamental（保留英文，首次括注“三基本表示”）；`bifundamental` → 双基本；`fundamental` → 基本。
- `ortho-symplectic` → 正交辛；`real form` → 实形式；`abelianization` → 阿贝尔化。
- `Berry connection` → Berry 联络；`hyperholomorphic` → 超全纯；`Dirac operator` → Dirac 算子；`zero mode` → 零模。
- `SQM` → 超对称量子力学（supersymmetric quantum mechanics），首次括注；`ADHM` 保留英文。
- `symplectic boson` → 辛玻色子；`conformal block` → 共形块；`spectral flow` → 谱流。
- `Geometric Langlands` 统一译“几何 Langlands”，不写“几何朗兰兹”；`Langlands dual group` → Langlands 对偶群。
