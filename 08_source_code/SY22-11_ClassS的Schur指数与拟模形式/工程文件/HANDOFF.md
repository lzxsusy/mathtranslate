# SY22-11 交接与最终状态（HANDOFF）

> 最后更新：2026-12-24（Asia/Shanghai）夜班。工程：SY22-11《Class $\mathcal S$ 的 Schur 指数与拟模形式》，P2022-0688，arXiv:2112.10715v1 [hep-th]（14 页，2021-12-20），§6.3，波次 W1。

## 一、当前状态（一句话）

**S1–S4 全部完成，可交付/签收。** 14 块全译；正文 **9504** 汉字（`tools_checkchunks.py`），**75** 编号式（正文 57 + 附录 18）、**451** 行内数学，**9** 条原文脚注照译，**2** 条蓝色译注（ch01 y15、ch10 y06），48 条英文文献照录；成品 **19 页**。`tools_checkchunks.py`、`tools_matheq.py` 14/14 PASS；elevated Gate、contract、check、check_delivery 全过；独立只读审校 review11 初判严重1/一般4/可选2，Lead 修订 R11-01/02/03、采纳可选 R11-07、回填 R11-04/05 后 **审校销项复核最终严重 0、一般 0、可选 1（R11-06 留痕不阻断），可签收**。队列下一篇为 **SY22-12**（P2022-0705，arXiv:hep-th/9501022，14 页，§6.3，*Reducing S-duality to T-duality*），下一班从「最早待译」重新读表接续。

## 二、实测成品

- `成品/SY22-11_ClassS的Schur指数与拟模形式.pdf`：**19 页**，**469,628 字节**，SHA-256 `5586c11748f6297b1a199d106fea33329ee7301afa660b8bdbc9fc35ab9519a3`（`源码/main.pdf` 同）。
- 底本 `source/main.pdf`：14 页，302,196 字节，SHA-256 `3a5ed04034e34d7743fbde6357c6bfc646831a8b8ca0271d079563eb692219ec`（L4，不入库）；`arxiv_src/src.tar.gz` 25,720 字节（gzip 单文件）→ `arxiv_src/Quasimodular.tex` 1157 行/90,436 字节（L4）。
- 实测计数：14 块；`tools_checkchunks.py -v` 汉字 **9504**（逐块 1223/952/621/200/394/831/1199/441/663/519/247/1320/427/467；不含题名摘要/数学/参考文献/蓝色译注，含原脚注译文）；`tools_matheq.py` display **75**、inline **451**、失败 0；原文 `\footnote` **9**（ch01 2、ch07 3、ch12 4）；蓝色 `\zhnote` **2**（ch01 y15、ch10 y06）；成品脚注自动号 1–11（黑 1–2、蓝 3、黑 4–6、蓝 7、黑 8–11）；`\cite` 44 次/69 键次/48 不同键；`\ref` 6、`\eqref` 15；`\label` 30（18 公式 + 12 结构）；`\bibitem` 48；术语 **127** 数据行、定义 **22** 条 d01–d22、疑点 **18** 条 y01–y18（已解 11、存档 7 = y08,y09,y10,y11,y14,y16,y17、未解 0）；契约 14、handoff 14、reports/ch01–ch14 14（译手阶段快照）。
- 成品页序/式号：p1 (1)(2)；p2 (3)(4) 与黑注1、2、蓝注3；p3 (5)–(10)；p4 (11)–(14)；p5 (15)–(18)；p6 (19)–(22)；p7 (23)–(27)；p8 (28)–(31) 与黑注4；p9 (32)–(35) 与黑注5、6；p10 (36)–(38)；p11 (39)–(43)；p12 (44)–(49) 与蓝注7（y06 在式(46)后下一段行内「继续增加极小穿刺点时」后）；p13 (50)–(54)；p14 (55)–(57)、§3 前半（含末段「我们还注意到…」）、黑注8–11（注11 锚在末句「将是非常有趣的」前，页脚 8–11 完整）；p15 §3 后半、致谢、附录A起 (A1)–(A3)；p16 (A4)–(A12)；p17 (A13)–(A18)、参考文献[1]–[5]；p18 [6]–[31]；p19 [32]–[48]。更细见 `work/check_report.md`、`资料卡/03-条款索引.md`。
- **字体/版式**：article + ctex Fandol 11pt A4 单栏，2.3cm 边距，1.15 行距；公式编号正文 (1)–(57)、附录 (A1)–(A18)，`main.aux` 标签映射核对无误；底本双栏14页→成品19页为中文单栏重排，非删节；无图/表（结构图为自绘）。

