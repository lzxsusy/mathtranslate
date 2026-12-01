# ch06b 块交稿报告

块：第 6 章 §6.5–§6.7，前置 §6.4 尾部（6.4.8 证明末句、6.4.9 例）；原书 pp.111–120（底本 PDF p-123–p-132）
译稿：`源码/chunks/ch06b.tex`（578 行、19 703 字符、汉字 4 453 个；不写 `\chapter`）
编译：`tools/check_chunk.py ch06b` → **error 0 / undefined 0 / missing char 0 / Overfull 0**，Underfull 1；xelatex 日志 `Output written ... (9 pages)`

---

## 1. 结构对照（编号一处不缺）

| 原书编号 | 中文标题 | 原书页 | 译稿位置 |
| --- | --- | --- | --- |
| 6.4.8 末句 | 证明续（承接 ch06a） | 111 | 开头无编号句，无 `\statement` 头 |
| 6.4.9 | 例（$V_k(\fg)$ 上的 $\Aut\OO$-作用） | 111 | `\statement{例}{6.4.9}{}` |
| §6.5 | 主构造 | 111 | `\section{主构造}` + `sec:6.5` |
| 6.5.1 | 定义（顶点代数丛 $\mathcal V_X$） | 112 | `\statement{定义}` + `def:6.5.1` |
| 6.5.2 | 坐标与 Zariski 拓扑 | 112 | `\para{6.5.2}` |
| 6.5.3 | 顶点代数丛 | 113 | `\para{6.5.3}` |
| 6.5.4 | 定理–定义（$\mathcal Y_x$ 的典范性） | 114 | `thm:6.5.4` |
| 6.5.5 | 证明（$w=\rho(z)$ 换坐标） | 114 | `\statement{证明}` |
| 6.5.6 | 引理（Huang；式 (6.5.1)） | 115 | `thm:6.5.6` + `eq:6.5.1` |
| 6.5.7 | 证明（$T_\rho$ 表示；式 (6.5.2)） | 115 | `\statement{证明}` + `eq:6.5.2` |
| 6.5.8 | $\mathcal Y_x$ 的对偶描述（式 (6.5.3)） | 116 | `\para{6.5.8}` + `eq:6.5.3` |
| 6.5.9 | 丛 $\mathcal V$ 的结构（式 (6.5.4)） | 116 | `\para{6.5.9}` + `eq:6.5.4` |
| §6.6 | 顶点代数丛上的平坦联络 | 117 | `\section` + `sec:6.6` |
| 6.6.1 | 平坦联络的定义 | 117 | `\para{6.6.1}` |
| 6.6.2 | 顶点代数丛的情形 | 118 | `\para{6.6.2}` |
| 6.6.3 | 定理（$\nabla_{\partial_z}=\partial_z+L_{-1}$） | 118 | `thm:6.6.3` |
| 6.6.4 | 证明（式 (6.6.1)） | 118 | `\statement{证明}` + `eq:6.6.1` |
| 6.6.5 | 注（Takhtajan；式 (6.6.2)） | 119 | `\para{6.6.5}` + `eq:6.6.2` |
| 6.6.6 | 对偶联络 | 119 | `\para{6.6.6}` |
| 6.6.7 | 命题（$\nabla^*\mathcal Y_x=0$） | 119 | `thm:6.6.7` |
| 6.6.8 | 证明 | 120 | `\statement{证明}` |
| 6.6.9 | 推论（$U(\mathcal V_x)$） | 120 | `thm:6.6.9` |
| 6.6.10 | 定理（李代数同态） | 120 | `thm:6.6.10` |
| 6.6.11 | 注（$\mathcal V,\mathcal V^*$ 为 $D$-模） | 120 | `\para{6.6.11}` |
| §6.7 | 文献注记 | 120 | `\section` + `sec:6.7`（5 段） |

编号断言 12 条（例 1、定义 1、定理–定义 1、引理 1、定理 2、命题 1、推论 1、证明 4），9 个 `\para`，全部译出，无跳过、无合并。

**块边界**：起于 p.111 首行 `This expression coincides with $Y(A,z)dz^\Delta$ by Proposition 6.4.4`（接续 ch06a 的 6.4.8 证明，故不另立 `\statement{证明}` 头），止于 p.120 末句「…都归功于 E. Frenkel。」。§6.8（p.121 起）归 ch07。

---

## 2. 公式核对清单（逐条对页面图 p-123…p-132，非文字层）

文字层把丛的花体 $\mathcal V$ 与顶点代数 $V$ 一律拉平成 `V`、把 $\mathcal E$ 拉平成 `E`、把 $\mathcal Y_x$ 拉平成 `Y_x`，以下每条均以页面图为准。

