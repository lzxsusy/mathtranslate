# SY22-08 工程简报（BRIEF）

## 一、底本

- 题名：*On M and F theory's frozen singularities*（源稿题名中 FROZEN 为 `frozen-caslon.eps` 图片装饰字；中译《M 理论与 F 理论中的冻结奇点》）
- 作者：Yuji Tachikawa（Department of Physics, Faculty of Science, University of Tokyo；Institute for the Physics and Mathematics of the Universe, University of Tokyo；报告号 IPMU-15-0138、UT-15-30）。
- 出处：arXiv:1508.06679v2 [hep-th]，2017-04-21；底本 PDF **9 页**（125,512 字节；本机 `source/main.pdf`）。**页码口径**：底本 PDF 页序 p1–p9（p1 为无页码题名/摘要页；p2–p9 页脚印 1–8，印刷页＝PDF 页−1）。成品 PDF 页序 p1–p8（p1 题名/摘要页；p2–p8 页脚 1–7）。
- 体裁：理论物理研究短文；单栏 article 12pt（utopia/mathdesign）；4 节（§1 Introduction and summary、§2 Frozen singularities in M-theory and their F-theory duals、§3 Frozen F-theory 7-branes and their M-theory duals、§4 Discussions）＋不编号致谢＋参考文献；编号 `equation` **1** 条 (1.1)（`\label{r}`）；`table` **3** 个（Table 1/2/3，标签 `M`,`F`,`B`）；无 figure、无 theorem/definition 环境；原文 `\footnote` **7** 条（显示于底本 p2、p4、p6；编号 1–7）；行内公式与矩阵/李代数记号极多。
- 源文件：`arxiv_src/frozenpaper7.tex`（474 行，25,615 字节）、`frozenpaper7.bbl`（113 行，16 条 `\bibitem`）、`frozen-caslon.eps`（25,771 字节，题名装饰图，不复制）。`source/`、`arxiv_src/`、`work/pages/`、`orig_pages/`、`pages_png/`、`src_chunks/`、`fulltext.txt`、`final_text.txt` 均 L4/派生本地，`.gitignore` 排除、不入库。
- 任务：作为 SY22-08 主控，从 S1 做到 S3 并补齐 S4 本地工程文件；**不**做 git/commit/push，**不**改施工表、根 `.gitignore`、`RELEASE_REGISTER.csv`、`MANIFEST.json`、stats、inventory 或任何其他工程；Lead 负责独立审校、仓级登记与提交推送。

## 二、目标

按唯一任务书《自动推进任务书_2026-12-21.md》与 Lead 指示完成：先通读落盘（通读笔记/glossary/definitions/疑点）、切块与 8 张已审契约 → 全译（数学零改动、三表全、原文脚注全、12 条有据 zhnote）→ 组稿与三遍 xelatex 全 0 → `tools_checkchunks.py`、`tools_matheq.py`、`translate_kit gate/check/contract --check` → 目检 9 页底本与 8 页成品 → S2 审校记录 → S3 资料卡 00–04、论证地图 24 节点/30 边、TikZ 结构图 1 页/PNG → S4 BRIEF/HANDOFF/STYLE_GUIDE/check_report/投稿信息/版权与署名 → `tools/check_delivery.py`。只推进这一篇。

## 三、状态（2026-12-22 凌晨，Asia/Shanghai）

**S1、S2、S3、S4 本地文件全部完成。** 未做 git/commit/push、未动仓级登记（见 `HANDOFF.md`「分工与未做事项」与 `work/check_report.md`）。

