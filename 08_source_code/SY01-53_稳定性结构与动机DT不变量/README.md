# SY01-53《稳定性结构、动机 Donaldson–Thomas 不变量与丛变换》中文翻译工程

> 底本：Maxim Kontsevich, Yan Soibelman, *Stability structures, motivic Donaldson-Thomas invariants and cluster transformations*（arXiv:0811.2435，148 页）。
> 本库按 `COMPLIANCE.md` 不收录原文 PDF；只收录中文翻译 LaTeX 源码、工程文件、资料卡与书目信息。

## 一句话

数学侧支柱：在分次李代数上公理化 Bridgeland 稳定性条件，引入 ind-可构造范畴上的稳定性结构，由此定义动机 Donaldson–Thomas 不变量并证明其壁交叉公式与整性猜想，与丛变换相联系。是 GMN 壁交叉公式的数学基础。

## 目录

| 路径 | 内容 |
|---|---|
| `源码/main.tex` | 主文件（XeLaTeX + ctexart，三遍编译） |
| `源码/preamble.tex` | 版式、定理环境与数学宏 |
| `源码/chunks/` | ch01–ch03 分块译文 |
| `源码/figs/` | 2 张（p.38 插图；p.14 F_k(t) 公式原图） |
| `工程文件/BRIEF.md` | 工程简报 |
| `工程文件/STYLE_GUIDE.md` | 文体与术语约定 |
| `工程文件/work/` | 术语表、译注/疑点记录、验收记录 |
| `资料卡/` | 速览、概念表、命题表、论证链 |

## 完成度

§1–3 全译（37 页，含 §2.1–2.9、§3.1–3.4）；**§4–8（动机函数、定向数据、动机 DT 不变量、拟经典极限、丛变换）未译**。§1.4 的 F_k(t) 公式以原图嵌入，待录入 LaTeX。

## 编译（本地验证用；成品 PDF 不入库）

```bash
cd 源码
xelatex main.tex && xelatex main.tex && xelatex main.tex
```

## 权利

底本为 arXiv 预印本，著作权归原作者。本工程中文翻译源码、笔记与资料卡为学术研读用派生材料；
权利人通知即撤下。见 `版权与署名.md` 与仓库 `COMPLIANCE.md`。
