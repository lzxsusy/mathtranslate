# 每日核验 2026-11-29

- 采样：20 张（`sample_daily.py --n 20`；确定性抽样，未手工换卡）。pool 1996、library 2016、历史 ledger 20（11-27）。
- 集分布：grassmann 2、dmod 2、raskin_lcft 2、kshms 2、glc 2，其余 lbook04、ggl17、benzvi_glc、cdm14、functoriality、raskin_glc、kw06、sy0530、sy0238、leanstmt 各 1。
- 判定：**pass 11 / issue 8 / unverifiable 1**；共 11 条 issue（**critical 0、major 0、minor 11**）。（13:29 更正：卡 1 的 `pdf_pages` 由 ok 改判 issue，见下表第 11 行与「复核补记」。）
- ⛔ 立即处理：**无**（本轮无 critical、无 major）。
- 页码口径（实测，非沿用 README）：
  - PDF 页 = 印刷页：ggl17（arXiv:1111.0691v3，164 pp.）、kshms（66 pp.）、glc（85 pp.）、benzvi（arXiv:2605.23167v1，34 pp.）、functoriality（arXiv:2210.11159v1，68 pp.）、cdm14（arXiv:1111.2087v4，65 pp.）、raskin_glc（18 pp.）、anschuetz2020（103 pp.）。
  - dmod（Miličić，149 pp.）：PDF = 印刷 + 6（PDF117 = 印刷111）。
  - kw06（hep-th/0604151，231 pp.）：PDF = 印刷 + 1（PDF51 页脚印 50）。
  - raskin_lcft（18.786 notes，118 pp.）：印刷 = PDF − 4（PDF80 = 印刷76）。
  - witten2015（arXiv:1506.04293v3，**79 pp.**）：印刷 = PDF − 2（PDF20 页脚「18」）。注意：`datasets/leanstmt/lean/ShuyiFormal/Witten2015/Statements.lean:24-33` 头部注释写的「印刷页 = PDF 页 − 1」是错的，应为 −2。
  - sy0530（Birkhäuser 2016 原书，230 PDF / 216 印刷）：印刷 = PDF − 10；卡的 `pdf_pages` 按**底本 PDF** 记（中译 main.pdf 184 页，其 pp.96–98 是第三章，页号不可比）。
  - lbook04：仓内 `lbook.pdf` 损坏；复核时改用替代扫描件（23 008 029 B，283 页），PDF p.9 页眉「1」= 印刷 p.1（页差 +8）；但该件比原书**少 6 页**（`ch00_preface.tex:7` 明言），末页 PDF 283 = 印刷 281（页差 +2），页差随章从 8 递减到 2。
- 校验：`check_daily.py --file ... --sample ...` → **0 error、0 warning**。11 条 issue 的 `card_says` 均按「去空白后为卡文件原文子串」逐条自检；`evidence.quote` 均为本人对一手 PDF 抽页逐字比对（无子代理拼接）。

## issue 清单

