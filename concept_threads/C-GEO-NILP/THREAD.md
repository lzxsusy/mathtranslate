# C-GEO-NILP · 全局幂零锥：两个全局 Nilp 与一个局部 Nilp

> 状态：**release_candidate（source_checked 9/9；B2 r1 19 → r2 23 → r3 24 → r4 27 → r5 27 → r6 24 → r7 28/30 pass，0 hard failures；KaTeX 83 公式 0 错；page_pdf 9/9 文本定位，未人工逐页核）**。第四条概念 thread；结构闸门 v2 已过，不是人工签收稿。
> 机器可读：`thread.json`；任务：`tasks.jsonl`；候选：`candidates.jsonl`。

## 1. 概念卡

| 项 | 内容 |
|---|---|
| 概念 | 两个全局 Nilp（Higgs 侧 `Nilp_H` / 谱侧 `Nilp_spec`）+ 一个局部 `Nilp(\check g*)/\check G` |
| 核心区分 | `Nilp_H=h^{-1}(0)⊂T^*Bun_G`（源书 ch13 写作 `Nilp`）；`Nilp_spec⊂Sing(LocSys_{\check G})`（源书 ch10 写作 `Nilp`）；两者同名不同义。 |
| 局部模型 | `Tor_x^d≅N_d/GL_d`；`\widetilde{Tor}^d→Tor^d` 是 Grothendieck–Springer 解消。 |
| 用途 | `Shv_Nilp(Bun_G)` 的奇异支撑上界；`IndCoh_Nilp(LocSys)` 的谱侧修正；Betti 猜想。 |
| 不覆盖 | 一般特征/正特征、完整 l-进分歧、所有奇异纤维分类。 |

**局部槽位**：E4 的 `Nilp(\check g*)/\check G` 是导出 Satake 谱 Hecke 叠里的局部幂零锥商栈；E6 的 `Tor_x^d≅N_d/GL_d` 是 x 处形式圆盘上的局部模型。GL_d 下二者作为商栈同为 `N_d/GL_d`，但 E4 是谱侧支撑、E6 是 Higgs 侧形式圆盘模型，不能互替；也不能把 E4 的局部 Nilp 当成全局 `Nilp_spec` 的纤维。

**Nilp_irreg 的“正则”**：指 E1 上下文的一般位置正则轨迹（不是正则半单）；`Nilp_irreg` 是它的闭补集（去掉正则部分）。

## 2. 证据链（9 条）

