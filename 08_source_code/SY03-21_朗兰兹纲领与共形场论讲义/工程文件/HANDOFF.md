# HANDOFF · SY03-21《朗兰兹纲领与共形场论讲义》中文译注本

> 交接对象：总控 / 后续维护者。本文件只记"现在是什么状态、怎么复现、还剩什么"，施工过程见 `BRIEF.md`。

## 0. 一句话

Edward Frenkel 的 128 页讲义（arXiv:hep-th/0512172v1）已成中文译注本：**124 页**、1,072,846 字节、sha256 前 16 位 `52a039fac75f04ab`；17 块译文、75,789 汉字、47 条译注；三遍 xelatex 零错误、零 Overfull、零缺字，gate 与 check 全过。

## 1. 交付清单

| 交付物 | 路径 | 说明 |
| --- | --- | --- |
| 成品 PDF | `成品/SY03-21_朗兰兹纲领与共形场论讲义.pdf` | 124 页，1,072,846 B，sha256 `52a039fac75f04ab472b248e3cd644d5b9ce7ec16c848c99e10896825029d75c` |
| 读书笔记 | `成品/SY03-21_朗兰兹纲领与共形场论讲义_读书笔记.pdf` | 同工程另附读物，非本轮生成（68 页） |
| 主文件 | `源码/main.tex` | 书名页 + 译本说明/阅读指南 + 目录 + 三部分/十节 + 参考文献 + 主题索引 + 术语表 |
| 译文块 | `源码/chunks/c01–c17.tex` | 17 块，236,643 字符 / 75,789 汉字 / 47 条 `zhunote` |
| 参考文献 | `源码/refs.tex` | 约 120 条，英文原文不译 |
| 前置页 | `源码/front/matter.tex`、`源码/front/terms.tex` | 译本说明与阅读指南；术语表 97 条 |
| 导言区 | `源码/preamble.tex` | 中文排版、定理名中文化、`zhunote` 译注环境、索引配置 |
| 底本 | `源码/源文/frenkel.tex` | 与 `source/frenkel.tex` 字节一致（sha256 `08b1a0dc924a67ca…`） |
| 条款索引 | `资料卡/03-条款索引.md` | 节/小节/定理/译注 → 成品 PDF 页码（取自 `.toc`/`.aux`，offset 7） |
| 资料卡 | `资料卡/00–04` 五件套 + `cards/` | 50 概念卡、25 命题卡、8 条论证链 |
| 投稿信息 | `03_translations_meta/SY03-21/投稿信息.md` | 页数/字节/sha256/资产/质检 |
| 出版元数据 | `版权与署名.md` | §0–§4 由 stamp 脚本生成未动，§5.1–5.4 为本轮补充 |
| 施工记录 | `工程文件/work/` | 通读笔记、疑点清单、glossary、definitions、chunks.json、17 张契约、生成脚本 |

## 2. 关键数字

| 项 | 值 |
| --- | --- |
| 底本 | arXiv:hep-th/0512172v1（2005-12-15），128 页，LaTeX 9,222 行 |
| 成品 | 124 页（比原书少 4 页：原书每页留白多，中文 ctex 行距 1.3 但字号紧） |
| 块数 | 17（c01–c17，按节切分，引言 1 块 + 9 节按长短拆 16 块） |
| 汉字 | 75,789（`源码/chunks` 合计）；PDF 全文 80,342 |
| 译注 | 47 处 `\begin{zhunote}`，每条带 `[来源：…]` 或 `[译者按…]` |
| 术语 / 定义 | 96 条 / 13 条 |
| 疑点 | 18 条，未解 0 |
| 公式 | 100 个 `equation`（原文 101，多出的 1 个在导言宏定义里非正文） |
| 定理 | 9 定理 + 1 引理 + 1 猜想（`lem` 与 `thm` 共用计数器，故引理占编号 2） |

## 3. 复现（重要：先清 aux）

```bash
cd 08_source_code/SY03-21_朗兰兹纲领与共形场论讲义/源码
rm -f main.aux main.out main.toc main.idx main.ilg main.ind main.log mainzh.*
export PATH="/c/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64:$PATH"
for i in 1 2 3; do xelatex -interaction=nonstopmode -halt-on-error -jobname=mainzh main.tex; done
```

- 必须删 `main.aux` / `main.out`：陈旧 `.aux` 尾部残留（NUL 填充）与 UTF-16 `.out` 会触发
  `! File ended while scanning use of \@newl@bel.`、`! Text line contains an invalid character. l.1 ^^@`。
- 用 `-jobname=mainzh` 是因为 `main.pdf` 常被 PDF 阅读器占用（`Device or resource busy`）。
- 成品拷贝：`cp 源码/mainzh.pdf 成品/SY03-21_朗兰兹纲领与共形场论讲义.pdf`。
- 质检脚本：
  - `python ../../04_playbook/tools/translate_kit.py gate 08_source_code/SY03-21_朗兰兹纲领与共形场论讲义`
  - `python ../../04_playbook/tools/translate_kit.py check 08_source_code/SY03-21_朗兰兹纲领与共形场论讲义`

当前编译统计（最后一次）：**0 error / 0 Overfull \hbox / 0 Overfull \vbox / 0 Missing character / 0 未定义引用**。

## 4. 遗留问题（按重要性）

1. **译稿来源是上一轮同工程成果**：`源码/tex/e00–e09d.tex`（2025-11-13 完成）经逐块核验后重排为 `c01–c17`，本轮补齐全部工程文档与质检，**不是重新逐句重译**。若要完全重译，按 `chunks.json` 逐块替换即可，管线不变。
2. **书末索引未收**：原文 `\begin{theindex}`（英文词条 + 英文页码，`%\printindex` 被注掉）按体例不收；成品末尾是 `\index{}` 生成的中文主题索引。
3. **参考文献保留英文**：约 120 条，按体例不译。
4. **资料卡页码三套口径**：`01-概念.tsv`/`02-命题.tsv` 的「原文页」是 arXiv 原书 128 页页码（旧口径），与成品 124 页 PDF 页序不同（差 7 页偏移）；换页统一查 `资料卡/03-条款索引.md`。
5. **读书笔记 PDF 非本轮生成**（68 页），内容与正文章节号对得上，但未随本轮重编译。
6. **台账未回填**：`_meta/`、`RELEASE_REGISTER.csv` 由总控回填；`版权与署名.md` §1 表里的「原作者/底本信息」两栏为空，可依 §5.1 补齐。
7. **索引键未中文化**：`\index{}` 的英文键原样保留（中文词条靠 `\index{}` 的显示参数呈现），未逐一翻译。
8. `源码/` 下残留编译中间产物（`main.aux/.log/.out/.idx/.toc`、`mainzh.*`），不影响交付，勿当源码。

## 5. 禁止事项（沿用工程硬约束）

- 不做任何 git 操作；
- 不改 `_meta/`、`RELEASE_REGISTER.csv`、`site/`、`datasets/`、`kb/`、`13_lecture_notes/` 与其他工程目录；
- 译注必须带来源，不得编造。
