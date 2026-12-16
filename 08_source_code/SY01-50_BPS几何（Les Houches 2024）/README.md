# SY01-50 BPS 几何（中译注本）

Andrew Neitzke（Yale University）在 Les Houches 2024 暑期学校所作系列讲座
*BPS geometry* 的中文译本：四讲分别讲 BPS 态与 Coulomb 分支、BPS 指数、穿墙公式、
线缺陷代数／UV-IR 映射与扭量空间。公式逐条重排，编号照底本；手绘示意图从 300 dpi 渲染页裁切，不重绘。

- 底本：Andrew Neitzke, *BPS geometry*，preliminary notes，18 页 PDF（letter，612×792 pt），2024-08-16；
  来源 `https://houches24.github.io/notes/Neitzke.pdf`，本机留档 `_neitzke/neitzke-notes/exports_houches/Neitzke_BPS_geometry.pdf`，底本不入库。
- 成品：`成品/SY01-50_BPS几何（中译注本）.pdf`，A4（595.28×841.89 pt），19 页。
- 成品 PDF 页序：封面 1 页（PDF 1）＋印刷页 1–18（PDF 2–19）；**印刷页 ＝ PDF 页码 − 1**。
- 编译：XeLaTeX ＋ ctex（`fontset=windows`），`kit/build.sh main.tex` 连跑三遍；
  当前日志 0 error／0 Overfull／0 Underfull／0 Missing character／0 undefined。

## 体例
- 按「讲」分块，块界以底本实际版式为准：ch01 收到底本 p5 顶部，ch02 自 p5「2. Lecture 2」起，ch03 收到底本 p12 中部「4. Lecture 4」标题前，ch04 自该标题起（p12 上半仍属第 3 讲）。
- 公式全部 LaTeX 重排；编号照底本，用 `\tag` 强制；不编号的行间公式用 `\[ … \]`。
- 插图 6 张（fig1_1、fig1_2、fig3_1–fig3_4），从底本 300 dpi 渲染页裁切、去白边，原图无图注故译文不加图注；不重绘交换图。
- 作者脚注全部照译，共 9 条，与底本 9 条一一对应；ch03 的「field→algebra」译者按已改随文，不占脚注号。
- 作者预印稿的方括号编辑占位（`[fig]`、`[insert a figure here]`、`[review]` 等）以橙色「原注」或【】保留，不当作漏译的插图。
- 术语以 `工程文件/work/glossary.tsv` 为准（100 条 ＝ kit 表 44 条 ＋ 本卷新增 56 条）。

## 结构与数量
| 项 | 数 |
|---|---:|
| 讲 | 4 |
| 小节 | 18（§1.1–1.6、§2.1–2.3、§3.1–3.3、§4.1–4.6）＋参考文献 |
| 编号公式 | 2（(3.1)(3.2)） |
| 未编号行间公式 | 56（ch01 10、ch02 22、ch03 9、ch04 15） |
| 编号陈述 | 19（全为 `example`：例 1.1–1.10、2.1–2.2、3.1–3.3、4.1–4.4） |
| 插图 | 6（第 1 讲 2、第 3 讲 4；第 2、4 讲 0） |
| 脚注 | 9 |
| 参考文献 | 12 |
| 疑点 | 33（已改 8、待裁定 3、照译未改 22） |

## 目录结构

```
源码/
  main.tex            封面、目录、正文入口
  preamble.tex        版式与记号（ctex、amsthm、共享计数器）
  sections/
    00_front.tex      封面与译者说明
    ch01.tex          第 1 讲：BPS 态与 Coulomb 分支（10 例、2 图、4 脚注）
    ch02.tex          第 2 讲：BPS 态与 BPS 指数（2 例、3 脚注）
    ch03.tex          第 3 讲：评注、穿墙与穿墙公式（3 例、4 图、1 脚注、(3.1)(3.2)）
    ch04.tex          第 4 讲：线缺陷、UV-IR 映射与扭量空间（4 例、1 脚注、12 条文献）
  figures/            fig1_1、fig1_2、fig3_1–fig3_4（6 张）
  main.pdf            编译产物，19 页
成品/
  SY01-50_BPS几何（中译注本）.pdf
  预览/               预览图
资料卡/
  00-速览.md          书目、一句话、五条核心结论、四讲结构、与其他卷的关系
  01-概念.tsv         22 条概念
  02-命题.tsv         19 条编号陈述（全为例）
  03-条款索引.md      按讲与节的关键条款索引
  04-术语文献勘误.md  术语取舍、先读文献、底本勘误
工程文件/
  BRIEF.md            工程简报（含切分修订）
  work/
    01_通读笔记.md    论证地图、四讲主线、三条读法、十处易错
    02_疑点清单.md    33 条疑点（含处置与依据）
    03_分块与编号对账.md  页锚、公式/陈述/插图/脚注/文献对账
    glossary.tsv      100 条术语
    reports/          ch01.md–ch04.md 四份施工报告
```

## 构建

```bash
cd "/d/C-Offload/Users/admin/Downloads/_audit/mathtranslate/08_source_code/SY01-50_BPS几何（Les Houches 2024）/源码"
bash /d/C-Offload/Users/admin/Downloads/_neitzke/kit/build.sh main.tex
```

`build.sh` 连跑三遍 XeLaTeX，中文依赖 ctex 的 `fontset=windows`；随后核对 `main.log` 中的
error、Overfull、Underfull、Missing character、undefined，并打印页数与纸张尺寸。
当前 `main.pdf` 为 19 页 A4，上述计数均为 0。

## 已知问题

本卷共 **33 条**疑点，逐条核对表见 [`工程文件/work/02_疑点清单.md`](工程文件/work/02_疑点清单.md)；
编号与页码以 `main.pdf`、`main.aux`、`main.toc` 与四份报告实测为准，详见
[`工程文件/work/03_分块与编号对账.md`](工程文件/work/03_分块与编号对账.md)。最该先注意的六条：

- **Q-32（待补）**：底本 p9 顶部在「3. Lecture 3」之前的三行（「One way to explore…」与 `[show animations at this point]`）现译文未收；ch02 止于 p8 末、ch03 自标题起。其余 32 条不涉漏页。
- **Q-07**：底本 p8 的 $M\ge\operatorname{Re}(\mathrm{e}^{\mathrm{i}\vartheta})Z$ 缺负号且括号位置有误，应为 $M\ge-\operatorname{Re}(\mathrm{e}^{\mathrm{i}\vartheta}Z)$；译文照印本转录。
- **Q-08**：同一超对称代数在底本 p5–p7 交替作 $\mathcal{S}$ 与 $\mathcal{A}$，译文分别照排，未统一。
- **Q-15／Q-27**：底本 p11 的 field 实为 algebra，译文改作「代数」并加随文译者按；原脚注改随文后全卷脚注仍为 9 条，与底本一致。
- **Q-23**：`[fig]`、`[insert a figure here]`、`[review]`、`[explain …]` 等为作者预印稿占位，照录不作插图。
- **Q-33**：`main.aux` 只有 7 条节标签（`sec:4`、`sec:4.1`–`4.6`），不含 19 条例编号；例编号由共享计数器、`main.toc` 节号与 PDF 文本层互证，均与底本同号。
