# SY02-89 施工简报（BRIEF）

## 一、原文表

| 项 | 内容 |
| --- | --- |
| 项目号 | SY02-89 |
| 中文题名 | Beilinson–Drinfeld Grassmann 簇上的 Langlands 对偶 |
| 原文题名 | *Langlands duality on the Beilinson–Drinfeld Grassmannian* |
| 作者 | Justin Campbell, Sam Raskin |
| 底本 | arXiv:2310.19734v2，95 页 |
| 底本 PDF | `source/2310.19734v2.pdf`（872,751 字节；不入库） |
| TeX 源 | `source/satake.tex`（arXiv e-print，3,692 行）+ `satake.bbl` |
| 主题 | 几何 Langlands / 因子化范畴 / 导出 Satake / BD Grassmann 簇 |
| 成品 | `成品/SY02-89_BD-Grassmannian上的Langlands对偶.pdf` |
| 资料卡 | `资料卡/00-速览.md` 等五件套 |

## 二、施工方式

1. **底本用 TeX 源，不重敲公式**。`source/satake.tex` → `tools_split.py` 按节切 18 块（`源码/源文/chNN.tex` 只读备份、`源码/chunks/chNN.tex` 工作副本），`tools_build_main.py` 拼 `源码/main.tex`。
2. **分块翻译、就地改散文**：每个子代理只改英文散文；`$...$`、`$$...$$`、`\[...\]`、数学环境、`\label/\ref/\eqref/\cite`、`\begin/\end`、`%` 注释一律不动。段落数与结构行序不变，每块 2–3 个 `\zhnote{}`。
3. **接口前置**：`工程文件/work/contracts/chNN.md` 先写清每块的断言、定义、记号、前提、公式清单、不做的内容、下游接口，`状态: 已审` 才动笔。
4. **结构校验**：`tools_verify.py chNN` 对比原文备份与译文的段落数、`\begin/\end`、`$` 数、label/ref/cite 数，必须 PASS。
5. **编译**：`tools_build_main.py` + xelatex 三遍（`tools_finalize.py`），要求 0 error / 0 Overfull / 0 Missing character。
6. **闸门**：`translate_kit.py gate` 必须「✓ 通过」；`check` 只允许「路线偏离」已知假阳性并书面说明。

## 三、分块表（块 id ↔ TeX 行 ↔ PDF 页）

| 块 | TeX 行 | PDF 页 | 节 | 主题 |
| --- | --- | --- | --- | --- |
| ch01 | 247–557 | 1–3 | §1.1–1.4 | 引言、球面情形、主定理路线 |
| ch02 | 558–791 | 4–6 | §1.5–1.8 | 手征设定、抛物启发、记号、致谢 |
| ch03 | 792–925 | 7–9 | §2.1–2.3 | 诱导晶体、张量 t-结构、相容 t-结构 |
| ch04 | 926–1071 | 10–13 | §2.4–2.5 | 几乎紧生成、函子性重整化 |
| ch05 | 1072–1278 | 14–19 | §2.6–2.9 | 范畴晶体、几乎 ULA、开闭基变换 |
| ch06 | 1279–1441 | 20–24 | §3.1–3.5 | Ran 空间、因子化范畴、组合表示、重整化 |
| ch07 | 1442–1700 | 25–32 | §3.6–3.18 | 对偶、交换因子化代数、因子化模、手征包络 |
| ch08 | 1701–1823 | 33–36 | §4.1–4.3 | 表示作为因子化范畴、t-结构、交换模 |
| ch09 | 1824–1994 | 37–41 | §4.4–4.6 | 心、局部无环判据、真空模 |
| ch10 | 1995–2150 | 42–47 | §4.7–4.10 | 对称代数、滤过、有限表示、定理收尾 |
| ch11 | 2151–2395 | 48–54 | §5 | 谱 Hecke 范畴、Υ(n_P) |
| ch12 | 2396–2572 | 55–59 | §6.1–6.6 | 标准扭、球面 Hecke 叠、Whittaker、主定理 |
| ch13 | 2573–2823 | 60–67 | §6.7–6.12 | 半无限 Whittaker、可及性、抛物 Satake |
| ch14 | 2824–2971 | 68–73 | §7 | 环面情形、局部几何类域论 |
| ch15 | 2972–3153 | 74–78 | §8.1–8.6 | Lie-! 余代数、余模、Koszul、Hopf |
| ch16 | 3154–3351 | 79–84 | §8.7–8.10 | 局部系统形变、Rep(P)-模、定点 |
| ch17 | 3352–3488 | 85–88 | §9 | P=G 的等价证明 |
| ch18 | 3489–3644 | 89–93 | §10 | 真抛物子群情形 |

