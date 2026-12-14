# SY02-188 几何 Langlands 引论（Beilinson）—— 交付状态

- 工程目录：`08_source_code/SY02-188_几何Langlands引论（Beilinson）/`
- 底本：`C:\Users\admin\Downloads\GL_待译_47\D\Beilinson_Intro-Geometric-Langlands_21p.pdf`
  （21 页，扫描手写稿，首页标 "Geometric Langlands Seminar / A. Beilinson — Introduction / 10/7/99"）
- 成品：`成品/SY02-188_几何Langlands引论_中译注本.pdf`
- 交付日期：2026-12-14

## 一、底本性质（重要）

底本 **不是排印本，而是手写讲稿的扫描件**：21 页全部是 300 dpi 的 1-bit CCITT 位图，
**没有文本层**（`pdftotext` 对 21 页输出 0 字节；`pdffonts` 无字体）。因此：

- 无法用 `pdftotext` 取文；本工程用 `pdfimages -png` 抽取每页扫描图（`工程文件/work/png/pg-000.png` … `pg-020.png`），
  以视觉逐页识读、转写、翻译，必要时用 `tools/crop.py` 局部放大核对字迹；
- 底本 **没有印本节号、公式编号、参考文献表**。译本中的节号（第 0–14 节，共 15 节）、
  公式编号、参考文献表均为译者所加，并在《译注说明》与正文中注明；
- 底本为 1999 年 10 月「几何 Langlands 讨论班」的四次讲稿：10/7、10/14、10/21、10/28，
  译本按页首日期保留这四次分界；
- 手写稿中的缩写（reps、irreals、wrt、nbds、fns、equiv、etc.）在译文中一律展开；
  箭头、方括号旁注按原稿形态保留（旁注排为页边小字）。

## 二、编译结果

工具链：MiKTeX `xelatex`（PATH 内），`ctexbook`，`fontset=windows`；
`\dot` 已按约定在 `\AtBeginDocument` 中重定义，未加载 `accents`。

- 三遍 `xelatex` 全部返回 0（`tools/build.sh` 依次跑 3 遍并保存 `main.pass1/2/3.log`）；
- 第 3 遍 `main.log`：**error = 0，Missing character = 0，Overfull = 0，未定义引用 = 0，
  未定义文献 = 0，Rerun 提示 = 0**；
- `pdfinfo`：**Pages = 27**（封面 1 + 目录 1 + 译注说明 1（页码 ii） + 正文 22 页
  （阿拉伯页码 1–22）+ 参考文献 2 页）。

`tools/verify_all.py` 自检输出（详见 `工程文件/work/reports/BUILD.md`）：

```
errors=0 overfull=0 missing=0 undef_ref=0 pages=27 -> PASS
```

## 三、页数与块数

| 项目 | 数值 |
|---|---:|
| 底本页数 | 21 |
| 译本 PDF 总页数 | 27 |
| 正文字数（不含公式，约） | 2.9 万字符（chunks 共 29,361 字节） |
| 块数 | 5（c01–c05） |
| 节数（`\mysection`） | 15（第 0–14 节） |
| 底本页锚 `\ysrc` | 27 处，覆盖底本第 1–21 页（全部 21 页均有锚） |
| 行间公式 | 85 |
| 译者注 `\tn` | 5 |
| 校勘 `jiaokan` | 2 |
| 手稿旁注 `sidenote` | 8 |
| 术语表条目 | 128（`工程文件/glossary.tsv`） |

### 分块（按底本页）

| 块 | 底本页 | 内容 | 字符数 |
|---|---|---|---:|
| c01 | 1–4 | 大纲；自守形式；Langlands；Satake（环面、对偶群、Satake 同构、Satake 表示）；扭化版本与旗流形 | 5,639 |
| c02 | 5–8 | 扭化的动机与 Satake 映射；交织算子；引论 II（10/14）：整体图景、自守谱、Galois 谱；一般 G 与 Serre 的例子；向 ℓ-进过渡 | 5,838 |
| c03 | 9–12 | 配对 (α,N)、Tate 模、函数域情形；纯度/Lefschetz/函子性；类域论；几何组合学（10/21）：格与 Bruhat–Tits 树 | 6,309 |
| c04 | 13–16 | 树上的轨道与 Hecke 代数；与 R 的类比；Gr 的几何：ind-概形与 Sato Grassmann 流形 | 4,717 |
| c05 | 17–21 | 10/28：轨道、连通分支与维数；有限域上的函数与层、反常层；几何 Satake 与 Hecke 特征层 | 6,858 |

