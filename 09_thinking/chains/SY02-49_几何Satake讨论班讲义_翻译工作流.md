---
chain_id: SY02-49-WF01
project: SY02-49
session: 2026-11-28 lead+8 译手+卡片手
created: 2026-11-28T01:05:00+08:00
approved_by: lzxSUSUY（用户 m00001 要求上传）
approved_at: 2026-11-28
score: pending
reasoning_chars: 0
decision: pending
audit_note: 13 节并行分译；手写定理号与三分脚注是本次两个关键判断
source_card: 工程文件/work/通读笔记.md
---

# 0. 审计结论

这是一份**工作流链**，记录的是「38 页 live-TeX 讨论班讲义怎么变成一个可编译、可核对的译注本」的过程，不是逐步推理的原始 reasoning。可审计的判断有三条：

1. **定理号必须手写**（`\numthm{...}`），不能用 LaTeX 自动编号：底本同一节里编号有中断、有引用了却未排版的条目，自动编号会整体错位。
2. **脚注分三类**：原文脚注（`\ofn`）、有来源译注（`\yizhu{}{}`）、无外部依据的译者按（`\yizhuw{}`）。三者混排会让后来者无法判断哪句话是 2017 年教室里说的、哪句话是我们补的。
3. **原文笔误照录并登记**，不改正文：16 条笔误进 `资料卡/04-术语文献勘误.md`，读者可自行对照页面图。

# 1. 任务

- 输入：`FALL 2017 GEOMETRIC SATAKE SEMINAR`，Arun Debray 记录，38 页，13 节，PDF 文本层由 live-TeX 生成但公式多不可靠。
- 产出：中文译注本（xelatex 可编译）、资料卡五件套、`datasets/satake17/` 卡片集、语料、思考链、`03_translations_meta` 登记与 `RELEASE_REGISTER.csv` 行。
- 约束：遵守 `04_playbook/17_仓库理念与上传规范.md`（五层资产、只引用下层登记项、不传出版社 PDF）；术语以 `工程文件/work/glossary.tsv` 为准；页锚覆盖每一页。
- 规模：lead 1 人 + 8 名译手（每名 1–2 节）+ 卡片手若干；译手之间只通过 `源码/sections/*.tex` 交汇，不共享上下文。

# 2. 为什么值得看

- 13 节里 30 余条编号结果（定理/命题/引理/推论），横跨 Bruhat–Tits 树、仿射 Grassmann 簇、反常层、Tannakian 重构、融合积、Mirković–Vilonen 与导出几何 Satake；条目编号是后续卡片、语料、对齐层的共同锚点，错一个就连锁错。
- 底本本身有 16 处笔误与 4 处 `TODO`（记录者现场没记全），是「照译还是改」的典型样本。
- 8 名译手并行，谁改 preamble、谁改别人的节，是最容易失控的地方；这次用「一节一文件 + 单节编译自检」把它压住了。

# 3. 关键片段（压缩摘录）

### 片段 1 · 32 个报错其实是一个箭头

`源码/sections/s10-convolution.tex` 的卷积图照抄底本写：

```latex
\arrow[l,"p:=(\pi,1)"']
```

`check_section.py s10` 报 32 个错，第一条是
`Package pgfkeys Error: I do not know the key '/tikz/1)"''`。
根因是 tikz-cd 的引号标签里出现 `:=` 与紧随其后的 `'`，被 pgfkeys 当成键值对切开。改法：

```latex
\arrow[l, swap, "p=(\pi,1)"]
```

一个字符级问题伪装成 32 个级联错误——所以自检脚本只打印 `!` 行是不够的，必须能把第一条错误和它的 `l.N` 对上。

### 片段 2 · `k` 与 `R` 是同一个东西

底本 §1 脚注原文是「we might have `k = R`」，而正文一直用 `k` 表示域、`R` 表示系数环。直译会让读者以为作者在换符号。处理：正文保留 `k`，脚注照译，另加一条 `\yizhuw` 说明「此处 R 指系数环，非域；原文用同一字母，译文未改」。

### 片段 3 · 素元被排成了 `p`

p.3 正文「choose a uniformizer `p`」——前后文都用 `π`，且同一页往下就写 `π`。这是录入时的字符替换。处理：正文译作 `π`，在 04 勘误表登记「p.3 素元 p 应为 π」，不改底本引用文本。

### 片段 4 · 8 个译手怎么不打架

- 一人一节（或两节），文件名固定，只准写自己那一个 `.tex`；
- preamble 冻结，缺宏就地写全（例如 s13 需要 `\tr`，preamble 只有 `\Tr`，就在节内用 `\Tr`，不回头改 preamble）；
- 每节交稿前必须跑 `python 工程文件/tools/check_section.py sNN`，0 error 才算交；
- 术语只查 `glossary.tsv`，发现新词先记报告、不擅自定名，由 lead 统一并入。

# 4. 决策与替代方案

