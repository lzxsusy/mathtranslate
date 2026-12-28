# SY22-13 HANDOFF（2026-12-28 定稿）

## 一、当前状态

- 工程 `08_source_code/SY22-13_量子可积系统与李代数表示`；P2022-0700，§6.3，W1；原题 *Quantum integrable systems and representations of Lie algebras*，作者 Pavel I. Etingof，arXiv:hep-th/9311132v1，**17 页**。
- **S1 翻译、S2 校对、S3 资料卡/论证地图/结构图均已完成；S4 登记/提交/推送实测见文末「S4 实测回填」。** 最终施工表状态以参考目录 `施工表.tsv` 为准。
- 2026-12-26 20:01 置「进行中」；2026-12-28 夜班接续补 G0 工件、并行 11 块全译、独立审校、S3 资料卡/结构图、S4。没有重译已成稿（本班开工时正式 chunks 为 0，旧探针只是源文，不是译文）。

## 二、最终实测资产

- 底本（L4）：`source/main.pdf`，194,366 字节，SHA-256 `6372e080cae95cbad5bdffb9464d38c5e62c340178edcc0704e5b21a82cecf76`；e-print `arxiv_src/src.eprint` 14,567 字节；原 `arxiv_src/9311132.tex` 44,653 字节/1,306 行；`work/src_chunks/chNN_src.tex` 为规范源（仅本机，不入库）。
- 成品 `成品/SY22-13_量子可积系统与李代数表示.pdf`：**14 页、387,055 字节、SHA-256 `6e3157228bcc0f36c5a73622ff93969b828aec90891e7afa32d91fea9731d85e`**；`源码/main.pdf` 同字节同哈希（根 `.gitignore` 默认忽略成品，须本工程例外）。
- 编译：MiKTeX xelatex 三遍 exit0：`passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`；成品 14 页。非阻断警告：`amsfonts` 的 `\frak` obsolete、3 处数学标题 hyperref PDF-string 警告。
- 译文：11 块 ch01–ch11；正文汉字 **5,046**（逐块 609/490/207/269/254/616/1148/442/511/326/174）；`\zhnote` 0、`\footnote` 0；`tools_checkchunks.py` 11/11 PASS，失败 0；`tools_matheq.py` 行间 **75**、行内 **655**，失败 0。
- 结构：`\section` 5、`\section*` 2（引论、致谢）；编号公式 75；编号定理类对象 16（命题 6、定理 7、引理 2、推论 1）；无编号 `definition`、`remark` 各 1；`\label` 93 = `main.aux` 的 `\newlabel` 93；`\cite` 6 命令/7 键次/5 不同键；`\bibitem` 7；字面 `[*]` 3 处。
- 工作件：`work/glossary.tsv` 107 条数据（8 列）、`definitions.tsv` 18 条 d01–d18、`疑点清单.tsv` 21 条 y01–y21（11 列；均记为已解、未解 0）、`chunks.json` 11 块、`contracts/ch01–ch11.md` 11 张已审、`handoff/` 与 `reports/` 各 11 份；`通读笔记.md`、`check_report.md`、本文件。
- S3：`00-速览.md`；`01-概念.tsv` 30 条（5 列）；`02-命题.tsv` 17 条 P01–P17（5 列）；`02-论证地图.md` **24 节点 N01–N24 / 35 边 E01–E35**（实线 34、虚线 1：E11；DAG 24/24；根 N01，叶 N10、N24）；`03-条款索引.md` 11 块、7 节标题、75 式逐号表、16 编号对象、93 标签、7 文献、3 处字面 [*]；`04-术语文献勘误.md` 30 条术语、**10 条**原文小疵/记号张力 E01–E10、7 条文献照录声明；`figs/结构图.tex` 14,995 B → `结构图.pdf` 1 页 206,779 B → `结构图.png` 6054×2970 / 999,733 B（200 dpi）；与地图同 id，目检通过。
- 登记：`03_translations_meta/SY22-13/投稿信息.md`；`RELEASE_REGISTER.csv` 本行；根 `.gitignore` 本工程成品例外；`MANIFEST.json`（S4 更新）。

## 三、S2 审校 / 质量门

- 独立只读审校：`reports/独立审校_ch01-11.md`，首轮严重 0／一般 0／可选 4；Lead 采纳全部 4 条可选（ch02 段落与 whenever 句、ch06 首段与 Remark、ch07 Uloc 性质句），不动数学；复测**严重 0／一般 0／可选 0**，可签收。
- `translate_kit gate` 通过；`contract --check` 11/11；`check` 全部通过（黑名单 0、译注来源缺失 0、引用闭合、无残留标记）；`tools/check_delivery.py` → `[ok] 交付完整`。
- 关键显示层处理：主前导 `\renewcommand{\i}{\imath}` 处理旧 amstex 数学模式的点无 i（ch11 两处），不改数学；ch07 去掉强制 `\linebreak` 消除一个 Underfull。
- 源中 10 条疑似笔误/记号张力（y07、y13–y21）**全部照源未改**，登记在 `04-术语文献勘误.md` E01–E10 与疑点清单；未做 7 条文献外核，未独立重证全文数学结论。

## 四、重建 / 复验命令（工程根 P；PYTHONIOENCODING=utf-8）

```powershell
$py = 'C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
& $py -X utf8 "$P\工程文件\work\tools_checkchunks.py"      # 11/11 PASS，汉字5046，译注0，失败0
& $py -X utf8 "$P\工程文件\work\tools_matheq.py"           # 行间75，行内655，失败0
& $py -X utf8 "$P\工程文件\work\tools_build_main.py"
& $py -X utf8 "$P\工程文件\work\tools_finalize.py"         # 三遍xelatex；会改PDF时间戳/哈希，无故不要重编
& $py -X utf8 04_playbook\tools\translate_kit.py gate $P
& $py -X utf8 04_playbook\tools\translate_kit.py contract $P --check
& $py -X utf8 04_playbook\tools\translate_kit.py check $P
& $py -X utf8 tools\check_delivery.py $P                    # [ok] 交付完整
```

最终日志：`工程文件/reports/{tools_checkchunks_final,tools_matheq_final,tools_finalize_final,translate_kit_gate,translate_kit_contract_check,translate_kit_check,check_delivery_final}.txt`。**重编后哈希若变须重验并回填全部文档**。

## 五、遗留 / 风险

- 原稿 10 条疑似笔误/记号张力照源未改、仅登记（含式(2.7) 后缺右括号、V_mu 定义上限 m、定理 5.3 证明末句疑似漏负号），不得当作已修正或作者确认。
- 7 条英文文献只照录未外核；未独立证明原文全部结论。
- 非阻断 LaTeX 警告（`\frak` obsolete、hyperref 数学标题）保留，不冒称 0-warning。
- 全仓共享脏树他人改动未动；S4 在 atomgit/main 基线的干净 worktree 提交；不 force、不重写远端历史。

## 六、S4 实测回填

（待提交/推送后回填真实 commit、merge、push、ls-remote 与施工表数字。）
