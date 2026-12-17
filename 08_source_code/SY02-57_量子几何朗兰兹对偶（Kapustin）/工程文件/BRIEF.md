# BRIEF —— SY02-57《量子几何朗兰兹对偶、规范理论与平坦联络模空间的量子化》

## 一、项目身份

| 项 | 内容 |
|---|---|
| 编号 | SY02-57（主题域 SY02 几何朗兰兹） |
| 原名 | *A Note on Quantum Geometric Langlands Duality, Gauge Theory, and Quantization of the Moduli Space of Flat Connections* |
| 作者 | Anton Kapustin（California Institute of Technology） |
| 底本 | arXiv:0811.3264v1 [hep-th]，2008-11-20，**18 PDF 页**，印刷页 0–17 |
| 中译名 | 《量子几何朗兰兹对偶、规范理论与平坦联络模空间的量子化》 |
| 权利状态 | arXiv 预印本（作者自存）；本库发布源码、工程文件与资料卡，成品 PDF 一并入库（`deliverable/`） |
| 语言 | 英文 → 简体中文 |

## 二、这篇短文讲什么

Kapustin–Witten 2006 大文把几何 Langlands 对偶解释为四维 N=4 规范理论在 GL-扭化下的 Montonen–Olive 对偶，但那条推导里量子参数 $q=\theta/2\pi$ 是实数，而 QGL 中的 $q$ 应是复数。本文的出发点是：把 GL-扭化参数取到 $t=0$ 端点，此时 $q=\bar\tau=-i\,\mathrm{Im}\,\tau$ 纯虚，$\mathrm{Im}\,\tau$ 恰好充当 Planck 常数的倒数。作者随后沿五步展开：

1. **规范理论侧**（§2–§3）：$t=0$ 的 GL-扭化理论在 $C\times\Sigma$ 上约化为以 Hitchin 模空间 $\mathcal{M}_H(G,C)$ 为靶的 A-模型，复化 Kähler 形式 $B+i\omega=-\bar\tau\omega_I$。
2. **膜与对偶**（§4）：Montonen–Olive 对偶给出 $\mathcal{M}_H(G,C)$ 与 $\mathcal{M}_H({}^LG,C)$ 上 A-膜范畴的等价，条件是 ${}^L\tau=-1/(n_g\tau)$；把 A-膜翻译成非交换 B-膜后，特异余各向同性膜（d.c. 膜）的边界可观测代数正是 $\mathcal{M}_{\mathrm{flat}}(G_\mathbb{C},C)$ 全纯函数环在 $\hbar=1/\mathrm{Im}\,\tau$ 下的量子化。
3. **非交换代数**（§4）：极大维数余各向同性膜的存在使 A-膜范畴等价于非交换形变上的 B-膜范畴，两个平坦联络模空间的量子化代数导出 Morita 等价。
4. **扭化余切丛**（§5）：平坦联络模空间可实现为 $\mathrm{Bun}_G(C)$ 上的扭化余切丛 $A_{L_0^{-1}}$；量子化给出 $K^{1/2}\otimes L_0^{-i\,\mathrm{Im}\,\tau}=L_0^{-h^\vee-i\,\mathrm{Im}\,\tau}$，于是 $q=-i\,\mathrm{Im}\,\tau$。
5. **结论**（§6.3）：取 $q$ 纯虚，MO 对偶即 QGL 对偶；$\mathrm{Im}\,\tau$ 就是 Planck 常数的倒数。第 6 节把结论推广到带 s 个曲面算子的分歧情形，条件是 eq (8) 与 $\mathrm{Im}\,{}^L\tau=1/(n_g\,\mathrm{Im}\,\tau)$。

## 三、本版做了什么

> **v1.1（2026-12-17 复校）**：从 arXiv 重新取得 0811.3264v1 e-print（gzip 单文件 `mflat.tex`，1021 行，SHA-256 `cbdad098…`）与 PDF（18 页），逐段复校。修订见新增的 `校对记录_v1.1.md`：删 ch-a2 开头重句；脚注改 `\on`/`\tn` 两类并消除“译者注：原注/译者注：译者注”双前缀；改正 $n_g$ 取值、余特征标格、极大维数、$\partial/\bar\partial$、$\mathsf A/A$、${}^L\mathfrak t/{}^L t$ 等误译误注；同步修订 `datasets/kp08` 13 张卡。最终 XeLaTeX 三遍：20 页，0 error、0 Overfull/Underfull、0 Missing character、0 undefined、0 Warning。

1. 全文中文译注，保留原文 §1–§6.3 的节号、公式编号 (1)–(8)、参考文献 18 条（英文原题照录）。
2. 页锚 `\ysrc{印刷页}`，印刷页 = PDF 页 − 1（封面为 0），供 `datasets/kp08` 的 `anchor` 机械定位。
3. 脚注 18 条：原文 5 条由 `\on` 排为以「原注：」起首，译者补注 13 条由 `\tn` 排为以「译者注：」起首；前缀只由宏加一次，共用连续编号。
4. 导读 `front/preface.tex`（为什么需要这篇、五步主线、读法建议、与 ggl19 的关系）与译者说明 `front/translator.tex`（底本、页锚约定、术语、公式、未解决疑点索引）。
5. 工程文件：本 BRIEF、`STATUS.md`、`build.bat`、`lint.py`、`work/术语表.tsv`（**61 条**；v1.0 文档误计为 60，v1.1 按实际数据行更正）、`reports/`、`校对记录_v1.1.md`。
6. 同批资料卡 `datasets/kp08/`（30 张，schema v1.0；内容随译注本 v1.1 复校为 v1.1）。

## 四、目录结构

```
SY02-57_量子几何朗兰兹对偶（Kapustin）/
├── README.md
├── 源码/
│   ├── main.tex / preamble.tex
│   ├── front/preface.tex, translator.tex
│   └── chunks/ch-a1-01.tex, ch-a2-01.tex, ch-a3-01.tex, ch-a4-01.tex
├── 工程文件/
│   ├── BRIEF.md / STATUS.md / build.bat / lint.py
│   ├── work/术语表.tsv
│   ├── reports/lint.md, 编译报告.md
│   └── 校对记录_v1.1.md
└── deliverable/SY02-57_量子几何朗兰兹对偶_译注本.pdf
```

## 五、切片依据

| 片 | 印刷页 | 内容 |
|---|---|---|
| `ch-a1-01.tex` | 0–4 | 标题、摘要、§1 引言、§2 开头（场表、BRST 变换） |
| `ch-a2-01.tex` | 5–9 | §2 配分函数、§3 约化到二维、§4 A-膜→非交换 B-膜（含五个例子） |
| `ch-a3-01.tex` | 10–13 | §5 扭化 D-模与量子化、§6.1 线算子 |
| `ch-a4-01.tex` | 14–17 | §6.2 曲面算子、§6.3 分歧 QGL、参考文献、作者信息 |

## 六、不在本版范围内

- 不做逐条外部核验（E1/E2）：卡与译注均 `dev`，见 `datasets/kp08/NOTES.md` 的 14 条待复核点。
- 不重做 ggl19 的 12 张旧卡；只在 `datasets/ggl19/README.md` 末尾加一行指向本集。
- 不处理底本自身的排版瑕疵（如 PDF 抽文中上标脱落、公式断行），译稿按语义重排，但保留公式编号。
