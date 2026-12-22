# agent3 一手证据与定位命令（2026-12-22，n=11–15）

工作根（仓库）：`D:\数译发布\gitee_shuyi`；以下 PowerShell 命令以仓库根为 cwd。
临时目录（仓库外）：`C:\Users\admin\AppData\Local\Temp\dv_20261222_3\`，内含本次 `pdftotext` 抽取文本与从 arXiv 下载的一手源：

- `witten_src.bin` / `witten_src\wild.tex`：arXiv:0710.0631 的 e-print（`curl.exe -sL https://arxiv.org/e-print/0710.0631`；与仓库 `src_body.tex` 的四处证据行逐句相同，已程序核对）。
- `bb_0111098.pdf`、`bb_abs.html`：arXiv:math/0111098v3 的 PDF 与摘要页（下载自 `https://arxiv.org/pdf/math/0111098`、`https://arxiv.org/abs/math/0111098`）。卡 12 的 C 条 quote 在 v3 PDF p.1 摘要，逐字成立（摘要跨行连字还原）。
- `gw06_src.bin` / `gw06_src\ramified.tex`：arXiv:hep-th/0612073 的 e-print（`curl.exe -sL https://arxiv.org/e-print/hep-th/0612073`）；与仓库审计 PDF `gw06.pdf`（v2）p.19–23 抽取文本 `gw06_p19_23.txt` 对照。
- `glc_raw_p34.txt`、`glc_p35_37.txt`、`mloc_p43_50.txt`、`mloc_p47_49.txt` 等：本次 `pdftotext` 输出。

> 约定：下面每个代码块是本次核验实际使用的 `evidence[].quote` 原文（未改符号；PDF 文本层的连字如 `ﬀ/ﬁ/ﬂ` 保留）。长 quote 的换行来自 PDF/TeX 源文件排版；可用紧随其后的 `Select-String -SimpleMatch` 关键片段复现。`grep` 在本机 PowerShell 不可用，故选 `Select-String` 或 Python。


---

## n=11 `glc/concept/hecke-laumon-stack` — issue / high


### issue 1：`definition.notation`（major，definition）

card_says（JSON 原文子串）: `是秩 $k$ 无挠凝聚层（向量丛）的叠`

problem: Coh_k 在底本中不是『秩 k 无挠凝聚层/向量丛』的叠，而是 {M_k∈Coh(X): rank M_k=k} 的秩 k 凝聚层叠；其中可有挠层，且正是保留这些挠层才得到 Hecke–Laumon 构造所需的 Hecke 叠。卡把定义域缩小成 Bun_k，后续 M'∈Coh_k 也被误读为无挠，改变了定义。

should_be: 把 $\operatorname{Coh}_k$ 改为『秩（泛型秩）$k$ 的凝聚层之叠 $\{M_k\in\operatorname{Coh}(X):\operatorname{rank}M_k=k\}$，不要求无挠/局部自由，可含有限支撑挠层』；去掉『无挠』『向量丛』的等同。


**evidence 1.1** kind=`pdf` ref=`glc.pdf p.34 §5.5『The naive iteration for GLn』（pdftotext -raw；PDF=印刷 p.34）`

```text
Let Cohk be the stack of rank-k coherent sheaves.
```

**evidence 1.2** kind=`pdf` ref=`glc.pdf p.36 §6.1（pdftotext -layout；PDF=印刷 p.36）`

```text
Cohk := {Mk ∈ Coh(X) : rank(Mk ) = k}.
```

**evidence 1.3** kind=`pdf` ref=`glc.pdf p.35 §5.6（PDF=印刷 p.35）`

```text
Hence the correct opens Ck ⊂ Cohk must be larger than Bunk .
```

**evidence 1.4** kind=`pdf` ref=`glc.pdf p.37 §6.2 前（PDF=印刷 p.37）`

```text
The target is allowed to lie in Cohn ,
not only in Bunn , because torsion defects must be retained.
```

### issue 2：`pitfalls[0]`（major，definition）

card_says（JSON 原文子串）: `都是秩 $k$ 的无挠层`