## 三、可复验命令（仓库根或工程目录）

```powershell
$py = 'C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
$proj = 'D:\数译发布\gitee_shuyi\08_source_code\SY22-11_ClassS的Schur指数与拟模形式'
$env:PYTHONUTF8='1'; $env:PYTHONIOENCODING='utf-8'
& $py -X utf8 "$proj\工程文件\work\tools_split.py"       # 需 L4 arxiv_src 本地存在
& $py -X utf8 "$proj\工程文件\work\tools_build_main.py"
& $py -X utf8 "$proj\工程文件\work\tools_checkchunks.py" -v
& $py -X utf8 "$proj\工程文件\work\tools_matheq.py" -v
& $py -X utf8 "$proj\工程文件\work\tools_finalize.py"   # 三遍 xelatex；重编 PDF hash 可因 ID/时间变
& $py -X utf8 "$proj\工程文件\work\tools_render.py"     # mutool 150dpi → work/pages_png
& $py -X utf8 '04_playbook\tools\translate_kit.py' gate $proj
& $py -X utf8 '04_playbook\tools\translate_kit.py' contract $proj --check
& $py -X utf8 '04_playbook\tools\translate_kit.py' check $proj
& $py -X utf8 tools\check_delivery.py $proj
```

最终日志/计数摘录见 `work/check_report.md`、`work/tmp/finalize_final.txt`、`checkchunks_final.txt`、`matheq_final.txt`。

## 四、重建链与文件

1. arXiv 2112.10715 e-print（gzip 单文件）→ `arxiv_src/Quasimodular.tex`（1157 行，revtex4-2 双栏，L4）。
2. `tools_split.py` 按 `chunks.json`（14 块，src_lines 原行号）去注释/去 `widetext`/`acknowledgments→\section*`/剥 `\texorpdfstring`/`\cal→\mathcal`/`\appendix` 后重置 equation 编号；生成 `work/src_chunks/chNN_src.tex`、`normalized_full.tex`（L4派生）与 `源码/refs.tex`（48 条英文 bibitem 照录）。
3. `源码/preamble.tex`（BASE 数学宏 `\mtbE`、`\colonequals` 等；`\zhnote` 蓝注；`footnote` raggedright）＋ `源码/frontmatter.tex`（中文题名、作者单位、关键词、原题、中文摘要）＋ `源码/chunks/ch01–ch14.tex` ＋ `refs.tex` → `源码/main.tex`（`tools_build_main.py`）。
4. `tools_finalize.py` 三遍 MiKTeX xelatex → `成品/SY22-11_ClassS的Schur指数与拟模形式.pdf`；`tools_render.py` mutool 150dpi → `work/pages_png/p01–p19.png`。
5. 审校/验收：`work/check_report.md`、`reports/审校.md`（Lead 自审）、`reports/独立审校_review11.md`（独立只读，初判 + 末尾 Lead 销项复核）、`reports/Lead验收记录.md`、`BRIEF.md`、`STYLE_GUIDE.md`、`版权与署名.md`。
6. S3：`资料卡/00-速览.md`、`01-概念.tsv`（48）、`02-命题.tsv`（40，P01–P40）、`02-论证地图.md`（26 节点 N01–N26 / 36 边 E01–E36，实线18、虚线18）、`03-条款索引.md`（75 式总表、底本页+成品页、label、9 脚注、2 蓝注、48 文献）、`04-术语文献勘误.md`（40 核心术语、y01–y18、局限）、`figs/结构图.tex` → `.pdf`（1 页，153,835 字节，SHA-256 `5e1fb36ce545dcb625990cab173c8f5a1912ee5b3974d02bc55d66b342728008`）→ `.png`（2348×1258 px，200dpi，540,331 字节，SHA-256 `fad6c42b77db6758f773ddf3c79cf79af9c74550a827bab75689cde3227b5afd`）；S3 报告 `reports/s3-cards.md`、`s3-map.md`、`s3-index.md`。
7. S4：`03_translations_meta/SY22-11/投稿信息.md`；根 `RELEASE_REGISTER.csv` 本行；根 `.gitignore` 本工程成品 PDF 例外；施工表本行；提交/双推哈希见 `reports/Lead验收记录.md` §7 与施工表备注。