- 底本 9 页 → 成品 **8 页**，**332,643 字节**，SHA-256 `fb756c992398b297dc156740fb4d1e3d2295f96d7d19e279e36d6d8bf67d086b`（前 16 位 `fb756c992398b297`）。
- S1：**8 块**全译（ch01–ch08）；正文汉字 **3,837**（ch01 176 / ch02 167 / ch03 847 / ch04 902 / ch05 57 / ch06 446 / ch07 719 / ch08 523）；译注 **12** 条（全部 `\zhnote`，带依据/译者按）；原文脚注 **7** 条全部用 `\footnote{}` 照译；编号公式 **1** 条 (1.1)；`tools_matheq.py`：行间公式体 **4** 条、行内数学 **273** 条；三表完整（Table 1 12 列 2 数据行；Table 2 8 列 8 数据行；Table 3 11 列 11 数据行）；参考文献 **16** 条照录（全部被引）。
- 术语 **71** 条（72 行含表头）；定义 **24** 条 d01–d24；疑点 **26** 条 y01–y26（**已解 23、存档 3、未解 0**；存档 y07/y08/y10）；通读笔记四节齐；8 张译前契约均「已审」。
- S2：`tools_checkchunks.py -v` **8/8 PASS，失败 0**；`tools_matheq.py -v` **行间 4/行内 273，失败 0**；xelatex 三遍每遍 exit 0，`errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`；`translate_kit gate` exit 0、`check` exit 0、`contract --check` exit 0。`reports/审校.md`：抽检全部 9 页底本与 8 页成品；初稿 **严重 0、一般 2（R08-01/R08-02，均已关闭）、建议 5（可选，不阻断）**；终稿 **严重 0、一般 0**。
- S3：资料卡 `00-速览.md`；`01-概念.tsv` **40** 条；`02-命题.tsv` **26** 条 P01–P26；`02-论证地图.md` **24 节点 N01–N24 / 30 边 E01–E30**（实线 26、虚线 4：E22/E24/E29/E30）；`03-条款索引.md`；`04-术语文献勘误.md`；`figs/结构图.tex`（10,823 字节）→ `结构图.pdf`（1 页，91,506 字节，sha256 `e08f45b6…71c545`）→ `结构图.png`（7195×3129 px，200 dpi，984,681 字节）；xelatex 两遍 exit 0，日志 `!` 0、Overfull 0、Underfull 0、Missing character 0、undefined 0；已目检全图＋4 块放大，无节点重叠/乱码/裁切。
- S4 本地：`BRIEF.md`、`HANDOFF.md`、`STYLE_GUIDE.md`、`reports/审校.md`、`work/check_report.md`、`版权与署名.md`、`03_translations_meta/SY22-08/投稿信息.md` 已生成；`tools/check_delivery.py` 实测见 `work/check_report.md`。仓级施工表/RELEASE_REGISTER/根 .gitignore/MANIFEST/stats/inventory **未动**（不属本角色权限）。

## 四、目录结构

```
SY22-08_M理论与F理论中的冻结奇点/
├── source/main.pdf                  底本（L4，gitignore）
├── arxiv_src/                       frozenpaper7.tex/.bbl/frozen-caslon.eps（L4，gitignore）
├── .gitignore                       排除 source/、arxiv_src/、编译中间品、页图/原文/源块/抽取文本/final_text
├── 版权与署名.md
├── 成品/SY22-08_M理论与F理论中的冻结奇点.pdf   （8 页，332,643 字节）
├── 源码/
│   ├── main.tex                     由 tools_build_main.py 生成：article+ctex(Fandol)+导言重定义源宏+8 块+refs
│   ├── refs.tex                     16 条 bibitem 由 tools_make_refs.py 自 frozenpaper7.bbl 照录（仅宽度/字号/ragged 显示层改动）
│   └── chunks/ch01–ch08.tex         8 块译文；12 条 \zhnote；原文脚注 7 条
├── 工程文件/
│   ├── BRIEF.md  HANDOFF.md  STYLE_GUIDE.md
│   ├── reports/审校.md              Lead 自审逐项记录（抽检 9 页底本+8 页成品；严重/一般/建议）
│   ├── work/
│   │   ├── 通读笔记.md  glossary.tsv  definitions.tsv  疑点清单.tsv  chunks.json
│   │   ├── contracts/ch01–ch08.md      8 张译前契约（均「已审」）
│   │   ├── src_chunks/ pages/ pages_png/ orig_pages/ fulltext.txt final_text.txt tmp/ （L4/派生，gitignore）
│   │   ├── tools_split.py tools_make_refs.py tools_build_main.py tools_finalize.py tools_render.py
│   │   ├── tools_checkchunks.py tools_matheq.py
│   │   └── check_report.md           全部门实测留痕
│   └── work/contracts/ （见上）
├── 资料卡/
│   ├── 00-速览.md  01-概念.tsv  02-命题.tsv  02-论证地图.md  03-条款索引.md  04-术语文献勘误.md
│   └── figs/结构图.tex → 结构图.pdf → 结构图.png
工程外：03_translations_meta/SY22-08/投稿信息.md
```