problem: 该坑明确教人『M,M' 都是秩 k 的无挠层（Coh_k），T 才是挠层；不要以为 M' 是挠的』，与底本相反：Coh_k 是秩 k 的凝聚层叠，含挠层；在 0→M'→M→T→0 中 M,M' 都可以带挠部分，只有商 T 被规定为长度 d 的挠层。原文 p.35–p.37 专门说明必须保留非向量丛/带挠缺陷的中间项。

should_be: 改成：$M,M'$ 是 $\operatorname{Coh}_k$ 中秩 $k$ 的凝聚层（不一定无挠，也不一定是向量丛），$\mathcal T$ 才是长度 $d$ 的挠层；不要把 $M'$ 预设为无挠。


**evidence 2.1** kind=`pdf` ref=`glc.pdf p.34 §5.5（pdftotext -raw）`

```text
Let Cohk be the stack of rank-k coherent sheaves.
```

**evidence 2.2** kind=`pdf` ref=`glc.pdf p.35 §5.6（pdftotext -layout）`

```text
Hence the correct opens Ck ⊂ Cohk must be larger than Bunk .
```

**evidence 2.3** kind=`pdf` ref=`glc.pdf p.37 §6.1–6.2（pdftotext -layout）`

```text
The target is allowed to lie in Cohn ,
not only in Bunn , because torsion defects must be retained.
```

**evidence 2.4** kind=`pdf` ref=`glc.pdf p.36 §6.1 定义（pdftotext -layout）`

```text
Cohk := {Mk ∈ Coh(X) : rank(Mk ) = k}.
```

**定位命令（PowerShell）**

```powershell
pdftotext -raw -f 34 -l 34 datasets/_audit/third_party_2026-11-26/tmp/sources/glc.pdf - | Select-String -SimpleMatch 'Let Cohk be the stack of rank-k coherent sheaves.'
pdftotext -layout -f 36 -l 36 datasets/_audit/third_party_2026-11-26/tmp/sources/glc.pdf - | Select-String -SimpleMatch 'rank(Mk ) = k'
pdftotext -layout -f 35 -l 35 datasets/_audit/third_party_2026-11-26/tmp/sources/glc.pdf - | Select-String -SimpleMatch 'must be larger than Bunk'
pdftotext -layout -f 37 -l 37 datasets/_audit/third_party_2026-11-26/tmp/sources/glc.pdf - | Select-String -SimpleMatch 'torsion defects must be retained'
```

---

## n=12 `ggl05/concept/wild-ramification` — issue / high


### issue 1：`formulas[1]`（major，formula）

card_says（JSON 原文子串）: `\\Phi=(A,\\varphi),\\qquad d\\Phi+\\Phi^2=0\\ \\Rightarrow\\ [T_i,T_j]=0\\ (i,j\\ge 2)`

problem: 把 Witten 的充分阿贝尔 ansatz 写成了 \(d\Phi+\Phi^2=0\) 的必要代数结论，且给 T_i 强加了原文没有的交换条件。原文 p.2 只说相关奇异行为『can be modeled by abelian solutions』/『are sufficient for modeling the local singularity』；p.6 (2.7) 的显式合法连接取 T2=diag(w,−w)、T1=[[v,b],[c,−v]]，b,c 为任意非对角元，故 [T2,T1]≠0。这个 ⇒ 命题在卡所给的任意 g_C-系数规范下为假：Witten p.4 指出（选定 holomorphic trivialization 后）平坦性等价于 A_z 在 p 外全纯。取 SL(2,C)、T_3=diag(1,−1)、T_2=[[0,1],[1,0]]、A_z=T_3/z^3+T_2/z^2；Φ=dz·A_z 是 p 外全纯的 (1,0) 型复联络，dΦ=0 且 Φ∧Φ=0，故 dΦ+Φ²=0，但 [T_3,T_2]=[[0,2],[−2,0]]≠0，且 3,2 都 ≥2。故不能从方程推出 [T_i,T_j]=0 (i,j≥2)。

