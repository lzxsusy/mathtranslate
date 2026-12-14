# STATUS —— SY02-213《局部 Langlands 对应的几何化》中译注本

## 一、基本信息

- 工程目录：`08_source_code/SY02-213_Langlands对应的几何化（Caraiani布尔巴基1239）/`
- 底本：A. Caraiani, *The Geometrization of Local Langlands [after L. Fargues and P. Scholze]*,
  Séminaire Bourbaki, 77e année, 2024–2025, exposé no 1239, juin 2025。
  原件：`Z_基础补充/Caraiani_Bourbaki-1239-Geometrization-of-local-Langlands.pdf`
- 底本页数：**53 页**（版面页码 1239–01 至 1239–53）
- 译文页数：**45 页**（PDF 总页数；封面 1 页 + 目录 1 页 + 译者说明 2 页 + 正文 41 页，正文自阿拉伯页码 1 起）
- 成品：`成品/SY02-213_Langlands对应的几何化_中译注本.pdf`（约 496 KB，45 页）

## 二、结构统计

| 项目 | 数量 |
|---|---|
| 一级标题（含不编号的 §0 与参考文献） | 6（0 引言组织与记号、1、2、3、4、参考文献；另有“译者说明”） |
| 编号子节 | 13（1.1–1.4、2.1–2.3、3.1–3.4、4.1–4.2） |
| 无编号小节 | 4（引言、本文的组织、记号、致谢） |
| 译稿分块 `源码/chunks/` | 13 块（c01–c12 正文，c13 参考文献） |
| 参考文献条目 | 122 条 |

### 定理类环境：原文 vs 译文

| 类型 | 原文 | 译文 |
|---|---|---|
| 定义 Definition | 8 | 8 |
| 注 Remark | 22 | 22 |
| 例 Example | 7 | 7 |
| 猜想 Conjecture | 4 | 4 |
| 定理 Theorem | 5 | 5 |
| 命题 Proposition | 1 | 1 |
| 推论 Corollary | 1 | 1 |
| **合计** | **48** | **48** |

编号自 1.1 至 4.4，逐条与底本一一对应（脚本核对：无缺号、无多号；底本正文中行首另有
一句“Definition 1.4 uses homomorphisms…”是行文引用而非环境，未计入）。

- 编号公式：原文 30 个 (1)–(30) / 译文 30 个
- 底本原有脚注：19 条（译文以普通脚注照录，不加“译者注”标记）
- 译者注：6 条（4 条 `\tn` 脚注 + 2 条 `【译注】` 段落）
- 术语表：`工程文件/glossary.tsv`，**83 条**（术语 / 译名 / 首见底本页）

## 三、编译结果

- 命令：`cd 源码 && xelatex -interaction=nonstopmode main.tex`，连续三遍。
- 结果：**0 error**，**0 个 Missing character**，**0 个 Overfull box**，1 个 Underfull box（无害），
  无 Undefined control sequence / Undefined reference。
- 日志 `源码/main.log` 中唯一出现 “error” 字样的行是 `infwarerr` 宏包的自述行，非错误。
- 编译环境：MiKTeX xelatex，ctexbook（`fontset=windows`），未加载 `accents` 包；
  `\dot` 已在 `\AtBeginDocument` 中重定义（本底本实际未用到 `\dot`，保留保险）。
- 页锚：`\ysrc{1239--01}` 至 `\ysrc{1239--53}` 共 53 个全部就位（正文 46 个 + 参考文献 7 个）。
- 版面核对：已把若干输出页渲染为 PNG 目视核对（封面、目录、译者说明、正文首页、
  含图 (6)(13)(15)(21)(29) 的页面），排版、页边底本页码、公式编号正常。

## 四、目录与文件

- `工程文件/source.txt`：`pdftotext -layout` 全文提取（2656 行）。
- `工程文件/pages/p01.txt … p53.txt`：逐页文本（用于核对页码锚点）。
- `工程文件/glossary.tsv`：术语表（UTF-8，制表符分隔，83 条）。
- `工程文件/img/`：目视核对用底本与成品页面 PNG；`工程文件/main.txt`：成品文本层。
- `工程文件/mkrefs.py`、`mkglossary.py`：参考文献与术语表的生成脚本（可复跑）。
- `源码/main.tex`：主控文件（封面、目录、`\mysection`/`\input` 次序）。
- `源码/preamble.tex`：版式与记号（`\ysrc`、`\tn`、`\ofn`、`\mysection`、`\mysub`、
  定理环境、本文专用记号）。
- `源码/front/tnote.tex`：译者说明。
- `源码/chunks/c01.tex … c13.tex`：译文分块（c13 为参考文献）。

分块与底本页码对照：