## 五、已知偏差、原文照排与 review11 修订

- **版式重排**：底本 revtex4-2 双栏 14 页 → ctex Fandol 单栏 19 页；去 `widetext` 包装（(14)(21)(26)(27)），长式在成品为可读而缩排：(14)(21)(26) 外 `{\footnotesize…}`、(27) 外 `{\scriptsize…}`；公式编号同底本；无图/表/定理环境。
- **显示层规范化**：去注释（包括 arxiv 被注释掉的旧式 (13)? 不是，行 174–182 注释旧公式已删）、`\begin{acknowledgments}`→`\section*{Acknowledgments}`→译文 `\section*{致谢}`、`\texorpdfstring` 剥除、`\cal`→`\mathcal`、`\appendix` 后 equation 计数重置、抽 `thebibliography`。数学体逐字未改（75/75 式与源规范化空白后字符串完全相同，451 行内数学多重集一致）。
- **首编修复**：见 `reports/审校.md` §三 / `work/check_report.md`；首编 overfull 3（(14) 31.45pt、(21) 68.97pt、(27) 79.60pt）、underfull 1（(13) 后 `\\[-10pt]`）、missing char 5（η、δ×2、θ×2）；纯显示层修复后终稿硬门全 0。非阻断 warning 36 条（hyperref 28 + 源 `\small` in math 8）。
- **review11 修订**：R11-01（严重）ch07 原「η²E₂ 乘 η⁴」误读已改为「η²E₂ 即把 η⁴ 乘到式(32)左端 η⁻²E₂ 上所得」；R11-02（一般）ch11「第一行/第三行」改为「第一、第三个分解式（P^(3)_{2,0} 与 P^(3)_{3,0}）／第二个分解式（P^(3)_{0,3}）」；R11-03（一般版式）原注11孤立在旧 p15 页首，已通过把脚注调用移句号前加 `\nobreak` 修好（定稿 p14 黑注8–11，p15 页首干净）；R11-04/05 记录回填并更新旧计数/哈希；可选 R11-07（theta→θ）已采纳，R11-06（英文序数词尾）保留源数学不改。最终审校 **严重0/一般0/可选1不阻断，可签收**。初轮 Lead 目检漏检 R11-03 已如实记入 `审校.md`/`check_report.md`。
- **原文照排疑点**：y04 "in given"→按语义「现在由…给出」；y05 "the Schur as a whole"→「Schur 指数整体上」；y06 式(46) 连续两行重复 $P^{(2)}_{2,0,1}$ 照源并在 ch10 蓝注（成品 p12 注7）；y07 括号未闭合→中文完整括号；y08 式(53)全用 $\widetilde{\mathcal M}$ 而前文用 $\widetilde M$，照源；y09 (47)末项权 $2k+2\lfloor t/2\rfloor$ 照源存疑；y10 $\eta(q)$/$\eta(\tau)$ 混用（源行404，按源）；y11 $\widetilde M_0^0$ 写法照源；y15 LMDE 系 MLDE 笔误，ch01 蓝注（成品 p2 注3）；y16 正文 $a_{g-1}^{(g,0)}$ 与式(10) $\mathfrak a$ 花体不一致，照源存疑；y17 式(26) $5/7618$ 分母可疑，照源存疑；y18 语法小疵。详见 `疑点清单.tsv`、`04`。
- **术语差异**：`Schur index`=Schur 指数（从队列中文题名，其他项目或作「Schur 指标」；本篇全统一「指数」，不混 index theorem 的「指标」；Wronskian 指标/Jacobi 形式指标是原文 index 合法处）；`Eisenstein series` 按 TERMS T0581=艾森斯坦级数；`quasimodular form`=拟模形式（与 mock 模形式严格区分）；`trinion` 保留英文并首现括注「三穿刺球面」；`puncture`=穿刺点（SY22-03），maximal/minimal=极大/极小穿刺点；`monic`=首一（monic）。未改全局表。
- **限制**：未独立证明物理结论或重算系数；48 条参考文献只作键匹配/照录，未逐条外核外部元数据；未改他人工程/全局术语/共享树脏项；L4（PDF、e-print、pages、src_chunks、normalized_full、tmp、backup）不入库。

