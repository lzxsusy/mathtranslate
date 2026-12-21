# SY22-05 HANDOFF（最终交付）

> 2026-12-21 中午一次性窗口，Asia/Shanghai。状态：**S1 翻译、S2 校对、S3 资料卡/论证地图/结构图、S4 登记/质量门/提交与推送全部完成**。本文件是接班与复核的入口；最终命令输出另见 `work/check_report.md`、审校见 `reports/审校.md` 与 `reports/独立审校_review05.md`。

## 一、接题与最终状态

- 队列：`D:\数译发布\全景物理数学2022_参考文献\施工表.tsv` 的 **SY22-05 / P2022-1111 / §9.1 / arXiv:1812.04016 / 6 页 / W1**。开工 12:00 现场：已完成 4、待译 111（6161 页）、进行中 0；无 SY22-05 目录、无其他活跃会话占用，按最早待译取本篇并立即置「进行中 / 开始时间 2026-12-21 12:00 / 备注 S1 开工…」。
- 底本与题名：Ibrahima Bah、Federico Bonetti、Ruben Minasian、Emily Nardoni，*Class $\mathcal S$ Anomalies from M-theory Inflow*，arXiv:1812.04016v1 [hep-th]，2018-12-10，PRL 式 revtex4-1 双栏 letter，**底本 6 页**。中文短题/成品名：**Class $\mathcal S$ 反常：来自 M 理论流入**（工程目录 `SY22-05_ClassS反常与M理论流入`）。
- **翻译/制作实测**：底本 6 → 成品 **9 页**（508,702 字节；SHA-256 `6d0773cbdef7afdbb40cef7b6834866b0daff62d0ac6c524aa342b0f107e95e4`；前 16 位 `6d0773cbdef7afdb`）；**8 块**；正文汉字 **4025**（ch01 550 / ch02 399 / ch03 593 / ch04 295 / ch05 621 / ch06 567 / ch07 276 / ch08 724）；译注 **14**；冻结术语表 **110** 条数据行；定义 **26** 条 d01–d26；疑点 **24** 条 y01–y24（**已解 20、存档 4：y13/y14/y15/y19、未解 0**）；编号公式 **(1)–(37)**（32 个数学环境：equation 24、eqnarray 6、align 1、gather 1）；图 **2**（PNG 原图）；参考文献 **12** 条（照录，全部被正文引用）；原文脚注 0。
- **S3**：概念卡 **38** 条（`资料卡/01-概念.tsv`，表头+38行）；命题卡 **32** 条 P01–P32（`02-命题.tsv`）；条款索引覆盖摘要/§I–§VI/致谢/参考文献、式 (1)–(37)、图1–2、14译注与12文献；论证地图 **23 节点 N01–N23 / 31 边 E01–E31**；TikZ 结构图 PDF 1 页（2214.73×865.25 pt）、PNG **6153×2404 px**（200 dpi），节点/边与地图一一对应；`00-速览.md`、`04-术语文献勘误.md` 齐。
- **S4**：`03_translations_meta/SY22-05/投稿信息.md`、`RELEASE_REGISTER.csv` 本行、施工表本行、发布统计/资产清单按仓规更新；只提交本次明确路径。本地提交与双远端推送/哈希见值班收尾回报及 `work/check_report.md` §4；推送原则为 atomgit `HEAD:main` 与 origin `HEAD:master`，失败不 force。

## 二、最终质量门摘要（实测）