- ✔ p.111 6.4.9：$V_k(\fg)=\Ind_{\fg\otimes\C[[z]]\oplus\C K}^{\widehat\fg}\C_k$（**原书无编号**，用 `\[...\]`）
- ✔ p.111 典范等同 $Aut_x\times_{\Aut\OO}\C[[z]]=\OO_x$、$Aut_x\times_{\Aut\OO}\C((z))=\KK_x$、$V_k(\fg)_x=Aut_x\times_{\Aut\OO}V_k(\fg)$（三式合为两组 display，无编号）
- ✔ p.112 $\mathcal V_x=Aut_x\times_{\Aut\OO}V$；定义 6.5.1 的 $\mathcal V_X=Aut_X\times_{\Aut\OO}V$
- ✔ p.113 分次 $V=\bigoplus_{n=K}^{\infty}$（**原文如此**，漏被加项 $V_n$，见第 3 节）；$V_{\le m}=\bigoplus_{n=K}^{m}V_n$
- ✔ p.114 (6.5.4) 前的 $\langle(z,\varphi),\mathcal Y_x(\imath_z(A))\cdot(z,v)\rangle=\langle\varphi,Y(A,z)v\rangle$
- ✔ p.114 6.5.5 的 $\widetilde{\mathcal Y}_x$ 定义式、$(z,v)=(w,R(\rho)^{-1}\cdot v)$ 与 $(z,\varphi)=(w,\varphi\cdot R(\rho))$、$w-\rho(y)=\rho_y(z-y)$、$\rho_y(t)=\rho(y+t)-\rho(y)$、$(z-y,A)\sim(w-\rho(y),R(\rho_y)^{-1}A)$、汇总式 $\langle(z,\varphi),\widetilde{\mathcal Y}_x(\imath_z(A))\cdot(z,v)\rangle=\langle\varphi,R(\rho)Y(R(\rho_z)^{-1}A,\rho(z))R(\rho)^{-1}v\rangle$ 及等价对
- ✔ (6.5.1) $Y(A,z)=R(\rho)Y(R(\rho_z)^{-1}A,\rho(z))R(\rho)^{-1},\ A\in V$（p.115）
- ✔ p.115 $(T_\rho\cdot X)(A,z)=R(\rho)X(R(\rho_z)^{-1}A,\rho(z))R(\rho)^{-1}$、$\mu_z*\rho_{\mu(z)}=(\mu*\rho)_z$、$v(z)\partial_z=-\sum_{n\ge0}v_nz^{n+1}\partial_z$
- ✔ (6.5.2) 两行 `aligned`：$[\mathbf v,Y(A,z)]+v(z)\partial_zY(A,z)+\sum_{m\ge0}\frac1{(m+1)!}(\partial_z^{m+1}v(z))Y(L_mA,z)$（粗体 $\mathbf v$ 经 p.127 放大确认；$\epsilon$ 在外、$o(\epsilon)$ 收尾）
- ✔ p.115 $\rho_z(t)$ 的两行展开 $\rho(z+t)-\rho(z)=z+t+\epsilon v(z+t)+\cdots-\rho(z)=t+\epsilon\sum_{m>0}\frac1{m!}\partial_z^mv(z)t^m+\cdots$
- ✔ p.116 完美配对 $\Gamma(D_x^\times,\mathcal V^*)\times\Gamma(D_x^\times,\mathcal V\otimes\Omega)\to\C$、$O_\mu=\Res_x\langle\mathcal Y_x,\mu\rangle$、(6.5.3)、$\mu=A\otimes z^ndz\Rightarrow O_\mu=A_{(n)}$
- ✔ p.116 $\rho_y(t)=\rho'(y)t+\frac12\rho''(y)t^2+\cdots$；$\rho_y(t)=\exp\bigl(\sum_{j>0}\nu_j(y)t^{j+1}\partial_t\bigr)\nu_0(y)^{t\partial_t}t$（幂记号，见第 5 节）；$R(\rho_y)^{-1}A=\rho'(y)^\Delta A$；$(dy)^{-\Delta}=\rho'(y)^\Delta(d\rho(y))^{-\Delta}$
- ✔ p.117 两条短正合列 $0\to V_{\le(m-1)}\to V_{\le m}\to V_m\to0$、$0\to\mathcal V_{\le(m-1)}\to\mathcal V_{\le m}\to\mathcal V_m\to0$；$\mathcal V_m\simeq(\Omega^{-m})^{\oplus\dim V_m}$
- ✔ p.117 $\nabla(f\phi)=f\nabla(\phi)+\phi\otimes df$、$\nabla_\xi(\phi)=\langle\nabla\phi,\xi\rangle$、$\nabla_{[\xi,\eta]}=[\nabla_\xi,\nabla_\eta]$、$d=\partial_z\otimes dz$
- ✔ p.118 $\nabla_{\partial_z}=\partial_z+L_{-1}$、$\widetilde\nabla_{\partial_w}=\partial_w+L_{-1}$、$\widetilde\nabla_{\partial_z}=R(\rho_z)\partial_zR(\rho_z)^{-1}+\rho'(z)R(\rho_z)L_{-1}R(\rho_z)^{-1}$
- ✔ (6.6.1)（p.118）及其两个中间式 $R(\rho_z)\partial_zR(\rho_z)^{-1}=\partial_z+\sum_{n\ge-1}F_n(z)L_n$、$R(\rho_z)L_{-1}R(\rho_z)^{-1}=\sum_{n\ge-1}G_n(z)L_n$
- ✔ p.118 $-\sum_{n\ge-1}F_n(z)t^{n+1}\partial_t\cdot t=(\partial_z\cdot\rho_z^{-1}(u))|_{u=\rho_z(t)}=(\partial_z\rho(z+t))^{-1}\rho'(z)-1$（原书此处 `\cdot` 照排）
- ✔ p.118 $-\sum_{n\ge-1}G_n(z)t^{n+1}\partial_t\cdot t=-(\partial_u\cdot\rho_z^{-1}(u))|_{u=\rho_z(t)}=(\partial_z\rho(z+t))^{-1}$
- ✔ p.119 ODE $\frac{\partial R(\rho_z)}{\partial z}=\rho'(z)R(\rho_z)L_{-1}-L_{-1}R(\rho_z)$、(6.6.2) $R(\rho_z)=\exp(-zL_{-1})R(\rho)\exp(\rho(z)L_{-1})$
- ✔ p.119 $\rho(t)=\exp\bigl(\sum_{i>0}v_it^{i+1}\partial_t\bigr)v_0^{t\partial_t}\cdot t$；$\rho_z(t)=\exp(z\partial_t)\exp(\cdots)v_0^{t\partial_t}\exp(-\rho(z)\partial_t)\cdot t$；$\rho_z(t)=\exp\bigl(\sum_{i>0}v_i(z)t^{i+1}\partial_t\bigr)v_0(z)^{t\partial_t}\cdot t$；$R(\rho_z)=\exp\bigl(-\sum_{i>0}v_i(z)L_i\bigr)v_0(z)^{-L_0}$
- ✔ p.119 $\langle\nabla^*\eta,\xi\rangle+\langle\eta,\nabla\xi\rangle=d\langle\eta,\xi\rangle$、$\nabla^*=d-L_{-1}\otimes dz$
- ✔ p.120 $\langle\varphi,(\partial_zY(A,z)-Y(L_{-1}A,z))\cdot v\rangle dz=0$；$U(\mathcal V_x)=\Gamma(D_x^\times,\mathcal V\otimes\Omega)/\operatorname{Im}\nabla$（`\operatorname{Im}`，不用 ℑ）

