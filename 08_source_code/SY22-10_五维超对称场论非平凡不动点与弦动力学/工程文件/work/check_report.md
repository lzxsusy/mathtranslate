# SY22-10 质量门与实测记录（check_report）

> 2026-12-23 夜班（Asia/Shanghai）。工程：`08_source_code/SY22-10_五维超对称场论非平凡不动点与弦动力学`；底本 arXiv:hep-th/9608111v2，13 页。最终成品：**8 页、330,657 字节、SHA-256 `8bf08d2684a25585bc6bd44c8a03ca60f038722e1dd3c6456417833b3cbbe44c`**。

## 1. 开工基线

- `git rev-parse --show-toplevel` → `D:/数译发布/gitee_shuyi`；`git branch --show-current` → `master`；开工时 `git log -1 --oneline` → `a9597d46e bricks D13: 宽可用集任务 T-0023..T-0034 + T-0025 装配尝试（L0 过、双裁判 L1 拒）`；`git status --short` 452 行、`git worktree list` 多条他人 worktree。共享脏树按任务书只记录、不清理、不 stash/reset/checkout、不提交他人路径。
- 施工表现场读取：115 行；开工时 **已完成 9、进行中 0、待译 106**，待译页数 6119；按工程号升序取第一条「待译」= **SY22-10**（P2022-1066，hep-th/9608111，13 页，§9.1，W1）；无「已完成但推送失败」条目。20:00 将本行置「进行中」、开始时间 `2026-12-23 20:00`、备注 `S1 开工`（Python csv，UTF-8-SIG/TAB/CRLF，临时文件替换，保留 115 行与 12 列，备份在参考目录 `_自动化备份/`）。
- 工程目录开工时不存在（无残留/无其他活跃会话）；`source/main.pdf` 复制自 `D:\数译发布\全景物理数学2022_参考文献\pdf\P2022-1066_Seiberg_Five-dimensional-SUSY-field-theories-nontrivial-fixed-points-and-strin_13p.pdf`，146,688 字节，SHA-256 `41b490b674f23ded2ac6625fadc711ee8acf9d01d89506525191a25e26d5f7a4`。
- arXiv e-print `hep-th/9608111` 下载 HTTP 200，13,239 字节 gzip 单文件（`tar` 不解，gzip 解压得 38,149 字节 `arxiv_src/hep-th9608111.tex`，770 行）；原稿 1996 harvmac。原始源与 PDF 为 L4，仅本机，被工程 `.gitignore` 排除。

## 2. 规范源与人工检查

- `tools_split.py` 将 harvmac 等价规范化：`\eqn\label{body}`→`equation+label`（19 条）；`\ref/\nref`→`\cite` + 20 条 `bibitem`（键序 nclp,dgdb,bds,threedone,threedtwo,dkps,sen,intse,mandf,nonren,aps,dl,dbwb,polwit,witsmi,ganoha,seiwit,minnem,swtwo,ganor）；`\refs{...}`→`\cite{...}`（闭区间展开）；`\foot`→`\footnote`（2 条）；`\newsec`→`\section`（5 条）；2 个 `\centerline{\it/\bf ...}`→`\subsection*`；`\cases{...\cr...}`→`cases` 环境（式 (3.1)(4.2)，`for~ $...$`→`\text{for } ...`，终稿再改中文「当」）。原始源未改。
- 重名标签：原始源行 400、406 两式都用 `\eqn\effgs`；规范源第一式 `label{effgs}`=(3.4)，第二式重命名 `label{effgsb}`=(3.5)；公式逐字不动、无正文 `\eqref` 指向它们。对应疑点 y01、04 §二。
- `tools_checkchunks.py -v`（最终）：**9/9 PASS；汉字 5944、译注 2、失败项 0**。逐块汉字：ch01 358、ch02 918、ch03 942、ch04 596、ch05 1042、ch06 761、ch07 359、ch08 668、ch09 300（不含数学/参考文献/译注文本；ch03 含 final cases 的「当」字计数）。
- `tools_matheq.py -v`（最终）：**9/9 PASS；行间公式体 19、行内数学 303、失败 0**。逐块 display/inline：0/11、6/33、5/56、3/25、1/39、4/68、0/14、0/51、0/6。
- `main.aux` 19 个 `\newlabel`：cfinf 2.1 p2；cfinfo 2.2 p2；intterm 2.3 p2；phidd 2.4 p2；bpse 2.5 p2；bpsm 2.6 p2；cone 3.1 p3；intterme 3.2 p3；effg 3.3 p3；effgs 3.4 p3；effgsb 3.5 p3；newcurrent 3.6 p4；centraln 3.7 p4；central 3.8 p4；typeIcou 4.1 p5；effcou 4.2 p5；conddi 4.3 p5；conddis 4.4 p5；conddir 4.5 p6。与底本逐页文本的编号行 (2.1)–(2.6)、(3.1)–(3.8)、(4.1)–(4.5) 同号、无跳号/重号（底本页：2.1–2.3 p3、2.4–2.6 p4、3.1–3.4 p5、3.5–3.6 p6、3.7–3.8 p7、4.1 p8、4.2–4.4 p9、4.5 p10）。

