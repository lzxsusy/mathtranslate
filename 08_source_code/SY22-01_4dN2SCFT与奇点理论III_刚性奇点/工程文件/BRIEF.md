# SY22-01 工程简报（BRIEF）

## 一、底本

- 题名：*4d $\mathcal{N}=2$ SCFT and singularity theory Part III: Rigid singularity*
  （4d $\mathcal N=2$ SCFT 与奇点理论 第三部分：刚性奇点）
- 作者：Bingyi Chen（清华大学数学科学系）、Dan Xie（哈佛大学数学科学与应用中心）、
  Stephen S.-T. Yau（清华大学数学科学系）、Shing-Tung Yau（哈佛大学数学系）、
  Huaiqing Zuo（清华大学丘成桐数学科学中心）
- 出处：arXiv:1712.00464，17 页，230,040 字节；<https://arxiv.org/abs/1712.00464>
- **LaTeX 源优先**：`curl -L -o arxiv_src/src.tar.gz https://arxiv.org/e-print/1712.00464`
  一次成功（21,934 字节 gzip），解出 `CNYYZ2017III.tex`（764 行）与 `toric.eps`（图 1）。
  **本工程按 arXiv 源 tex 逐块翻译，未按 PDF 重建任何内容**；`source/main.pdf` 只作对照底本。
- 页映射：原书页 = PDF 页（offset 0）。正文 p1–p16，参考文献 p15–p17。
- 编码小坑：e-print 的 tex 是**混合编码**——整体 UTF-8，但文献 [ALLM] 里 "Lü" 的 ü 是单字节
  `0xFC`（latin-1）。`tools_split.py` / `tools_build_main.py` 先把这个字节补成 UTF-8 再整体解码，
  其余一字未动。

## 二、目标

把底本完整译为中文 LaTeX 成品：数学零改动、中文书面语、全角标点、每块 3 条带来源的译注；
产出可直接发布的 PDF 与可复建源码，并配套通读笔记、术语表、定义表、疑点清单、逐块契约与投稿元信息。
**本工程不做资料卡**（00–04 与论证地图、结构图由后续 SY22-W0 卡统一做）。

## 三、结构与文件

```
SY22-01_4dN2SCFT与奇点理论III_刚性奇点/
├─ source/main.pdf              对照底本（L4，不入库）
├─ arxiv_src/                   arXiv e-print：src.tar.gz、CNYYZ2017III.tex、toric.eps（L4，不入库）
├─ 源码/
│  ├─ main.tex                  由 tools_build_main.py 生成（前导区 + 底本宏区 + 9 块 + refs）
│  ├─ chunks/ch01–ch09.tex      按节分块译文
│  ├─ refs.tex                  参考文献原文照录（不译）
│  └─ toric.pdf                 图 1：由 toric.eps 经 Ghostscript -dEPSCrop 转出的等价矢量图
├─ 成品/SY22-01_4dN2SCFT与奇点理论III_刚性奇点.pdf
├─ 工程文件/
│  ├─ BRIEF.md  HANDOFF.md  STYLE_GUIDE.md
│  └─ work/
│     ├─ 通读笔记.md  疑点清单.tsv  glossary.tsv  definitions.tsv  chunks.json
│     ├─ contracts/ch01–ch09.md（均「已审」）
│     ├─ tools_build_main.py  拼 main.tex（前导区 + 宏区 + 9 块 + refs）
│     ├─ tools_finalize.py    xelatex 三遍 + 日志统计 + 拷成品
│     ├─ tools_split.py       按 chunks.json 的 src_lines 切英文源块 → src_chunks/
│     ├─ tools_checkchunks.py 逐块自查（label/ref/cite、行间与行内数学多重集、环境计数、
│     │                        section 条数、译注来源、全角标点、残留标记）
│     ├─ src_chunks/ch01–ch09_src.tex   英文源块（对照用）
│     ├─ pages/  fulltext.txt  pages.json   底本分页文本（页码定位、环境数比对用）
│     └─ check_report.md     translate_kit.py check 的报告
├─ 版权与署名.md
└─ .gitignore                  排除 source/、arxiv_src/、src.tar.gz 与编译中间产物
```

### 分块与页表（块 ↔ 底本页 ↔ 成品页）

| 块 | 内容 | 底本源行 | 底本页 | 成品页 |
|---|---|---|---|---|
| ch01 | §1 引言 | 215–248 | p1–p2 | p1–p2 |
| ch02 | §2 三折奇点与 4d $\mathcal N=2$ SCFT | 249–279 | p2–p4 | p2–p3 |
| ch03 | §3 分类：定理 3.1–3.3、推论 3.1、注 3.1 | 280–323 | p4–p5 | p3–p5 |
| ch04 | §3 记号 (1)–(5) ＋ 定理 3.3 的证明 | 324–361 | p5–p8 | p5–p7 |
| ch05 | 极小生成元：$H_{n,p}$、定理 3.4、注 3.2、例 1 | 362–407 | p8–p9 | p7–p8 |
| ch06 | 三维切片、三角形 (ma1)、基本形式、例 2 | 408–439 | p9–p11 | p8–p10 |
| ch07 | 定理 3.5、eq5/eq6、注 3.3、断言 3.1 | 440–503 | p11–p12 | p10–p11 |
| ch08 | 断言 3.1 的证明、推论 3.2、例 3 | 504–553 | p12–p14 | p11–p13 |
| ch09 | §4 环簇视角 ＋ §5 讨论 | 554–622 | p14–p16 | p13–p15 |

成品 16 页，参考文献起于 p15。节标题落页：§1 p1、§2 p2、§3 p3、"不变环的极小生成元及其关系式" p7、
§4 p13、§5 p14、参考文献 p15。