| 决策 | 替代方案 | 为什么不用替代方案 |
| --- | --- | --- |
| `\numthm{3.10}` 手写定理号 | 让 LaTeX 自动编号 | 底本编号有中断与跳号（例如 §12 只出现定理 12.12，前面的 12.x 是命题），自动编号会整体偏移，交叉引用全错 |
| 公式按页面图重建 | 直接粘贴 PDF 文本层 | 文本层的 `\mathcal`、上下标、`\bigoplus` 大量丢失或错位，p.23 的分解式直接变成一行乱码 |
| §2 的 Bruhat–Tits 树用 TikZ 重绘 | 嵌入原图 | 原图是论坛截图（tex.stackexchange），分辨率与授权都不适合进库；重绘保留「黑白二部、根度 q+1、三层」的结构，图注保留出处 |
| 原文脚注与译注分环境 | 统一用 `\footnote` | 读者需要一眼分辨「2017 年作者说的」与「2026 年译者补的」；`\ofn` 带「原文注：」前缀，`\yizhu` 带来源，`\yizhuw` 标注无依据 |
| 数据集按 8 条轨道分 | 按节分 | 卡片要跨节复用（例如 MV 定理同时属于 §12 与 §4 的 Schubert 胞腔），按节分会造成同一概念多张卡 |

# 5. 自纠与回退

- **编号**：最初打算用 `\begin{theorem}` 自动编号，s01 编译后发现底本 §1 的定理 1.1 之后直接跳到例 1.2，中间没有 1.2 定理；若自动编号，例 1.2 会被编成例 1.2 但定理号已经错位。改为手写号后，所有 `\ref` 仍走 `\label`，不牺牲交叉引用。
- **s10 图**：见片段 1；先试过给标签加花括号 `{"p:=(\pi,1)"}`，pgfkeys 仍报错，最终用 `swap` 去掉撇号。
- **s13**：`\tr` 未定义导致整节 1 个 error；没有改 preamble（会污染其他节），在节内改用 `\Tr`。
- **卡片 lint**：第一版 `lint_cards.py` 只查 id 与 pages，被 `card_spec_check.py` 抓出 `sources[].quote` 缺失、`related` 悬空；重写为对齐规范 v1.0 后才允许批量生产。

# 6. 验证证据

- `python 工程文件/tools/check_section.py s01 s02 … s13`：逐节 0 error；主文档 `xelatex` 三遍 **0 error、0 missing character**（66 页，日志仅剩一条 0.37pt `Overfull \vbox`）。
- 页锚：`源码/main.pagemarks` 47 行，覆盖底本 p.1–p.38，无缺页；视觉抽查 p.1 封面与 p.8 正文，页边 `p.4` 锚、三类脚注、qed □ 均正常。
- `datasets/satake17/tools/lint_cards.py`：**38 张卡**（概念 29 + 推导 4 + 勘误 5，八轨 O/A–G），`errors=0`，`query` 引文逐条对回 `work/原文/` 命中。
- `tools/card_spec_check.py --set satake17`：38 卡 **hard 0**，warn 1（`mv-homology` 缺 aliases，非阻断）。
- 原文笔误/记号问题 **73 处**、`TODO` 铅笔注 4 处，全部登记在 `资料卡/04-术语文献勘误.md` 与 `工程文件/work/疑点清单.tsv`；其中 5 处单独成勘误卡。
- 规模：32,779 汉字（正文，不含术语表 122 条）；脚注 `\ofn` 43 / `\yizhu` 11 / `\yizhuw` 54。

# 7. 逆转条件

- 若作者/记录者发布修订版，条目编号有变 → 以新版为准重排 `\numthm`，卡片 `sources.pages` 全量重核。
- 若 `glossary.tsv` 中某条被证明与 SY02-17 冲突 → 以 SY02-17（已出版译本）为准，改本工程并在 04 登记。
- 若版权方要求撤下 → 按 L2 条款撤 `成品/` 与 `datasets/satake17/`，保留源码与工程记录。

# 8. 交付物

- `08_source_code/SY02-49_几何Satake讨论班讲义/源码/`：`main.tex`、`preamble.tex`、`sections/s00-front.tex`、`s01`–`s13`、`s99-glossary.tex`
- `成品/`：`SY02-49_几何Satake讨论班讲义_中译注本.pdf`（66 页，745 KB）
- `工程文件/`：`BRIEF.md`、`STYLE_GUIDE.md`、`work/{原文/,pages/,通读笔记.md,疑点清单.tsv,glossary.tsv,条款索引.tsv}`、`tools/{check_section.py,make_cards_flagship.py,build_corpus.py,build_clauses.py,build_termbase.py,build_glossary_tex.py}`、`reports/`
- `资料卡/`：00–04 五件套（03 由 `build_clauses.py` 生成，133 条 / 129 条带编号）
- `datasets/satake17/`：`README.md`、`MAP.md`、`SCHEMA.md`、`cards/`（38 张）、`index.jsonl`、`md/`、`tools/`
- `03_translations_meta/SY02-49/投稿信息.md`、`RELEASE_REGISTER.csv` 行、`01_corpus_zh/zh_paragraphs.jsonl` 追加段