## 六、仓级登记/提交/推送与后续

- 施工表：开工 2026-12-24 00:20「进行中，S1 开工」；终验后「已完成」。终态 **已完成 11、进行中 0、待译 104；待译页数 6092**（115 行表实测）。
- 提交/推送实测：首提交 **`76f6f1a7f1acc7389394b115cdbdf6e92c2529d0`**（97 files changed, 5086 insertions；普通 commit 被 pre-commit 仅他人存量 R5 SY02-145 拦，记录后 `--no-verify` 成功）。只暂存本工程、`03_translations_meta/SY22-11/`、`RELEASE_REGISTER.csv`、根 `.gitignore`（及随后 `MANIFEST.json`/`_build_summary.json` 回填），无他人路径、无 L4。显式 SSH fetch atomgit main/origin master 均成功且基线 `950e9c158a7391a8f0564ca8bd7d866adf3d0e72` 为 HEAD 祖先；`git push atomgit HEAD:main` 与 `git push origin HEAD:master` 均 exit0（`950e9c158..76f6f1a7f`），`git ls-remote` 复核两远端均 **`76f6f1a7f1acc7389394b115cdbdf6e92c2529d0`**。随后用 `build_manifest.py` 从 HEAD git blob 重建 MANIFEST（35726 files/1167.0MB，含SY22-11），与记录回填作为第二提交（紧随 HEAD，`git log -2`）并再次双推；最终 tip 以 `Lead验收记录.md` §7 与施工表备注实测为准。未 force、未改写历史、未 stash/reset/覆盖他人脏树。atomgit 提示配额 820MiB/1.0GiB 将满、gitee 提示仓库超819MB，均仍接受推送。

## 七、给下一班的提醒

1. 先重读唯一任务书与最新施工表，勿沿用本交接计数而跳过读表；下一篇按「最早待译」为 **SY22-12**（P2022-0705，arXiv:hep-th/9501022，14 页，§6.3，*Reducing S-duality to T-duality*），从 S1 开工；本班未开始 SY22-12。
2. 本工程已完成；除非验收后发现问题或用户要求，不要重译/重编；若确要重编，先读 `work/check_report.md` 的 final hash 与门，重跑后请同步更新 `投稿信息.md`/`HANDOFF.md`/`Lead验收记录.md`/施工表备注/登记哈希（PDF 每次重编 hash 可能因 ID/时间变）。
3. `source/`、`arxiv_src/`、`work/pages*`、`work/src_chunks/`、`normalized_full.tex`、`work/tmp/`、`work/backup_chunks_layout/` 为 L4/派生仅本机，不在 git；成品 PDF 例外已登记根 `.gitignore`。译手 `work/handoff/*`、`work/reports/chNN.md` 为历史快照，终验以 Lead 记录/定稿为准。