should_be: 删去这个 implication/交换条件；如需保留，应只写『存在阿贝尔（可差 Weyl 元）的局部模型，足以模拟局部奇点（Witten p.2；依 Biquard–Boalch [8]、Sabbah [32]）』，并注明 T2..Tn 可非对易、非对角；若额外假设 T_n 正则半单，可经形式/亚纯规范逐阶对角化，但那是规范选择，不是原方程对系数的强制。


**evidence 1.1** kind=`tex` ref=`Witten arXiv:0710.0631 原始 e-print wild.tex L174–181（p.2 §1；repo 工程文件/work/src_body.tex L80–87 同句）`

```text
resolution of this point is simply that the relevant singular
behavior of Hitchin's equations can be modeled by abelian
solutions, in which $d\Phi$ and $\Phi^2$ both vanish. There is no
problem in finding abelian solutions of Hitchin's equations with
poles of arbitrary order. It is perhaps surprising that abelian
solutions (possibly twisted by an element of the Weyl group) are
sufficient for modeling the local singularity, but this follows
from classical facts about irregular singularities.
```

**evidence 1.2** kind=`tex` ref=`Witten arXiv:0710.0631 原始 e-print wild.tex L324–327（p.4 §2；repo src_body.tex L230–233）：平坦性⇔A_z 在 p 外全纯`

```text
Flatness of the connection $\CA$ is
now equivalent to the statement that $\CA_z$, defined by
$\partial_\CA=dz\left(\partial_z+\CA_z\right)$, is holomorphic
away from $p$.
```

**evidence 1.3** kind=`tex` ref=`Witten arXiv:0710.0631 原始 e-print wild.tex L449–454（p.6 §2.1，式 (2.7)；repo src_body.tex L355–360）`

```text
\begin{equation}\label{zork}\CA_z=\frac{1}{z^2}\begin{pmatrix}w& 0\\ 0 & -w\\
\end{pmatrix}+\frac{1}{z}\begin{pmatrix}v& b\\ c & -v\\
\end{pmatrix}.\end{equation}
```

### issue 2：`key_points[1]`（major，formula）

card_says（JSON 原文子串）: `要求奇异部分两两交换`

problem: 『奇异性强于 1/|z| 时 dΦ+Φ²=0 要求奇异部分两两交换，故可同时对角化』是错误理由：原文只断言阿贝尔解足以 model 奇点（sufficient），并未称一般解的主部必须两两交换；Witten p.6 (2.7) 的非对易 T1 就是反例。后面『阿贝尔 ansatz 局部足够一般』的结论本身可保留，但依据必须改为引理/构造而非方程的强制交换性。

should_be: 改为：『Witten p.2 指出（依 [8][32]）野分歧的局部奇异行为可用阿贝尔解（差 Weyl 元）来建模，因此阿贝尔 ansatz 足以描述局部奇点；这不是说 dΦ+Φ²=0 强制 [T_i,T_j]=0（p.6 (2.7) 有非对易主部）。』


**evidence 2.1** kind=`tex` ref=`Witten wild.tex L174–181（p.2 §1）`

```text
resolution of this point is simply that the relevant singular
behavior of Hitchin's equations can be modeled by abelian
solutions, in which $d\Phi$ and $\Phi^2$ both vanish. There is no
problem in finding abelian solutions of Hitchin's equations with
poles of arbitrary order. It is perhaps surprising that abelian
solutions (possibly twisted by an element of the Weyl group) are
sufficient for modeling the local singularity, but this follows
from classical facts about irregular singularities.
```

**evidence 2.2** kind=`tex` ref=`Witten wild.tex L324–327（p.4 §2）：平坦性⇔A_z 在 p 外全纯；由此可取 T_3=diag(1,−1), T_2=[[0,1],[1,0]] 的 Φ=dz(T_3/z^3+T_2/z^2) 反例（i,j≥2 亦非强制交换）`

```text
Flatness of the connection $\CA$ is
now equivalent to the statement that $\CA_z$, defined by
$\partial_\CA=dz\left(\partial_z+\CA_z\right)$, is holomorphic
away from $p$.
```

**evidence 2.3** kind=`tex` ref=`Witten wild.tex L449–454（p.6 式 (2.7)）`