| ID | 源文件:行 | 关系 | 作用 | 缺口 |
|---|---|---|---|---|
| E1 | `08_source_code/SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版/源码/chapters/ch13.tex:88-92` | definition | Higgs 侧：T^*Bun_G=Higgs_G，Hitchin 映射 h，源书写作 Nilp=h^{-1}(0)=Nilp_H；Nilp_irreg 是其中一般位置正则轨迹的闭补集（去掉正则部分）。 | 只到 h^{-1}(0) 与 Nilp_irreg 的定义；没有给奇异纤维的完整分类；PDF 页 83 为文本定位，未人工核。 |
| E2 | `08_source_code/SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版/源码/chapters/ch11.tex:91-106` | definition | 逐点定义 Nilp_glob：φ_x 在每一点都属于李代数幂零锥 N_{g*}；并明确写出 Nilp_glob=h^{-1}(0)（Hitchin 映射的零纤维）。 | 只给定义与等价；等价由不变多项式分离零锥（Chevalley）给出，是定义级事实，不是深定理；没有给奇异纤维完整分类或 PDF 页核。 |
| E3 | `08_source_code/SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版/源码/chapters/ch10.tex:60-63` | definition | 谱侧另有一个 Nilp_spec：Sing(LocSys_{\check G})（T^*LocSys 的导出版本）中 A_x 逐点幂零的全局幂零水平场；IndCoh_Nilp 由奇异方向落在它里面的 ind-凝聚层组成。原书 ch13 与 ch10 分别用裸 Nilp 指这两个对象；本 thread 用 Nilp_H / Nilp_spec 区分。 | 没有展开 Sing(LocSys) 的导出几何；没有给出 Nilp_H→Nilp_spec 的映射；同名不同义需靠本 thread 的注记区分。 |
| E4 | `08_source_code/SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版/源码/chapters/ch10.tex:80-83` | application | 导出 Satake 的谱侧是 IndCoh_{Nilp(\check g*)/\check G}(Hecke^spec)；这里的 Nilp 是局部幂零锥商栈，不是 E3 的全局 Nilp_spec；下标限制奇异支撑，普通 QCoh 看不见。注意：本条 quote 的后半是译注（引 nLab/AG15），不是原书正文。 | 只给导出 Satake 的结论与背景直觉；没有给完整证明；局部 Nilp(\check g*)/\check G 与 E3 的全局 Nilp_spec 只是局部-整体类比，不能直接等同。 |
| E5 | `08_source_code/SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版/源码/chapters/ch11.tex:115-124` | application | Betti 幂零支撑猜想：Shv^all_Nilp(Bun_G) ≃ IndCoh_Nilp(LocSys^Betti_{\check G})；并给环面检验、Hecke 特征层、紧生成三项检验。 | 这是猜想，不是定理；l-进情形要换成受局限变体 LocSys^restr，本文没有展开。 |
| E6 | `08_source_code/SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版/源码/chapters/ch04.tex:173-184` | special_case | 局部模型：Tor_x^d ≅ N_d/GL_d；\widetilde{Tor}^d→Tor^d 是 Grothendieck–Springer 解消，限制到 Tor_x^d 是幂零锥的 Springer 解消；Springer 层按 S_d 表示/幂零轨道分解。 | 只给 x 的 étale 局部/形式圆盘模型；只对 GL_d/Laumon 局部故事，不是一般曲线的整体定理。 |
| E7 | `08_source_code/SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版/源码/chapters/ch07.tex:101-109` | analogue | Grothendieck–Springer 层的抛物限制定理：复形 (p/P→m/M)_!(p/P→g/G)^* Spr_g 是从两个特征多项式正则且互不相交的轨迹作出的 IC 延拓，Weyl 局部系统由 S_d 单值作用限制到 S_{d1}×S_{d2}。 | 只给 GL_d、P=P_{d1,d2} 的抛物情形；一般 G / 一般抛物没有展开；源文用 regular，但中译与英文原词的精确对应未独立核，不要把它扩展成正则半单判定。 |
| E8 | `08_source_code/SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版/源码/chapters/ch10.tex:139-157` | definition | 微局部奇异支撑 SS(F)⊂T^*Y 是闭锥；层是局部系统当且仅当 SS 包含于零截面；quote 主体是原书正文（ch10.tex:139-140、145-157 primary），仅 141-143 是 transnote（引 nLab/BZN16，二手）；151-157 `definition*` 给出 Nilp_glob 与 Shv_Nilp。 | 微局部分析的解析/拓扑细节没有展开；与 D 模特征簇的对应只给类比；仅 141-143 译注为二手，139-140、145-157 为原书 primary；158 行收尾句未引。 |
| E9 | `08_source_code/SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版/源码/chapters/ch13.tex:96-104` | boundary | 微局部定理：Shv_{Nilp_irreg}(Bun_G)=Shv_Nilp(Bun_G)^{anti-temp}；支撑避开一般位置正则幂零轨迹，等价于反温和。 | 只给 Nilp_irreg 的边界版本；不是所有 Nilp 支撑层都反温和，也不是完整分类。ch13.tex:93-95 明确：非正则指不在一般位置正则，不要求每点非正则。 |

### 2.1 成对关系