6 条编号公式（(6.5.1)–(6.5.4)、(6.6.1)–(6.6.2)）与 49 组无编号 display 全部就位；编号公式一律 `\begin{equation}\tag{6.x.y}\label{eq:6.x.y}`，不依赖自动编号。

---

## 3. 原文笔误（2 条，均照排 + 页下【原文如此】+ tsv）

| 页 | 位置 | 原文 | 应为 | 依据 |
| --- | --- | --- | --- | --- |
| 111 | §6.4.9 第 2 段 | `these commutation relations have no pole at k ≠ −h∨` | `k = −h∨` | 交换关系 (6.3.5) 作为 $k$ 的有理函数在临界水平有极点；只有断言极点相消，才能把 $\Der\OO$ 的作用延拓到 $k=-h^\vee$，紧接的「even for $k=-h^\vee$」正用此结论。同段前一处的 $k\ne-h^\vee$ 无误 |
| 113 | §6.5.3 第 2 段 | `V = ⊕_{n=K}^∞`（直和号后无被加项） | `V = ⊕_{n=K}^∞ V_n` | 同书 p.117 同一分次写作 $\bigoplus_{n=K}^\infty V_n$；本页下文 $V_{\le m}=\bigoplus_{n=K}^m V_n$ 亦以 $V_n$ 为被加项 |

两条均未径改原文，公式一个字未动。

---

## 4. 新增术语（7 条已追加到 `工程文件/work/glossary.tsv` 末尾）