## 五、流程与关键决定

1. **先通读后落笔**：读任务书、playbook/样板最终形态；通读源 474 行、9 页原图（含 p2 Table 1、p3 Table 2、p5 Table 3）；先落盘 `通读笔记.md`（含主旨/论证/体裁/阅读顺序）、`glossary.tsv`、`definitions.tsv`、`疑点清单.tsv`、`chunks.json` 与 8 张契约；`translate_kit gate` 通过后才写 `源码/chunks/*.tex`（通读笔记 mtime 00:11，早于块落笔）。
2. **页码口径修正**：底本 p1 为无页码题名页，PDF p2–p9 页脚印 1–8；Lead 在任务中更正「PDF 页=印刷页」为「底本页码统一取 PDF 页序 p1–p9，印刷页=PDF 页−1」。通读/契约/卡片/索引/审校全部按此；成品页按成品 PDF 页序 p1–p8。
3. **分块**（`chunks.json`）：ch01 74–121 题名页/摘要（titlepage 环境保留，使机器可比较；主文件不再 `\maketitle`）；ch02 123–143 §1 前段/式 (1.1)/Table 1/脚注 1；ch03 145–221 §1 后段/Table 2/脚注 2–4；ch04 223–271 §2 前段/脚注 5；ch05 274–375 Table 3 整表；ch06 377–395 §2 后段/脚注 6–7；ch07 399–441 §3；ch08 443–466 §4/致谢。参考文献由 `refs.tex` 负责（不占块，来自 bbl，源 `\bibliography{ref}` 行 470–473 不译）。
4. **数学保真**：所有 `$...$`、`\[...\]`、`equation`、table 内 array/matrix 逐字符照源（仅空白折叠后等价）；`\label`/`\ref`/`\eqref`/`\cite` 参数与多重集不变；表内仅 `\text{}` 内人话译中文（`\text{alg.}`→`\text{代数}`、`\text{outer}`→`\text{外自同构}`、`\text{fixed}`→`\text{不动子代数}`、`\text{sample equation}`→`\text{示例方程}`、提升式的英文描述）；Table 3 外加 `\footnotesize`、`\tabcolsep=3pt` 仅排版。导言重定义源宏（`\bC,\bR,\bZ,\SU,\SL,\ff,\fg,\fh,\fk,\fsu,\fso,\fsp,\fe,\cM,\cG,\cO,\Nequals,\ket,\bra,\vev,\vvevv,\ord,\gcd,\mid,\iia,\iib,\II,\III,\IV`）。
5. **原文脚注 vs 译注**：原文 7 条 `\footnote` 照译、不改成 `\zhnote`；译注 12 条用 `\zhnote`（蓝色脚注，带 `[依据：…]`/`[译者按…]`）。因自动编号，成品显示号 1–19；映射见 `03-条款索引.md` 4.1–4.2。原文脚注 3/4 的调用在底本 p2，但在成品随 Table 2 的文本排在 p3（显示 6/7）；属版式重排，不丢内容。
6. **编译/版式**：article+ctex(Fandol) 11pt A4 单栏、2.5cm、1.15 行距；`\numberwithin{equation}{section}` + `\theequation=\arabic{section}.\arabic{equation}` 得 (1.1)；`\allowdisplaybreaks`、`\emergencystretch=6em`、`\tolerance=5000`、`\raggedbottom`。Table 1 在 ch02 用 `{\small \[...\]}`；Table 2 在 ch03 用 `{\small \[...\]}`；Table 3 在 ch05 用 `\footnotesize`+`\tabcolsep=3pt`+`\centerline{$\begin{array}...\end{array}$}`；表位置 `[tbp]`（从 `[p]` 调整，见 R08-01）。
7. **参考文献排版**：`tools_make_refs.py` 从 bbl 照录 16 条，`{10}`→`{99}`、保留 `\begingroup\raggedright` 并加 `\small`（修复 [16] 溢出到单独一页，R08-01）；文献文字未改、不删条目。
8. **审校**：机器门 + 逐页目检 + `reports/审校.md`；发现 2 个一般版式问题与 3 个行内数学多重集初稿告警，均修复后重跑全部门。无严重项。
9. **S3**：由主控（本 agent）按源逐页起草并逐条回核页码/数学/引文；结构图 TikZ 坐标版式自绘，节点 N01–N24、边 E01–E30（与 `02-论证地图.md` 与 `结构图.tex` 逐项对应）。结构图 PDF/PNG 已目检全图与 4 块放大；临时 crop 文件在 gitignored `work/tmp/`。
10. **S4**：本地文件全部生成；`check_delivery.py` 实测见 check_report。未做 git/commit/push 与仓级登记（Lead 负责）。