| 从 | 到 | 关系 | 说明 |
|---|---|---|---|
| E1 | E2 | **restatement** | 同一 Higgs 侧对象的跨章写法：ch13 写 Nilp=h^{-1}(0)，ch11 写 Nilp_glob 的逐点定义并说明等价于 h^{-1}(0)；不是两个不同对象。 |
| E1 | E3 | **analogue** | ch13 的 Nilp 是 Nilp_H=Nilp_glob；ch10 的 Nilp 是 Nilp_spec⊂Sing(LocSys)。两侧在几何 Langlands 中配对，但 E1/E3 没有给出 Nilp_H→Nilp_spec 的锥映射，不能把“对偶”写成具体等价。 |
| E2 | E8 | **refinement** | E8 的 Shv_Nilp 用 E2 的 Nilp_glob 定义奇异支撑上界；E2 是定义，E8 是微局部范畴版本。 |
| E3 | E4 | **analogue** | E4 的导出 Satake 用局部幂零锥商栈 Nilp(\check g*)/\check G 作为 IndCoh 的支撑范围；它是 E3 全局 Nilp_spec 的局部类比，不是同一个对象。 |
| E2 | E5 | **application** | E5 的 Betti 猜想把 Higgs 侧 Nilp_glob 的支撑条件搬到 Betti 自守侧。 |
| E3 | E5 | **analogue** | E5 是 Betti 版本；E3 是 de Rham/谱侧版本，二者是类比，不是同一个定理。 |
| E6 | E7 | **analogue** | E6 是 GL_d 的局部 Springer 解消；E7 是 GL_d、P=P_{d1,d2} 的整体抛物限制；E7 不是 E6 的简单精细化，而是另一条 GS 层定理，二者是局部-整体类比。 |
| E5 | E9 | **boundary** | E5 的 Shv_all_Nilp 与 E9 的 anti-temp 子范畴是边界关系：E9 只处理 Nilp_irreg，不是全部 Nilp。 |

## 3. 真正值得教给模型的差异

1. ch13 的 Nilp 就是 Nilp_H=Nilp_glob=h^{-1}(0)⊂T^*Bun_G；ch10 的 Nilp 是 Nilp_spec⊂Sing(LocSys_{\check G})。两者同名不同义；不能因为都叫 Nilp 就互相替换，也不能把谱侧对象写成 LocSys 本身。

2. Nilp_H=h^{-1}(0) 包含零截面（φ=0，其像≅Bun_G），但一般还包含非零幂零 Higgs 场；Bun_G 是底叠，零截面才是 T^*Bun_G→Bun_G 的截面，不能把 Nilp_H 等同于 Bun_G。

3. IndCoh_Nilp 不是 QCoh，也不是无条件的 IndCoh：它要求奇异支撑落在 Nilp 中；普通 QCoh 看不见奇异支撑，因而在导出 Satake/GLC 中不够。

4. Betti 幂零支撑猜想是猜想，不是定理；它断言 Shv^all_Nilp(Bun_G) 与 IndCoh_Nilp(LocSys^Betti) 等价，并附带紧生成性等检验；E5 只给三项检验，不是必要性证明。

5. 局部 Springer 模型 Tor_x^d≅N_d/GL_d 与整体 Grothendieck–Springer 抛物限制不是同一句话：前者是 x 处的形式圆盘模型（GL_d），后者是 GL_d、P=P_{d1,d2} 的抛物限制 IC 陈述。

6. E4 的 Nilp(\check g*)/\check G 是局部幂零锥商栈，不是 E3 的全局 Nilp_spec；前者用于导出 Satake 的谱 Hecke 叠，后者用于全局 IndCoh_Nilp(LocSys)。

7. 源书有两个“Nilp”写法：ch13 的 Nilp=Nilp_H，ch10 的 Nilp=Nilp_spec；本 thread 用下标区分。任何不带下标的 Nilp 都必须先问“哪一章/哪个叠”。

8. Nilp_H 是 Hitchin 映射 h 的零纤维；零纤维通常是奇异纤维，不能由“稳定/光滑部分是 Lagrangian 纤维化”直接推出 Nilp_H 是 T^*Bun_G 中的 Lagrangian。Hitchin 纤维化的 Lagrangian 性/SS 上界是外部几何背景，不是 E1–E9 的 sourced 结论；不要把第 8 条当作证据链内容，也不要把“零纤维”与“光滑部分的 Lagrangian 纤维”混为一谈。

