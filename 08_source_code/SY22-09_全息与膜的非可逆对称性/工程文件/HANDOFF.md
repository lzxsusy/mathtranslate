# SY22-09 交接与最终状态（HANDOFF）

> 最后更新：2026-12-22（Asia/Shanghai）夜班。工程：SY22-09《全息与膜的非可逆对称性》，P2022-0199，arXiv:2208.07373v2 [hep-th]。

## 一、当前状态（一句话）

**S1–S4 全部完成，可交付/签收。** 16 块全译、9 条有据译注、原文脚注2、图1、表(16)、文献41、最终成品12页；三道机器门/仓交付门通过；独立只读审校及 Lead 处置见 `reports/`。队列下一篇为 SY22-10（非本班范围，未开始）。

## 二、实测成品

- `成品/SY22-09_全息与膜的非可逆对称性.pdf`：**12 页**，**461,133 字节**，SHA-256 `81453a325244529c3aa598cea02f4a453fc05ba31d6ea507a62d33f7bd274ea9`。
- 底本 `source/main.pdf`：10 页，503,021 字节，SHA-256 `48cb2d118ba0553ea57fdb8a9ee9d763ab838b0904148fcffdf19b9c15ab3277`（L4，不入库）。
- 成品页序：p1 题名/摘要/引言与图1；p2–p5 主文；p6 主文末/致谢/说明/文献[1]–[4]；p7 文献[5]–[41]；p8–p10 附录A；p11 附录B；p12 附录C。
- 参考文献41、主文编号式17、附录编号式33、合计50；显示公式体51（含δL无编号align），行内数学546；原文脚注2，蓝色译注9，成品脚注自动编号1–11；术语137、定义22、疑点28（已解20、存档8、未解0）；契约16、译手交接16、块报告16。

## 三、可复验命令（在仓库根运行）

```powershell
$py = 'C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
$proj = 'D:\数译发布\gitee_shuyi\08_source_code\SY22-09_全息与膜的非可逆对称性'
$env:PYTHONUTF8='1'; $env:PYTHONIOENCODING='utf-8'
& $py "$proj\工程文件\work\tools_split.py"       # 本地有 arxiv_src 时；L4不入库
& $py "$proj\工程文件\work\tools_make_refs.py"  # 本地有 arxiv_src 时；当前 refs.tex 已入库
& $py "$proj\工程文件\work\tools_build_main.py" # 重生成 源码/main.tex
& $py "$proj\工程文件\work\tools_checkchunks.py" -v
& $py "$proj\工程文件\work\tools_matheq.py" -v
& $py "$proj\工程文件\work\tools_finalize.py"  # 三遍 xelatex，全零硬门，拷成品
& $py "$proj\工程文件\work\tools_render.py"    # mutool 150dpi → work/pages_png
& $py '04_playbook\tools\translate_kit.py' gate $proj
& $py '04_playbook\tools\translate_kit.py' contract $proj --check
& $py '04_playbook\tools\translate_kit.py' check $proj
& $py tools\check_delivery.py $proj
```

最终日志/计数摘录见 `work/check_report.md`；不要用 poppler `pdftotext` 来目检中文成品（本机缺 Adobe-GB1 CMap，字符/字体标签会乱报），应使用 mutool 渲染的 `work/pages_png/` 或看 PDF。

## 四、重建链与文件

1. arXiv:2208.07373 e-print `src.tar.gz` → `arxiv_src/Non-InvsHolov2.tex/.bbl`（L4）。
2. `tools_split.py` 读 `chunks.json` → `work/src_chunks/ch01–16_src.tex`（清理/规范化，仅本地）；原始 `arxiv_src/` 未改。
3. `tools_make_refs.py` 从 bbl → `源码/refs.tex`（41条，可选年标签→数字；不改文字）。
4. `tools_build_main.py` 组合 `preamble_macros.tex`+`frontmatter.tex`+`chunks/ch01–16.tex`+refs → `源码/main.tex`。成品版式 article+ctex Fandol 11pt A4单栏2.3cm、1.15行距；宏块来自源前导区（自包含副本，无正文）；`\zhnote`蓝色脚注。
5. `tools_finalize.py` 三遍 MiKTeX xelatex → `成品/…pdf`；`tools_render.py` mutool → PNG。
6. S2 机器/人工/独立：`work/check_report.md`、`reports/审校.md`、`reports/独立审校_review09.md`、`reports/Lead验收记录.md`。
7. S3：`资料卡/00-速览.md`、`01-概念.tsv`（40）、`02-命题.tsv`（28）、`02-论证地图.md`（24节点/32边，实线30、虚线2）、`03-条款索引.md`、`04-术语文献勘误.md`、`figs/结构图.tex/.pdf/.png`（PDF1页63,068字节；PNG1562×992，200dpi）；Lead逐项核验见 `reports/Lead验收记录.md` §四。
8. 元数据：`03_translations_meta/SY22-09/投稿信息.md`；根 `RELEASE_REGISTER.csv` 本行；根 `.gitignore` 本工程成品例外；施工表本行；元数据/统计见验收记录。

## 五、已知偏差、原文照排与记录