## 六、已知偏差、原文照排与遗留

详见 `HANDOFF.md`「已知偏差、原文照排与遗留」、`资料卡/04-术语文献勘误.md`、`work/疑点清单.tsv`。要点：

- 9 页底本 → 8 页中文 A4（版式差异，非增删）；底本 p1 题名页与成品 p1 题名页对应，PDF 页序均从题名页起算；成品页码比底本少 1 页（底本 p8–p9 的 16 条文献在成品 p7–p8 紧凑两页）。
- 原文脚注号因插入译注而顺延（成品 1、4、6、7、10、15、16）；原文脚注 3/4 从底本 p2 挪到成品 p3 与 Table 2 同页（不丢内容）。
- Table 3 用 `\footnotesize`+`\tabcolsep=3pt` 才不超宽；150 dpi 目检可读、11 行全；如未来放大字号须重跑全部门。
- 原文记号/约定照源不改并已登记：$\fsp(2)=\fsu(2)$ 约定（y07 存档，成品注 1/2）；O$^-$ 正交、O$^+$ 辛约定（y08 存档，成品注 7/8）；$y^2=x^2+z^{2k}$ 照源（y10 存档，成品注 11）；源注释 Cherkis 笔误（y11 已解，注 12）；源行 423 注释脚注不入正文（y12 已解）；$\widetilde{\mathrm{O7}}^+$ 记号（y13 已解，注 18）；stuck $\frac12$ D7（y20 已解）。**未解 0**。
- 术语差异：orientifold 本工程定「定向折叠（orientifold）」，与 `TERMS.tsv` T1403 candidate「定向轨形」不同（已登记、未改全局表）；axiodilaton 工程拟「轴子-伸缩子（axiodilaton）」；monodromy 分「单值性/单值变换」。
- 未外核参考文献；未独立证明原文物理结论、未符号重算表格。
- 未做：git commit/push、施工表、RELEASE_REGISTER.csv、根 `.gitignore`、MANIFEST.json、stats/inventory、资料卡仓级 audit（Lead 负责）。

## Lead 终验回填（2026-12-22）

S1–S4 已全部完成。独立审校 `review08` 初评严重 0、一般 5、建议 6；Lead 已修复 R08-01（将 Z03 `\zhnote` 移入紧随正文首句句末，重编三遍并目检 p3 孤立上标消失）及资料卡/核对记录 R08-02–R08-05，采纳 R08-06–R08-10；R08-11 作为可选读者提示留痕不改表。**最终成品（已重编）：8 页 / 332,643 字节 / SHA-256 `fb756c992398b297dc156740fb4d1e3d2295f96d7d19e279e36d6d8bf67d086b`**。独立审校原件所引 332,558 字节/`199521cc…a9e2a1` 为修复前受审版本，保留为历史记录；生产文档已刷新为最终值。Lead 独立重跑 gate/check/contract/checkDelivery/checkchunks/matheq 全通过，xelatex 三遍全 0；逐项处置见 `reports/Lead验收记录.md` 与 `reports/独立审校_review08.md`。仓级登记、commit 与推送由 Lead 完成，最终哈希见施工表备注与 git 日志。