- `tools_checkchunks.py -v`：**8/8 PASS**，失败 0，汉字 4025，译注 14；软提示仅 ch03 5.1、ch06 5.3 条/千字（非失败）。`tools_matheq.py`：25 个 equation/align 体 + 399 条行内数学，失败 0（其余环境由 checkchunks 覆盖）。
- `translate_kit.py gate`：✓ exit 0（G0：通读/疑点未解0/术语/定义26/8契约已审/通读早于落笔）；`check`：全部通过 exit 0（8块 20,477 字符，译注14 缺来源0，黑名单0，悬空引用0，残留0；术语表111行含表头）。
- xelatex（MiKTeX + ctex/Fandol）三遍每遍 exit0：`errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`；main.log Warning0。
- 成品逐页渲染 9 页并人工目检；最终重编（审校修订后）复看受影响 p2/p3/p5/p6/p7/p8 等；37 式号、14【译注】、两图、12文献、致谢均可见。图 1 成品 p4，图 2 成品 p5。
- **独立审校 review05（只读）**：快照严重 **0**、一般 **4**、建议 **2**；Lead 修完后由独立审校复核确认 G-01–G-04 全部关闭、S-01/S-02 采纳关闭，无遗留必改，**最终严重 0、一般 0**。详见 `reports/审校.md` 与其原始报告。
- `tools/check_delivery.py`、全仓 `check_compliance`、`make_stats --check`、`tools/inventory.py --check`、`tools/check_manifest.py` 等实测原文见 `work/check_report.md` §4。

## 三、重建命令

```powershell
cd "D:/数译发布/gitee_shuyi/08_source_code/SY22-05_ClassS反常与M理论流入"
$PY="C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe"
$env:PYTHONUTF8="1"
# 0) 仅本机已有 arxiv_src/Inflowarxiv.tex/.bbl、source/main.pdf（L4，不入库）
& $PY 工程文件/work/tools_split.py            # 按 chunks.json 切 L4 源块（work/src_chunks 被忽略）
& $PY 工程文件/work/tools_make_refs.py        # bbl → 源码/refs.tex（12条，只改bibitem显示层）
& $PY 工程文件/work/tools_build_main.py       # 生成 源码/main.tex
& $PY 工程文件/work/tools_checkchunks.py -v
& $PY 工程文件/work/tools_matheq.py -v
& $PY 工程文件/work/tools_finalize.py         # xelatex 三遍 + 统计 + 拷入 成品/
& $PY 工程文件/work/tools_render.py           # 成品逐页 PNG → 工程文件/work/pages_png（gitignored）
# 资料卡结构图（在本目录 资料卡/figs 下）
cd 资料卡/figs
xelatex -interaction=nonstopmode 结构图.tex   # MiKTeX xelatex；standalone → 结构图.pdf
# PNG：PyMuPDF 以 200 dpi 渲染 结构图.pdf → 结构图.png（6153×2404）
cd ../..
# 工程门/仓规（在仓库根）
cd "D:/数译发布/gitee_shuyi"
& $PY 04_playbook/tools/translate_kit.py gate  "08_source_code/SY22-05_ClassS反常与M理论流入"
& $PY 04_playbook/tools/translate_kit.py check "08_source_code/SY22-05_ClassS反常与M理论流入"
& $PY tools/check_delivery.py "08_source_code/SY22-05_ClassS反常与M理论流入"
```

注意：`tools_finalize.py` 会覆盖 `源码/main.pdf`（自产编译结果），不改 `source/main.pdf`（原底本 L4）；`work/src_chunks`、`pages`、`pages_png`、`fulltext.txt`、`pages.json` 均由工程 `.gitignore` 排除。`tools_make_refs.py // tools_build_main.py` 可重复运行。结构图 aux/log 若重编生成，已被 `资料卡/figs/*.aux`、`*.log` 忽略，不提交。

## 四、目录与资产