```text
\begin{equation}\label{zork}\CA_z=\frac{1}{z^2}\begin{pmatrix}w& 0\\ 0 & -w\\
\end{pmatrix}+\frac{1}{z}\begin{pmatrix}v& b\\ c & -v\\
\end{pmatrix}.\end{equation}
```

### issue 3：`pitfalls[2]`（major，formula）

card_says（JSON 原文子串）: `的奇异项必须两两交换，这是代数事实`

problem: 该 pitfall 用『奇异项必须两两交换，这是代数事实』为阿贝尔 ansatz 辩护，但这是假的：Witten p.2 把阿贝尔解作为可用的充分模型（following earlier work [8],[32]），p.6 (2.7) 的非对易 T2,T1 是合法反例。因此这里不是『不是循环论证』的正确说明，而是重复了 formulas[1]/key_points[1] 的错误必要性主张。

should_be: 改为：『阿贝尔 ansatz 的充分性来自 Witten 引 [8]/[32] 的经典结果（p.2：can be modeled / are sufficient），不是 dΦ+Φ²=0 的代数推论；方程不强制奇异部分两两交换。』


**evidence 3.1** kind=`tex` ref=`Witten wild.tex L174–181（p.2 §1）`

```text
resolution of this point is simply that the relevant singular
behavior of Hitchin's equations can be modeled by abelian
solutions, in which $d\Phi$ and $\Phi^2$ both vanish. There is no
problem in finding abelian solutions of Hitchin's equations with
poles of arbitrary order. It is perhaps surprising that abelian
solutions (possibly twisted by an element of the Weyl group) are
sufficient for modeling the local singularity, but this follows
from classical facts about irregular singularities.
```

**evidence 3.2** kind=`tex` ref=`Witten wild.tex L324–327（p.4 §2）：平坦性⇔A_z 在 p 外全纯；由此可取 T_3=diag(1,−1), T_2=[[0,1],[1,0]] 的 Φ=dz(T_3/z^3+T_2/z^2) 反例（i,j≥2 亦非强制交换）`

```text
Flatness of the connection $\CA$ is
now equivalent to the statement that $\CA_z$, defined by
$\partial_\CA=dz\left(\partial_z+\CA_z\right)$, is holomorphic
away from $p$.
```

**evidence 3.3** kind=`tex` ref=`Witten wild.tex L449–454（p.6 式 (2.7)）`

```text
\begin{equation}\label{zork}\CA_z=\frac{1}{z^2}\begin{pmatrix}w& 0\\ 0 & -w\\
\end{pmatrix}+\frac{1}{z}\begin{pmatrix}v& b\\ c & -v\\
\end{pmatrix}.\end{equation}
```

### issue 4：`definition.text`（minor，definition）

card_says（JSON 原文子串）: `A=A+iφ 是平坦联络`

problem: 同一符号 A 同时被当作实规范场与复化联络，写成 $A=A+i\varphi$ 字面上迫使 φ=0；Witten 原文（p.4，式 (2.1) 下）用 calligraphic $\mathcal A=A+i\varphi$ 表示复化平坦联络，$A$ 为实规范场。这是非关键但真实的记号冲突，影响形式化时变量的区分。

should_be: 写成 $\mathcal A=A+i\varphi$ 是平坦的复化联络（或另取 $\mathcal A$、$A_\mathbb C$ 等符号），并说明 $\Phi$ 为合并后的复联络/ Higgs 场记号；$A$ 保留给实规范场。


**evidence 4.1** kind=`tex` ref=`Witten arXiv:0710.0631 原始 e-print wild.tex L2424（p.4 §2，式 (2.1) 下；repo src_body.tex L2330）`

```text
complex-valued connection $\A=A+i\phi$ is flat
```

**定位命令（PowerShell）**