> 注：`thread.json` 的 `differences` 只列 6 条可教学差异；第 7 条同名记号点已并入第 1 条，第 8 条是外部几何背景，不作为差异或证据。

## 4. 记号（源书同名冲突必须显式标注）

源书 ch13 与 ch10 都写 `Nilp`，但分别指 `Nilp_H` 与 `Nilp_spec`；本 thread 不沿用裸 `Nilp`。范畴名里的 `IndCoh_Nilp(LocSys)` 下标指 `Nilp_spec`；`Shv_Nilp(Bun_G)` 下标指 `Nilp_H`。

| 记号 | 含义 |
|---|---|
| Nilp_H / Nilp_glob | Higgs 侧：Nilp_H=h^{-1}(0)⊂T^*Bun_G；φ_x∈N_{g*} 对每点成立；源书 ch13 写作 Nilp。 |
| Nilp_spec | 谱侧：Sing(LocSys_{\check G})（T^*LocSys 的导出版本）中 A_x 逐点幂零的全局幂零水平场；源书 ch10 写作 Nilp。 |
| Nilp(\check g*)/\check G | 局部幂零锥商栈；导出 Satake 的谱 Hecke 叠里的支撑范围，不是全局 Nilp_spec。 |
| SS(\cF) | 微局部奇异支撑，T^*Y 中的闭锥；局部系统当且仅当 SS 落在零截面。 |
| IndCoh_Nilp | 奇异支撑落在 Nilp_spec（谱侧）中的 ind-凝聚层全子范畴；不是普通 QCoh。Shv_Nilp(Bun_G) 的下标则指 Nilp_H（Higgs 侧）。 |
| Spr_g | Grothendieck–Springer 层/解消；E6/E7 的局部与抛物版本。 |
| \widetilde{Tor}^d→Tor^d | E6 的局部解消；限制到 Tor_x^d 是幂零锥的 Springer 解消。 |
| \cN_d | gl_d 中的幂零锥；Tor_x^d≅N_d/GL_d 的局部模型。 |
| LocSys_{\check G} | 谱侧局部系统叠；Nilp_spec 住在它的奇异叠 Sing(LocSys) 里，不在 LocSys 本身。 |
| Nilp_Betti | Betti 侧的幂零锥（LocSys^Betti 上）；E5 的 IndCoh_Nilp(LocSys^Betti) 下标指它，不是 de Rham 的 Nilp_spec；本 thread 不声称二者同锥。 |
| Sing(LocSys_{\check G}) | T^*LocSys 的导出奇异叠/derived cotangent stack；不是 LocSys 的奇异轨迹，也不是 LocSys 本身；Nilp_spec 是它里面的锥。Nilp_spec 包含 A=0 的零截面，其像≅LocSys；但 Nilp_spec 不是 LocSys 本身。 |

## 5. 任务样本（11 条，均为 candidate；训练样本，不是 hold-out）