- 根：`.gitignore`、`版权与署名.md`、`成品/SY22-05_ClassS反常与M理论流入.pdf`、`源码/{main.tex,refs.tex,chunks/ch01–ch08.tex,figures/coordinates2.png,figures/cycles.png}`。
- 工程文件：`BRIEF.md`、`STYLE_GUIDE.md`、`HANDOFF.md`、`reports/{独立审校_review05.md,审校.md}`；`work/{通读笔记.md,glossary.tsv,definitions.tsv,疑点清单.tsv,chunks.json,check_report.md}`；`work/contracts/ch01–ch08.md`；`work/handoff/ch01–ch08.md`（译手初交记录，只作过程留痕）；`work/tools_*.py`（7个：split,makes_refs/build_main/finalize/render/checkchunks/matheq）。
- 资料卡：`00-速览.md`、`01-概念.tsv`(38)、`02-命题.tsv`(32)、`02-论证地图.md`(23节点/31边)、`03-条款索引.md`、`04-术语文献勘误.md`、`figs/{结构图.tex,结构图.pdf,结构图.png}`。
- 仓外元信息：`03_translations_meta/SY22-05/投稿信息.md`；`RELEASE_REGISTER.csv` 本行；施工表本行与必要统计/清单（见 S4）。
- **入库边界**：`source/`、`arxiv_src/`（含 `src.tar.gz`、tex/bbl/原图 L4 来源）、`work/src_chunks`、`work/pages`、`work/pages_png`、`fulltext.txt`、`pages.json`、编译中间品均不入库。`源码/figures/` 两 PNG 为译文本排版引用的原图副本（与样板做法一致）；底本 PDF、e-print 原包、原始抽取全文、页图不入库。

## 五、分块、页与原 PDF 对账

| 块 | 源 tex 行 | 底本实际页 | 成品起始约页 | 内容/式 |
|---|---|---|---|---|
| ch01 | 51–79 | p1 | p1–p2 | §I 引言 |
| ch02 | 82–154 | p1–p2 | p2–p3 | §II 膜、R-对称、式 (1)(2) |
| ch03 | 158–286 | p2 | p2–p3 | §II 光滑化/下降/分解式 (3)–(9) |
| ch04 | 292–368 | p2–p3 | p3–p4 | §III 体贡献式 (10)–(12) |
| ch05 | 375–483 | p3（图1 p3；图2浮动 p4页首） | p4–p5 | §IV 坐标/单极子、式 (13)–(15)、图注 |
| ch06 | 486–633 | p3–p4 | p5–p7 | §IV E4/分拆/味群/局部 I8、式 (16)–(25) |
| ch07 | 639–713 | p4–p5 | p7–p8 | §V 结果、Young图、CFT，式 (26)–(36) |
| ch08 | 718–830 | p5 | p8–p9 | §VI 全息式 (37)、致谢（含 `\end{acknowledgments}`） |

底本印刷式分布：p1 (1)(2)；p2 (3)–(10)；p3 (11)–(16)；p4 (17)–(26)；p5 (27)–(37)；成品 p2 (1)–(4)、p3 (5)–(10)、p4 (11)–(13)、p5 (14)–(16)、p6 (17)–(25)、p7 (26)–(36)、p8 (37)。`eq:answer20` 的 aux anchor 是 `equation.30` 但印刷号 (31)，以印刷号为准。

## 六、已知偏差、原文照排与遗留

1. **版式**：revtex4-1/prl 双栏 6 页 → article+ctex(Fandol) A4 单栏 11pt、2.5cm、1.15 行距、9 页；节号仍 I–VI；公式/图/参考文献自动编号同底本；页数增加只是版式，无增删内容。
2. **图**：只译两幅图注；原 PNG 原样保留、不重绘、不改尺寸（7.7cm/3.3cm），图内拉丁/数学标签（$\mu,\eta_{\max},C_a,\mathcal S_a$ 等）保留不译。成品图 2 落在 p5（原 PDF 图 2 在 p4 页首是原排版浮动，不代表其正文在 p4）。
3. **参考文献显示层**：`refs.tex` 从 `Inflowarxiv.bbl` 照录，仅将 revtex `\bibitem[作者-年]{key}` 改为数字编号 `\bibitem{key}`；条目正文不改不译。[1] 的 `arXiv:arXiv:0904.2715` 重复前缀照原；[7] 仅 `To appear`；[11] 无 arXiv 号；[10] arXiv:dg-ga/9710001 [dg-ga] 照原。未做外部数据库核验（Lead 尝试 arXiv API 超时/HTTP429，无外部数据）；不作书目正确性声明。
4. **原文疑点/记号照排**（`疑点清单.tsv`、`资料卡/04` 详）：
   - **y19（存档，关键）**：式 (12) 的 $c_1^rc_2^R$ 系数是 $-\frac16(4N^3-N)\chi$，式 (26) 的标准参数化同项写 $-n_v$，但原文式 (33) 左端写 $n_h^{\rm inf}$、式 (35) 写 $n_h^{\rm inf}+n_h^{\rm CFT}=0$。疑为约定或命名张力，六页主文不能判定；译文式 (33) **保留 $n_h^{\rm inf}$**，式 (32)–(36) 照排，ch07 脚注11 说明；未读配套 [7] 全文/作者勘误，不擅改。
   - y13：式 (14) 的 $\eta_0$ 未显式定义，照原；ch05 脚注7。
   - y14：式 (18) 未在式旁写 $a$ 的上限，照原不补。
   - y15：式 (22) $G_F=S[\prod U(k_a)]$ 方括号照原；ch06 脚注9。
   - y22：式 (37) 照原 `in cohomology`、$\overline E_4=S^4$；不改写为 $[S^4]$。
   - 其他记号照原：式 (20) 负 Cartan 矩阵、式 (25) 取平移前类、式 (3) $f$ 端点 $-1/0$、$\widetilde G_4$ 三项负号、式 (24) 陈根平移等；详见 y10/y11/y12/y16/y17/y18/y20/y22/y23/y24。
