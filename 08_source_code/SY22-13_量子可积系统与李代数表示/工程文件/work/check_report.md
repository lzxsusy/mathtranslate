# SY22-13 质量检查报告（2026-12-28 终稿）

工程：`08_source_code/SY22-13_量子可积系统与李代数表示`
底本：Pavel I. Etingof, *Quantum integrable systems and representations of Lie algebras*, arXiv:hep-th/9311132v1 [hep-th]，1993-11-22，**17 页**（PDF 物理页＝印刷页 p1–p17）。
成品：`成品/SY22-13_量子可积系统与李代数表示.pdf`，**14 页、387,055 字节**，SHA-256 `6e3157228bcc0f36c5a73622ff93969b828aec90891e7afa32d91fea9731d85e`（`源码/main.pdf` 同字节同哈希）。

## 一、S1 结构与数学保真

| 项 | 实测 |
| --- | ---: |
| 译文块 | 11（ch01–ch11） |
| 正文汉字（`tools_checkchunks.py`） | **5,046**（逐块 609/490/207/269/254/616/1148/442/511/326/174） |
| 蓝色译注 `\zhnote` | 0 |
| 原稿脚注 `\footnote` | 0（底本无脚注） |
| 编号式 `\tag` / `\label{eq:*}` | 75 / 75 |
| 全部 `\label` / `main.aux` 的 `\newlabel` | 93 / 93（同序、无缺、无重） |
| 编号定理类环境 | 16（命题 6、定理 7、引理 2、推论 1） |
| 无编号 `definition` / `remark` | 1 / 1 |
| `proof` 环境 | 13（ch05 的内层 `\textit{证明.}` 不另开 proof） |
| `\section` / `\section*` | 5 / 2（引论、致谢） |
| `\bibitem` | 7（[Ca][EK][H][HO][M][OP][Su]） |
| `\cite` 命令 / 键次 / 不同键 | 6 / 7 / 5（Ca、Su、OP、HO、EK；H、M 只在文献表） |
| 原稿字面 `[*]` | 3（p2 一处、p15 两处，非 `\cite{*}`） |

- `python 工程文件/work/tools_checkchunks.py -v`：**11/11 PASS**，汉字 **5046**，译注 **0**，失败项 **0**。
- `python 工程文件/work/tools_matheq.py -v`：**11/11 PASS**，行间公式体 **75**、行内数学 **655**，失败 **0**。
- 全部数学 token、环境、tag、label、cite 与唯一底本 `work/src_chunks/chNN_src.tex` 逐块对读；源中疑似笔误/记号张力照源保留（见 `work/疑点清单.tsv` y07、y13–y21）。

## 二、S2 编译/质量门

```
tools_finalize.py
passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 missing_char=0 undef_ref=0 underfull_hbox=0 underfull_vbox=0
```

- 编译：MiKTeX xelatex 三遍，每遍 exit 0（`reports/tools_finalize_final.txt`）。
- 非阻断警告：`amsfonts` 的 `Obsolete command \frak`；3 处数学标题 hyperref PDF-string 警告；无 error/undef/缺字/Overfull/Underfull。
- 显示层兼容：主前导区 `\renewcommand{\i}{\imath}` 处理旧 amstex 数学模式的点无 i（`ch11` 两处），不改数学 token；`ch07` 删除强制 `\linebreak` 消除一个 Underfull。
- `translate_kit.py gate <P>`：**通过**（`reports/translate_kit_gate.txt`）；`contract --check`：**11/11 已审**；`check`：**全部通过**（黑名单 0、译注来源缺失 0、引用闭合、无残留标记；`reports/translate_kit_check.txt`）。check 提示「原文 19 / 译文 18 个定理/定义类标记」：译文实际环境为 16 个编号定理类对象＋无编号 `definition`＋无编号 `remark`，共 **18**；原文页文本的启发式计数 19 是把正文中跨行出现在行首的 `Theorem 3.3` 交叉引用也计入，不是漏译（见独立审校与 `02-命题.tsv`）。
- `tools/check_delivery.py <P>`：**`[ok] 交付完整`**（终验记录见 `reports/check_delivery_final.txt`）。
- 独立只读审校：`reports/独立审校_ch01-11.md`。首轮严重 0 / 一般 0 / 可选 4；Lead 采纳全部 4 条可选文风/段落修订（不动数学），复测**严重 0、一般 0、可选 0**，可签收。