```powershell
Select-String -Path '08_source_code/SY02-116_规范理论与野分歧/工程文件/work/src_body.tex' -SimpleMatch 'can be modeled by abelian' -Encoding UTF8
Select-String -Path '08_source_code/SY02-116_规范理论与野分歧/工程文件/work/src_body.tex' -SimpleMatch 'sufficient for modeling the local singularity' -Encoding UTF8
Select-String -Path '08_source_code/SY02-116_规范理论与野分歧/工程文件/work/src_body.tex' -SimpleMatch 'begin{pmatrix}v& b' -Encoding UTF8   # L359, 式 (2.7) 的非对角 b,c
Select-String -Path '08_source_code/SY02-116_规范理论与野分歧/工程文件/work/src_body.tex' -SimpleMatch 'complex-valued connection' -Encoding UTF8   # calligraphic \A
# 原始 e-print（本次下载到临时目录）: C:\Users\admin\AppData\Local\Temp\dv_20261222_3\witten_src\wild.tex L174-181, L449-454, L2424
# 下载: curl.exe -sL https://arxiv.org/e-print/0710.0631 -o witten_src.bin; tar -xf witten_src.bin -C witten_src
```

---

## n=13 `mloc/concept/n-homology` — pass / high

无 issue。

pass 的关键一手定位：
- `mloc.pdf`（`datasets/_audit/third_party_2026-11-26/tmp/sources/mloc.pdf`）PDF p.47 页眉印刷 43、p.48→44、p.49→45：定义在 p.47 开头；Lemma 2.1 p.47；Lemma 2.2 p.48；Cor 2.3/2.4 p.49。
- 中译源码 `08_source_code/SY07-11_局部化与约化李群的表示论（Miličić）/源码/chapters/ch03b.tex`：定义/引理 2.1 行 4–33；引理 2.2/推论 2.3/2.4 行 37–93。
- 第 4 章标准复形说法：`mloc.pdf` 印刷 p.90（PDF p.94）§4 开头。

**定位命令（PowerShell）**

```powershell
pdftotext -layout -f 47 -l 49 datasets/_audit/third_party_2026-11-26/tmp/sources/mloc.pdf -   # 逐页对照印刷 43-45（偏移 -4）
Get-Content '08_source_code/SY07-11_局部化与约化李群的表示论（Miličić）/源码/chapters/ch03b.tex' -Encoding UTF8 | Select-Object -Index (3..32),(36..92)   # 4-33,37-93 行
```

---

## n=14 `ggl15/concept/loop-operator-algebra` — issue / high


### issue 1：`definition.text`（major，definition）

card_says（JSON 原文子串）: `单连通情形取 R=1`

problem: 把原文的条件 simply-laced（单根等长，ADE 型）误写成 simply connected（单连通）。二者不同：PSU(2) 单连通性失败但属于 simply-laced，仍是 R 可取 1 的情形；反之非 simply-laced 的 B/C/F/G 型即便某些群单连通也不在此结论。原文 p.22 §4.8 明确写『For simply-laced groups one can define Montonen-Olive duality so that R = 1.』

should_be: 把『单连通情形取 R=1』改为『simply-laced（单根等长）群可取 Montonen–Olive 对偶使 R=1』；不要把单连通与单根等长混用。


**evidence 1.1** kind=`pdf` ref=`ggl15底本.pdf PDF p.22 §4.8（printed p.21；行 23–24 跨行；ﬁ 连字保留）`

```text
For simply-laced groups one can deﬁne Montonen-
Olive duality so that R = 1.
```

**evidence 1.2** kind=`tex` ref=`Kapustin–Saulina arXiv:0710.2097 工程文件/work/src_body.tex L1031–1032（PDF p.22 §4.8）`

```text
For simply-laced groups
one can define Montonen-Olive duality so that $\frR=1$.
```

### issue 2：`key_points[1]`（major，definition）

card_says（JSON 原文子串）: `单连通取 1`

problem: key point 再次把 R=1 的条件写成『单连通』，与 p.22 原文『simply-laced groups』不符；这会把单连通但非单根等长的群，以及非单连通但 simply-laced 的 PSU(2) 放错类。

should_be: 改为『R²∈W；simply-laced（单根等长）时可取 R=1』（若只谈论单连通且 simply-laced，需同时保留两个条件，不能替换）。


**evidence 2.1** kind=`pdf` ref=`ggl15底本.pdf PDF p.22 §4.8（printed p.21）`

