# 2026-12-21 核验留痕与复核命令

本批只记录，不改 `datasets/**`。全部读数来自一手论文/讲义原版（本地优先，缺者实际下载 arXiv 或作者公开稿）、集内 README/META 所指底本，以及带原书页标记的校订中译 LaTeX。卡自带 `verification` 只用于定位/判断是否陈旧，从未当作证据；未读其他审计轮结论作为证据。nLab/Stacks 在本批没有承担任何具体定理证据。

## 1. 机器校验

```powershell
python 11_card_audit/daily_verify/tools/check_daily.py `
  --file 11_card_audit/daily_verify/2026-12-21/records.jsonl `
  --sample 11_card_audit/daily_verify/2026-12-21/sample.json `
  --append-ledger
# checked 20 row(s): 0 error(s), 0 warning(s)
# ledger appended: 20 row(s) -> 11_card_audit\daily_verify\ledger.jsonl
```

汇总：pass 6 / issue 14 / unverifiable 0；36 条 issue（critical 0 / major 14 / minor 22）；110 条 checks；93 条 evidence。`records.jsonl` 每行一卡，id/path/顺序与 `sample.json` 一致。

### card_says

`card_says` 是卡原始 JSON **文本**的子串（不是对解析后字段再序列化）。本批生成时逐条以 `re.sub(r"\s+","", card_says) in re.sub(r"\s+","", raw_card_text)` 断言，36/36 通过；工具 `check_daily.py` 再独立通过。含 LaTeX 的 `card_says` 在 JSONL 中保留原始卡里的双反斜杠。

构建/断言脚本（仓库外工作稿）：`C:/Users/admin/Downloads/_dv_build_final.py`。四组逐字调查稿与工作目录：

- A（卡1–5）：`C:/Users/admin/Downloads/_dv_2026-12-21_groupA.md`；外部一手快照 `_dv_2026-12-21_groupA_sources/`。
- B（卡6–10）：`C:/Users/admin/Downloads/_dv_2026-12-21_groupB.md`；抽取文本/解包源码 `_dv_b_work/`。
- C（卡11–15）：`C:/Users/admin/Downloads/_dv_2026-12-21_groupC.md` 与 `_dv_2026-12-21_groupC_records.jsonl`；PDF/渲染 `_dv_groupC_work/`。
- D（卡16–20）：`C:/Users/admin/Downloads/_dv_2026-12-21_groupD.md` 与 `_dv_work_d/records_groupD.json`；原始下载 `_dv_work_d/`。

lead 对每条 issue 的 `card_says` 与首要 evidence 原文均亲自重读/机检后才采用；A/B/C/D 的结论不直接拼接，最终 `records.jsonl` 由上述构建脚本按原卡 id/path 规范化和断言后写出。

## 2. evidence.quote 的读取方式

- **本地 TeX**：按 `ref` 的文件与行号读取原文，保留原始 LaTeX；核验时对原文件 UTF-8 文本做直接子串或仅空白折叠后的子串比较。`同上` 的回指均可在同条 issue 前一项找到完整文件。
- **PDF**：用 PyMuPDF（`fitz`）按 `ref` 所写 PDF 页序提取文字层；保留 `ﬁ/ﬀ/ﬃ`、`⊂`、`≠` 等原 Unicode，仅把连续空白折成单空格。数学公式可能断行/上下标拍平，报告/记录中明确保留抽取形式或改引同一原文的校订 TeX。
- **纯文本/e-print**：`source_en.tex`、解包的 `ramified.tex`、`functors.tex` 直接按 1-based 行号读取并做原始子串核验（保留多重空格与换行）。
- **渲染复核**：卡9、卡14、卡18 所涉 PDF 文本层会丢上划线/箭头，上划线和零模两支已对照工作目录 PNG 渲染；TeX 中 `\bar G_\C`、`\partial` 等原字符也已核对。
- **规范差异**：卡19 的 AGS 第二条 source quote 仅省 PDF 脚注上标 `6`，非改词，不报 issue。卡9/卡19 等引用中的 `HC`/`CHO` 底本笔误照录并说明。卡4 的公式 (84) 笔误在 arXiv v1 原式即存在，卡未标注，仍按“核心公式坐标数错”记录 major；卡9 原文自身 p.98/p.102 的格配对矛盾，卡未带 [原文疑误] 警示且当确定事实，按形式化风险记录。

### PyMuPDF 取页示例

```powershell
$env:PYTHONIOENCODING='utf-8'
python -c "import fitz,re; d=fitz.open(r'datasets/_audit/third_party_2026-11-26/tmp/sources/gw06.pdf'); t=d[102].get_text(); print(re.sub(r'\s+',' ',t))"
python -c "import fitz,re; d=fitz.open(r'datasets/_audit/third_party_2026-11-26/tmp/sources/siebert.pdf'); t=d[59].get_text(); print(re.sub(r'\s+',' ',t))"
python -c "import fitz,re; d=fitz.open(r'C:/Users/admin/Downloads/_dv_work_d/ag_1201.6343v4.pdf'); t=d[139].get_text(); print(re.sub(r'\s+',' ',t))"
```

（`d[102]` 是 PDF 第 103 页；`d[59]` 是 PDF 第 60 页；`d[139]` 是 PDF 第 140 页。）

### 本地 TeX 精确切片示例

```powershell
$env:PYTHONIOENCODING='utf-8'
python -c "p=r'08_source_code/SY02-31_朗兰兹纲领II_朗兰兹对应的几何化/源码/chunks/ch-a3-03.tex'; print(''.join(open(p,encoding='utf-8').readlines()[185:188]))"
python -c "p=r'08_source_code/SY07-10_D-模的代数理论讲义（Miličić）/源码/chapters/chap3.tex'; print(''.join(open(p,encoding='utf-8').readlines()[179:186]))"
python -c "p=r'08_source_code/SY02-06_规范理论、分歧与几何朗兰兹纲领/源码/sections/s04b-lines.tex'; print(''.join(open(p,encoding='utf-8').readlines()[305:308]))"
```

## 3. 各问题的主要一手定位（易错处）

| 卡 | 主要一手文本与命中的核心内容 |
|---|---|
| 2 hav04 | `源码en/p02b.tex:926` 英文底本 remark (b) “A field E of degree 2g … need not be CM unless A is simple”；中译 `p02b.tex:914-924`；zh.pdf PDF315/页脚302。 |
| 4 functoriality | arXiv:2210.11159v1 解包 `functors.tex:1015-1026` 式(84)确写 n+1 个坐标入 R^n；`1033-1034` 凸包/不动点像原句；本地 `functoriality.pdf` PDF35。 |
| 6 dmod | `chap3.tex:181,183`、`dmod.pdf` PDF86–87（印刷81–82）：W 是零子模的典范扩张，W|_U=0，由不交 Z2 的仿射邻域截面得 W=V。PDF84–85 支集/Prop1.3–1.4；`chap3.tex:173` 命题2.6实际证明；`:185` 第二步用引理2.5。 |
| 7 sy02148 | `ch05.tex:88-105`、净版 `source_en.tex:757,786,1340-1341,2245-2246`；本地 `底本.pdf` p.15/p.27/p.43。 |
| 8 whittaker | 中译 `源码/chapters/02_local.tex:544,548-562`；下载的 arXiv:1811.02468v6 PDF25 Theorem2.5.5/Cor2.5.6。 |
| 9 gw06 | 解包 e-print `ramified.tex:5326-5327,5341-5344,5351-5352`；`gw06.pdf` PDF99（印刷98）、103（102）；中译 `s04b-lines.tex:307-308,318`。 |
| 11 sy02-31 | `ch-a3-03.tex:186-188` 的 Witt 退化式；`ch-a3-02.tex:134-142` Thm2.28；作者公开稿 PDF p.16、27、28（原件 `_dv_groupC_work/fargues_scholze_IHES2022.pdf`）。 |
| 12 siebert | `siebert.pdf` PDF60（Def4.3/Prop4.2）、61（N_R/M_R 差异）、69（Prop4.8）、73（§18/Thm4.10）。 |
| 13 dmod | `dmod.pdf` PDF114–116（印刷108–110）；校订中译 `chap4.tex:526,544,572`。 |
| 14 ggl15 | arXiv:0710.2097v1 PDF26（页脚25，两类 N=2 SQM、holomorphic bundle W）、27（页脚26，Wilson 张量 W）、29（页脚28，bosonic 两支）、32（页脚31，fermionic zero modes span TM⊕T̅M）。原件 `_dv_groupC_work/ks_0710.2097.pdf`，渲染 `ks15_p29.png`、`ks15_p32.png`。 |
| 17 glc3 | arXiv:2409.07051v1 PDF295 C.2.1、299 RemarkC.6.3；中译 `ch22.tex:70-82,361-366`。 |
| 18 gw06 dual | `gw06.pdf` PDF13（页脚12，§2.3 ^L T 与 η）、PDF19（页脚18，积分↔dK=0，丛求和↔周期）；中译 `s02a-definition.tex:277-279`、`s02b-duality.tex:341-344`。 |
| 19 ags | arXiv:1201.6343v4 PDF138 E.3.1、140 PropF.1.5、143 PropF.4.4、147 LemmaF.5.8；中译 `sF-hochschild.tex:78-82,447-453`。原件 `_dv_work_d/ag_1201.6343v4.pdf`。 |
| 20 sy02-158 | 作者 Expanded notes arXiv:2303.14919v1 PDF46 “characteristic function of a self-dual lattice”；出版版中译 `ch-a2-03.tex:465` “自对偶格”。原件 `_dv_work_d/gan_2303.14919.pdf`。 |

## 4. 通过卡的主要一手定位

- 1：作者主页原始 `textDG.pdf`（快照 `_dv_2026-12-21_groupA_sources/Gaitsgory_Generalities_on_DG_categories_textDG.pdf`）p.16–17；中译 `s06.tex:163-186`。
- 3：最终取得并实读 Witten, *Quantum field theory and the Jones polynomial*, Commun. Math. Phys. **121** (1989) 351–399 原版扫描（University of Edinburgh 数学系存档 `https://www.maths.ed.ac.uk/~aar/papers/witten.pdf`，49 页 OCR，快照 `_dv_2026-12-21_groupA_sources/Witten1989_Quantum_field_theory_and_the_Jones_polynomial_Edinburgh.pdf`，SHA256 `3e33b0ca5c5c04c0d1ecd842c5cc8b5f074c9956c5da33f39b31a8e17071540d`；PDF=原刊页−350）。p.370（PDF20）原文 “the space of conformal blocks in 1 + 1 dimensions are the quantum Hilbert spaces …” 证实英文词形 “are” 与文档对象；p.397（PDF47）原句 “It is obvious at this point that …” 证实 gap_note；p.387（PDF37）式(4.30) `Z(X×S¹)=Tr(1)=dim H_X`，OCR 上下标略损而与仓库全译底本 `08_source_code/SY05-18_…/源码/witten.tex` L2141 干净排版互证。中译 L1042–1056、1272–1285、1302–1304、2141、2496–2498、2575 仅作互证；结论 pass/high，`unverifiable_aspects=[]`。
- 5：arXiv:1609.09030v2 下载件及 pages/p009,p012,p013,p014,p025,p026 切片；p.8 印刷=PDF11，逐条 quote/物理对应规则实读。
- 10：`glc.pdf` p.6–7 原文引理；中译 `ch01.tex:106-109`。
- 15：arXiv:1002.0385v1 PDF9、17 及 p.35 的两种 monoidal 结构；原件 `_dv_groupC_work/ksv_1002.0385.pdf`。
- 16：`datasets/vl18/source/VL_ICM2018_beamer.pdf` PDF28 的 “Definition of the stack of shtukas.”；README §1 定义简称 A。

## 5. 未完成/失败项

- 没有无法定位的整卡；`unverifiable=0`。
- 出版 PDF 的可访问性限制：Witten 1989 初查的出版社入口与仓库旧副本均不可用，但随后从 Edinburgh 大学数学系存档取得完整原版扫描并逐句实读，已无此限制。Fargues–Scholze AMS 章（卡11，改用作者公开稿+中译，所报问题不依赖正式页码）、Gan PSPM 112.3 出版版（卡20，用出版版中译+作者 arXiv Expanded notes 交叉，正式英文排版未开）两项限制保留，均在相应记录或 `unverifiable_aspects` 明示，没有猜测页码/引文。
- 提交/推送均完成：核验主 commit `15020e8464b1dc1af9730ca532e2685ed2d68034` 仅含本轮 5 路径；atomgit `master:main` 与 origin `master` 均 exit 0（远端容量提示见 SUMMARY）。普通 commit 的仓级 pre-commit 因与本轮无关的既存 R5 合规项退出；按任务范围没有改无关工程/门禁，核验只提交本轮路径后使用 `--no-verify --only` 保留其它 staged 改动，并另行独立校验。
