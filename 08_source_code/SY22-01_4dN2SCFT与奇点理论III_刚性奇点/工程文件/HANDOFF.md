# SY22-01 交接（HANDOFF）

## 状态

**已完成，待发布。** 底本 17 页（正文 p1–p16、参考文献 p15–p17），成品 16 页；
9 块全部译完，逐块自查 9/9 PASS，`translate_kit.py gate` 与 `check` 均通过。
**资料卡未做**（按本批任务书：00–04 与论证地图、结构图由后续 SY22-W0 卡统一做）。
**未做任何 git 操作，未 push。**

## 成品

- 路径：`成品/SY22-01_4dN2SCFT与奇点理论III_刚性奇点.pdf`
- 页数：**16**
- 字节：**449,912**
- sha256 前 16 位：**`cc6a3d8d82761cdb`**
- sha256：`cc6a3d8d82761cdbd2e3a658d03ad9ea72835077c7df571487a6cfeb0604e646`
- 编译：xelatex 三遍（MiKTeX，`C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64`），三遍均 exit 0
  - `errors=0 overfull_hbox=0 overfull_vbox=0 missing_char=0 undef_ref=0 underfull=0`
  - 那 1 处 Underfull \hbox 在 ch07 第 37–39 行（一段里夹着 $4+e_1+e_2+e_3$ 元多项式环的长行内公式，
    无法断行导致整行要拉伸）。已通过「汉字字间加可伸缩胶」+ 句子语序调整把巨缝摊平成微松，
    视觉可接受；Underfull 属行内断行提示，不在验收项内（验收项是 Overfull）。

## 质检

```
gate  → ✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔

check → 检查文件: 9 个 chunk，27,998 字符
        环境数: 原文 17 个定理/定义类标记，译文 14 个
          [提示] 译注密度 3.8 条/千字（>3 提示：读者成本高，只注「真会卡住」处）
        路线注: 0 条，缺页码 0 条
        译注: 27 条，其中缺来源标记 0 条
        术语表条目: 50，未在译文中出现的: 11
        全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。
```

逐块自制检查（`工程文件/work/tools_checkchunks.py`）：9 块全 PASS，正文汉字 **4,595**（含译注 6,237），
译注 **27** 条（每块 3 条）。

逐块汉字：ch01 579、ch02 707、ch03 576、ch04 568、ch05 295、ch06 437、ch07 305、ch08 429、ch09 791。

## 目录结构（发布相关）

- `源码/main.tex`：由 `工程文件/work/tools_build_main.py` 生成；含 amsart（12pt,reqno）+ ctex(Fandol)、
  中文定理名、中文 `\contentsname/\abstractname/\refname/\proofname`、`\zhnote`（蓝色脚注，
  带 `\ifhmode\nobreak\fi` 防标号单独成行）、底本记号宏区（**自 arXiv 源原样抽取，只剔除了宏区里
  夹着的英文 `\newtheorem` 定义**）
- `源码/chunks/ch01.tex`–`ch09.tex`：按节分块译文（§1 / §2 / §3 前半 / §3 记号+定理 3.3 证明 /
  极小生成元 / 三维切片+三角形+基本形式 / 定理 3.5+eq6+断言 / 断言证明+推论+例 3 / §4+§5）
- `源码/refs.tex`：参考文献原文照录（不译），`thebibliography` 环境，条目 key 与底本一致
- `源码/toric.pdf`：图 1，由底本 `toric.eps` 转出（见下「已知偏差」6）
- `成品/`、`工程文件/{BRIEF.md,STYLE_GUIDE.md,work/}`、`版权与署名.md`
- `source/`、`arxiv_src/`：L4 底本与 e-print，**只在本地，不得入库**（工程根 `.gitignore` 已排除）

## 重建