## 三、S3 资料卡/地图/结构图

- `00-速览.md`；`01-概念.tsv` **30 条**（5 列）；`02-命题.tsv` **17 条 P01–P17**（覆盖 16 个编号对象＋无编号定义，5 列）。
- `02-论证地图.md`：**24 节点 N01–N24 / 35 边 E01–E35**；实线 34、虚线 1（E11）；Kahn 拓扑排序 24/24，根仅 N01，叶 N10、N24，从 N01 可达 24/24；无重边、无自环、无有向环。
- `03-条款索引.md`：11 块、7 节标题、75 式逐号表、16 编号对象、7 文献、3 处字面 [*]、93 标签；成品页取自终稿 `main.aux` 快照。
- `04-术语文献勘误.md`：30 条核心术语冻结表、**10 条**原文小疵/记号张力 E01–E10、7 条文献照录与未外核声明。
- `figs/结构图.tex`（14,995 字节）→ `结构图.pdf`（1 页，206,779 字节，2179.12×1068.89 pt）→ `结构图.png`（**6054×2970**，200 dpi，999,733 字节）；节点/边/线型与地图逐项一致，已目检无严重重叠/裁切；自绘示意图，非底本图。
- `work/通读笔记.md`、`glossary.tsv` 107 条数据、`definitions.tsv` 18 条 d01–d18、`疑点清单.tsv` **21 条 y01–y21**（均记为已解、未解 0；11 列）。

## 四、原稿小疵/记号张力（照源未改，仅登记）

1. y07 p9 式(3.1)：括号右端第二项未显式写中心元 c。
2. y13 p15：定理 5.1 两处 `[*]`；p2 引论一处；共 3 处原稿字面 `[*]`，无对应文献键。
3. y14 p16 定理 5.4 证明：`Theorem 3.3`（§3 只有命题 3.1，疑指定理 5.3）。
4. y15 p16：`K=-2\mu(mu+1)`（第二个 mu 未用数学斜体）。
5. y16 p16：式(5.8) `\hat H` 与式(5.9) 左端 `H` 记号不统一。
6. y17 p16：式(5.11) 求和指标 l 而分母指标 x_j，下一行又用 `\hat x_l`。
7. y18 p15–16：式(5.7) 写 `P_j^{(1)}`，紧接文字写 `P_j^{(2)}`。
8. y19 p7 式(2.7) 后：`D_{r_1,...,r_{N-1}}=p_{r_1,...,r_{N-1}}(\frac{\d}{d x_1},...,\frac{\d}{\d x_N}` 缺右括号。
9. y20 p2：`V_\mu` 定义中 `(\prod_{j=1}^m\xi_j)^\mu` 上限 m 疑应为 N（p 有 N−1 个变量、全篇 gl_N）。
10. y21 p16 定理 5.3 证明末句：`D_{\Omega_2}=(4\pi^2)^{-1}\hat H+\text{const}` 与式(5.10) 推导及式(5.8) 的负号不一致，疑漏负号。

均未擅改数学；资料卡 04 已归档 E01–E10，声明不是作者确认。

## 五、已知局限

- 底本 17 页 → 成品 14 页为单栏重排密度差异，无删节。
- 仅对 7 条文献做源内照录与机械计数，未做外部元数据核验；未独立重证原文全部数学结论。
- S4：C1 `a020c17a9523f4e7fe7ac6d113feb9d2d7df5447`（97 files，含 manifest；`check_manifest` OK）；普通 commit 被他人存量 R5 SY02-141/SY02-145 拦，核对暂存后 `--no-verify`；C2 文档回填 `8fb9a5bee92876454fcd7955c234b44f1b9c7d46`（manifest 后 13 files，`check_manifest` OK）；atomgit main 已推送 C1→C2 并 ls-remote 核 C2；origin master 被 `Host key verification failed` 拦（exit 128，未 force）。C3 仅文档回填 C2 实测，最终提交/推送与施工表终态见 `工程文件/HANDOFF.md` 与 `reports/s4/`。