另：`源码/front/notes.tex` 为《译注说明》，`源码/chunks/refs.tex` 为参考文献（译注者补出，
底本无）与「底本页码索引」表。

## 四、环境数对比

底本为手写扫描件，**不存在 LaTeX 环境可对比**（无源 LaTeX、无源结构）。按规范以
「结构量」替代原「源/译环境数对比」，译本自身环境计数如下：

| 环境 / 结构 | 次数 |
|---|---:|
| center | 8 |
| itemize | 2 |
| quote | 2 |
| pmatrix | 4 |
| tikzcd | 2 |
| tikzpicture | 1 |
| 合计（`\begin{...}`） | 19 |

与此前处理排印本的工程不同，本工程不能做 `源文/*.tex ↔ chunks/*.tex` 的逐环境比对；
`tools/verify_all.py` 已改为检查编译日志与结构统计，并在 `BUILD.md` 中逐块列出
`\ysrc`、`\tn`、行间公式、列表环境、环境总数。

## 五、疑点与存疑处理

手写稿释读的不确定性集中在以下各处（译本已分别用 `\tn`（译者注）、`\begin{jiaokan}`
（校勘）或 页边小字 标明，未作无声的猜测）：

1. **底本第 1 页**：`G(O_A) ⊃ G(O_{A,D})` 右旁方括号中语词（释读为
   「对应 O_{A,D} 的极大理想」）字迹潦草，存疑。
2. **底本第 5 页**：「W canonical correspondence — G-orbit on X×X labelled by w」中
   「G-orbit」应即 Bruhat 轨道 C_w；已按 Bruhat 胞腔处理并加说明。
3. **底本第 5 页**：「kernel of intertwining must be in O on square」——`\tn` 存疑，
   疑指核算子在 X×X 上平方可积或全纯的条件。
4. **底本第 3 页**：`C(T^∨)^W ↔ C(G^∨)^{G^∨}` 按字面为常数，已用【校勘】记其本意
   为共轭不变（类）函数，照录原文不改。
5. **底本第 3 页**：`Γ = Hom(G_m,T)` 与 `T = Γ ⊗ G_m` 的记号、对偶 `T^∨ = Spec C[Γ]`
   照录手稿写法。
6. **底本第 7 页**：`C(G^∨)^{Ad}`、`G^∨_C`、`/Ad` 等手稿简写保留为 `\ad`/下标形式；
   其中一条页边小字（局部 `Spec C(G^∨)^{Ad}`、半单部分）字迹不清，按可见部分排为旁注。
7. **底本第 9 页**：旁注 `autoclinically nilpotent` 字迹难辨，释读为「Im(α) 规范化过 N
   的直线」，并加 `\tn`。
8. **底本第 9 页末句**：`pt × pt = pt but with fund. group is just a Frob…` 手稿未写完，
   译文照录并注明「未写完」。
9. **底本第 11 页**：`A^×/F^× in □ × compact group` 符号不清，加 `\tn`（类域论中
   连通部分为 R_{>0}、商为紧群）。
10. **底本第 12 页**：$\GL_n$ 的格、$\SL_n$ 的「det 为 F 中的格（Z = F_v^×/O_v^×）」、
    $\PGL_n$ 的位似与「体积 ≡ 0 (n)」一段，按手稿字面转写，个别箭头方向与下标从原稿。
11. **底本第 13–14 页**：树上的轨道段（T(F_v)、N(F_v)、B(F_v) 的作用）、
    「单幂幺子群 N(F_v) 与 T(F_v)」的旁注属重构性释读；整段以「距离」与 Z-挠子为主线。
12. **底本第 15–16 页**：`Gr^Sato` 的 ind-概形描述，手稿中 `lacunary space`、
    `O×2 ⇒ core`、`π^1(c)`、`Gr(2,4) in Sato (N=2)`、`H^+ fixed points` 等记号按
    字面保留（`lacunary space` 照录英文并说明系手稿用语，未代拟译名）。