## 3. 编译与成品

- 命令：`python 工程文件/work/tools_build_main.py` → `源码/main.tex`；`python 工程文件/work/tools_finalize.py`（MiKTeX xelatex 三遍，`-interaction=nonstopmode -halt-on-error`）。最终 stdout 存 `work/build_final.stdout.txt`：
  - `pass 1 exit 0` / `pass 2 exit 0` / `pass 3 exit 0`
  - `passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`
  - `pdf: 成品/SY22-10_五维超对称场论非平凡不动点与弦动力学.pdf`；`bytes: 330657`；`pages: 8`；`sha256: 8bf08d2684a25585bc6bd44c8a03ca60f038722e1dd3c6456417833b3cbbe44c`
- 唯一警告：`Package amsmath Warning: Foreign command \over;`（底本旧写法照源，非阻断；无 Overfull/Underfull/Missing/undefined/error）。首版曾报 7 个 `Missing character: There is no ′`，已在主前导区加入 `newunicodechar` 映射 `′→\ensuremath{\prime}` 后重编清零；该映射只作用于显示字形，不改数学/字符源。
- `tools_render.py`（mutool draw 150dpi）→ `work/pages_png/p01.png–p08.png`；`latex_look`（main.tex，110dpi）复看第 1 页与 `read_image` 目检 p1–p8：首页题名/摘要/关键词/作者/单位/邮箱完整；式 (2.1)–(2.6) p2、(3.1)–(3.5) p3（cases 两行「当 U(1)」「当 SU(2)」）、(3.6)–(3.8) p4、(4.1)–(4.4) p5（cases 三段均「当」）、(4.5) p6；脚注黑 1（p2）、黑 2（p4）、蓝 3（p5）、蓝 4（p7）上标与页脚对应；p7 参考文献 [1]–[8]、p8 [9]–[20] 英文完整；无重叠、裁切、出界，p8 末页留白正常。
- 版本演进（工作记录，不属最终基线）：初编 331,030 字节 SHA-256 `72aec4938ee2861943e4f5c2d35e1100c1caa626d9ccc483bf4562512c526503`（曾出现 ch03 `for` 残留英文、ch09 长句）；最终定稿把 ch03 cases 改 `\text{当 }`、ch09 长句按中文拆短句，重编后为 330,657 字节 `8bf08d26…3cbbe44c`。以最终哈希为准。

## 4. translate_kit 门与交付完整度

- `translate_kit.py contract <工程> --check`：9 块全部「✓」、全部契约已填已审（exit 0）。
- `translate_kit.py gate <工程>`：`✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔`（exit 0）。
- `translate_kit.py check <工程>`（最终）：检查 9 chunks；`环境数: 原文 0 个定理/定义标记，译文 0 个`；`[提示] 译注密度 0.3 条/千字（正常）`；`路线注: 0 条，缺页码 0 条`；`译注: 2 条，其中缺来源标记 0 条`；`术语表条目: 139（含表头），未在译文中出现: 9`（字面变体属提示）；`全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。`
- `tools/check_delivery.py <工程>`：见 §7 终验。
- 记录计数：`glossary.tsv` 138 条数据（6 列；表头 1 行）；`definitions.tsv` 17 条 d01–d17（5 列）；`疑点清单.tsv` 16 条 y01–y16（12 列；已解 14、存档 2 = y08、y10；未解 0）；契约 9；handoff 9；reports 9。

## 5. 译注/脚注

