# HANDOFF · SY01-35 共形块讲义

## 一句话状态

v0.1 已定稿：译本 77 页，xelatex+biber 三遍 **0 error / 0 Overfull / 0 undefined**；资料卡五件套齐全；已暂存进发布仓 `08_source_code/SY01-35_共形块讲义/` 并登记 `RELEASE_REGISTER.csv`，**未 commit、未 push**。

## 交付物位置

| 内容 | 路径 |
|---|---|
| 译本 PDF | `成品/SY01-35_共形块讲义_v0.1.pdf`（77 页） |
| LaTeX 源码 | `源码/main.tex`、`preamble.tex`、`_macros.tex`、`chunks/ch01–ch18.tex`、`figures/`、`conformal-blocks.bib` |
| 资料卡五件套 | `资料卡/00-速览.md` … `04-术语文献勘误.md`（另附 `01-概念.tsv`、`02-命题.tsv` 机器可读版） |
| 工程文件 | `工程文件/BRIEF.md`、`STYLE_GUIDE.md`、`work/`（通读笔记、疑点清单、分块与编号对账、glossary.tsv、definitions.tsv、chunks.json、reports/） |
| 元信息 | `投稿信息.md`、`版权与署名.md`；`03_translations_meta/SY01-35/投稿信息.md` |

## 如何重编

```bash
cd 源码
rm -f main.aux main.toc main.out     # 必须先删，否则残留 aux 会报假错误（实测两次）
xelatex main.tex && biber main && xelatex main.tex && xelatex main.tex
```

引擎 XeLaTeX + ctex（Fandol）；需要 `biblatex/biber`、`tikz`、`tikz-cd`、`mathtools`、`framed`、`xspace`、`slashed`、`enumitem`、`booktabs`、`multirow`。

## 三个必须知道的决定

1. **公式编号**：底本 PDF 只因 `showonlyrefs` 显示 43 个号；译本按源码编号全部 **307** 个。译本式号 ≠ 底本式号，但内部一致、可反查源码（`工程文件/work/chunks.json`、`03_分块与编号对账.md`）。启用 `showonlyrefs` 会编译失败，已实测两次。
2. **作者批注**：51 处 `\fixme` 译作橙色〔…〕，内容照译，不臆补文献（源文件正文 73 处，22 处在整段注释里不译）。
3. **笔误**：24 条登记在 `资料卡/04-术语文献勘误.md`，一律照译不擅改；唯一结构性修补是 ch12 一处多余右括号（补左括号）。

## 遗留问题（交接给下一版）

- **未 commit / 未 push**（按任务要求只做到暂存自检）。发布时需 `git add` 本工程目录 + `RELEASE_REGISTER.csv` + `03_translations_meta/SY01-35/`，并跑 `python make_stats.py --write`。
- `check_delivery.py` 要求的部分「新标准」文件已补齐（chunks.json、通读笔记.md、definitions.tsv、HANDOFF.md、资料卡/01-概念.tsv、02-命题.tsv）；`check_compliance.py` 全仓跑的告警与本工程无关（多为其他工程的外链/大文件告警）。
- 17 条「待核」+ 7 条「存疑」条目需作者或文献确认；不影响当前排版。
- §5.6 U(1) 命题的 Sketch 证明与 GitHub 版是否一致仍未逐字核对（底层本 PDF 也未显示全部编号，无法逐条对页）。
- 若日后作者更新源码（本工程基于 6 057 行的版本），需重跑 `count_eq.py` 与 `index_table` 生成脚本更新 03 卡页码。
