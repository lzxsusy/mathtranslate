# SY02-224 四维规范理论中的 Wilson–'t Hooft 算符与 S 对偶（Kapustin）

> **一句话**：Anton Kapustin 2005 年的奠基论文，把四维规范理论中的混合 Wilson–'t Hooft 线算符用一对电、磁权（模 Weyl 群）分类，并给出猜想的 $SL(2,\ZZ)$／$\Gamma_0(q)$ 对偶群在这些算符上的作用。本工程交付**全文中文译注本、可读导读笔记、资料卡五件套，以及找到的原始 arXiv LaTeX 源码**。

## 一分钟入口

| 想做什么 | 打开 |
|---|---|
| 读中文全文（26 页，A4） | [`成品/SY02-224_四维规范理论中的Wilson-tHooft算符与S对偶（Kapustin）.pdf`](成品/SY02-224_四维规范理论中的Wilson-tHooft算符与S对偶（Kapustin）.pdf) |
| 先读独立导读笔记 | [`导读笔记.md`](导读笔记.md)（另已排入译本前 5 页作「导读笔记」） |
| 回源原始 LaTeX | [`工程文件/work/arXiv源.tex`](工程文件/work/arXiv源.tex)（arXiv:hep-th/0501015v3 解压原件，未改一字） |
| 查概念／命题 | [`资料卡/00-速览.md`](资料卡/00-速览.md)、[`01-概念.tsv`](资料卡/01-概念.tsv)（26 张）、[`02-命题.tsv`](资料卡/02-命题.tsv)（19 条） |
| 按节找译文／公式 | [`资料卡/03-条款索引.md`](资料卡/03-条款索引.md) |
| 看术语、勘误、译注 | [`资料卡/04-术语文献勘误.md`](资料卡/04-术语文献勘误.md)、[`工程文件/work/glossary.tsv`](工程文件/work/glossary.tsv)（133 行） |
| 看审读地图／疑点 | [`工程文件/work/通读笔记.md`](工程文件/work/通读笔记.md)、[`工程文件/work/疑点清单.tsv`](工程文件/work/疑点清单.tsv)（16 条：15 已解、1 待核、0 未解） |
| 复现 | 见下文「构建」 |

## 底本辨正：2005 年首稿，2006 年 v3 定稿

- 作者：**Anton Kapustin**（California Institute of Technology, Pasadena）。原题 *Wilson-'t Hooft operators in four-dimensional gauge theories and S-duality*，报告号 CALT-68-2536。
- arXiv:hep-th/0501015 版本史：**v1 2005-01-04**（用户口述的「零五年」）；v2 2005-01-11；**v3 2006-05-14**。v3 的 Comments 自述 `32 pages, latex ... v3: numerical factors corrected, other minor changes`。
- 本工程以 **v3 为翻译底本**：arXiv 官方 PDF 为 **34 页**（Letter；含标题摘要页与参考文献），期刊版 Phys. Rev. D **74**, 025005 (2006)，DOI `10.1103/PhysRevD.74.025005`。因此口述的「2005 年」「30 多页」与底本标 v3 2006、实测 34 页并不矛盾：前者是首稿年份，后者是所译定稿的页数。
- 原始 e-print：<https://arxiv.org/e-print/hep-th/0501015>。分发包 SHA-256 `005ba08da0cda02098034bffef54701f4d8429dc0a6ded9fbec68e91fbcef890`；解压 `wilson.tex` 74,590 字节，SHA-256 `a99ad08ec5b04ec7a5f8c3dcdb0692c8da24282cecbb9dbfc5ad99ac8b775994`；官方 v3 PDF SHA-256 `92fc1fb32c20de7dc3338126de7cb56a84cc94e548be49190cee2604ff98500e`（PDF 只留仓外核对，不入库）。取得记录见 [`工程文件/work/arXiv源说明.md`](工程文件/work/arXiv源说明.md)。
- arXiv 页面所链为 `assumed-1991-2003` 非独占分发许可；著作权归原作者。本译是非官方学术译本。

## 交付物与规模（以 `工程文件/reports/stats.json` 为准）

| 项 | 实测 |
|---|---|
| 成品 | 26 页，A4，500,394 字节；SHA-256 `ffdfa4bf3df6b72d5d60db54c776f3fbd57949b410ea922175b435102329b39f`（同名 `.sha256` 可复核） |
| 译注本正文 | 12,874 个汉字（含译注与标题；不含公式、标点）；摘要 351 汉字；前置导读 2,492 汉字；合计 15,742 汉字 |
| 独立《导读笔记》 | 约 5,581 汉字，8 节 + 一分钟版、易错点、阅读路线、自测题 |
| 原文结构 | 5 节 + 附录 A + 致谢；无图无表；**22 个编号公式**（3.1–3.8、4.1–4.13、A.1），34 个有效参考文献 [1]–[34] |
| 译注／页锚 | 21 条蓝色【译注】脚注，全部带来源；34 个页边「原文 p. N」锚（覆盖 p.2–31 的正文、附录、致谢） |
| 资料卡 | 速览 1 + 概念 26 + 命题 19 + 条款索引（按节、22 公式、定义） + 术语/文献/勘误/译注索引 |
| 术语 | `glossary.tsv` 133 条（含 4 条备用行，冻结使用 129 条） |
| 原始 LaTeX | `wilson.tex` v3 原貌保存在 `工程文件/work/arXiv源.tex`；原稿 `pdflatex` 两遍可重建 34 页；与本译互不修改 |