```text
For simply-laced groups one can deﬁne Montonen-
Olive duality so that R = 1.
```

**evidence 2.2** kind=`tex` ref=`工程文件/work/src_body.tex L1030–1032（arXiv:0710.2097，PDF p.22 §4.8）`

```text
For simply-laced groups
one can define Montonen-Olive duality so that $\frR=1$.
```

**定位命令（PowerShell）**

```powershell
Select-String -Path '08_source_code/SY02-113_Wilson-tHooft算符代数（Kapustin-Saulina）/工程文件/work/pages/p022.txt' -Pattern 'simply-laced groups' -Context 0,1 -Encoding UTF8   # PDF p.22 = printed p.21
Select-String -Path '08_source_code/SY02-113_Wilson-tHooft算符代数（Kapustin-Saulina）/工程文件/work/src_body.tex' -SimpleMatch 'For simply-laced groups' -Context 0,1 -Encoding UTF8   # L1031-1032
```

---

## n=15 `gw06/concept/theta-shift-t` — issue / high


### issue 1：`key_points[5]`（major，internal）

card_says（JSON 原文子串）: `作格平移时只模 $2\\pi i$ 不变`

problem: 把方向说反：原文 Witten p.22 §2.5 说常数项 −πiD∩D Trαη 在 α 或 η 作格平移时『is not invariant mod 2πi』。该 term 的变化属于 πiZ 而不一定属于 2πiZ；D∩D 与 Trλη 都为奇数时 e^{−ÎI} 变号。卡说『只模 2πi 不变』会让人以为它是模 2πi 良定义的，正好与原文及本卡下一句的线丛截面/变号结论相反。

should_be: 改为『该常数项在 α 或 η 作格平移时并不模 2πi 不变（变化量∈πiZ；当 D∩D 与 Trλη 都为奇数时 e^{−ÎI} 变号），故当 D∩D≠0 配分函数是 T×{}^L T 上复线丛的截面，而不是 α,η 的复值函数』。


**evidence 1.1** kind=`pdf` ref=`gw06.pdf 印刷 p.22 §2.5（PDF p.23；arXiv:hep-th/0612073v2）`

```text
The constant term −πiD ∩ D Tr αη that we included in the action is not invariant
mod 2πi under lattice shifts of α or η.
```

**evidence 1.2** kind=`tex` ref=`gw06 e-print ramified.tex L1405–1407（p.22 §2.5；中译 s02b-duality.tex:630 作『并不模 2πi 不变』）`

```text
The constant term $-\pi i  D\cap D\,\Tr\,\alpha\eta$ that we
included in the action is not invariant mod $2\pi i$ under lattice
shifts of $\alpha$ or $\eta$.
```

### issue 2：`annotations[0].text`（major，internal）

card_says（JSON 原文子串）: `在 $\\alpha$ 作格平移时只模 $2\\pi i$ 不变`

problem: 注解重复同一反向说法『只模 2πi 不变』，但同句随后说『当 D∩D 与 Trλη 都为奇数时 e^{−ÎI} 变号』——变号恰说明 ÎI 改变 πi（mod 2πi 非零），不是模 2πi 不变。原文 p.22 明言 not invariant mod 2πi；中译 L630 也作『并不模 2πi 不变』。注解的物理解释（不是纯 c 数可丢弃、是线丛截面）方向正确，但『只模 2πi 不变』必须改掉。

should_be: 改为『该常数项在 α 或 η 作格平移时并不模 2πi 不变（变化量∈πiZ；当 D∩D 与 Trλη 都为奇数时 e^{−ÎI} 变号）』；保留后面的线丛截面结论。


**evidence 2.1** kind=`pdf` ref=`gw06.pdf 印刷 p.22 §2.5（PDF p.23）`

```text
The constant term −πiD ∩ D Tr αη that we included in the action is not invariant
mod 2πi under lattice shifts of α or η.
```

**evidence 2.2** kind=`tex` ref=`gw06 e-print ramified.tex L1405–1407（p.22 §2.5）`