- 版式与底本不同属重排：底本两栏10页 → 成品单栏12页；成品引用数字在 `cite` 下从 [1] 连续；图1是源TikZ逐行保留、仅caption译；式(16)表内Brane/D3/D5/F1/X及数学未改（表头Brane在数学内照源）。原文脚注2条仍以 `\footnote` 翻译；新增9条蓝色 zhnote 为译者注，自动编号混排。
- 原文脚注的「双边呈现」：底本 REVTeX 实际把两条 `\footnote` 注文排成英文文献注 [36]（ch06 的平坦场拓扑扇区截断说明）与 [38]（ch07 的两个 $U(1)_M$ 融合积分），底本 p4–p5 正文以 [36]/[38] 调用、而英文注文在参考文献中。本译正文按任务书把两条原文脚注照译为中文页脚（成品黑色注6、7），同时按任务书原样照录 bbl 的41条（英文 [36]/[38] 仍在p7）；故这两段注文以中文脚注、英文文献各一次出现，并非新增文献/重复编号。9条蓝色为译者注，自动编号1–11。详见 03 条款索引 §3.2 与独立审校。
- 源疑似笔误/记号张力（均照源未擅改）：
  * y14 / ch15 成品p11：p9 的 $I_9^{D7}$ 末项原文为 $+\frac1{4!}F_1(da-B_2)^3$，疑指数应为4；zhnote说明。$F_1=0+\dots$，故该项实不贡献B8，但排版照源。
  * y15 / ch11 成品p8：p6 圆度规 $ds^2(S_i^2)=d\theta_i^2+\sin^2\theta_i d\phi_i$ 疑漏 $d\phi_i^2$ 的上标；页图与源TeX确认；zhnote照排不改。
  * y25 / ch04 成品p3：正文 $G_{\beta_1}=\widetilde G_{\beta_1}$，附录(A8)–(A10)字面给 $G_{\beta_1}=d_4\Pi_{\beta_1}$、$\widetilde G_{\beta_1}=-d_4\widetilde\Pi_{\beta_1}$、$\Pi_{\beta_1}=\widetilde\Pi_{\beta_1}$，联立得负号相反；zhnote只提示、不擅改。
  * y16 / ch14 成品p10：(A16)/(A17)左端无 $1/(2M)$，与主文p3相位写法异；且原文说对a,c积分「重现右端」，按公式应得左端；(A17)右端因子 $-2\pi i\,2M$ 等亦照源；zhnote记录。
  * y26 / p12附录C：$\mathbb R^3$横向度规 $\frac1{2r_0^2}(dr^2+r^2d\Omega_2)$ 的 $d\Omega_2$ 疑漏平方、系数非标准，照源并在04/y26记录。
  * y27：C1用 $\sqrt{-\det g^\parallel}$，C7二次展开用 $\sqrt{g^\parallel}$；疑行列式记号简写/张力，照源；04/y27记录。
  * y20/ch05：$\mathcal A^{N,-1}$ 的 $N$ 与同段 $M$ 不一致，照源加zhnote/04。拼写 trival/fiels/mimicks 等按义译并记04；`\mathcal A^{M,2}` 与 `U(1)_{2M}` 只按源在该处的对应语气说明；式(4)前 M odd 条件保留。
- 版式微调：ch01图[H]；ch13 δL `\scriptsize`、A8/A9/A10 `\small`；ch15 B1 `\small`；ch16 C7 `\footnotesize`、标题 `\texorpdfstring`；参考文献 `\footnotesize\linespread{0.98}`。皆显示层，全部重过数学门。

## 六、仓级登记/提交/推送与后续

- 施工表：本行由待译→进行中（2026-12-22 20:00）→已完成（最终完成时间/实测备注见施工表与 `reports/Lead验收记录.md`）。
- `RELEASE_REGISTER.csv` 本行、根 `.gitignore` 例外、MANIFEST/stats 的结果与 commit 哈希/双推 hash 详见 `reports/Lead验收记录.md` 与施工表备注。推送无 force、无 rewrites；如远端失败原文照留。
- 实测：入库首提交 **`fe8d844555784a23131284072de7152069c1e34f`**（`fe8d84455`，20:32:48 +08，102 files/6281 insertions，仅本工程/SY22-09元数据/根`.gitignore`/RELEASE本行）；显式SSH fetch atomgit main→merge `Already up to date.`→push atomgit、origin 均 exit0，`git ls-remote` 两远端点名均首提交 hash。之后按仓规重建 MANIFEST（35080 files/1150.7 MB）与回填记录，回填提交及最终双推 HEAD 见施工表备注与`reports/Lead验收记录.md`。Gitee仅提示体积配额警告，推送成功。
- 仓级合规/统计若被他人未提交存量拦住，只在记录中写明（开工后基线 R5 为他人 SY02-145；`make_stats --check` README 既有漂移），不替他人改、不清理共享树。
- 队列：开工前实际 8 已完成、0 进行中、107 待译（6129页）；本班完成 SY22-09 后为 **9 已完成、0 进行中、106 待译**，待译页数 **6119**（6129−10；以最终施工表实测为准）。下一篇 SY22-10（P2022-1066，arXiv:hep-th/9608111，13页，§9.1）按「最早待译」由下一班重新读表接续，从 S1 开工；本班未开始 SY22-10。
- 独立只读审校 review09：**签收；严重0、一般0、可选建议6（R09-01–06，不阻断）**。Lead采纳R09-03记录侧，新增y28/04；其余可选不改签名成品。最终PDF hash与审校基线一致；报告 `reports/独立审校_review09.md`、处置 `reports/Lead验收记录.md`。
- 未解/外部阻塞：无未解翻译阻塞；未外核参考文献、未独立证明物理结论；原文6类主要笔误/张力存档照源。无对他人工作树/他人的改动做清理。

## 七、给下一班的提醒

1. 先重读唯一任务书与最新施工表，勿沿用本交接的计数而跳过读表。2. 本工程已完成；除非验收后发现问题或复核要求，不要重译更新。3. `source/`、`arxiv_src/`、`work/pages*`、`work/src_chunks/` 等 L4/派生只本机，不在 git；成品PDF例外已登记根 `.gitignore`。4. 若重建，先用现有脚本，最后重跑 checkchunks/matheq/finalize 与目检。
