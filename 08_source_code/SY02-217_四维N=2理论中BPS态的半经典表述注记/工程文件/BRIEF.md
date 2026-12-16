# BRIEF — 四维 $N=2$ 理论中 BPS 态的半经典表述札记（中译注本）

## 一、任务

把 T. Daniel Brennan 与 Gregory W. Moore 的 *A Note On The Semiclassical Formulation Of BPS
States In Four-Dimensional N=2 Theories*（arXiv:1610.00697v1，22 页）**完整**译成中文，按「数译」工程体例
交付可编译的 LaTeX 源码与可阅读的 PDF；公式逐条回页图核对，编号与原文一一对应。

## 二、底本

| 项 | 内容 |
|---|---|
| 作者 | T. Daniel Brennan、Gregory W. Moore（Rutgers 大学 NHETC 与物理与天文系） |
| 标题 | A Note On The Semiclassical Formulation Of BPS States In Four-Dimensional N=2 Theories |
| 出处 | arXiv:1610.00697v1 [hep-th]，2016 年 10 月 3 日（正文署 2016 年 10 月 4 日） |
| 篇幅 | PDF 22 页 = 封面 1 + 目录 1 + 印刷页 1–21 |
| 编号公式 | 71 条：(2.1)–(2.10)、(3.1)–(3.9)、(4.1)、(5.1)–(5.25)、(A.1)–(A.7)、(B.1)–(B.19) |
| 脚注 | 9 条（原注 1–9） |
| 插图 | 1 幅（图 1，D-膜构型示意，印刷页 8） |
| 参考文献 | 30 条 |
| 文本层 | PDF 自带文字层；但抽取会打乱上下标与分式，故**全部公式均回页图核对**（150 dpi 渲染 + 逐页目视） |

## 三、体例（照 `01_译注工程/Ben-Zvi_…/BRIEF.md` 与 `STYLE_GUIDE.md`）

1. **逐段移译，不做意译压缩、不删段**。宁可译得笨，不可漏。段落对照见 `校对记录/段落对照表.md`。
2. **术语先冻结**：动笔前先立 `校对记录/术语表.tsv`（88 条），全文严格一致；首次出现写「中文（English）」，
   之后只用中文。人名、群名、定理名（Nambu、Hecke、't Hooft–Wilson、Seiberg–Witten、Chebyshev、
   Bogomolnyi、Borel、Deck、Fredholm 等）与 class S、Darboux、vev 一律保留原文。
3. **正文只放译文**。译者补白一律入脚注，以「译注｜」起首；作者原注以「原注｜」起首，两者不混。
4. 每条解释性译注末尾标来源等级：**A** 原始文献／作者他文；**B** 权威综述、nLab、教材；**I** 译者推断。
   **黑名单不看不引**：知乎、百度百科、CSDN、简书、公众号、B 站、个人博客。
5. 公式环境统一 `equation` / `align`，**禁用 `eqnarray`**；原文编号用 `\tag{2.1}` 形式的 `\tag` 原样保留。
6. 图 1 用 TikZ 按原图几何重绘（图注中注明「译者按：重绘」）。
7. 参考文献 [1]–[30] 全部保留、按原序照排，标题不译；只修 PDF 抽取造成的连字断行（如 `diﬀ` → `diff`、
   `ﬁ` → `fi`），并去掉 arXiv 侧栏戳记造成的断行。

## 四、分工与产出

本工程由单一译者（子代理 `trans-bm1610`）独立完成：通读定术语 → 逐节译 → 统一编译 → 逐条自检。

| 目录 | 内容 |
|---|---|
| `原文/1610.00697v1.pdf` | 底本 PDF 副本 |
| `原文/EN.txt` | 底本文字层抽取（照抄，供对照，未作任何修改） |
| `源码/main.tex` | xelatex 主文件，`ctexart` 11pt + amsmath + tikz + fancyhdr |
| `源码/chapters/` | 按节拆分：ch00_abstract、ch01_intro、ch02_statement、ch03_bundles、ch04_sen、ch05_indices、ch06_appA、ch07_appB、ch08_refs |
| `校对记录/术语表.tsv` | 88 条中英对照 + 首见位置 |
| `校对记录/段落对照表.md` | 22 个 PDF 页逐页 + 逐段对照 |
| `校对记录/遗漏清单.md` | 图/表/公式落地情况 + 与原文的已知差异 |
| `校对记录/自检报告.md` | 六项自检逐条打勾 |
| `成品/Moore_Brennan_1610_中译.pdf` | 20 页成品 |

## 五、编译

```
cd 源码
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex     % 第二遍出目录与书签
```

本机 MiKTeX 26.5 / XeTeX 4.18 实测：**零 error、零 overfull**（`main.log` 中无 `!` 开头行）。

## 六、完成度自述

| 项 | 状态 |
|---|---|
| 原文正文（§1–§5.1、附录 A、附录 B） | **100% 译出**，无删节、无「略」 |
| 封面摘要、致谢 | 译出 |
| 目录 | 中译自建（对应原文 Contents） |
| 编号公式 71 条 | 全部落地、编号一致 |
| 原注 9 条 | 全部落地（`原注｜`） |
| 译注 | 17 条（`译注｜`）：A 级 11 条、B 级 1 条、A+B 1 条、A+I 1 条、I 级 2 条；另在图注中有一处「译者按」说明重绘。其中第 18 号脚注指出 (5.18) 首项二项式的排印错（原文 $\binom{N_c+1}{m}$ 应为 $\binom{N_c+m}{m}$），正文按原文原样保留 |
| 图 1 | TikZ 重绘，无遗漏 |
| 参考文献 30 条 | 全部保留 |
| 已知未落地项 | 仅封面页的 arXiv 侧栏戳记与 JHEP 页眉装饰（非内容），见 `遗漏清单.md` §三 |
| 自检六项 | 全部通过，见 `自检报告.md` |
