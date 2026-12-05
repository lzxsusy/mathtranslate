# SY02-88 交付说明（HANDOFF）

日期：2026-12-05　执行：lead（数译 · DeepSeek Harness）

## 一、成品

| 项 | 值 |
|---|---|
| 文件 | `成品/SY02-88_Hecke范畴与奇偶层三篇译注.pdf` |
| 总页数 | **62**（篇一 36 + 篇二 6 + 篇三 20） |
| 字节数 | **1,475,215** |
| sha256 | `646693dba24daf932e97912369a6ab0a248afd0b412ef016f54e6e09f7cf6ac0` |
| sha256 前 16 位 | `646693dba24daf93` |
| 页码 | 篇一 p1–36、篇二 p37–42、篇三 p43–62，连续 |
| 编译 | xelatex 三遍：**0 error / 0 Overfull hbox / 0 Missing character**（三篇分别编译后 PyMuPDF 合并） |

三篇底本页数 30 / 7 / 18（合 55 页）；成品因中文排版、卷首、目录与译文长度，篇一 36 页、篇二 6 页、篇三 20 页。

## 二、质检

- `python 04_playbook/tools/translate_kit.py gate .` → **✓ 通过**：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔。
- `check .` → **全部通过**：
  - 19 个 chunk，116,733 字符；环境数原文 114 / 译文 99（比值 0.87，未触发「路线偏离」）；
  - 译注 32 条，缺来源标记 0；路线注 0；黑名单 0；引用闭合；无残留标记；
  - 提示级：译注密度 1.1 条/千字；术语表 51 行中 3 条未在译文中出现（如「换色」等备用词）。
- 逐块 `tools_verify_chunks.py`：**19/19 通过**（数学段多重集一致、`\begin/\end` 序列一致、`\label/\item` 序列一致、`\ref/\eqref/\cite` 多重集一致、段落数一致）。
- 数学零改动：译块直接由英文 LaTeX 源就地改散文，公式与环境未重抄；两处超宽显示公式仅加 `\resizebox{\linewidth}{!}{...}` 包装，内容逐字未动。

## 三、工作台数字

| 项 | 数 |
|---|---|
| 术语条数（glossary.tsv 数据行） | 50 |
| 定义/接口条数（definitions.tsv） | 9 |
| 译注（`\zhnote`） | 32 |
| 疑点（疑点清单.tsv） | 15（D01–D15），**未解 0** |
| 分块 | 19（w01–w11、e01–e04、m01–m04） |
| 契约 | 19 份，全部「已审」，审阅 lead 2026-12-05 |

## 四、文件清单

新建（均在本工程内；`03_translations_meta/SY02-88/投稿信息.md` 另见）：

- `工程文件/BRIEF.md`、`工程文件/HANDOFF.md`
- `工程文件/work/`：`通读笔记.md`、`glossary.tsv`、`definitions.tsv`、`疑点清单.tsv`、`chunks.json`、`块清单.tsv`、`翻译须知.md`、`page_starts.json`、`编译报告.txt`、`contracts/{w01..w11,e01..e04,m01..m04}.md`
- `源码/源文/*.tex`（19）、`源码/chunks/*.tex`（19）、`源码/main_w.tex`、`main_e.tex`、`main_m.tex`
- `工具`：`tools_split.py`、`tools_build_main.py`、`tools_finalize.py`、`tools_make_tables.py`、`tools_fill_contracts.py`、`tools_verify_chunks.py`
- `成品/SY02-88_Hecke范畴与奇偶层三篇译注.pdf`
- `资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-条款索引.md`、`04-术语文献勘误.md`
- `版权与署名.md`、`.gitignore`

未入库（按 `.gitignore`）：`source/*.pdf`、`source/*.tar.gz`、`source/*/`、`工程文件/work/pages/`、`fulltext.txt`、编译残渣、`源码/main_*.pdf`。**成品 PDF 另被仓库根 `.gitignore:59` 的 `08_source_code/**/成品/*.pdf` 排除**（仓库政策：PDF 走 Release 外链，不随仓）；本地产物保留在 `成品/`，发布时按 `投稿信息.md` 上传。

## 五、遗留与说明

1. **底本缺陷原样保留**（已记 `资料卡/04-术语文献勘误.md`）：篇一 `\label{rem:LC}` 重复；篇二 `$\CC_i$` 疑为 `$\CC$` 笔误；篇三 `2-sided` 疑为 `two-sided`；篇一源文 abstract 被注释，卷首中文提要为译者所加。
2. **篇二 6 页 < 底本 7 页**：中文标题块与摘要更紧凑，非内容缺失；四节、定理、图、7 条参考文献齐全。
3. `chunks.json` 的 `from/to` 是**底本 PDF 页**（1–55），不是成品页；成品页映射见 `page_starts.json = [1,37,43]`。
4. 篇二图元由 `gs -dEPSCrop` 转 PDF 后插入，图与底本一致；`srcltx`、`todonotes` 编译期移除（不影响正文）。
5. 未执行 `git add` / `git commit`；主工作区他人未提交改动未触碰。

## 六、复现

```bash
cd 08_source_code/SY02-88_Hecke范畴与奇偶层三篇合卷
python tools_split.py          # 源文切块（source/ 需先有 arXiv 源）
python tools_verify_chunks.py  # 19/19
python tools_build_main.py --starts 1,37,43
python tools_finalize.py       # 编译三篇 + 合并 + 统计
python 04_playbook/tools/translate_kit.py gate .
python 04_playbook/tools/translate_kit.py check .
```