| english | 中文 | 依据/备注 | 首现 |
| --- | --- | --- | --- |
| jet scheme | 射流概形 | 原书 §6.5.2；BD 形式几何通行译名 | ch06b |
| étale map | 平展映射 | 原书 §6.5.2；SGA 1 通行译名 | ch06b |
| transition function | 过渡函数 | 原书 §6.5.2 | ch06b |
| quasi-coherent | 拟凝聚 | 原书 §6.5.3 | ch06b |
| canonical bundle | 典范丛 | 原书 §6.5.9（不用「标准丛」） | ch06b |
| total derivative | 全导数 | 原书 §6.6.9 | ch06b |
| ind-group | ind-群 | 原书 §6.7；保留英文前缀，不译作「归纳群」 | ch06b |

另：`torsor 主齐性空间` 表中已有（第 68 行，首现 ch06b），本块首次在正文给出英文括注，未重复追加。正文共 8 处 `\term`（含 torsor），全部与 glossary 一致。

---

## 5. 疑点与说明

1. **节号显示 5.5/5.6**：`check_chunk.py` 对无 `\chapter` 的 b 块只设 `\setcounter{chapter}{5}`（ch06a 的 `\chapter` 之后章号为 6），故单块编译显示 5.5/5.6。译稿开头按 ch05b 先例加了 `\setcounter{section}{4}`（合册时是空操作），合册后为 §6.5/§6.6，无需改动。
2. **$\nu_0(y)^{t\partial_t}$**：p.116 与 p.119 的 `v_0^{t\partial_t}`、`v_0(z)^{-L_0}` 是算子幂记号（$\nu_0^{t\partial_t}=\exp((\log\nu_0)t\partial_t)$，即把 $t$ 缩放 $\nu_0$ 倍），已加译注并在公式中照排为上标形式，未展开改写。
3. **$\underline{\Aut}\OO$**：§6.7 首段原书作带下划线的 ind-群符号，译稿写作 `\underline{\Aut}\OO`；正文其余各处 $\Aut\OO$ 不加下划线，与原书一致。
4. **$\mathbf v$**：6.5.7 中「把 $\sum v_nL_n$ 记作 $\mathbf v$」的粗体经 p.127 放大确认，用 `\mathbf v`；同段的 $\epsilon$ 与 $v(z)$ 不粗。
5. **Underfull 1**：`chunks/ch06b.tex` 第 477–479 行（badness 1946，「反之，若能…」段中 `\mbox{L.~Takhtajan}` 不可断行所致），目视可接受；Overfull 为 0。
6. **原书 p.111 第二处 `k≠−h∨`** 见第 3 节；正文两处都保留原式，只给第二处加注，以免读者误以为两处皆有误。
7. **6.4.9 的句式**：原书「Consider the action of Aut O on [display] induced by…」中 display 打断句子，译稿按中文语序改为「考虑 Aut O 在 [display] 上的作用。它由…诱导而来」，公式本身未动。
8. **页眉**：preamble 的左页眉取 `\leftmark`（由 ch06a 的 `\chapter{顶点代数丛}` 设定），右页眉固定为书名「顶点代数与代数曲线」。单块编译时本块无 `\chapter`，左页眉为空、只显示右侧书名，属正常；合册后左页眉显示「顶点代数丛」，本块无需设置。
9. **$V_k(\fg)_x$ 的字体（块间记号冲突，待负责人裁决）**：原书 p.111 作正体 $V_k(\fg)_x$，本块照排；但 ch06a 第 26 行译注把扭真空模改记作 $\mathcal V_k(\fg)_x$ 并沿用 14 处。建议按原书统一回正体（改 ch06a 并撤其字体约定）；若保留 ch06a 的写法，本块只需改 3 处，文字不动。详见交接单「需要负责人决定的事」第 2 条。

---

## 6. 自检结果

```
tools/check_chunk.py ch06b
error 0 | undefined 0 | missing char 0 | Overfull 0
Underfull 1（lines 477–479，badness 1946）
xelatex: Output written ... (9 pages)
```

- 逐页目视（PyMuPDF 110 dpi 渲染）9 页：无溢出、无缺字、无公式越界；3 条脚注（2 条【原文如此】+ 1 条算子幂记号辨析）均落在正确段落，每条 ≤4 行。
- 页数：工具打印「页数 ?」是日志路径折行导致的解析失败，实际 9 页（preamble + 本块），并非原书 10 页。
- 编号核对：`eq:6.5.1`–`eq:6.5.4`、`eq:6.6.1`–`eq:6.6.2` 齐全且顺序与原书一致；6.4.9 的 $\Ind$ 式与 6.5.8 的配对式原书无编号，译稿亦不编号。
- 块内公式引用改用 `\eqref`（10 处），跨块引用一律写原书编号文本（如「命题 6.4.7」「关系 (6.3.5)」「§6.2.3」「第 8 章」「推论 19.4.14」），因此 `undefined` 恒为 0，不依赖其他块是否已挂入。
