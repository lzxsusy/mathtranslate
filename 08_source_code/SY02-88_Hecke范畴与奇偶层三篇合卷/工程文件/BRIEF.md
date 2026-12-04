# SY02-88 工程简报（BRIEF）

## 一、项目与成品

- 项目号：SY02-88
- 中文题名：**Hecke 范畴与奇偶层：三篇译文与注释**
- 成品：`成品/SY02-88_Hecke范畴与奇偶层三篇译注.pdf` —— 62 页（篇一 36 / 篇二 6 / 篇三 20），1,473,167 字节，sha256 前 16 位 `e75c61260a1d02ec`
- 底本：三篇 arXiv 论文合卷（本地 PDF 各 30 / 7 / 18 页，合计 55 页）
- 施工方式：取 arXiv LaTeX 源，按节切块，**就地翻译散文**；公式、环境、编号、引用一律保持底本原样。

## 二、原文表

| 篇 | 作者 | 原文题名 | arXiv | 页数 | 合卷页 |
|---|---|---|---|---|---|
| 一 | Geordie Williamson | Parity sheaves and the Hecke category | 1801.00896v1 | 30 | 1–30 |
| 二 | Ben Elias | The Hecke category is bigraded | 2305.08278v1 | 7 | 31–37 |
| 三 | Vanessa Miemietz | Categorification in Representation Theory | 2608.19830v2 | 18 | 38–55 |

底本文件（不入库）：`source/1801.00896v1.pdf`、`source/2305.08278v1.pdf`、`source/2608.19830v2.pdf`、合并件 `source/volume.pdf`；TeX 源在 `source/{1801.00896,2305.08278,2608.19830}/`。

## 三、分块表（19 块）

| 块 | 篇 | 源文件行号 | 合卷页 | 内容 |
|---|---|---|---|---|
| w01 | 一 | 579–781 | 1–3 | Introduction |
| w02 | 一 | 782–933 | 4–5 | §2 与 2.1–2.2（Maschke/Weyl、分解定理） |
| w03 | 一 | 934–1105 | 6–7 | 2.3–2.4（奇偶层、相交形式） |
| w04 | 一 | 1106–1294 | 8–9 | 2.5（例子） |
| w05 | 一 | 1295–1536 | 10–12 | §3、3.1、3.2（Hecke 代数、几何化身） |
| w06 | 一 | 1537–1965 | 13–16 | 3.3–3.4 前半（生成元与关系） |
| w07 | 一 | 1966–2309 | 16–17 | 3.4 后半（生成元与关系） |
| w08 | 一 | 2310–2606 | 18–21 | 3.5–3.6（球模与反球模、图解实现） |
| w09 | 一 | 2607–2870 | 21–23 | 3.7–3.8（挠爆炸、p-典范基开问题） |
| w10 | 一 | 2871–3034 | 24–25 | §4、4.1（经典 Koszul 对偶） |
| w11 | 一 | 3035–3184 | 26–30 | 4.2–4.3（幺半与模 Koszul 对偶） |
| e01 | 二 | 376–419 | 31–32 | §1（双分次主定理） |
| e02 | 二 | 420–450 | 32–33 | §2（分次分类） |
| e03 | 二 | 451–507 | 33–34 | §3（自等价分类） |
| e04 | 二 | 508–575 | 34–37 | §4（证明） |
| m01 | 三 | 321–490 | 38–43 | Introduction、§2（k-线性范畴与 2-范畴） |
| m02 | 三 | 491–676 | 44–48 | §3（2-表示基本定义） |
| m03 | 三 | 677–772 | 49–50 | §4（H-胞腔归约与双中心化定理） |
| m04 | 三 | 773–973 | 51–54 | §5（单 2-表示的分类） |

## 四、文件约定

- `源码/源文/<id>.tex`：英文原块（由 `tools_split.py` 按行号切出；W 源为 latin1，已转 UTF-8）。
- `源码/chunks/<id>.tex`：中文译块（子代理只改散文）。
- `源码/main_w.tex`、`main_e.tex`、`main_m.tex`：由 `tools_build_main.py` 生成，前导区取自底本并打补丁，注入 ctex 与中文定理名。
- `工程文件/work/contracts/<id>.md`：19 份翻译契约（已审）。
- `工程文件/work/{通读笔记.md, glossary.tsv, definitions.tsv, 疑点清单.tsv, chunks.json, 块清单.tsv}`：第四步工作台。

## 五、完稿对账清单

- [x] 19 块齐备；`tools_verify_chunks.py` **19/19 通过**（数学段多重集一致、环境序列一致、label/ref/cite 一致、段落数一致）。
- [x] `translate_kit.py gate` **✓ 通过**；`check` **全部通过**（环境比值 0.87，未触发「路线偏离」；仅译注密度/术语未出现两条提示）。
- [x] 三份 main 各连编三遍：**0 error / 0 Overfull hbox / 0 Missing character**。
- [x] PyMuPDF 合并，三篇连续页码；成品 **62 页 / 1,473,167 字节 / sha256 `e75c61260a1d02ecf50bf1187ec517d219f452da5142d50fb3e56bb6b3163fc1`**，已记 HANDOFF。
- [x] 资料卡五件套、版权与署名、HANDOFF、`03_translations_meta/SY02-88/投稿信息.md` 完成。
- [x] 未 `git add` / `git commit`（总控统一提交）。

## 六、已知坑（照做）

1. **编码**：篇一源文件是 latin1，切块时须 `decode('latin1')`；否则乱码进正文。
2. **tabu**：MiKTeX 未装 `tabu.sty`，前导区 `longtable,tabu` 只能保留 longtable（正文未用 tabu）。
3. **pinlabel**：篇二的顶点图宏用 `\pinlabel`，**不能删**；xelatex 下可正常编译。图在 `source/2305.08278/fig/*.eps`，需 gs 转同名 PDF，并在 main_e 加 `\graphicspath{{../source/2305.08278/}}`。
4. **abstract 禁数学**：9pt 下 `\mathbb`/`\check` 家族缺字会报 `! \textfont 6 is undefined`；摘要改用纯文本（`Z 的平方`、`(m,n) 映到 m+n`）。
5. **xy 与 `\textup`**：`\textup{...}` 在 `\xymatrix` 单元格里会崩；仅前导区需要时全局换成 `\mathrm{`。
6. **CRLF**：篇一源文件是 CRLF，切块/拼接时统一 LF，避免 `^^M`。
7. **续页**：篇二、篇三 `\begin{document}` 后立即 `\setcounter{page}{...}`，页码由 `page_starts.json` 控制。
8. **路线偏离假阳性**：check 用 `工程文件/work/pages/` 的定理环境数对比 chunks，中文计数会把 Theorem/Lemma 直方图打偏，属已知假阳性（见 `03_translations_meta/SY02-69/投稿信息.md:26`）。
9. **Overfull**：优先 `\emergencystretch`、`\allowbreak`、拆长行内公式；不许改字降级。
10. **译注**：`\zhnote` 必须含 `[来源：…]` 或 `[译者按：…]`，否则 check 报错；每块 ≤3 条。