## 这篇论文做了什么

1. **线的共形几何（§2）**：直线算符在 CFT 中保持直线的全部对称性；Weyl 重标度 $\RR^4\to H^2\times S^2=AdS_E^2\times S^2$ 后等价于保持全部等距的边界条件。由归一化 $\langle T_{\mu\nu}\rangle_W$ 定义标度权重 $h_W$；它不是普通初级场的标度维数，可负可复。
2. **自由精确练习（§3）**：自由标量 $h_\lambda=-\lambda^2g^2/(96\pi^2)$；自由 Maxwell 的 $h(W_n)=n^2g^2/(32\pi^2)$、$h(H_m)=m^2/(8g^2)$；加 $\theta$ 的混合双荷子 $h=\frac1{16\pi}|n+m\tau|^2/\Im\tau$ 及 $S,T$ 作用；$N=4$ Maxwell 的 BPS 混合线 $h=\frac1{24\pi}|n+m\tau|^2/\Im\tau$。高斯理论，结果精确。
3. **非阿贝尔分类（§4.1–§4.3）**：GNO 量子化 $\exp(2\pi iB)=id_G$；中心平凡 $G_0$ 时 $\alpha(B)\in\ZZ$，纯 't Hooft 算符 $H_B$ 由磁权的 Weyl 轨道／$\hg$ 的不可约表示分类。其磁通仅为 $B\bmod\Lambda_{cr}\in\Lambda_{mw}/\Lambda_{cr}$，分类严格细于磁通。混合算符由**电权 $\mu$ 与磁权 $B$ 的有序对模 $\W$ 同时作用**分类，等价于 $(B,R)$、$R$ 为万有覆盖稳定子 $\tG_B$ 的不可约表示。
4. **对偶群作用（§4.4）**：$T:(\mu,B)\mapsto(\mu+B^*,B)$ 是 $\theta$ 平移 $2\pi$ 的 Witten 效应（依赖短余根长平方归一化为 2）；作者**提出/猜测** $S:(\mu,B)\mapsto(-B^*,\mu^*)$（单边），非单边用 $ST^qS:(\mu,B)\mapsto(-\mu,q\mu^*-B)$，$q=2$ 对 $\so,\sp,F_4$、$q=3$ 对 $G_2$。这是对偶的自洽证据，不是证明。
5. **弱耦合权重（§4.5–§4.6）**：普通与 BPS Wilson 分别 $g^2c_2(R)/(64\pi^2)$、$/(96\pi^2)$；普通／BPS 't Hooft 领头 $h(H_{B,\eta})=(1-\eta^2/3)\langle B,B\rangle/(4g^2)+O(1)$。树图下 $j(j+1)$ 与 $j^2$ 的群论依赖已不同，作者明言**两边都需高阶修正**，不能拿弱耦合当 $S$ 对偶的精确检验。
6. **讨论（§5）**：权对模 $\W$ 比 $\mathrm{IRep}(G)\times\mathrm{IRep}(\hg)$ 多信息；$\sl_2$ 例子中多出「相对定向」$\xi=\pm1$，只有这样 $T,S$ 才能非平凡作用。这是后来 Kapustin–Witten 2006、Kapustin–Saulina 2007（本库 SY02-113）路线的起点之一。

## 原始 LaTeX 源码：找到了，且可独立编译

用户要求寻找的 LaTeX 源码已从 arXiv e-print 分发包完整取得，原文件就是单文件 `wilson.tex`（旧式 `article` + `amsmath`/`amssymb`/`latexsym`，无外图无外部 bib）。仓库保存位置：`工程文件/work/arXiv源.tex`。校验方式：

```powershell
Get-FileHash '工程文件/work/arXiv源.tex' -Algorithm SHA256
# a99ad08ec5b04ec7a5f8c3dcdb0692c8da24282cecbb9dbfc5ad99ac8b775994

# 在仓外 scratch 目录复制一份后：
pdflatex -interaction=nonstopmode -halt-on-error arXiv源.tex
pdflatex -interaction=nonstopmode -halt-on-error arXiv源.tex
# 本次实测：exit 0，34 页（与 arXiv v3 PDF 页数一致）
```

原始 `wilson.tex` 中的拼写/记号问题**没有在底本里改**：疏漏与照录决定只记在 `资料卡/04-术语文献勘误.md`。中文译注本另建 `源码/preamble.tex`、`源码/main.tex`、`源码/chunks/ch01–ch08.tex`，对四处明显集合符号笔误（E11/E12，原稿把 $\subset$ 排成 $\in$）在**译文**更正并逐处出注，源文不动。

## 构建中文译注本

