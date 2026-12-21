# SY22-06 HANDOFF（最终交付）

> 2026-12-21 夜班（Asia/Shanghai，20:00 起）。状态：**S1 翻译、S2 校对、S3 资料卡/论证地图/结构图、S4 登记/质量门/提交与推送全部完成**。首笔入库提交 `52f25136c2cabf0f0b20ce7c7db01121eee244a4` 已双推 `atomgit main`、`origin master` 并 `ls-remote` 核一致；本文件所属回填提交再次更新 MANIFEST 并双推，最终 HEAD 以远端 `ls-remote` 与施工表备注为准。全部门实测原文见 `work/check_report.md`，审校见 `reports/审校.md` 与 `reports/独立审校_review06.md`。

## 一、接题与最终状态

- 队列：`D:\数译发布\全景物理数学2022_参考文献\施工表.tsv` 的 **SY22-06 / P2022-0701 / §6.3 / arXiv:hep-th/9401021 / 8 页 / W1**。开工 20:00 现场：115 行；SY22-01/02/03/04/05 已完成（5），待译 109（6147 页），进行中 0，无推送失败备注；SY22-06 目录不存在、无他人活跃会话占用，按工程号取最早待译并立即置「进行中 / 开始时间 2026-12-21 20:00 / 备注 S1 开工…」。中午窗已完成 SY22-05，本班不重译。
- 底本与题名：Alexander Gorsky、Nikita Nekrasov，*Elliptic Calogero-Moser System From Two Dimensional Current Algebra*，arXiv:hep-th/9401021v1 [hep-th]，1994-01-06，1994 年旧式单文件 LaTeX 理论物理论文，**底本 8 页**。中文短题/成品名：**从二维流代数到椭圆 Calogero–Moser 系统**（工程目录 `SY22-06_从二维流代数到椭圆Calogero-Moser系统`）。
- **翻译/制作实测**：底本 8 → 成品 **5 页**（**269,041 字节**；SHA-256 `ee304c5f245d8e371208570c2e3db5ab80ecf39052ec8e043f75cb3947d463be`；前 16 位 `ee304c5f245d8e37`）；**7 块**；正文汉字 **1657**（ch01 167 / ch02 62 / ch03 355 / ch04 182 / ch05 432 / ch06 401 / ch07 58）；译注 **11**；冻结术语表 **98** 条数据行；定义 **21** 条 d01–d21；疑点 **26** 条 y01–y26（**已解 18、存档 8：y03,y05,y09,y10,y11,y14,y17,y20、未解 0**）；编号公式 **7**： (1.1)–(1.5)、(2.6)、(3.7)；行间公式体 20（6 equation + 1 eqnarray + 13 无编号 `$$`）；行内数学 65；图 0（原书无图）；参考文献 **10** 条照录（[3] `efpara` 原书未引、保留）。
- **S3**：概念卡 **30** 条（`资料卡/01-概念.tsv`，表头+30行）；命题卡 **25** 条 P01–P25（`02-命题.tsv`）；条款索引覆盖题名/摘要、§1–§4、致谢、7 编号式、U01–U16 无编号关键式、d01–d21、11 译注、10 文献/17 次 cite；论证地图 **24 节点 N01–N24 / 30 边 E01–E30**（实线 19、虚线 11）；TikZ `资料卡/figs/结构图.tex`（15,032 字节）→ `结构图.pdf`（1 页，MediaBox 2045.32×1470.24 pt，116,439 字节，SHA-256 `ea2646b808a02d16ef48cd03efbbf8ead23b6658aab773f878d877cd1811c514`）→ `结构图.png`（5682×4084 px，200 dpi，920,096 字节，SHA-256 `06ce4ce644148cefd788d4af191d697f51d8461067ded45c2aa547823c2edeab`）；节点/边与地图一一对应；`00-速览.md`、`04-术语文献勘误.md` 齐。
- **S2**：独立只读审校 `review06` 初稿可签收（严重 0、一般 0、建议 5）；Lead 采纳 R06-01–04 并重编，审校员终稿复核确认 4/4 关闭，R06-05（p3 注8/9短尾行轻微观感）保留且判定可接受；**最终严重 0、一般 0、建议 1（仅可选观感）**，**可签收**。
- **S4**：`03_translations_meta/SY22-06/投稿信息.md`、`RELEASE_REGISTER.csv` 本行、根 `.gitignore` 本工程成品 PDF 例外、施工表本行、`MANIFEST.json`（本次 index 更新）与提交/双推哈希见文末回填与 `work/check_report.md`。全仓 `check_compliance` exit1 仅他人存量 R5（SY02-145 未登记）；`make_stats --check`/`inventory --check` 被他人工作树存量漂移拦，如实记录不代改；`check_delivery` exit0、`check_manifest` 核本次后通过。提交按任务书用 `--no-verify` 并留痕。