13. **底本第 16 页**：`O×2`、`π^1(c)`、「零维轨道」一句语义不完整，按字面转写，
    未强行补足。
14. **底本第 18 页**：「functions ↔ faisceaux」的法文词照录为「层（faisceaux）」；
    「`T(K)/T(O)` 起标准坐标轴集的作用」一段保留原比喻。
15. **底本第 20–21 页**：手稿以数字「2」代记待定对象（相当于问号 `?`），已用【校勘】
    说明并统一改记为 `?`；`2 is a Hecke eigensheaf`、`D(Bun_G) ∋ 2 ↦ …` 等处同此。
16. **底本第 21 页**：`Fr_x ↦ Tr_{s(φ)}(Fr_x)`、`φ(?) = s(φ)_ψ ⊗ ?` 及
    「兼容同构系」一句按字面转写。
17. 底本多处以省略号（…、⋯）截断论述（如第 3、5、6、10、11、19、21 页），
    译文一律保留省略号，不作补写。
18. 底本页码以扫描件页序（1–21）为准，与手稿自身页码一致；页边 `[n]` 即此。

## 六、术语

- `工程文件/glossary.tsv`：三列 `术语<TAB>译名<TAB>首见页`，共 128 条；
  「首见页」由 `tools/make_glossary.py` 按译稿中 `\ysrc` 锚点自动定位（即该译名
  在正文中首次出现时所在的底本页）。
- 统一译名示例：automorphic forms 自守形式 / adele ring adele 环 / Hecke algebra
  Hecke 代数 / Satake isomorphism Satake 同构 / Langlands dual group Langlands 对偶群 /
  twisted version 扭化版本 / intertwining operators 交织算子 / near-by cycles 附近循环 /
  purity 纯度 / perverse sheaf 反常层 / constructible sheaf 可构造层 / Hecke eigensheaf
  Hecke 特征层 / Bruhat–Tits tree Bruhat–Tits 树 / Sato Grassmannian Sato Grassmann 流形 /
  ind-scheme ind-概形 等。
- 保留原文不译的术语/缩写：adele（adeles）、Bun_G、Gr、Satake、Serre、Lusztig、
  Hecke、Tate、Garodsky–MacPherson、Frobenius、Bruhat–Tits、ind-、pro-unipotent 等。

## 七、文件清单

```
源码/main.tex            主文件（封面、目录、译注说明、5 块、参考文献）
源码/preamble.tex        版式与记号（ctexbook, fontset=windows；\mysection、\ysrc、\tn、\sidenote、\handhead、\AtBeginDocument 重定义 \dot）
源码/front/notes.tex     译注说明
源码/chunks/c01.tex … c05.tex   译文 5 块
源码/chunks/refs.tex     参考文献与底本页码索引
源码/main.pdf            编译产物（27 页）
成品/SY02-188_几何Langlands引论_中译注本.pdf   最终交付（27 页）
工程文件/glossary.tsv    术语表（128 条）
工程文件/STATUS.md       本文件
工程文件/work/png/       底本扫描页（21 张 PNG，300 dpi）
工程文件/work/pages/     按页抽取的文本占位（底本无文本层，均为空）
工程文件/work/reports/BUILD.md   自动装配报告
tools/build.sh           三遍 xelatex + 自检 + 归档
tools/verify_all.py      编译/结构自检
tools/make_glossary.py   术语表生成（首见页自动定位）
tools/crop.py            手稿局部放大（识读核对用）
```

## 八、遵循的规范

1. 只译散文；公式、记号、箭头与（手稿无编号的）编号约定一律按原样转写，未改写、未补证。
2. 术语统一见 `工程文件/glossary.tsv`（128 条）。
3. 译者注用 `\tn{...}`；底本页码用 `\ysrc{页码}`（页边方括号）。
4. 章节用 `\mysection{编号}{标题}`，未用 `\chapter`；小节用 `\handhead{...}`（不编号，对应手稿小标题）。
5. 三遍 `xelatex`，0 error、无 Missing character。
6. 成品：`成品/SY02-188_几何Langlands引论_中译注本.pdf`（27 页）。
7. 本报告：`工程文件/STATUS.md`。
8. 只改本工程目录；未 git commit。
