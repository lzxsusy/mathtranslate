# SY02-159《自守表示导论》中文翻译工程

> 底本：Jayce R. Getz, *An Introduction to Automorphic Representations*（课程讲义，2015 年 PDF，89 页）。
> 本库按 `COMPLIANCE.md` 不收录原文 PDF；只收录中文翻译 LaTeX 源码、工程文件、资料卡与书目信息。

## 一句话

Getz 的自守表示课程讲义，从阿代尔环与约化代数群出发，依次讲自守表示的定义、Hecke 代数与 (g,K)-模、
Flath 因子分解、Satake 同构与 Langlands 函子性，最后讲到简单（相对）迹公式、区分与局部对称空间上同调。

## 目录

| 路径 | 内容 |
|---|---|
| `源码/main.tex` | 中文翻译 LaTeX 主文件（XeLaTeX，ctexbook） |
| `源码/preamble.tex` | 版式、页锚 `\ysrc{印刷页}`、定理环境与数学宏 |
| `源码/front/translator.tex` | 译注说明 |
| `源码/front/intro.tex` | 引言（lead 样板） |
| `源码/chunks/ch01.tex` … `ch10.tex` | 10 个分块译文（p.3–89） |
| `工程文件/BRIEF.md` | 工程简报 |
| `工程文件/STYLE_GUIDE.md` | 文体与术语约定 |
| `工程文件/work/` | 通读笔记、疑点清单、术语表、施工须知、交接卡、验收报告 |
| `资料卡/` | 叙述体五件套（速览、概念、命题、论证链、术语文献勘误） |

## 页锚与编号

- 印刷页 = PDF 页（p.1 扉页/目录，p.3 Introduction，p.86–89 参考文献）。
- 定理、定义、引理、命题、推论、例、注、断言编号沿用底本；节号自动生成，与底本 1–15 节一致。

## 编译（本地验证用；成品 PDF 不入库）

```bash
cd 源码
xelatex main.tex
xelatex main.tex
xelatex main.tex
```

## 权利

底本为未出版课程讲义，著作权归原作者 Jayce R. Getz。本工程中文翻译源码、笔记与资料卡为学术研读用派生材料；
权利人通知即撤下。见 `版权与署名.md` 与仓库 `COMPLIANCE.md`。