## 二、最终质量门摘要（实测）

- `tools_checkchunks.py -v`：**7/7 PASS**，失败 0，汉字 1657，译注 11；软提示仅 ch03 注密度 8.5 条/千字（非失败）。
- `tools_matheq.py -v`：行间公式体 **20**（equation 6、eqnarray 1、无编号 `$$` 13）+ 行内数学 **65**，失败 0。
- `translate_kit.py gate`：✓ exit0（G0：通读/疑点未解0/术语/定义/7 契约已审/通读早于落笔）；`check`：全部通过 exit0（7 chunks、7424 字符、译注11缺来源0、黑名单0、悬空引用0、残留0；术语表 99 行含表头；译注密度提示 4.6 非失败）。
- xelatex（MiKTeX + ctex/Fandol）三遍每遍 exit0：`passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 missing_char=0 undef_ref=0 underfull_hbox=0 underfull_vbox=0`；`main.log` Warning 0。
- 成品逐页 MuPDF（`mutool draw`）渲染 5 页并 Lead/独立审校目检；最终重编后复看 p1–p4 受影响页与 p5；7 式号、11【译注】、节1–4、10 文献、致谢均可见。`latex_look` 终稿再编译 OK（5 页）。
- **独立审校**：`reports/独立审校_review06.md`（含「终稿复核确认」）；Lead 修订与复测见 `reports/审校.md`。最终严重 0、一般 0、建议 1（R06-05 可选观感保留）。
- S3 实测：01 30 行/5 列；02 25 行 P01–P25/5 列；地图 24 节点/30 边；TikZ 节点24唯一、pgtag24、draw30/%Exx30、逐边首末节点与表 30 条一致；结构图两遍 xelatex exit0，日志 error/Overfull/Underfull/Missing/undefined/Warning 全0；PNG 目检无乱码重叠。详见 `work/check_report.md` §6。
- `tools/check_delivery.py`、全仓 `check_compliance`、`make_stats --check`、`inventory --check`、`check_manifest` 实测原文见 `work/check_report.md` §7–§8。

## 三、重建命令

```powershell
cd "D:/数译发布/gitee_shuyi/08_source_code/SY22-06_从二维流代数到椭圆Calogero-Moser系统"
$PY="C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe"
$env:PYTHONUTF8="1"
# 0) 仅本机已有 arxiv_src/hep-th9401021.tex、source/main.pdf（L4，不入库）
& $PY 工程文件/work/tools_split.py            # 按 chunks.json 切 L4 源块（仅把 \beq/\eeq 规范为 equation；work/src_chunks 被忽略）
& $PY 工程文件/work/tools_make_refs.py        # 源 thebibliography → 源码/refs.tex（10条照录，只加 raggedright）
& $PY 工程文件/work/tools_build_main.py       # 生成 源码/main.tex
& $PY 工程文件/work/tools_checkchunks.py -v
& $PY 工程文件/work/tools_matheq.py -v
& $PY 工程文件/work/tools_finalize.py         # xelatex 三遍 + 七项统计 + 拷入 成品/
& $PY 工程文件/work/tools_render.py           # 成品逐页 PNG → 工程文件/work/pages_png（mutool，gitignored）
# 资料卡结构图（在本目录 资料卡/figs 下；中文 xeCJK SimHei）
cd 资料卡/figs
xelatex -interaction=nonstopmode -halt-on-error 结构图.tex   # 两遍
mutool draw -q -r 200 -o 结构图.png 结构图.pdf                # 5682×4084 px
cd ../..
# 工程门/仓规（在仓库根）
cd "D:/数译发布/gitee_shuyi"
& $PY 04_playbook/tools/translate_kit.py gate  "08_source_code/SY22-06_从二维流代数到椭圆Calogero-Moser系统"
& $PY 04_playbook/tools/translate_kit.py check "08_source_code/SY22-06_从二维流代数到椭圆Calogero-Moser系统"
& $PY tools/check_delivery.py "08_source_code/SY22-06_从二维流代数到椭圆Calogero-Moser系统"
```