需要 MiKTeX（XeLaTeX）、ctex 与 fandol 字体（本机已装）。在 `源码/` 下跑三遍（目录/交叉引用/页码须收敛）：

```powershell
cd '08_source_code\SY02-224_四维规范理论中的Wilson-tHooft算符与S对偶（Kapustin）\源码'
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

- 文档类 `amsart` 11pt + `ctex`（`fontset=fandol`）+ A4 几何；导言保留原论文宏并加入 `\zhnote` 蓝注、`\ysrc` 灰色页锚、`hyperref` 书签安全标题。
- **质量门实测（最终版的 `源码/main.log`，副本 `工程文件/reports/编译日志_main.log`）**：三遍 XeLaTeX exit 0；**0 error / 0 Overfull / 0 Underfull / 0 Missing character / 0 undefined / 0 Warning**（含 hyperref、font、marginpar 警告均为 0；`\scshape` 用直立字形替代 Fandol 缺失的小型大写）。
- 结构闸门：`\label` 26/26、`\cite` 唯一 key 34/34、`equation` 20/20、`align` 1/1、`multline*` 1/1 与底本有效 TeX 完全一致；从成品 PDF 提取到 22 个公式号 (3.1–3.8)(4.1–4.13)(A.1)。源码摘要可在 `工程文件/reports/结构核对.txt` 复跑/查看。
- 版面目检：封面/摘要、导读、正文公式页、附录、参考文献末页均已渲染抽检；详见 `工程文件/reports/编译报告.md`。

## 目录结构

```text
SY02-224_四维规范理论中的Wilson-tHooft算符与S对偶（Kapustin）/
├── README.md、版权与署名.md、导读笔记.md
├── 成品/                  # 26 页 PDF + .sha256
├── 源码/                  # main.tex、preamble.tex、refs.tex、front/导读.tex、chunks/ch01–ch08.tex
├── 资料卡/                # 00-速览.md、01-概念.tsv、02-命题.tsv、03-条款索引.md、04-术语文献勘误.md
└── 工程文件/
    ├── BRIEF.md、STYLE_GUIDE.md
    ├── reports/           # stats.json、编译报告.md、结构核对.txt、编译日志_main.log 等
    └── work/
        ├── arXiv源.tex、arXiv源说明.md、页码-节-公式对照.tsv
        ├── 通读笔记.md、疑点清单.tsv、glossary.tsv
        ├── contracts/ch01.md…ch08.md（8 份译前契约与施工记录）
        └── _pdftotext.txt（成品 PDF 机读文本，MuPDF 抽取，供 QA）
```

## 质量状态与边界（2026-12-22）

- 8/8 块完成；`通读笔记.md` 与首轮契约在翻译前落盘；最终由 Lead 合稿并逐块复核。
- 编译质量门全绿（见上）。页数由 34 页英文 TeX 定稿排为 26 页中文 A4；译文并非逐页对应，定位以节号、公式号和 **原文 p.N** 页锚为准，映射表 `工程文件/work/页码-节-公式对照.tsv` 为官方 v3 PDF 实测，不采用本机 pdflatex 的页码偏移。
- 论断强度三级保留：自由高斯精确结果；非阿贝尔分类与 $T$ 平移推导；$S:(\mu,B)\mapsto(-B^*,\mu^*)$ 与 $ST^qS$ 作用是**猜想的对偶规律/自洽证据**，P13–P14 与导读均明确标注。弱耦合 $\eta$ 公式是领头阶，混合 BPS 原文未完整处理，不夸大。
- 原文笔误照录或按文意更正均留痕：`classifed`、`Mayorana`、注释掉的 `\bibitem{WY}`、§1 p.4 复化耦合 $\tau$ 式漏排 $i$（照录并出注）、$\Lambda\in\t$ 与 $\Phi\in\t^*$ 应为 $\subset$、$[A_0,B]=O(r)$ 待核等，见 `04-术语文献勘误.md` 与 `疑点清单.tsv`。
- **未解疑点 0**；1 条「待核」D10 是原稿 $[A_0,B]=O(r)$ 比直接能读出的 $O(1)$ 更强，属专家复核项，不是翻译漏项，译文照录。
- **独立审校闭环**：独立审校给出 S=2（自由 Maxwell 的 $\hat g$ 误写、对偶群指数核/权格混淆）、G=4（$\tau$ 漏 $i$ 未注、附录页码、§2 范围及未编号式页码、导读两处 $T$ 归一化表述）、A=3；全部采纳修正，见 `工程文件/reports/独立审校报告.md` 末节 Lead 回执。审校后重编终稿 26 页、0 warning，成品指纹已更新。
- 非官方译本，底本与原文权利归 Anton Kapustin／期刊；原始 arXiv 源码仅作回源。译文是演绎作品，本库不代原作者授权、不另设限制、可撤下；本库自产的导读、资料卡、术语与工程整理按 CC BY 4.0（详见 `版权与署名.md`）。底本 PDF（官方 v3）与页图不入库；TeX 是 arXiv 公开源码，按用户要求保存供回源。
