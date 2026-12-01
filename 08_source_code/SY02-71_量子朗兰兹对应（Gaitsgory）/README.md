# SY02-71 · 量子朗兰兹对应（Gaitsgory 2007）译注本

## 一、这是什么

D. Gaitsgory 2007 年 11 月 13 日的未刊笔记 *Quantum Langlands Correspondence*（11 页，无 arXiv 编号、无正式发表）的中文译注本，附导读与译者说明，XeLaTeX 编译，成品 19 页。

- 底本：*Quantum Langlands Correspondence*, D. Gaitsgory, unpublished notes, 2007-11-13, 11 pages.
- 成品：`deliverable/SY02-71_量子朗兰兹对应_译注本.pdf`（19 页）。
- 编号理由：`08_source_code/` 中 SY02-01…70 已占用，SY02-71 为下一个空号；主题域沿用 SY02（几何朗兰兹语料）。

## 二、开工前的查重结论

1. **仓库里没有这份笔记**：以标题 `Quantum Langlands Correspondence`、作者 `Gaitsgory` 在 `03_translations_meta/_PDF清单.tsv`、`GL-INDEX.md`、`08_source_code/` 全量检索，只命中 Kapustin 的 *A Note on Quantum Geometric Langlands Duality…*（SY02-57，arXiv:0811.3264，物理侧的量子几何朗兰兹）与 Gaitsgory 本人的其他篇目（`arXiv:1105.4857` 归纳凝聚层 = SY08-05、`arXiv:1111.2087` 晶体与 D-模 = SY02-12），都不是本篇。
2. **它是一份"清单式"的纲领文献**：把局部量子朗兰兹对应写成一个由若干条公理刻画出来的 2-函子 $\Psi^{c,-1/c}_{G\to\check G}$，再整体化到曲线 $X$ 上，最后取 $c=0$ 与 $c=\infty$ 两个极限，退化为已知的、以及若干条待证的经典几何朗兰兹陈述。
3. **与 SY02-57 的关系**：Kapustin 那篇讲这个对应在四维 $\mathcal N=4$ 超对称规范理论中的物理来源与 $\Omega$-形变；Gaitsgory 这份笔记讲它在几何表示论里"应当是什么"。两篇题目几乎同名，指向同一族猜想的两侧，**建议对照阅读**。

## 三、为什么这样组织

- **一片一页段，按底本 $\S$ 切**：底本共 6 节，故切成 6 片（`ch-a1-01`…`ch-a6-01`）。底本的节号 1–6 直接用作译本的正文章标题，编号与底本严格一致。
- **底本编号全保留**：段落号 1.1–1.8、2.1–2.14、3.1–3.17、4.1–4.10、5.1–5.9、6.1–6.4，猜想/定理一律用手写编号（猜想 2.10、定理 2.13、猜想 3.2、3.10、3.11、3.13、3.17、4.2、4.5、4.7、4.10、5.3、5.4、5.7、5.8、6.2、6.4），公式编号 (1)–(13) 与底本一一对应。读者可以拿译本直接对着原文读，不会因为编号错位而找不到地方。
- **页锚**：底本只有 11 页，译本正文的切口侧页边印浅色方括号数字 `[n]`，表示该处对应底本第 $n$ 页；正文首页即底本第 1 页，故正文第 $n$ 页通常正好落在底本第 $n$ 页附近，核校时一翻即得。

## 四、目录结构

```
SY02-71_量子朗兰兹对应（Gaitsgory）/
├── README.md
├── 源码/
│   ├── main.tex / preamble.tex
│   ├── front/preface.tex, translator.tex
│   └── chunks/ch-a1-01.tex … ch-a6-01.tex
├── 工程文件/
│   ├── BRIEF.md / build.bat
│   └── work/术语表.tsv
├── 版权与署名.md
└── deliverable/SY02-71_量子朗兰兹对应_译注本.pdf
```

## 五、本版做了什么

1. 全文中文译注（底本 11 页 → 成品 19 页），公式 (1)–(13) 与全部编号保留。
2. 导读 `front/preface.tex`：背景、$\Psi$ 的两条刻画性质、六节导读、预备知识（手性范畴、可因子化层、$W$-代数、opers）。
3. 译者说明 `front/translator.tex`：底本与版本、页码与页锚、译注与校勘标记、术语表、校勘清单（6 条）、与库内其他工程的关系、排版说明。
4. 脚注与独立【校勘】7 处：底本自身的印刷错误（2.6 的括号、3.14 [Sto] 段脱一 `there`、4.7 脱 `-mod`、[FG1]/[FG2] 的 arXiv 号疑互换）与译者补注（$D_c$ 的左右水平约定、(3.10) 指猜想而非公式、opers 一词的处理、$c=0$ 时 $G\leftrightarrow\check G$ 的对称性）。
5. 工程文件：本 README、`BRIEF.md`、`build.bat`、`work/术语表.tsv`（44 条）。

## 六、不在本版范围内

- 底本引用的 [FG1][FG2][FG3][AB][FF][BFS][Ga][KL][Sto] 九篇文献本身未译（其中 [FG1]「Fusion and convolution」与 [FG2]「Local geometric Langlands correspondence and affine Kac--Moody algebras」是本篇的直接技术基础，若要顺藤摸瓜，建议下一步译这两篇）。
- 底本没有证明任何定理，译本也不补证明；只在译注里指出"哪一步是已知定理、哪一步仍是猜想"。

## 七、与库内其他工程的关系

| 工程 | 关系 |
|---|---|
| SY02-57（Kapustin，《量子几何朗兰兹对偶…》） | 同题异侧：物理来源 vs 几何表示论表述，互为姊妹篇 |
| SY02-70（Gaitsgory，《几何朗兰兹对应的消失猜想》） | 同一作者的猜想清单，方法学上同源 |
| SY02-12（晶体与 D-模）、SY08-05（归纳凝聚层） | 本篇使用的语言（归纳概形、$\mathcal D$-模、凝聚层）在那两篇里有系统展开 |
| SY02-27（无穷范畴讲义） | 本篇的 2-范畴/2-等价、手性范畴需要一点 $(\infty,2)$ 语言，可先读那本讲义 |