注意：`tools_finalize.py` 会覆盖 `源码/main.pdf`（自产编译结果，gitignored），不改 `source/main.pdf`（原底本 L4）；`work/src_chunks`、`pages`、`pages_png`、`orig_pages`、`fulltext_raw.txt` 均被工程 `.gitignore` 排除。`tools_render.py` 必须优先 PyMuPDF 或回退 `mutool draw`；不要用本机 Poppler `pdftoppm/pdftotext` 判成品中文（缺 Adobe-GB1 CMap，会假缺字）。

## 四、目录与资产

- 根：`.gitignore`、`版权与署名.md`、`成品/SY22-06_从二维流代数到椭圆Calogero-Moser系统.pdf`、`源码/{main.tex,refs.tex,chunks/ch01–ch07.tex}`（无 figures）。
- 工程文件：`BRIEF.md`、`STYLE_GUIDE.md`、`HANDOFF.md`、`reports/{独立审校_review06.md,审校.md}`；`work/{通读笔记.md,glossary.tsv,definitions.tsv,疑点清单.tsv,chunks.json,check_report.md}`；`work/contracts/ch01–ch07.md`；`work/handoff/ch01–ch07.md`（译手初交记录，仅过程留痕）；`work/tools_*.py`（7个：split,make_refs,build_main,finalize,render,checkchunks,matheq）、`build_doubts.py`。
- 资料卡：`00-速览.md`、`01-概念.tsv`(30)、`02-命题.tsv`(25)、`02-论证地图.md`(24节点/30边)、`03-条款索引.md`、`04-术语文献勘误.md`、`figs/{结构图.tex,结构图.pdf,结构图.png}`（aux/log 忽略）。
- 仓外元信息：`03_translations_meta/SY22-06/投稿信息.md`；`RELEASE_REGISTER.csv` 本行；施工表本行与根 `.gitignore` 本次例外、`MANIFEST.json`。
- **入库边界**：`source/`、`arxiv_src/`（gzip+tex）、`work/src_chunks`、`work/pages`、`work/orig_pages`、`work/pages_png`、`fulltext_raw.txt`、`源码/main.aux|log|pdf|fls|out` 均不入库；无底本 PDF、e-print、逐块原文、页图入库。

## 五、分块、页与原 PDF 对账

| 块 | 源 tex 行 | 底本实际页 | 成品页（约） | 内容/式 |
|---|---:|---|---|---|
| ch01 | 96–126 | p2 | p1 | §1 前段：中心扩张 2-余循环 (1.1)、周期归一、四元组、配对 (1.2) |
| ch02 | 128–155 | p2–p3 顶 | p1–p2 | §1 后段：流群作用 (1.3)、辛形式 (1.4)、矩映射 (1.5) |
| ch03 | 156–210 | p3–p4 顶 | p2 | §2 前段：扩大相空间、零级约化、大规范变换/模空间、矩阵元方程、对角约束与冻结 |
| ch04 | 213–254 | p4–p5 顶 | p2–p3 | §2 后段：非对角分解/单值性、θ11 商解 (2.6)、Krichever Lax、迹哈密顿量、量子修正、Toda |
| ch05 | 255–310 | p5–p6 | p3–p4 | §3 前段：Sutherland/Wilson 线、提议 Sτ (3.7)、Imτ/CS 评论、正则表示/环路群、Verma 模、缠结算子 |
| ch06 | 312–339 | p6–p7 上 | p4 | §3 后段：椭圆 Sklyanin 代数、有限差分/微分算子、Casimir、谱参数、结论/Ruijsenaars 预期 |
| ch07 | 346–355 | p7 | p4 | §4 致谢（人名、资助、基金号） |

