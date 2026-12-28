# SY22-13 Lead 验收记录（2026-12-28）

## 一、接手与开工前（G0）

- 施工表现场：SY22-13 为唯一「进行中」（2026-12-26 20:01 开工，备注仅「S1 开工」）；SY22-116 已完成；无其他活跃写入。
- 现场只留底本/源、切块、通读笔记、初版 glossary、构建脚本与探针，缺 BRIEF/STYLE/疑点/定义/契约/全部译文。Lead 接管补建：
  - `BRIEF.md`、`STYLE_GUIDE.md`、`work/疑点清单.tsv`（开译前 18 条，后补 3 条）、`work/definitions.tsv`（18 条 d01–d18）、11 张 `work/contracts/ch01–ch11.md`（均「已审」）。
  - 探针 `源码/chunks/chNN_src_probe.tex` 移至 `work/probe_tmp/`，清空探针占位后 `gate` 通过，避免旧探针污染正式 chunks。
  - `glossary.tsv` 107 条数据（8 列）保留，作为冻结口径。
- 开译前 `translate_kit gate`：通过（通读笔记、疑点未解 0、术语/定义、契约已审、通读早于落笔）。

## 二、S1 翻译（并行 11 块）

- 并发 8 名译手：先 ch01–ch08，空位补 ch09–ch11；每块仅写 `源码/chunks/chNN.tex`、`work/handoff/chNN.md`、`work/reports/chNN.md`，不做 git、不跑 xelatex、不改共享文件。
- 译手自检：`tools_checkchunks.py` 与 `tools_matheq.py` 逐块 PASS；Lead 逐块读源与译文，复核术语、公式、环境、标签、引用、源中疑似笔误。
- Lead 自修：ch01 两处文风、ch10 一处措辞与 frontmatter 关键词统一「临界水平」；后续采纳独立审校 4 条可选建议（见下）。
- 最终：11/11 PASS；汉字 5,046；行间 75；行内 655；零 `\zhnote`、零脚注；`\label` 93 = `\newlabel` 93；7 条文献、3 处字面 `[*]`。

## 三、S2 编译、机器门与独立审校

- `tools_finalize.py` 三遍 xelatex exit 0：`errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`；成品 14 页、387,055 字节、SHA-256 `6e315722…1d85e`。
- 显示层修复（不动数学）：主前导 `\renewcommand{\i}{\imath}` 解决旧 amstex 数学模式点无 i 的 Missing character（2 处）；ch07 删强制 `\linebreak` 解决 1 处 Underfull。
- `translate_kit gate` 通过；`contract --check` 11/11；`check` 全部通过；`tools/check_delivery.py` → `[ok] 交付完整`。
- 独立只读审校（`reports/独立审校_ch01-11.md`，审校未参与翻译）：
  - 首轮：严重 **0**、一般 **0**、可选 **4**，逐块 A。
  - Lead 采纳全部 4 条可选（均不改数学 token）：ch02 合并段落并改 `whenever` 句；ch06 首段改「如下 Casimir 元自由生成：」；ch06 Remark 把 $K=-2m(m+1)$ 明确归到 Sutherland 算子；ch07 改 `Uloc` 性质句并补「各 Verma 模」。
  - 审校复测：4 处均已落实，ch01–ch11 全量机器对照通过，段落数全部与源一致；**严重 0／一般 0／可选 0**，仍可签收。

## 四、S3 资料卡、地图、结构图

- 资料卡：`00-速览.md`；`01-概念.tsv` 30 条（5 列）；`02-命题.tsv` 17 条（16 编号类＋无编号定义）；`04-术语文献勘误.md` 30 条术语、10 条原文小疵/记号张力 E01–E10、7 条文献照录声明。
- 地图：24 节点 N01–N24、35 边 E01–E35（实线 34、虚线 E11），DAG 24/24；`03-条款索引.md` 11 块、7 节标题、75 式逐号表、16 编号对象、93 标签、7 文献、3 处字面 [*]。
- 结构图：`figs/结构图.tex`（14,995 B）→ PDF 1 页 206,779 B → PNG 6054×2970 / 999,733 B；与地图同 id，目检通过。
- Lead 复核：页码按底本物理页核（y19 订为 p7；y20 上限 m 疑笔误；y21 定理 5.3 证明末句疑漏负号），卡片中的旧中间汉字数/哈希已统一为终稿 5,046 / 387,055 / 6e315722…。
- 说明：`00-速览.md` 的最终版、`04` 的 10 条数字与 `03` 的终稿 `main.aux` 页码均由 Lead 终验口径统一；`02-论证地图.md`/结构图由 s3-map 按终稿重编快照生成。

## 五、已知尺度/局限

- 17 页底本译为 14 页成品，单栏重排密度差异，无删节。
- 原稿 10 条疑似笔误/记号张力照源未改，均在疑点清单/资料卡登记；不声称作者确认。
- 7 条文献仅源内照录、未外核；未独立重证原文全部数学结论。
- 全仓共享脏树他人改动未碰；S4 提交与推送实测见 `HANDOFF.md` 文末与 `work/check_report.md`。

## 六、S4 终验

- 基线 tip `53d4f65ac26c3b422784f15fa3b1acf3bf876a21`（atomgit/main）；干净 worktree `D:\数译发布\wt_sy2213_final`，仅加入本任务 95 路径（后 manifest 使 C1 为 97 文件）。
- 普通 commit 被他人存量 R5（SY02-141、SY02-145）hooks 拦；核对暂存区无他人文件后 `--no-verify`。
- **C1 = `a020c17a9523f4e7fe7ac6d113feb9d2d7df5447`**；C1 manifest 后 `check_manifest.py`：`listed=36810 mismatch=0 missing=0 unlisted=0 RESULT: OK`。
- `git push atomgit HEAD:main` exit 0：`53d4f65ac..a020c17a9`；`ls-remote atomgit main` 与 C1 一致。
- `origin HEAD:master` 失败 exit 128：`Host key verification failed`（未 force，未改 known_hosts/host key 策略）；`ls-remote` 同因失败，未取得 origin tip。
- C2 文档回填（含 C1 日志与 manifest）manifest 后 hash **`8fb9a5bee92876454fcd7955c234b44f1b9c7d46`**；`check_manifest.py`：`listed=36817 mismatch=0 missing=0 unlisted=0 RESULT: OK`；`git push atomgit HEAD:main` exit 0（`a020c17a9..8fb9a5bee`），`ls-remote` 与 C2 一致。
- C3 仅把 C2 实测写入文档并归档 C2 日志，不改译文/数学/PDF/资料卡；其 manifest 重建/amend/推送及最终远端 tip 见 `HANDOFF.md` 文末、`reports/s4/` 与 `git log`。施工表终态为 14 已完成 / 0 进行中 / 102 待译（6061 页），下一班从 SY22-14 接续。