- `\footnote` 2 条（原文）：ch02（PDF p3 预势因子 $i$）、ch04（PDF p6 脚注，dilation 零模；原文脚注所在的整段讨论在 PDF p6–p7）。成品自动脚注 1、2（黑色）。
- `\zhnote` 2 条（蓝色译注，均在 Lead 契约中指定、译手写入，Lead 复核）：ch05（成品 p5，注 3，y14：作者把预势三次项系数 $c$ 称为反常，取与四维标准反常及三维反常类比之意；`[依据：原书 PDF p4、p8；并见本工程疑点 y14。]`）；ch09（成品 p7，注 4，y11：底本 [18] arXiv 号 hep-th/9808047 应为 hep-th/9608047；引 arXiv 两摘要页 2026-12-23 访问；参考文献照底本未改）。`translate_kit check` 缺来源 0。
- 外部核对仅 [18]：arXiv:hep-th/9608047 = Minahan & Nemeschansky, *An N=2 Superconformal Fixed Point with E6 Global Symmetry*, 1996-08-08，Nucl. Phys. B482 (1996) 142–152；hep-th/9808047 = Jifeng Yang, *On the underlying theory approach for quantum theories*, 1998。底本 refs.tex 仍照录原号不改；其余 19 条未逐条外核。

## 6. 独立只读审校与 Lead 处置

- review10（未参与翻译，max，只读）：报告 `工程文件/reports/独立审校_review10.md`，最终被审基线 **8 页/330,657 字节/8bf08d26…**。初判：严重 0、一般 1（仅译外记录 R10-01）、可选 5（R10-02–06）；R10-01 由 Lead 修订并经审校只读复核**销项**后，最终结论：**严重 0、一般 0、可选 5（均不阻断）；译文与最终成品可签收**（报告末尾「Lead 销项复核」）。
- R10-01（records）：Lead 已按 pages 文本逐条修正：glossary 10 处 + 复核续报 3 处（enhanced symmetry→p8、instanton charge §4→p10、dimensionless→p8）、definitions d08→PDF p4–p5、d14→p6–p7（脚注在 p6）、疑点 y08→PDF p6（印刷 p5）、y15→PDF p7、STYLE_GUIDE 脚注页→p6、contracts/ch03 `R/Z2=R+`；同步修正 04 的 instanton charge→p10、gauge superfield→p6、y08→p6、y15→p7、heterotic→p9 与 03 脚注表（ch04 底本页 p6），并修正 01-概念 `$U(1)_I$ 对称性` 页码为 p6–p8、p10。详见 `reports/Lead验收记录.md`；review10 复核销项记录见其报告末尾。
- R10-02–06（可选，均非阻断）：Lead 评估后不修改已独立签收的成品（保持最终哈希），逐条留痕于 `Lead验收记录.md`：R10-02「fermion zero modes makes them spinors」译文可按更明确主语润色（非误译，保留；建议下一版优先）；R10-03 括号弦对应可显化（非漏译，保留）；R10-04 gauging/gauged 译「规范化」为 glossary 冻结（保留并加记录）；R10-05、R10-06 为可读性微调（保留）。下一版若改，须重跑全部门并更新哈希/页码。
- 全仓检查（首提交前基线，记录）：
  - `python tools/check_compliance.py` → 最后 `违规 1 项： [R5] 08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）：未在台账登记`，为他人存量，非本工程；不改他人。
  - `python make_stats.py --check` → `[FAIL] README.md 的统计块与实测不一致，请跑 python make_stats.py --write`（既有漂移）；未重写全仓统计。
  - `build_manifest.py` 首次运行输出 `rev=HEAD files=35518 total=1162.9 MB`（在暂存本工程之前，仅 HEAD 已跟踪内容；最终重建结果见 §7）。

## 7. S3/S4 与终验回填

- `tools/check_delivery.py <工程>` → `[ok] 交付完整`（最终）。
- 首提交 `88ced6321d2950cacd0986d78fab4fca3fe8a939`（72 files changed, 3247 insertions(+)；仅本工程/元数据/RELEASE 本行/`.gitignore` 例外；普通 commit 被他人存量 R5 合规钩子拦，按任务书记录后 `--no-verify` 成功）。
- 显式 SSH fetch atomgit main、origin master 成功；两远端 tip 均 `e8e6ec2dc…`，比本地基线领先 2 个正式日志提交。共享主工作树 `git merge --no-edit atomgit/main` 被他人未提交脏文件挡住退出2（未 stash/reset/checkout）；直接非 force push 两远端均 `non-fast-forward` 被拒（exit1）。原文见 `work/tmp/git_*_1.out`。
- 干净 detached 临时 worktree 合流/回填/双推与 ls-remote 实测见 `reports/Lead验收记录.md` §7 与施工表最终备注。
- MANIFEST：`build_manifest.py` 首提交后重建（含本工程）；全仓 `check_compliance.py` 仅他人存量 R5（SY02-145）；`make_stats.py --check` README 既有漂移，如实记录未重写全仓统计。
- 施工表终态：**已完成 10、进行中 0、待译 105**；待译页数 **6106**；下一篇 SY22-11（P2022-0688，arXiv:2112.10715，14 页，§6.3）下一班从 S1 开工。