底本编号式分布：p2 (1.1)–(1.4)；p3 (1.5)；p4 (2.6)；p5 (3.7)。成品：p1 (1.1)–(1.3)；p2 (1.4)(1.5)；p3 (2.6)(3.7)。成品页分布：p1 题名/摘要/关键词/§1 起；p2 余下 §1/§2 至约束；p3 非对角解/迹/§3 至表示论；p4 §3 后段/§4/文献[1]–[4]；p5 文献[5]–[10]。底本 p1–p8、成品 p1–p5 均由 Lead 与独立审校逐页核。

## 六、已知偏差、原文照排与遗留

1. **版式**：1994 旧式 12pt 单栏、大间距、8 页 → article+ctex(Fandol) A4 11pt、2.5cm、1.15 行距、5 页；节号 1–4、公式号、文献号同底本；页数变化只是版式，无增删内容。
2. **卷首非原文内容已明示**：成品题下「译者拟关键词：」明标拟加（非原文）；题注写原题、arXiv、1994-01-06，并注明底本 `\today` 排印为 2018-09-24。`ITEP-NG1/94, hepth/9401ddd`、作者邮箱照源。
3. **旧稿宏/编号**：源 `\beq/\eeq` 只在比对源块规范成 `equation`，其余自定义宏在导言重定义，符号照源；旧式计数器累计用 `\setcounter` 复现 (2.6)(3.7)。`\raggedright` 仅参考文献显示层，条目文字未改。
4. **原文数学/记号张力照排 + 注 + 登记**（详见疑点、04）：
   - y03：式 (1.3) 第三行 `c→c+∫ω tr(φ g ∂bar g)` 原文无逆号；同式第二行与通常变换为 `g∂bar g^{-1}`/`g^{-1}∂bar g`，疑漏 `-1`；照源，成品注 1（p2）。
   - y09：指数因子 `τ2` 未定义；通行 `τ2=Im τ`，照源，注 5（p3）。
   - y10：迹恒等式 `-℘(z)` 在 `ν²/κ²` 分式和 `Σ_{i<j}` 之外；照排版/源语法，注 6（p3）。
   - y11：Toda 约化 `a_i=x_i+(j−1)b/κ` 左端 i、括号 j−1，原文如此；照源，注 8（p3）。
   - y04：`Ω_{Fubini-Shtudi}` 原拼写照源，说明用通行 Fubini–Study，注 2；y05：O_nu^- 定义后文 O_nu 上标时有时无，逐处照源，注 3；y07：f/f^+/f_i^* 未单独定义，注 4 仅上下文说明（归一化后才是正交投影）；y14：Rν 为第 Nν 个对称幂、范围/整数性未说，注 9；y13：ν²→ν(ν−1) 为作者陈述无推导，注 7；y17/y18：正则表示用直和/积分替换为启发式提议，不补测度；y20：Casimir→两粒子哈密顿量未给阶数/公式，注 11；y12：ν=ν0 e^{b/κ} 同名重标度照源。
   - 英文拼写笔误（convinient, homogeneus, ellpitic, freezed, Hamitonian, strenght, analysys, Essentually, neibouhrs, proceedure, as wee as, Mozer, quations, Acknowledegments, indepted 等）中文按正确语义表达，不复制错拼、不逐条加注；统一列 04 §2.1，源标题/公式/文献不改。§4 标题译「致谢」为第4节。