| # | 卡 | 字段 | severity | 一句话 | 证据 |
|---|---|---|---|---|---|
| 1 | lbook04/concept/all-map | definition.text | minor | 「第 1–5 章讲 L 函数」把 ch3《Classical Automorphic Forms》算进来，且与同句「第 3、7 章讲自守形式」自相矛盾 | 底本目录（PDF p.5 = 印刷 vii）：ch3 Kowalski *Classical Automorphic Forms* p.39、ch4 *Artin L Functions* p.73、ch5 *L-Functions of Elliptic Curves…* p.89；中译 `chapters/ch03.tex` 等标题一致 |
| 2 | dmod/concept/direct-image-functor | definition.text | minor | 把 `F_+(M)=D_{Y←X}⊗_{D_X}M` 的出处写成「讲义 §2」，实为第 I 章 §11 | dmod.pdf 印刷 p.47–48（PDF53–54）「11.1. Lemma / 11.2. Theorem」，§11 标题 *Direct images*；卡自身 `sources[1].section` 也写「§11」 |
| 3 | raskin_lcft/concept/norm-group | theorems[1].statement | minor | statement 里 `\mathrm`/`\,`/`\neq`/`\times` 双反斜杠，渲染成换行 | 卡原文该字段为 `$\\mathrm{char}\\,K\\neq2$`；同卡其它字段均单反斜杠 |
| 4 | dmod/concept/direct-image-of-immersion | sources[0]（pages/pdf_pages） | minor | pages [115,118] 漏两端：命题 4.6.1 在印刷 p.114、推论 4.6.9 在 p.119 | dmod.pdf 印刷 p.114「6.1. Proposition」、p.119「6.9. Corollary」；应为 [114,119]（pdf_pages [120,125]） |
| 5 | dmod/concept/direct-image-of-immersion | theorems[0].statement | minor | 定理写「有限生成**左** D_Y-模」，底本 6.8 是 coherent **right** D_Y-module，且卡自身 `i_+(V)=i_•(V⊗_{D_Y}D_{Y→X})` 只对右模定义 | dmod.pdf 印刷 p.117（PDF123）「6.8. Theorem … for any coherent right D_Y-module V」 |
| 6 | functoriality/concept/witch-curve | sources[0].pages | minor | 定理出自底本 Remark 4.3，在印刷 **p.45**；pages [42,44] 未覆盖 p.45 | functoriality.pdf p.45「Remark 4.3 … 2M_n is homeomorphic to B^{|n|+r−3}」 |
| 7 | functoriality/concept/witch-curve | pitfalls[0] | minor | 「只在 r=1 时是带边流形」与自身 theorem「对每个 r≥1 是紧带边拓扑流形」冲突 | 同 p.45 Remark 4.3 对一切 n 断言 *topological* manifold with boundary；p.44–45 只否定「与分层相容的**光滑**带边/带角」结构 |
| 8 | raskin_lcft/concept/idele-class-group | definition.notation | minor | `\\mathrm{Gal}` 双反斜杠，渲染成换行 | 卡原文 `C_F=\\mathrm{A}_F^\\times/\\mathrm{F}^\\times`；`definition.text` 同处为单反斜杠 |
| 9 | sy0530/concept/real-fundamental-group | theorems[0].name | minor | 把「α 满射、指数 2」并入「命题 2.2.8」，但原书/中译把它归命题 2.2.12，卡 `key_points[1]` 自己也标 2.2.12 | 中译 `chapters/ch02e.tex`：`\label{prop:2.2.8}` 只证 ker α=π_1 正规，紧接「见命题 2.2.12」 |
| 10 | leanstmt/witten2015-s02 | source.pages | minor | §2.6.6 在印刷 p.18–19，卡写 [14,16]（那是 §2.6.2–2.6.4） | arXiv:1506.04293v3 目录 p.2「2.6.6 The Group PSU(N) 18」；正文 PDF p.20–21，页脚「18」 |
| 11 | lbook04/concept/all-map | sources[0].pdf_pages | minor | [9,289] 越界：底本扫描件仅 283 页且页差 8→2 递减，末页应为 PDF 283 | `ch00_preface.tex:7`「所用底本 PDF 与印刷本相比缺 6 页，故 … 从 8 逐段递减到 2」；`ch12_raw.txt`「===== PDF PAGE 283 (BOOK 281) =====」；PDF p.283 页眉「281」 |

## unverifiable

- `grassmann/concept/affine-grassmannian`（判定 unverifiable，confidence=low）：底本 = Clay 14 第 5 章（Kamnitzer），原书 p.81–94、英文 PDF p.90–103、中译 p.82–93。试过：`datasets/_audit/third_party_2026-11-26/tmp/sources/`（无）、`08_source_code/GRASSMANN-精读_格拉斯曼模空间与向量丛精读/`（只有 BRIEF/README/STATUS/tmp/tools/产出，**无 pdf、无 tex**；卡引的 `chapters/ch05.tex:62` 在仓库中不存在）、arXiv API 检索 "symplectic knot homology"（返回空）。数学内容用同作者 PCMI 讲义 arXiv:1603.05593v2 p.27「Lemma 2.1.13 … minuscule Schubert varieties in Gr_G are exactly those partial flag varieties」交叉印证，方向与卡一致，但页码/定理号/引文无法定位。
- 附带的 unverifiable 面（已写入各卡 `unverifiable_aspects`，不计卡级判定）：
  - `sy0530/concept/real-fundamental-group` 的英文底本（Birkhäuser 2016, Schaffhauser 章）无 PDF、无 arXiv 版，印刷页 86–88 只能用中译间接核。
  - `lbook04/concept/all-map` 的 `pdf_pages` 原为 unverifiable（仓内 `lbook.pdf` 缺 trailer/Catalog，替代件两次下载截断）；**13:00 补记：**替代扫描件下载完成，PDF p.5 = 印刷 vii 目录、PDF p.9 页眉「1」，偏移 +8 与 [9,289] 自洽，该面已消解，`unverifiable_aspects` 清空，issue 另补一条书页证据。

## 复核补记（13:00）

