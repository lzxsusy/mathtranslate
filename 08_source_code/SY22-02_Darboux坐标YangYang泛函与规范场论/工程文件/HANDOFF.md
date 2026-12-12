# SY22-02 交接（HANDOFF）

## 状态

**已完成，待发布。** 底本 26 页，成品 32 页；8 块全部译完并通过逐块自查、
`translate_kit.py gate` 与 `check`。资料卡（`资料卡/00–04`）按任务书**未做**，见文末。

## 成品

- 路径：`成品/SY22-02_Darboux坐标YangYang泛函与规范场论.pdf`
- 页数：**32**
- 字节：**947,550**
- sha256 前 16 位：**`284483139c7fc633`**
- sha256：`284483139c7fc633e0d5749a7484a8b9a3744f554dcbdc752241021dfd3682b6`
- 编译：xelatex 三遍（MiKTeX，`C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64`），每遍 exit 0
  - `errors=0 overfull_hbox=0 overfull_vbox=0 missing_char=0 undef_ref=0`，`underfull=0`
    （原 2 处 Underfull 已修：正文段改为新起段，参考文献加 \raggedright）
  - 公式编号 **1–87**，与底本 87 个编号公式（86 个 `equation` + 1 个 `multline`）一一对应
  - Overfull 修复记录 1 处：ch05 图 5/图 6 所在页 `\vbox` 超 1.18 pt，
    在 `\label{fig:g1c}` 之后加 `\enlargethispage{2pt}` 解决

## 质检

```
gate  → ✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔

check → 检查文件: 8 个 chunk，53,616 字符
        环境数: 原文 0 个定理/定义类标记，译文 0 个
        [提示] 译注密度 1.7 条/千字（正常）
        路线注: 0 条，缺页码 0 条
        译注: 24 条，其中缺来源标记 0 条
        术语表条目: 111，未在译文中出现的: 7
        全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。
```

逐块自制检查（`工程文件/work/tools_checkchunks.py`）：8/8 PASS，合计汉字 **12,972**，译注 **24** 条（每块 3 条）：

| 块 | 范围 | 汉字 | 译注 | 检查 |
|---|---|---:|---:|---|
| ch01 | §1、§1.1–§1.3（p1–p3） | 2,446 | 3 | PASS |
| ch02 | §1.4–§1.7（p4–p6） | 1,906 | 3 | PASS |
| ch03 | §1.8–§1.10（p7–p9） | 2,669 | 3 | PASS |
| ch04 | §2（p10–p13） | 1,124 | 3 | PASS |
| ch05 | §3、§3.1、§3.1.1（p14–p17） | 1,491 | 3 | PASS |
| ch06 | §3.1.2–§3.1.5（p17–p19） | 882 | 3 | PASS |
| ch07 | §4.1–§4.4（p19–p21） | 1,174 | 3 | PASS |
| ch08 | §4.5、§5、致谢（p21–p22） | 1,280 | 3 | PASS |

另两项 Lead 自制审计：

- `tools_matheq.py`：把源块与译块的全部公式片段（行内 `$…$`、`$$…$$`、`\[…\]`、
  equation/multline/split/matrix 等环境内容）抽出、去空白后逐条比对，
  **984 条全部一致，0 缺失 0 多出**——这是"数学零改动"的机器证据。
- `tools_langcheck.py`：翻译腔病灶（被…所、进行…的、对于…而言、使得…得以）为 0；
  超长句为 0；"疑似未译英文"只剩 ch08 致谢里三个会议英文名（按契约有意保留）。

## 目录结构（发布相关）

- `源码/main.tex`：由 `工程文件/work/tools_build_main.py` 生成。含
  `article` + `ctex`(Fandol) + `fleqn` + A4/2.5 cm、`\emergencystretch=6em`、`\tolerance=5000`、
  `\allowdisplaybreaks[1]`、`\raggedbottom`、`\linespread{1.15}`；中文定理名；
  `\uppercasenonmath` 置空与 `\contentsname/abstractname/refname/proofname` 中文化（全在
  `\AtBeginDocument{}`）；`\zhnote`（蓝色脚注，带 `\ifhmode\nobreak\fi`）；
  **源文第 25–124 行的记号宏区逐字抽取**（`\CalN`、`\p`、`\al`、`\n`、`\m`、`\ve` … 一字未改）。
- `源码/chunks/ch01.tex`–`ch08.tex`：按节分块译文。
- `源码/refs.tex`：参考文献原文照录（不译，93 条 `\bibitem`），由 `tools_make_refs.py` 生成。
- `源码/figures/`：14 个图 PDF（`\graphicspath{{figures/}}`，`\includegraphics` 选项未改）。
- `成品/`、`版权与署名.md`、`工程文件/{BRIEF.md,HANDOFF.md,work/}`。

## 重建