5. **§3 语气**：propose/hypothetical/expect/hope/suggest/should 逐处保留为提出/假想/预期/希望/提示/应当；结论段作者 `we derived...` 照原文第一人称记录，不把假想作用量升格为已证（疑点 y26、命题 P23、地图 N17/N24 均注明）。
6. **参考文献**：10 条原貌照录不译不纠错；[3] 未被正文 cite 保留；未联网外核 DOI/期刊/arXiv 版本；源 `hepth/`、`Lame`、`Ruijsenaars` 等照录。
7. **遗留/下一步**：无未解翻译阻塞、无未修严重/一般审校项；仅 R06-05 为有意保留的可选版式观感（p3 注8末行「改。]」、注9短尾行；无溢出缺字孤立编号）。学术上数学结论为作者陈述，本工程只翻译/结构核对，未独立重算 θ 商单值性、迹恒等式、量子修正、Casimir 极限或外查作者勘误；后续如得作者勘误可更新 04，不阻断交付。**下一班按施工表从最早待译 SY22-07（arXiv:1608.02952，9 页，Localization techniques in quantum field theories）续做；SY22-06 不重译。**

## 七、提交、合流、双推与收班回填

1. **首笔入库提交**：`52f25136c2cabf0f0b20ce7c7db01121eee244a4`（短 `52f25136c`），message `SY22-06: 从二维流代数到椭圆 Calogero–Moser 系统 全译与资料卡入库`，`master` 分支；57 个新增/修改 own 路径 + `MANIFEST.json` 共 58 files changed，3504 insertions(+), 7 deletions(-)；仅含本工程、`03_translations_meta/SY22-06/`、`RELEASE_REGISTER.csv` 本行、根 `.gitignore` 自己例外、`MANIFEST.json`（`--index` 重建，files=34725）。提交用 `--no-verify`：全仓合规门最终只报他人存量 `[R5] SY02-145…未在台账登记`；`make_stats --check`/`inventory --check` 被他人工作树存量漂移拦（详见 `work/check_report.md` §7），本班未代为修改任何他人文件。
2. **合流**：`GIT_SSH_COMMAND='ssh -i C:/Users/admin/.ssh/id_ed25519_shuyi -o IdentitiesOnly=yes' git fetch atomgit main` exit0（`0c0fa40f6..` 远端原在基线，SSH 仅提示非后量子密钥交换警告）；`git merge --no-edit atomgit/main` → `Already up to date.` exit0，无冲突、未 stash/reset/checkout。
3. **双推**：`git push atomgit HEAD:main` exit0 → `0c0fa40f6..52f25136c HEAD -> main`，remote hooks `[PASSED]`（另有仓库配额 851MiB/1.0GiB 提醒）；`git push origin HEAD:master` exit0 → `0c0fa40f6..52f25136c HEAD -> master`（Gitee 提醒仓库 1019.535MB/额度）。
4. **ls-remote 核验**（显式同钥匙）：`atomgit refs/heads/main` 与 `origin refs/heads/master` 均为 `52f25136c2cabf0f0b20ce7c7db01121eee244a4`，与本地 HEAD 相同。
5. **回填提交**：仅更新 `HANDOFF.md`、`work/check_report.md`（及必要 `投稿信息.md`）并`--index` 重建 `MANIFEST.json`，message `SY22-06: 回填质量门与双推实测记录`；再次 fetch/merge/双推并 `ls-remote` 核最终哈希（施工表备注记录首笔+回填哈希）。仓外施工表 SY22-06 置「已完成」，填完成时间与实测备注。
6. **收班**：2026-12-21 夜班当日完成，未到次日 06:00 截点；不再取第二篇。队列最终：已完成 6（+SY22-06）、进行中 0、待译 109（6147 页，含下一篇 SY22-07）；无外部阻塞需主人处理（远端配额/仓容警告为提示，双推均成功）。原始命令与输出摘录见 `work/check_report.md` §8。
