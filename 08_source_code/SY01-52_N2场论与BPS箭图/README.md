# SY01-52《N=2 量子场论及其 BPS 箭图》中文翻译工程

> 底本：Murad Alim, Sergio Cecotti, Clay Córdova, Sam Espahbodi, Ashwin Rastogi, Cumrun Vafa, *N=2 Quantum Field Theories and Their BPS Quivers*（arXiv:1112.3984，93 页）。
> 本库按 `COMPLIANCE.md` 不收录原文 PDF；只收录中文翻译 LaTeX 源码、工程文件、资料卡与书目信息。

## 一句话

BPS 箭图纲领的奠基论文：用箭图量子力学描述 4d N=2 理论的精确 BPS 谱，箭图变异（Seiberg 对偶的一维版本）对应不同腔中的等价描述，由此给出计算谱的变异法（mutation method）。

## 目录

| 路径 | 内容 |
|---|---|
| `源码/main.tex` | 主文件（XeLaTeX + ctexart，三遍编译） |
| `源码/preamble.tex` | 版式、定理环境与数学宏 |
| `源码/chunks/` | ch01–ch06 分块译文 |
| `源码/figs/` | 17 个箭图/变异序列 TikZ 重绘 + 图 5（中心荷平面） |
| `工程文件/BRIEF.md` | 工程简报 |
| `工程文件/STYLE_GUIDE.md` | 文体与术语约定 |
| `工程文件/work/` | 术语表、译注/疑点记录、验收记录 |
| `资料卡/` | 速览、概念表、命题表、论证链 |

## 完成度

§1–4 全译（36 页）；**§5（SU(N) 理论）、§6（Gaiotto 型理论）为骨架待续译**。9 处原文笔误以译注标注。

## 编译（本地验证用；成品 PDF 不入库）

```bash
cd 源码
xelatex main.tex && xelatex main.tex && xelatex main.tex
```

## 权利

底本为 arXiv 预印本，著作权归原作者。本工程中文翻译源码、笔记与资料卡为学术研读用派生材料；
权利人通知即撤下。见 `版权与署名.md` 与仓库 `COMPLIANCE.md`。