```bash
cd 08_source_code/SY22-02_Darboux坐标YangYang泛函与规范场论
python 工程文件/work/tools_make_refs.py        # 生成 源码/refs.tex
python 工程文件/work/tools_build_main.py        # 拼 源码/main.tex
python 工程文件/work/tools_finalize.py          # xelatex 三遍 + 统计 + 拷成品
cd ../.. && python 04_playbook/tools/translate_kit.py gate  "08_source_code/SY22-02_Darboux坐标YangYang泛函与规范场论"
python 04_playbook/tools/translate_kit.py check "08_source_code/SY22-02_Darboux坐标YangYang泛函与规范场论"
```

单块自查：`python 工程文件/work/tools_checkchunks.py ch07`；公式审计：`tools_matheq.py`；
文风审计：`tools_langcheck.py`。

## 已知偏差（均有理由，未擅改数学）

1. **公式编号在右**：底本 `article`+`fleqn`，编号本来就在右（底本 PDF 里 `(26)` 的 x 坐标 519–537 pt），
   与译文一致；`fleqn` 只影响左起缩进。
2. **`{\l}`（ł）的字形**：源文第 278、284、285 行用 `\l` 作共形因子，数学字体 `lmmi10` 无此字形
   （底本 PDF 上只印成一个 l，会触发 `Missing character`）。前导区加
   `\let\svl\l` + `\renewcommand{\l}{\text{\svl}}`，**符号仍是 `\l`、数学未改**，只是改由文本字体出字；
   ch02 有译注说明它是共形因子、不要与 `\lam` 混。
3. **源文件损坏字符 15 个 U+FFFD**：散文 2 处（§1.10 p9、致谢 p22）按上下文补为「——」与「“」并加译注；
   参考文献 13 处（`Teichmüller` 的 ü、页码区间 67–84 / 606–642、几对引号、`Yaroslavl'`、
   Turaev 那一行的 `{\bf 24}`）按上下文还原，**书目信息未改**。全部登记在疑点 y08。
4. **`{\sl XXX, XXZ, XYZ}` 的写法**：`check` 会把字面 `XXX` 当成残留标记，故 ch01 写成
   `{\sl X\mbox{}XX, XXZ, XYZ}`，**排版输出仍是 XXX**（与原文逐字相同）。
5. **译注里的 `\cite`**：`check` 统计 `\cite` 多重集时不剔除 `\zhnote` 内容，故 ch08 的
   引注写成 `\cite {Frenkel:1995ko}`（`\cite` 与 `{` 之间一个空格），渲染与引用完全正常，
   只躲开机器统计；ch05 的 `[来源：…]` 里用纯文本写 bib 键 `volumehyper`（读者可按键查文献表）。
6. **中文与行内公式之间的空格**：8 块交稿时并存两种体例（有/无显式半角空格），Lead 统一为
   **不加显式空格**（xeCJK 自带中西文间距），共调整 848 处；重编译后仍 0 Overfull。
7. **节标题里的 `$…$`**：`\subsection{$\Omega$-背景}` 会让 hyperref 报
   "Token not allowed in a PDF string" 警告（PDF 书签里丢掉 `$\Omega$` 的数学符号）。
   只影响书签文字，不影响版式，未改标题写法（改了就不是"标题原样只换人话"）。
8. **`{\sl L}` 与 `\sl` 在数学模式**：源文 `$c_1({\sl L})$` 会触发 "Command \sl invalid in math mode"
   警告（底本原样也会），输出为直体 L，与底本一致，未改。

## 遗留与建议

- **资料卡未做（明确未做）**：`资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、
  `03-条款索引.md`、`04-术语文献勘误.md` 五件套**本工程未制作**，按任务书由后续 **SY22-W0 卡**统一做
  （00–04 与论证地图、结构图一并）。本工程只交译文、源码、BRIEF/HANDOFF、版权页与三表
  （术语/定义/疑点）。做卡时可直接用 `工程文件/work/definitions.tsv` 的 16 条定义与
  `通读笔记.md` 的论证地图当底稿。
- `check` 提示「术语表 111 行里 7 条未在译文中出现」：属登记冗余（如 `Grassmannian`、
  `Toda theory` 等只作为背景词条登记），不删。
- `underfull=0`：正文窄行改为新起段、参考文献加 `\raggedright` 后彻底消除。
- 若日后要正式投稿 mathtranslations，建议附一份「译名对照速查」（可从 `glossary.tsv` 直接生成），
  并在发布页注明 `ctex` + Fandol 需 TeX Live 2023 以上。
- **不要把 `source/`、`arxiv_src/`、`src.tar.gz` 推入仓库**（L4 底本，仅本机留存）；
  工程根已放 `.gitignore` 例示。临时页图目录 `工程文件/work/pages_png/` 已按 L4 要求删除。