| ID | 类型 | 任务 | 证据 | 难度 |
|---|---|---|---|---|
| T01 | compare_statements | 两种“全局 Nilp”（源书都写作 Nilp）分别在哪个叠上？为什么不能把 Nilp_H 与 Nilp_spec 当成同一个对象？ | E1,E2,E3 | hard |
| T02 | explain_mechanism | Nilp_H=h^{-1}(0) 为什么包含零截面（其像≅Bun_G）？它是否等于 Bun_G？用零截面与非零幂零 Higgs 场解释。 | E1,E2 | medium |
| T03 | state_theorem | 写出微局部奇异支撑 SS(F) 的定义，并说明“F 是局部系统”与“SS(F) 落在零截面”的关系。 | E8 | medium |
| T04 | state_theorem | 陈述 Betti 幂零支撑猜想；E5 给了哪三项检验、各检验什么？它是否构成“为什么必须”的证明？ | E5 | hard |
| T05 | explain_mechanism | 导出 Satake 中为什么用 IndCoh_{Nilp(\check g*)/\check G} 而不是普通 QCoh？这里的 Nilp 是局部还是全局？ | E4 | hard |
| T06 | explain_mechanism | 在 x 的局部模型里，Tor_x^d 与 N_d/GL_d 是什么关系？\widetilde{Tor}^d→Tor^d 限制到 Tor_x^d 后又是什么？ | E6 | medium |
| T07 | state_theorem | 写出 Grothendieck–Springer 层的抛物限制复形，并说明 Weyl 局部系统如何限制。 | E7 | hard |
| T08 | error_detection | 找出并修正三句话：(a) “Nilp_H=Bun_G”；(b) “Nilp_spec=Nilp_glob”；(c) “IndCoh_Nilp=QCoh”。 | E1,E2,E3,E4 | hard |
| T09 | boundary | Shv_{Nilp_irreg}(Bun_G)=Shv_Nilp(Bun_G)^{anti-temp} 说明了什么？它是否覆盖所有 Nilp 支撑层？ | E9 | medium |
| T10 | compare_statements | 比较 E5（Betti 猜想）与 E3（de Rham 谱侧定义）：对象、侧、是否定理；为什么不能把 Betti 猜想当成 de Rham 定理？ | E3,E5 | hard |
| T11 | cross_source_synthesis | 原书 ch13 与 ch10 都写 Nilp，各指什么？为什么本 thread 必须加 Nilp_H/Nilp_spec 下标注记？ | E1,E2,E3 | hard |

## 6. 验收状态

- [x] 9 条源文逐条对到实际文件/行号；quote 逐字取自 TeX；B2 r7 已独立核 9/9 quote 与源文归一化逐字一致。
- [x] 任务均绑定 evidence_id；expected 不超出证据范围。
- [~] PDF 页码：9/9 已用 `pdftotext -layout` 文本定位（E2=73 等）；尚未人工逐页核。
- [x] KaTeX 渲染 83 个公式，0 错（`KATEX_REPORT.json`）。
- [x] E4/E8 的译注来源与正文分层；E8 evidence 为 `ch10.tex:139-157`，quote 含 `Shv_Nilp` 的 `definition*`。
- [x] source_checked 分层：E4 是 transnote secondary；E8 是 mixed（139-140、145-157 primary；141-143 secondary）。
- [x] AI 读者 B0 5/6；B2 r5 27/30 fail（0 HF）；B2 r6 24/30 fail（0 HF；E8 分层错、THREAD 陈旧、E7 overclaim）；r7 28/30 pass（0 HF，三项 MAJOR 已核销）。
- [-] Owner/人工复读：按用户标准由 AI 读者判定，人工复读不是门槛；保留为信息项。

## 7. 卡级候选

| 卡 | anchor | 对应证据 | 说明 |
|---|---|---|---|
| `GL.C.glc.global-nilpotent-cone-higgs` | `ch11.tex:91-99` | E2 | 定义卡；anchor 在 SY02-33，quote 为空，需补逐字 quote。 |
| `GL.C.glc.nilpotent-cone-microsupport` | `ch10.tex:139-157` | E8 | 微支撑卡；anchor 与 evidence 均 139-157（139-140、145-157 为原书 primary；141-143 为译注二手）；quote 为空。 |
| `GL.C.glc.betti-nilpotent-conjecture` | `ch11.tex:115-124` | E5 | Betti 猜想卡；anchor 在 SY02-33，quote 为空；不要把猜想当定理。 |
| `GL.C.glc.grothendieck-springer-parabolic-restriction` | `ch07.tex:101-109` | E7 | 抛物限制卡；anchor 在 SY02-33，quote 为空。 |

**注意**：这 4 张卡均属 glc SY02-33；`sources[0].quote` 为空，anchor 只证明位置，不证明逐字；补 quote 前保持 `queued`。
- 2026-12-11 重复披露：本条与另一已发布 thread 有 1 条逐字相同 evidence（见 reports/OVERLAP_AUDIT.md），概念分工不同，披露保留。