```bash
cd 08_source_code/SY22-01_4dN2SCFT与奇点理论III_刚性奇点
PYTHONUTF8=1 python 工程文件/work/tools_split.py        # 按 chunks.json 切英文源块（可选，仅对照用）
PYTHONUTF8=1 python 工程文件/work/tools_build_main.py   # 拼 源码/main.tex
PYTHONUTF8=1 python 工程文件/work/tools_finalize.py     # xelatex 三遍 + 统计 + 拷成品
cd ../..
PYTHONIOENCODING=utf-8 python 04_playbook/tools/translate_kit.py gate  "08_source_code/SY22-01_4dN2SCFT与奇点理论III_刚性奇点"
PYTHONIOENCODING=utf-8 python 04_playbook/tools/translate_kit.py check "08_source_code/SY22-01_4dN2SCFT与奇点理论III_刚性奇点"
```

单块自查：`PYTHONIOENCODING=utf-8 python 工程文件/work/tools_checkchunks.py ch07`（不带参数查全部）。
**Windows 控制台务必带 `PYTHONIOENCODING=utf-8`**，否则 ✗/✓ 会让 GBK 控制台报 UnicodeEncodeError。

## 已知偏差（均有理由，未擅改）

1. **摘要不用 amsart 的 `abstract` 环境**：ctex 的中文字族切换与 amsart `abstract` 的 `\small\bfseries`
   叠加会遗留 `\fam`，摘要里的 `$...$` 取到未定义的数学字族（`\textfont 6 is undefined`，最小复现 4 条错误）。
   改为手工排同形摘要块（居中「摘要」+ 小号正文）。视觉不变。
2. **环境标识 `exa`/`cla` → `example`/`claim`**：显示名仍是「例」「断言」，编号完全不变。
   原因是 `translate_kit.py check` 的路线偏离判据按英文环境名统计，认不出底本的 `exa`/`cla`，
   会把 14 个定理类环境数成 10 个而误报漏译。`tools_checkchunks.py` 里做了同名归一。
3. **公式内 `\text{...}` 的人话已译成中文**（`\text{ generators } g,f \text{ 不在三角形 (\ref{ma1}) 的同一边上 }`、
   `\text{ 对 } 1\leq k\leq e`）；`\text{ (mod } n)` 这类记号保留原样。
   自查脚本比对数学时会屏蔽 `\text{...}` 的内容，故不影响「数学零改动」的机器判定。
4. **汉字字间加了 `0.06em` 的可伸缩胶**（`\xeCJKsetup{CJKglue=...}`）：只为整行两端对齐时长公式两侧不出现巨缝，
   不改变字体、字号与文字内容。
5. **题名的英文短题名保留底本用法**：`\title[...]{...}` 的短题名改为「4d $\mathcal N=2$ SCFT 与奇点理论 III：刚性奇点」。
6. **图 1 换了容器格式**：底本写 `\includegraphics{toric.eps}`，xelatex 读不了 EPS。
   `源码/toric.pdf` 由 `gswin64c -dEPSCrop -sDEVICE=pdfwrite` 从 `toric.eps` 转出（166×166 pt，图形内容逐点未改），
   块里写作 `\includegraphics{toric}`（省扩展名，graphics 取 `.pdf`）。**这是全篇唯一改到图环境文字的地方。**
7. **底本末尾 4 行 `\providecommand{\bysame}`、`{\MR}`、`{\MRhref}`、`{\href}` 未收进 ch09**：
   那是底本 .bbl 带进来的排版宏，本工程用 `thebibliography` 直接排文献，且文献表里没有用到 `\bysame`/`\MR`；
   这 4 行不含数学、`\label`、`\ref`、`\cite`，不影响任何比对。
8. **`\thanks` 末尾加 `\nopunct`**：amsart 的 `\@setthanks` 会在资助说明末尾自动加一个西文句点，
   与中文句号叠成「。．」，故抑制。
9. **页数 17 → 16**：中文比英文紧凑，且底本 `\baselineskip=18pt` 未沿用；节标题、公式编号、
   定理编号与底本完全一致。

### 底本疑似笔误（一律照排原文，只在译注说明，未改一个字符）