| 块 | 内容 | 底本页 |
|---|---|---|
| c01 | 引言、本文的组织、记号、致谢 | 1239–01 至 04 |
| c02 | §1 引言、1.1 光滑表示、1.2 L-参数 | 04 末至 09 |
| c03 | 1.3 精细局部 Langlands 猜想 | 09 末至 11 |
| c04 | 1.4 Kottwitz 集与扩张纯内形式 | 12 至 15 |
| c05 | §2 引言、2.1 曲线的三种化身 | 16 至 21 |
| c06 | 2.2 曲线上的 G-丛 | 21 末至 23 |
| c07 | 2.3 Bun_G 的几何与 D(Bun_G,Λ) | 23 末至 27 |
| c08 | §3 引言、3.1 几何 Satake 等价 | 27 至 32 |
| c09 | 3.2 局部 Langlands 参数的模叠 | 32 至 34 |
| c10 | 3.3 漫游算子 | 34 末至 37 |
| c11 | 3.4 谱作用与范畴猜想 | 37 末至 40 |
| c12 | §4 进一步的方向与应用（4.1、4.2） | 40 至 46 |
| c13 | 参考文献 | 46 至 53 |

## 五、疑点清单

1. **底本语种**：任务书称底本为法文，实际该 Bourbaki 报告正文为**英文**（仅封面题署为法文）。
   译文据英文底本译出；封面题署照录，并在译者说明中注明。
2. **§0 的编号**：底本“引言/本文的组织/记号/致谢”不编号。为与 `\mysection` 约定一致，
   译文以 `\mysection*{0}{引言、组织与记号}` 排出“0 引言、组织与记号”，属于体例上的添加。
3. **底本记号不一致（照录，未擅改）**：
   - 1239–17 作 $Y_S^\diamond\simeq S^\diamond\times\Spd E$，1239–18 作
     $Y_S^\diamond\simeq S^\diamond\times\Spd\OO_E$；译文两处分别照底本保留。
   - 1239–44 起整体 Shimura 情形底本改用黑体 $\mathbb{G},\mathbb{X},\mathbb{E}$，译文统一作
     $G,X,E$（与全篇一致），未改公式内容。
   - 1239–12 定义 1.13 前“$b\in B(G)$ 的基本元素”与 1.16 中 $B(\mathrm{GL}_n)_{\mathrm{bas}}=\frac1n\Z$
     照录；$\lambda\mapsto\lambda\cdot n$ 中的 $n$ 与 $1/n$ 的约定照底本。
4. **底本行文小疵（照译）**：
   - 1239–31 有一处重复 “for the construction for the construction of semi-simple L-parameters”，
     译文只作一次。
   - 1239–38 “$\Lambda$ is either the ring of integers in a finite extension of $\Q_\ell(\sqrt q)$,
     such that $\ell$ does not divide … or a finite extension of $\Q_\ell(\sqrt q)$” 结构松散，
     译文按原意理顺为两句。
   - 1239–17 “over $*:=\Spd\F_q$” 中的 “$*$” 在 PDF 文本层显示为 “$F_q^*$”，已按图核对为终对象 $\ast$。
5. **图表 (6)(13)(14)(15)(21)(29)**：均为交换图，已用 tikz-cd 重排；箭头标注（$\iota_{\mathrm w}$、
   $\gamma\circ\kappa$、$\pi_b,q_b$、$p_1,p_2,q$、$\pi_{\mathrm{HT}},\bar\pi_{\mathrm{HT}}$ 等）
   经底本页面出图逐一核对。图 (15) 中 $\mathcal{H}\mathrm{ck}$（整体）与 $\mathrm{Hck}$（局部）
   的字体区分沿用底本。
6. **$\widehat{\mathcal{D}}$ 记号**：1239–39/40 的 $\widehat{\mathcal{D}}^{\mathrm{qc}}_{\mathrm{coh},\mathrm{Nilp}}$
   与 $\widehat{\mathcal{D}}^{\mathrm{f.g.}}$ 的帽号位置经页面出图核对（帽在 $\mathcal D$ 上）。
7. **参考文献**：122 条由 pdftotext 提取后按行合并；跨行断词依据全文语料中
   “行内是否出现过该连字符复合词”的启发式判定（如 p-adic、Fargues–Fontaine、non-quasi-split
   保留连字符；clas-sification 等合词），并人工清理了 “mpim- bonn” 空格、URL 断行、
   “F -isocrystals” 等提取瑕疵。个别条目中的数学记号（如 GLn、B(G)-parametrization、$B_{\mathrm{dR}}$）
   保留为文本形式，未统一转成数学排版；这是参考文献照录的取舍，若需严格排版可再加工。
8. **术语取舍**：generic 译“一般的”，tempered 译“缓增的”，tame 译“驯”；excursion operator
   译“漫游算子”；solid modules 译“固模”；diamond、Igusa、shtuka 等保留原文。相关说明已写入
   译者注与 `glossary.tsv`。
9. **译者注性质**：6 条译者注中，2 条（c01 底本说明、c03 术语说明）为【译注】段落，4 条为
   脚注；均与底本原有 19 条脚注区分。
10. **未做之事**：未改动 `08_source_code` 下其它工程；未执行 git commit；未对译文做独立第二人
    精校（本轮只做了抽页目视核对与脚本层面的结构核对）。

## 六、复现

```
cd 08_source_code/SY02-213_Langlands对应的几何化（Caraiani布尔巴基1239）/源码
xelatex -interaction=nonstopmode main.tex   # 连续三遍
cp main.pdf ../成品/SY02-213_Langlands对应的几何化_中译注本.pdf
```
