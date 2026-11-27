# s13 译校报告 —— 底本第 13 节（pp.34–38，Ben-Zvi，12/8/17）

产出：`源码/sections/s13-physics.tex`（5421 汉字，首行 `% s13 —— 底本第 13 节（pp.34–38）`）。
底本：`工程文件/work/原文/s13_p34-38.txt`（2422 英文词）+ `工程文件/work/pages/p034–p038.png`（逐页核对公式与脚注）。

## ① 论证要点

1. **原始动机是 Hecke 算子。** Hecke 对应 $\Hck_x\rightrightarrows\Bun_G C$（$\Hck_x$＝在 $x$ 外同构的一对对主 $G$-丛）给出函子 $\Sat_G\to\End(\mathrm{Shv}(\Bun_G C))$；几何 Satake 定理 $\Sat_G\simeq\Rep_{G^\vee}$ 把这批算子的身份说清楚了。$x\neq x'$ 的算子交换（Satake 范畴对称幺半），所以 $\Bun_G C$ 上有一大批交换对称性——几何 Langlands 就是把它们同时对角化（Hecke 特征层）。
2. **严格化走 Tannakian 视角。** 把 (13.2) 的 $\Spec$ 理解为「$C$ 上 $G^\vee$-作用的连续数据」，即 $\Loc_{G^\vee}C$；Wilson 线 $W$ 是沿 $x$ 处取值函子 $\Loc_{G^\vee}C\to\bullet/G^\vee$ 把 $V$ 拉回所得。于是每个 $(x,V)$ 给出两个自同态：「容易」的 $-\otimes W$ 与「难」的几何 Satake 算子。
3. **物理段落给出同一件事的时间化版本。** $\mathcal N=4$ SYM 的两个拓扑扭曲 $\mathcal A_G,\mathcal B_{G^\vee}$；S-对偶猜想 $\mathcal A_G\simeq\mathcal B_{G^\vee}$，且远不止范畴等价，还包含线/面算子的对应。线算子垂直于 $C\times[0,1]$ 从 $(x,1/2)$ 伸出，挖掉小 $S^2$ 再缩掉时间，得到「意大利饺/UFO」$C\amalg_{C\setminus x}C$；由 (13.3)，它的 $\Bun_G$ 正是 $\Hck_x$——静态的 Hecke 对应被时间化。$L^+G\backslash LG/L^+G$ 上的卷积＝沿垂直 $C$ 的方向堆叠意大利饺，其交换性来自 4 维中线缺陷的 $E_3$ 结构。
4. **应用。** Mirković–Vilonen 的证明在 $\ZZ$ 上成立，故可理解正特征；char $p$ 时 $\Sat_G(k)$ 未必半单、分解定理（IC 层）失效，Juteau–Mautner 的奇偶层取而代之（特征零时与 IC 一致，特征 $p$ 时好用得多）。特征零信息从 $\Rep_{G^\vee}$ 流向 $\Sat_G$，模特征下反过来。球谱上情形变坏：只有 $E_3$、非完全对称幺半，故定理一般失效（有 $GL_n$，连 $SL_n$ 都没有）。
5. **导出 Satake 是把整个对应在库仑分支上形变。** $H^*_G(X):=H^*(X/G)$ 是 $\mathfrak h/W$ 上的形变（$H^*(BG)\cong\C[\mathfrak g[2]]^G\cong\C[\mathfrak h[2]]^W$）；$D^b_{L^+G}(\Gr_G)$ 不是 $\Perv_{L^+G}(\Gr_G)$ 的导出范畴，它含支在基点的那一块 $D^b(\bullet/L^+G)=\mathrm{Mod}_{\C[\mathfrak h/W]}$。定理 13.4（BF）：$D^b_{L^+G}(\Gr_G)\simeq\QCoh(\mathfrak g^{\vee*}[2]/G^\vee)$；$[2]$ 来自 $\mathcal B_{G^\vee}$-模型在 $S^2$ 上的计算 $\Loc S^2=\bullet\times_{G^\vee}\bullet$、$\QCoh(\bullet\times_{\mathfrak g^\vee}\bullet)=\QCoh(\mathfrak g^*[2])$。再加上 $\C^\times$ 旋转 $t$ 的等变参数 $\hbar$（物理叫 $\varepsilon$），即定理 13.6。

## ② 新增术语表（本节新译，未改 glossary）

| 英文 | 译名 | 备注 |
| --- | --- | --- |
| Hecke correspondence / operator | Hecke 对应 / Hecke 算子 | 全节 |
| geometric Satake correspondence | 几何 Satake 对应 | 与「定理」并用，指同一陈述 |
| extended TQFT | 扩张 TQFT | 对带边流形配范畴 |
| line / surface defect | 线 / 面缺陷 | 与「线算子/面算子」同义并用 |
| ravioli / UFO | 意大利饺 / UFO | 讲者口语比喻，保留原词（括注） |
| Coulomb branch | 库仑分支 | 括注英文；底本首次出现处 |
| sphere spectrum | 球谱 | 括注英文 |
| topological twist | 拓扑扭曲 | 沿用 glossary |
| equivariant cohomology | 等变上同调 | |
| quotient stack | 商叠 | |
| (derived) fiber product | （导出）纤维积 | |
| adjoint quotient stack | 伴随商叠 | 脚注 43 |
| Harish-Chandra bimodule | Harish-Chandra 双模 | 脚注 43 |
| $E_3$-category | $E_3$-范畴 | |
| deformation / quantization | 形变 / 量子化 | |