## 四、流程（七步，全部走完）

1. **交接**：读 `04_playbook/01_数学文献翻译纪律.md`（全文）、`00_学术翻译总纲.md`、`17_仓库理念与上传规范.md`、
   `23_资料卡制作规范_v1.md`、`tools/translate_kit.py` 的 gate/check 用法；参考工程 SY02-110 的
   BRIEF/HANDOFF、`tools_build_main.py`、`tools_finalize.py` 与契约体例。
2. **底本**：拷 PDF 到 `source/main.pdf`；`curl` 取 arXiv e-print，得真源 tex（未限流，不必照 PDF 重建）。
3. **通读**：`translate_kit.py prep` 拆页 → 通读全书 → 写 `work/通读笔记.md`（主旨/论证/体裁/阅读顺序四节）；
   按节把源 tex 切成 9 块，定底本页与源行区间，写 `work/chunks.json` 与 9 张中文契约（全部「已审」）。
4. **术语**：`glossary.tsv` 49 条、`definitions.tsv` 20 条、`疑点清单.tsv` 25 条（**未解 = 0**）。
5. **分块译**：一块一个子代理（并发 ≤8）；先交 ch01–ch08，ch09 在名额空出后接上。
   每块的接口由契约冻结，铁律是数学零改动、只译人话。
6. **质检**：`tools_checkchunks.py` 逐块比对（label/ref/cite 多重集、行间与行内数学多重集、
   环境计数、section 条数、译注来源、半角标点、残留标记）→ 9/9 PASS；整书 xelatex 三遍 →
   0 error / 0 Overfull hbox / 0 Overfull vbox / 0 Missing character / 0 未定义引用；渲染全 16 页目视检查。
7. **回填**：写 BRIEF、HANDOFF、版权与署名、投稿信息；跑 `gate` 与 `check`；删临时页图。

## 五、关键决定（都记了理由）

1. **按节切 9 块**而非 PDF 每 2 页切 9 块：块边界与章节/段落边界一致，跨块引用最少，契约更好写。
2. **译文直接由源 tex 改写**（复制源块后逐条替换人话）：数学、环境、`\label` 一字不差，不用 PDF 重建。
3. **定理环境名中文化但计数器逐个照搬**：底本里 `thm/prp/cor/lem/state/cla` 各自带 `[section]` 的
   独立计数器、`exa` 为全局编号，本工程逐个照搬，于是 定理 3.1–3.5、推论 3.1–3.2、注 3.1–3.3、
   断言 3.1、例 1–3 与底本完全对得上。**没有合并计数器。**
4. **环境标识改用 `example` / `claim`**（显示名仍是「例」「断言」，编号不变）：
   `translate_kit.py check` 的「路线偏离」判据按 `\begin{example}`/`\begin{claim}` 等名字统计定理类环境，
   底本用的 `exa`/`cla` 不在它的词表里，会导致 14 个环境被数成 10 个而误报漏译。
   `tools_checkchunks.py` 里做了 `exa→example`、`cla→claim` 的归一，两端口径一致。
5. **摘要不用 amsart 的 `abstract` 环境**，改为手工排的同形摘要块（居中「摘要」+ 小号正文）。
   原因：ctex 的中文字族切换与 amsart `abstract` 的 `\small\bfseries` 叠加会遗留 `\fam`，
   摘要里的 `$...$` 取到未定义的数学字族（XeTeX 报 `\textfont 6 is undefined`，实测最小复现）。
   视觉与阅读效果不变。
6. **图 1 的容器格式**：底本是 EPS，xelatex 读不了 EPS。`源码/toric.pdf` 由
   `gswin64c -dEPSCrop` 从 `toric.eps` 转出（图形内容逐点未改），块里把 `\includegraphics{toric.eps}`
   写成 `\includegraphics{toric}`（省扩展名让 graphics 取 `.pdf`）。**这是全篇唯一改到图环境文字的地方**，
   已在 HANDOFF「已知偏差」与 `版权与署名.md` 记录。
7. **汉字之间给一点可伸可缩的胶**（`\xeCJKsetup{CJKglue={\hskip 0pt plus 0.06em minus 0.06em}}`）：
   行内若有长公式无法断开，缺的空白只能落在公式两侧的西文空格上，会出现难看的巨缝；
   让 CJK 字间也参与伸缩，缝被摊到整行（视觉上不可见）。
8. **正文与公式里的 `\text{}`**：公式内 `\text{...}` 的英文人话（如 `\text{ generators }…`、
   `\text{ for }`）译成中文；`\text{ (mod } n)` 这类公式内记号保持原样。
9. **底本的疑似笔误一律照排 + 译注说明**，绝不悄悄改（清单见 HANDOFF）。

## 六、当前状态（2026-12-12）

- [x] 底本与 e-print 取回；页映射确定
- [x] 通读笔记（四节齐）、疑点清单（25 条，未解 0）、术语表 49 条、定义表 20 条
- [x] 9 块契约（全部「已审」）、9 块译文（`tools_checkchunks.py` 9/9 PASS）
- [x] 整书 xelatex 三遍：0 error / 0 Overfull hbox / 0 Overfull vbox / 0 Missing character / 0 未定义引用
- [x] 成品 16 页、450,265 字节、sha256 前 16 位 `b1f4ac98f904c4ba`
- [x] `translate_kit.py gate` → ✓ 通过；`check` → 全部通过
- [x] BRIEF / HANDOFF / STYLE_GUIDE / 版权与署名 / 投稿信息 齐
- [ ] **资料卡未做**（按本批任务书，00–04 与论证地图、结构图由后续 SY22-W0 卡统一做）
- [ ] 未 push（任务书要求：不做任何 git 操作）