参考文献：`satake.bbl` 直接 `\input`，不译条目；参考文献页 p94–95。

## 四、完稿对账清单

- [ ] 18 块全部译完，`tools_verify.py` 全 PASS
- [ ] `translate_kit.py gate` 输出「✓ 通过」
- [ ] `translate_kit.py check` 清零（或仅「路线偏离」假阳性并写明）
- [ ] xelatex 三遍：0 error、0 Overfull、0 Missing character
- [ ] 成品页数、字节、sha256 前 16 位记入 `工程文件/HANDOFF.md`
- [ ] 术语表 ≥30 条、定义 ≥5 条、疑点「未解」= 0
- [ ] 每块 `\zhnote` 2–3 个，全部含 `[来源：原文 §x pN]` 或 `[译者按：...]`
- [ ] 资料卡五件套齐备（00-速览、01-概念 ≥20、02-命题 ≥25、03-条款索引、04-术语文献勘误）
- [ ] `03_translations_meta/SY02-89/投稿信息.md` 按 SY02-86 体例
- [ ] 未完成项逐条写进 HANDOFF，不虚报

## 五、已知坑（SY02-87 踩过，照做）

1. ctex 必须 `\usepackage[fontset=fandol,scheme=chinese]{ctex}`；否则字体缺失。
2. 作者前导区里 `\textup{...}` 在 `\xymatrix` 单元格会让 xy 崩（`! Missing { inserted ... \__kernel_tl_set:Nx`）→ 拼前导区时把 `\textup{` 全局换成 `\mathrm{`（只改前导区）。
3. `\begin{abstract}` 里不许出现 `$...$`（9pt 下 `\mathbb`/`\check` 家族缺失报 `! \textfont 6 is undefined`）→ 摘要用纯中文散文。
4. amsart 封面/页眉英文：`\begin{document}` 后重定义 `\uppercasenonmath`、`\contentsname`、`\abstractname`、`\refname`、`\@setdate`。
5. 中英混排断行：`\setlength{\emergencystretch}{3em}\tolerance=5000`。
6. `\footnotesize` 下自定义重音宏可能丢脚本字体家族，译文里少用。
7. `satake.bbl` 实际在 `source/`，拼装时复制到 `源码/satake.bbl` 再 `\input`；否则参考文献空白。
8. ctex 的 1.3 行距会使成品页数与原文不同；本工程实测成品 106 页（原文 95 页），属正常。
9. 首轮试编有 3 条 Overfull（8.38pt / 4.54pt / 18.71pt，pass3.log 第 365/692/777 行），译完后逐条用 `\sloppy`、断行点或 `\mbox` 修掉。
10. 原 TeX 的 `\mod` 被重定义为 `\mathendash\mathsf{mod}`；译文不要动宏定义。
11. 子代理只改 `源码/chunks/chNN.tex`；原文备份在 `工程文件/work/backup/`，禁止改备份。

## 六、风险与说明

- 底本有完整 TeX 源，**不存在**「公式由 PDF 文本层转录」的风险。
- 译文是中文演绎作品，底本权利归原作者；成品走 Release 外链，PDF 不随仓托管。
- §10 对 proper parabolic 的证明依赖 Færgeman–Hayash 的在研工作（原文 Remark 1.6.1），译文照译并加译注说明条件性，不补写证明。