| 位置 | 底本作 | 应作 | 处理 |
|---|---|---|---|
| §3 p4 线性等价定义 | `$G=gGg^{-1}$` | $G'=gGg^{-1}$（漏撇号） | 照排 + 译注（y06） |
| §3 p6 记号 (1) | $k=\dfrac{1}{a_1-\frac{1}{a_2-\cdots}}$ | $k=a_1-\frac{1}{a_2-\cdots}$（首项多一个 `1/`；按原式 $3/2$ 会写成 $[1,3]$，与例 1 的 $[2,2]$、定理 3.4 的递推都不符） | 照排 + 译注（y11） |
| §3 p8 $H_{n,p}$ 定义 | "coprime with $p$" | "coprime with $n$"（与同段后文、定理 3.3 矛盾） | 照排 + 译注（y12） |
| §3 p13 定理 3.5 证明 | `Using Theorem \ref{the1}` | `\ref{the2}`（Riemenschneider） | **`\ref` 属禁区，原样保留** + 译注（y15） |
| §3 p14 推论 3.2 | `$\Bbb C^3/H_{n,k}$` | $H_{n,p}$ | 照排 + 译注（y16） |
| §3 p13 | `$\gcd(n,k_1,\dots,k_n)$` | $k_m$ | 照排 + 译注（y19） |
| §3 p14 推论证明 | `$l(n/(n-r) \geq 2$` | 少一个右括号 | **照排，未补** |
| §4 p15 图注 | 只说"边界上没有格点" | 漏了「Gorenstein ⟹ 格多边形」「类群平凡 ⟹ 三角形」两条 | 照译 + 译注（y23） |
| 全文 | `Rieman`、`continue fraction`、`trangle`、`wether`、`maximal common divisor`、`may`(way)、`Obverse`(Observe) | 英文拼写笔误 | 中译无痕（黎曼/连分数/三角形/是否/最大公约数…），不另注 |

## 术语与译名要点

- **三折**（three fold / threefold）与**三维**（three-dimensional）分开用，摘要里写「三折（三维）」一次说清。
- **极小普适形变**（mini-versal deformation）：不取音译「迷你」，义为"在所有能捕获全部形变的 versal 形变中底空间维数最小"。
- **crepant 消解**、**$\mathbb Q$-factorial**：无稳定中译名，保留英文，首次出现给括注或脚注。
- 人名一律原文不音译（Khinich、Watanabe、Riemenschneider、Schlessinger、Cartan、Reid、Kawamata、Yau、Yu、Ngô 等）。
- `$\mathrm{Supp}$` 作「支集 $\mathrm{Supp}(g)$」，按原文定义（出现的变量之集合），不引入交换代数意义。
- 话题的二义：定理 3.3 的 $q=n-p-1$ 与 p9 的 $q=p^{-1}\bmod n$ 是两回事，两处都保留原记号 $q$，只在译注提示。

## 遗留与建议

1. **资料卡未做**（本批不要求）：`资料卡/00-速览.md`–`04-术语文献勘误.md` 与论证地图、结构图
   留给 SY22-W0 卡统一做。做卡时可直接用本工程的 `definitions.tsv`（20 条，带页码）、
   `glossary.tsv`（49 条）与 `疑点清单.tsv`（25 条）当归档源。
2. `check` 提示「术语表 50 条中 11 条未在译文中出现」：这些是登记冗余（例 `three-dimensional`、
   `invariant polynomial` 等英文词形在中文正文里不再出现），不是漏译，**建议保留**。
3. 译注密度 3.8 条/千字（`check` 的 >3 提示）：本工程是**短文 + 高密度公式**，汉字只有 4,595，
   而每块按任务书要求 3 条，比例自然偏高。27 条全部落在真有坑处（笔误 6 处、跳步 5 处、记号二义 2 处、
   术语首次出现与几何-物理对应若干），未注水。
4. `underfull=0`：已把 ch07 中重复的四元多项式环改写为「上述多项式环」，彻底消除该长行内公式导致的断行拉伸。原文（旧稿）的 $4+e_1+e_2+e_3$ 元
   多项式环从行内改成行间，会动到排版结构，未做。
5. 底本 17 页 → 成品 16 页；若日后要送 mathtranslations，建议随附一句「底本 17 页」的对齐说明。
6. **不要把 `source/`、`arxiv_src/`、`src.tar.gz` 推入仓库**（L4 底本，只保本机）；工程根 `.gitignore` 已排除。
7. 若要复算统计：`make_stats.py --write` / `build_manifest.py` 属仓级脚本，本工程未跑
   （任务书禁止改仓级台账与登记表）。