5. **术语选择**：anomaly inflow=反常流入；bulk=体、体贡献；puncture=穿刺点、正则穿刺点；M5-brane=M5-膜、stack=M5-膜堆叠；Chern root=陈根；Pontryagin 类/Cartan/Taub-NUT/Young/ALF 保留拉丁；hyper-Kähler=超凯勒；flavor symmetry=味对称性（与 master「味对称」同义，未改全局表）；flavor central charge=味中心荷；free tensor multiplet=自由张量多重态。glossary 110 条数据为冻结+Lead 后补 10 条（half-strip、two/four-cycle、bubble、gauging、non-puncture、completion、direct sum、dimensional reduction、overall normalization、cohomology），未改仓库全局术语表。
6. **译注**：14 条为译者补注，非原文脚注；13 条原书依据、1 条上下文推断明示无外部依据。初稿部分注的页码被独立审校指出，已修（ch03 注4/5、ch07 注11/12/13）；最终见成品 p1–p8 蓝字脚注 1–14 与 `reports/审校.md`。
7. **致谢环境**：源 `\end{acknowledgments}` 在 830 行（首轮源块切至 828 行时缺闭合），已把 ch08 源块修为 718–830，译文保留成对环境；导言将其排成不编号「致谢」，删原英文标题词，11 人名与 3 基金号照源。
8. **遗留/下一步**：无未解的翻译阻塞或未修严重/一般审校项，本篇可收尾。学术上唯一值得后续跟进的是 y19（若配套 [7] 或作者勘误可得，更新译注/04）；不阻断交付。**20:00 夜班无需续做 SY22-05；重新读施工表，按工程号取当时最早「待译」（若本窗完工登记则为 SY22-06，原表下一待译，8 页，hep-th/9401021）**。如推送/登记异常，以施工表备注和值班收尾记录为准。

## 七、独立审校与 Lead 复核记录（摘要）

- 独立只读审校 `review05` 原件：`reports/独立审校_review05.md`（含「复核确认」）。快照严重0/一般4/建议2；Lead 修 G-01–G-04、采纳 S-01/S-02；终态复核确认全部关闭，无新增问题，可签收。
- Lead 复核详情：`reports/审校.md`；命令实测：`work/check_report.md`。
- **入库后独立二次复核（2026-12-21 14:22–14:35，review05b，只读）**：`reports/二次复核_review05b.md`。新派复核员独立看成品 PDF p1–p9 与原稿 6 页、300/600 dpi 公式裁切：37/37 编号式渲染与符号正确、32/32 行间环境同源、405/405 行内数学可对应、译文/排版无必修项（严重0、一般0）。仅 3 条可选建议（p7 脚注10 `]` 孤行；gauging/completion 措辞）；为不改变已入库成品与页码，终版不改，建议留痕备查。