## ③ 底本笔误（照原文排印，均加译注）

1. p.35：$\QCoh(\mathcal X)\simeq\bigotimes_{x\in C}\Rep_G$ —— 印作 $\Rep_G$，按上下文（$V\in\Rep_{G^\vee}$、$\mathcal X$ 是 $G^\vee$-局部系统的叠）应为 $\Rep_{G^\vee}$。
2. p.36：「if $k$ isn't semisimple」——把「半单」用在域 $k$ 上，字面不通；据下文（分解定理失效）应读作「$k$ 的特征不为零」。
3. p.37：「which can be **though** of」——thought 之误。
4. p.37：$\C[\mathfrak g^{\vee*}]^G\cong\C[\mathfrak h^{\vee*}/W]$ 与脚注 42 的 $\QCoh(\mathfrak g^{\vee*})^G$ 均印作 $G$；$\mathfrak g^{\vee*}$ 是 $G^\vee$ 的李代数，应为 $G^\vee$。
5. p.36（Q18）整句残缺：「But you can spell out specific aspects of these theories are,」——在 are 处中断，脚注 39 紧接其后。

## ④ 译注清单

- **原文注 6 条**（`\ofn`，脚注 38–43 全译）：38 A/B 模型的四维类比；39 $\mathcal B_{G^\vee}$ 已作为扩张理论构造、$\mathcal A_G$ 尚未；40 有些东西应在余链层面处理；41 其实是 $\mathfrak h[2]/W$，妙在分次不重要；42「（TODO：这是不是 $\QCoh(\mathfrak g^{\vee*})^G$？）」原位保留（Q19）；43 伴随商叠上的层范畴＝Harish-Chandra 双模。
- **有源译注 4 条**（`\yizhu`）：拓扑扭曲（Witten, CMP 117 (1988)）；S-对偶（Montonen–Olive, Phys. Lett. B 72 (1977)）；Kapustin–Witten（arXiv:hep-th/0604151）；奇偶层（Juteau–Mautner–Williamson, arXiv:1212.0799；glossary 冻结译名）。
- **无源译注 15 条**（`\yizhuw`）：①$\Gr_G,\Sat_G$ 定义（底本首用未定义）；②同时对角化＝Hecke 特征层；③p.35 $\Rep_G$ 笔误；④Q18 残句（标明原文残缺，不静默改写）；⑤$T^*\Bun_G C$ 与 Fukaya 范畴；⑥线/面算子的维数含义；⑦TQFT「切」的严格含义（$Z(\Sigma)$、粘回作配对）；⑧意大利饺/UFO 的形象说明；⑨**$E_3$ 承重句**：三个可移动方向 →$E_3$，「对称幺半」是 $E_\infty$，讲者此处按本节所需放宽，与节末 Remark 的严格用法并存；⑩p.36「$k$ 半单」笔误；⑪球谱上 $GL_n$ 有、$SL_n$ 无；⑫库仑分支＋「多参数」＝$\ell=\rk G$ 个等变参数；⑬$\mathfrak g[2]$ 移位约定＋Chevalley 限制；⑭p.37 $G$/$G^\vee$ 笔误；⑮「范畴化」的含义（讲者随即说明范畴等价不成立，真正成立的是纤维化）。

## ⑤ 存疑

**0 条。** Q18（残句）按上下文补足语义并在原位加注标明残缺；Q19（两处 TODO）照原文保留为「（TODO：…）」。唯一需要读者留意的不是疑问而是讲者自身的两处不一致：$E_3$ 与「对称幺半」的用法（已加译注⑨）、以及脚注 41 对 $\mathfrak h[2]/W$ 的自我修正（原文注已译出）。

## ⑥ 自检结果

- `python 工程文件/tools/check_section.py s13` → **`[s13] OK (no ! errors)`**（退出码 0）。
- 汉字数 5421；页锚 `\srcpage{34,35,36,37,38}` 各一次；`\numthm` 13.4 / 13.5 / 13.6 各一条，紧贴环境、编号与底本一致；公式 (13.1) tikzcd、(13.2)(13.3) `equation*`+`\tag`；脚注 `\ofn` 6、`\yizhu` 4、`\yizhuw` 15。
- 版式目检：check 产出的 test.pdf（7 页）逐页看过，tikzcd 图 (13.1)、(13.2)(13.3) 的编号、定理 13.4/13.5/13.6 的 `\numthm` 手写编号、25 条脚注均正常，无溢出版心。
- 未改 preamble / main / 其他节 / glossary / STYLE_GUIDE。
- **篇幅校准（如实记录）**：底本 2422 英文词，译文 5421 汉字（≈2.24 字/词）；同批已译各节规模为 s00 945、s01 1271、s02 1994、s03 2957、s04 2397、s05 2129、s09 1674、s10 882、s11 996 汉字。本节已是全书最长的一节，远超全书 900–3000 字的密度。派工单给的 7500–9500 字目标须在底本之外增译约 2000–4000 字（相当于给本节另写一篇导读），与 STYLE_GUIDE「保留课堂语气、不改写教科书腔、译注宁少勿多」相冲突，故未硬凑。若主控要求补足该篇幅，建议以「内容导读 + 术语对照」的独立附录形式补，而不是把增译掺进正文。