```text
The constant term $-\pi i  D\cap D\,\Tr\,\alpha\eta$ that we
included in the action is not invariant mod $2\pi i$ under lattice
shifts of $\alpha$ or $\eta$.
```

### issue 3：`sources[0].pages`（minor，sources）

card_says（JSON 原文子串）: `"pages": [19, 21]`

problem: 声明来源只覆盖印刷 p.19–21（PDF p.20–22），anchor 也只到中文 TeX L620（式 (2.50) 末）；但卡自己在 key_points[1] 与 pitfalls[3] 引用了 G 非单连通时的式 (2.51) T^k:τ→τ+k、η→η−kα。该式在原文印刷 p.22=PDF p.23（gw06 文本 p.22，ramified.tex L1418–1423；中译源码 L645–654），超出声明范围，核查者按卡源范围取不到该主张的证据。

should_be: 把 sources[0] 扩为 pages=[19,22]、pdf_pages=[20,23]，anchor 延伸至 s02b-duality.tex:452–655（至少到 L654 的 (2.51) 完），或把 key_points[1]/pitfalls[3] 的 (2.51) 降为有独立出处的补充。


**evidence 3.1** kind=`tex` ref=`gw06 原始 e-print ramified.tex L1418–1423（印刷 p.22 / PDF p.23，式 (2.51)）`

```text
This discussion generalizes straightforwardly to the case that $G$
is not simply-connected and the instanton number takes values in
${1\over k}\Z$.  One considers the symmetry $T^k:\tau\to\tau+k$,
and the same derivation shows that it acts as
\eqn\zimax{\eqalign{\eta&\to\eta-k\alpha\cr \alpha&\to
\alpha.\cr}}
```

**evidence 3.2** kind=`tex` ref=`中译 s02b-duality.tex:645–654（式 (2.51)；anchor 止于 :620）`

```text
这一讨论可直接推广到 $G$ 不单连通、瞬子数取值于
${1\over k}\Z$ 的情形。此时考虑对称性 $T^k:\tau\to\tau+k$，
同样的推导表明它作用为

% 式 (2.51)
\setcounter{equation}{50}
\begin{equation}\label{eq:2.51}
  \begin{aligned}\eta&\to\eta-k\alpha\\ \alpha&\to
\alpha.\end{aligned}
\end{equation}
```

**定位命令（PowerShell）**

```powershell
pdftotext -layout -f 23 -l 23 datasets/_audit/third_party_2026-11-26/tmp/sources/gw06.pdf - | Select-String -SimpleMatch 'not invariant'
pdftotext -layout -f 23 -l 23 datasets/_audit/third_party_2026-11-26/tmp/sources/gw06.pdf - | Select-String -SimpleMatch 'One considers the symmetry'
Select-String -Path 'C:\Users\admin\AppData\Local\Temp\dv_20261222_3\gw06_src\ramified.tex' -SimpleMatch 'is not invariant mod' -Encoding UTF8   # L1406
Select-String -Path '08_source_code/SY02-06_规范理论、分歧与几何朗兰兹纲领/源码/sections/s02b-duality.tex' -SimpleMatch 'eq:2.51' -Encoding UTF8   # L651, 式 (2.51) 在第 645-654 行；anchor 止于 620
# 下载原始 e-print: curl.exe -sL https://arxiv.org/e-print/hep-th/0612073 -o gw06_src.bin; tar -xf gw06_src.bin -C gw06_src
```

---

## 自检（Python，未用 --append-ledger、未改 datasets/**）

```text
5 records；每卡 checks >= 4 且 aspect 覆盖 A/B/C；verdict=issue ⇔ issues 非空；每条 issue 必带 severity/aspect/field/card_says/problem/should_be/evidence；每条 evidence 的 quote 均能在对应一手源抽取中按空白规范化后命中；card_says 去空白后逐字是卡 JSON 原文子串。
用 sample.items[10..14] 生成的临时子样本运行 check_daily.py（records 的 n 临时改为 1..5，仅用于校验器）：checked 5 row(s): 0 error(s), 0 warning(s)。最终 agent3.json 的 n 为 11..15。
```