- lbook04 底本替代件（`C:\Users\admin\Downloads\pdfwork\lbook_full.pdf`）下载完成，补做一手核对：目录（PDF p.5）逐条列出 1–12 章与起始页——ch1 p.1、ch2 p.21、ch3 *Classical Automorphic Forms* p.39、ch4 *Artin L Functions* p.73、ch5 *L-Functions of Elliptic Curves and Modular Forms* p.89、ch6 p.109、ch7 p.133、ch8 p.153、ch9 p.197、ch10 p.229、ch11 p.251、ch12 p.269；末页页眉 281。
- 结论：卡 1 的 issue 成立（ch3 不是 L 函数章），证据由「中译章标题」升级为一手书页；`pages [1,281]` 与目录一致。
- **13:29 更正**：上一条原先写「`pdf_pages [9,289]` 偏移均确认」，这个判断是错的。替代件只有 283 页，页差从 +8 递减到 +2（底本缺 6 页，`ch00_preface.tex:7` 明言；`ch12_raw.txt` 末页标 `PDF PAGE 283 (BOOK 281)`），故末页 289 不存在。已把 B 检查由 ok 改判 **issue**、补一条 minor issue（见上表第 11 行）、confidence 由 medium 提到 high；`check_daily.py` 复跑仍 **0 error 0 warning**（20 张，11 条 issue）。ledger 中 2026-11-29 该行仍是首次落账的快照（`n_issues=1`），以 `records.jsonl` 为准；11-28 补跑轮独立复核也命中了同一问题。

## 本批可形式化提示

- `lbook04/concept/all-map`：作为「全书结构图」，修正后可直接映射为例程式导引（ch1/2/4/5 → L 函数；ch3/7 → 自守形式；ch6/8 → Tate 与谱理论；ch9–11 → GL_n；ch12 → 几何），适合做形式化项目的第一层目录骨架。
- `leanstmt/witten2015-s02`：`addOrderOf (1 : ZMod N) = N` 已是 mathlib 一行（`ZMod.addOrderOf_one`），可作 Witten 2015 §2.6.6「Z_N 中心」形式化链条的起点；注意 N=0 退化情形需显式 `NeZero` 或 hypo 说明。
- `glc/concept/hecke-lisse-sheaves` 与 `glc/concept/locsys-on-homotopy-type`：两卡共用 §12 的 `Shv^all` / `LocSys` 记号，可合并成一份「Hecke 特征层 ↔ 局部系统」形式化接口约定。

## 备注

- **工作树 playbook 与工具不一致**：`11_card_audit/DAILY_VERIFICATION_PLAYBOOK.md` 在工作树里被改写成 126 行的「漂移监控」版，删掉了 §4 找源、§5 A1–A8/B1–B6/C1–C6 检查清单、§6 判定、§7 JSONL schema、§10 SUMMARY 模板；但 `tools/sample_daily.py`、`tools/check_daily.py` 仍按 HEAD 的 v1.0 schema 校验，定时任务提示词也引用 §7/§10。本轮按 **HEAD 版 v1.0** 执行（`git show HEAD:11_card_audit/DAILY_VERIFICATION_PLAYBOOK.md`），工作树文件未改动。
- **11-28 跑批已补完**（13:40）：`11_card_audit/daily_verify/2026-11-28/` 已落 `records.jsonl`（20 行，pass 8 / issue 10 / unverifiable 2；17 条 issue：critical 1、major 5、minor 11）与 `SUMMARY.md`，ledger 补 20 行。该轮 critical 是 `lawrge/concept/derived-satake`（定理 7.10 的 symmetric monoidal 被写成「不是对称幺半」）。
- 核验本身对 `datasets/**` 零改动。提交分三次：`6f137440` 只含 `2026-11-29/` 与 ledger（首次 20 行）；`a349af3b` 为 lbook 补核；`633f7360` 同时含 **2026-11-28 补跑全部产物**（records/SUMMARY/notes/sample）与本目录的卡 1 更正、ledger 补到 60 行。`MANIFEST.json` 由 `.githooks/pre-commit` 自动重生成。
- 一手件全部落在仓库外临时目录 `C:\Users\admin\Downloads\pdfwork\`（raskin_lcft / raskin_glc / cdm1111.2087 / aprodu_farkas / witten2015 / lbook 替代件），未入库。
- 复跑命令：`python 11_card_audit/daily_verify/tools/check_daily.py --file 11_card_audit/daily_verify/2026-11-29/records.jsonl --sample 11_card_audit/daily_verify/2026-11-29/sample.json`。
