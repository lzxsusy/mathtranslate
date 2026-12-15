# BLK-005 参考文献与核查笔记

> 课程：Nikita Nekrasov, *Integrable many-body systems and gauge theories*（5 讲），Beijing Summer Workshop in Mathematics and Mathematical Physics 2024（BMPSW-2024），BIMSA，北京。官方英文名为 *Workshop*，不是 *Summer School*。
> 核查日期：2026-12-15。每条尽量给出 arXiv 号或 DOI、年份、可访问 URL，并附一句与本课程的关系；无法核实者另列于第 6 节。

**先看订正与说明（均已核实）**

1. **日期订正**：BMPSW-2024 为 **2024-06-24 至 07-05**；Nekrasov 五讲实际在 **6 月 30 日、7 月 1 日、7 月 3 日、7 月 4 日、7 月 5 日**，不是“整个 7 月”，7 月 2 日为 Igor Krichever 纪念日，无 Nekrasov 报告。
2. **编号订正**：`hep-th/9510014` 不是 Gorsky–Nekrasov 的论文，而是 Chernodub–Polikarpov 的 *Aharonov–Bohm Effect in the Abelian Higgs Theory*。Gorsky–Nekrasov 1995 年正式发表论文应引 `hep-th/9401017`（Nucl. Phys. B 436 (1995) 582–608）；另见 `hep-th/9304047` 与 `hep-th/9401021`。
3. **标题订正**：2009 年 Nekrasov–Shatashvili 是三条记录而非两条：`0901.4744` 题名 *Supersymmetric vacua and Bethe ansatz*，`0901.4748` 题名 *Quantum integrability and supersymmetric vacua*，`0908.4052` 题名 *Quantization of Integrable Systems and Four Dimensional Gauge Theories*；前两条为会议短文，第三条为更完整版本。
4. **标题订正**：`1211.2240` 的准确题名是 *Seiberg-Witten Geometry of Four-Dimensional N=2 Quiver Gauge Theories*，不是“Quiver gauge theories and quantum integrability”；2023 年发表于 SIGMA。
5. **页面限制**：BIMSA 官方日程只标 `(1/5)`–`(5/5)`，**没有分讲标题**；若二手资料给出每讲标题，需另行核实，不应冒充官方日程。

## 0. 官方课程页面与五讲日程

- BIMSA, *Beijing Summer Workshop in Mathematics and Mathematical Physics 2024 — Program*, https://www.bimsa.cn/bmpsw/program.html — 官方日程：逐日列出 Nekrasov 五讲日期、时间、地点（A6-101）与讨论课安排（A7-1）。
- BIMSA, *Course Descriptions — Nikita Nekrasov*（含课程摘要与 5 个 YouTube 录像链接），https://www.bimsa.cn/bmpsw/courses.html — 直接给出本课程官方摘要与五讲视频入口。
- BIMSA, *北京雁栖湖应用数学研究院活动页：Beijing Summer Workshop in Mathematics and Mathematical Physics*（2024-06-24 至 07-05），https://www.bimsa.cn/zh-CN/research_detail/summerMMP.html — 中文官方页，确认日期、地点与主题。

| 讲次 | 日期（北京时间） | 时间 | 地点 | 录像（BIMSA 课程页链接） |
|---|---|---|---|---|
| 1/5 | 2024-06-30（周日） | 11:00–12:30 | A6-101 | https://youtu.be/arYPy3rJtc0 |
| 2/5 | 2024-07-01（周一） | 11:00–12:30 | A6-101 | https://youtu.be/3TUHoEyzYog |
| 3/5 | 2024-07-03（周三） | 11:00–12:30 | A6-101 | https://youtu.be/hC1ZSDV9XP0 |
| 4/5 | 2024-07-04（周四） | 11:00–12:30 | A6-101 | https://youtu.be/KnvAPJf2Zzo |
| 5/5 | 2024-07-05（周五） | 11:00–12:30 | A6-101 | https://youtu.be/SZt6wUVUaYE |

> 官方摘要（节录）：*Elliptic Calogero-Moser and Toda systems, Gaudin and other spin chains are algebraic integrable systems which have intimate connections to gauge theories in two, three, and four dimensions. I will explain two such connections: first, classical, through Hamiltonian reduction and second, quantum, through dualities of supersymmetric gauge theories.*

注：课程属于主题为 *Integrable Systems and Algebraic Geometry* 的首届 BMPSW（2024-06-24 至 07-05），献给 Igor Krichever 的纪念；Nekrasov 的课在第二周；讨论课见官方日程（多数日期为 16:30–18:30，7 月 5 日为 14:00–16:00，A7-1）。Nekrasov 课程条目下未列 PDF 讲义；最接近的成稿为下列 Chaban–Nekrasov 讲义。

## 1. 课程直接讲义与 Nekrasov 核心论文（12 条）

- Chaban, Igor; Nekrasov, Nikita, *Lectures on Gauge theories and Many-Body systems*, arXiv:2512.23099（2025；v2 2026），https://arxiv.org/abs/2512.23099 — 最直接的课程成稿：致谢明言主要据 2024 北京 BMPSW 讲座整理（兼及 2024 Les Houches），56 页、9 道习题，覆盖 CM/Sutherland、2d YM、椭圆 CM、分区测度、秩序/无序与 qq-character。
- Nekrasov, Nikita, *Seiberg-Witten Prepotential from Instanton Counting*, arXiv:hep-th/0206161; Adv. Theor. Math. Phys. 7 (2003) 831–864; DOI:10.4310/ATMP.2003.v7.n5.a4, https://arxiv.org/abs/hep-th/0206161 — 瞬时子计数/Ω-背景的奠基论文，是课程“量子对应”的技术起点与 SW prepotential 的定位点。
- Nekrasov, Nikita; Okounkov, Andrei, *Seiberg-Witten Theory and Random Partitions*, arXiv:hep-th/0306238; Prog. Math. 244 (2006) 525–596; DOI:10.1007/0-8176-4467-9_15, https://arxiv.org/abs/hep-th/0306238 — 用随机分区、自由费米子严格导出 SW 几何与 prepotential，对应讲义第 6 节“Gauge theories and measures on partitions”。
- Nekrasov, Nikita; Shatashvili, Samson, *Supersymmetric vacua and Bethe ansatz*, arXiv:0901.4744; Nucl. Phys. B Proc. Suppl. 192–193 (2009) 91–112; DOI:10.1016/j.nuclphysbps.2009.07.047, https://arxiv.org/abs/0901.4744 — Bethe/gauge 对应第一篇会议短文：Heisenberg/XXZ/XYZ 自旋链分别对应 2d/3d/4d 理论。
- Nekrasov, Nikita; Shatashvili, Samson, *Quantum integrability and supersymmetric vacua*, arXiv:0901.4748; Prog. Theor. Phys. Suppl. 177 (2009) 105–119; DOI:10.1143/PTPS.177.105, https://arxiv.org/abs/0901.4748 — 与上一篇互为姊妹篇，强调量子可积性与超对称真空的一一对应，课程讲自旋链时的入口。
- Nekrasov, Nikita; Shatashvili, Samson, *Quantization of Integrable Systems and Four Dimensional Gauge Theories*, arXiv:0908.4052; in *XVIth International Congress on Mathematical Physics*, World Scientific (2010) 265–289; DOI:10.1142/9789814304634_0015, https://arxiv.org/abs/0908.4052 — Ω-背景的 ε 参数识别为 Planck 常数 ħ，twisted superpotential 成为 Yang–Yang 泛函；课程量子对应的主文献。
- Nekrasov, Nikita; Pestun, Vasily, *Seiberg-Witten Geometry of Four-Dimensional N=2 Quiver Gauge Theories*, arXiv:1211.2240; SIGMA 19 (2023) 047; DOI:10.3842/SIGMA.2023.047, https://arxiv.org/abs/1211.2240 — ADE 箭图理论、Hitchin 系统与自旋链的统一几何，适合课程第 4/5 讲的推广阅读。
- Nekrasov, Nikita; Pestun, Vasily; Shatashvili, Samson, *Quantum geometry and quiver gauge theories*, arXiv:1312.6689; Commun. Math. Phys. 357 (2018) 519–567; DOI:10.1007/s00220-017-3071-y, https://arxiv.org/abs/1312.6689 — 量子几何与箭图规范理论，Yangian/量子仿射/椭圆量子代数；课程“量子几何”方向的代表。
- Nekrasov, Nikita, *Five Dimensional Gauge Theories and Relativistic Integrable Systems*, arXiv:hep-th/9609219; Nucl. Phys. B 531 (1998) 323–344; DOI:10.1016/S0550-3213(98)00436-2, https://arxiv.org/abs/hep-th/9609219 — 5d 理论对应相对论性 Ruijsenaars–Schneider 系统，1/R 起光速作用；课程讲椭圆/相对论版本时的直接前身。
- Nekrasov, Nikita, *Holomorphic Bundles and Many-Body Systems*, arXiv:hep-th/9503157; Commun. Math. Phys. 180 (1996) 587–604; DOI:10.1007/BF02099624, https://arxiv.org/abs/hep-th/9503157 — 椭圆 CM、Gaudin 作为 Hitchin 系统退化；连接第 4 讲“椭圆 CM”与 Hitchin 几何。
- Nekrasov, Nikita; Witten, Edward, *The Omega Deformation, Branes, Integrability, and Liouville Theory*, arXiv:1002.0888; JHEP 09 (2010) 092; DOI:10.1007/JHEP09(2010)092, https://arxiv.org/abs/1002.0888 — Ω-形变同时连到可积系统与 Liouville 理论；课程中 AGT/量子对应交叉处的关键解释。
- Nekrasov, Nikita; Rosly, Alexey; Shatashvili, Samson, *Darboux coordinates, Yang-Yang functional, and gauge theory*, arXiv:1103.3919; Nucl. Phys. B Proc. Suppl. 216 (2011) 69–93; DOI:10.1016/j.nuclphysbps.2011.04.150, https://arxiv.org/abs/1103.3919 — 量子 Hitchin 系统的 Darboux 坐标与 Yang–Yang 泛函，补足 0908.4052 的几何侧。

## 2. BPS/CFT 与 qq-character（5 条）

- Nekrasov, Nikita, *BPS/CFT correspondence: non-perturbative Dyson-Schwinger equations and qq-characters*, arXiv:1512.05388; JHEP 03 (2016) 181; DOI:10.1007/JHEP03(2016)181, https://arxiv.org/abs/1512.05388 — qq-character 的定义与第一组非微扰 Dyson–Schwinger 方程；课程“order/disorder observables”一支的起点。
- Nekrasov, Nikita, *BPS/CFT correspondence II: Instantons at crossroads, Moduli and Compactness Theorem*, arXiv:1608.07272; Adv. Theor. Math. Phys. 21 (2017) 503–583; DOI:10.4310/ATMP.2017.v21.n2.a4, https://arxiv.org/abs/1608.07272 — 交叉瞬时子模空间及其紧性；为 qq-character 的几何实现提供模空间基础。
- Nekrasov, Nikita, *BPS/CFT correspondence III: Gauge Origami partition function and qq-characters*, arXiv:1701.00189; Commun. Math. Phys. 358 (2018) 863–894; DOI:10.1007/s00220-017-3057-9, https://arxiv.org/abs/1701.00189 — gauge origami 与 qq-character 算符；连接分区函数与交叉瞬子。
- Nekrasov, Nikita, *BPS/CFT correspondence IV: sigma models and defects in gauge theory*, arXiv:1711.11011; Lett. Math. Phys. 109 (2019) 579–622; DOI:10.1007/s11005-018-1115-7, https://arxiv.org/abs/1711.11011 — 二维 sigma 模型与缺陷/表面 operator 的 BPS/CFT 构造。
- Nekrasov, Nikita, *BPS/CFT correspondence V: BPZ and KZ equations from qq-characters*, arXiv:1711.11582 (2017), https://arxiv.org/abs/1711.11582 — 从 qq-character 导出 BPZ/KZ 方程，直接对接 Liouville/WZW 与 AGT 侧。

## 3. 经典可积多体系统（11 条）

- Calogero, Francesco, *Ground State of a One-Dimensional N-Body System*, J. Math. Phys. 10 (1969) 2197–2200; DOI:10.1063/1.1664821, https://doi.org/10.1063/1.1664821 — 一维 N 体反平方相互作用基态，Calogero 模型的源头。
- Calogero, Francesco, *Solution of the One-Dimensional N-Body Problems with Quadratic and/or Inversely Quadratic Pair Potentials*, J. Math. Phys. 12 (1971) 419–436; DOI:10.1063/1.1665604, https://doi.org/10.1063/1.1665604 — 含谐振/反平方势的可解模型；课程“CM 系统”的标准定义与可积性出发点。
- Moser, Jürgen, *Three integrable Hamiltonian systems connected with isospectral deformations*, Adv. Math. 16 (1975) 197–220; DOI:10.1016/0001-8708(75)90151-6, https://doi.org/10.1016/0001-8708(75)90151-6 — Lax 对与等谱形变；“Calogero–Moser”中 Moser 一侧的矩阵/三体系统来源。
- Sutherland, Bill, *Quantum Many-Body Problem in One Dimension: Ground State*, J. Math. Phys. 12 (1971) 246–250; DOI:10.1063/1.1665584, https://doi.org/10.1063/1.1665584 — 三角/周期势的 Sutherland 模型；另见同作者 *Exact Results for a Quantum Many-Body Problem in One Dimension*, Phys. Rev. A 4 (1971) 2019, DOI:10.1103/PhysRevA.4.2019。
- Ruijsenaars, S. N. M.; Schneider, H., *A new class of integrable systems and its relation to solitons*, Ann. Phys. 170 (1986) 370–405; DOI:10.1016/0003-4916(86)90097-7, https://doi.org/10.1016/0003-4916(86)90097-7 — 相对论性 Ruijsenaars–Schneider 模型；课程椭圆/5d 一支的直接对象。
- Olshanetsky, M. A.; Perelomov, A. M., *Quantum integrable systems related to Lie algebras*, Phys. Rept. 94 (1983) 313–404; DOI:10.1016/0370-1573(83)90018-2, https://doi.org/10.1016/0370-1573(83)90018-2 — 根系统/Lie 代数框架的量子综述；若指经典有限维版本，则为同作者 Phys. Rept. 71 (1981) 313–400, DOI:10.1016/0370-1573(81)90023-5。
- Toda, Morikazu, *Vibration of a Chain with Nonlinear Interaction*, J. Phys. Soc. Jpn. 22 (1967) 431–436; DOI:10.1143/JPSJ.22.431, https://doi.org/10.1143/JPSJ.22.431 — 指数相互作用晶格；课程“Toda 系统”的原始文献。
- Gaudin, Michel, *Diagonalisation d'une classe d'hamiltoniens de spin*, J. Phys. France 37 (1976) 1087–1098; DOI:10.1051/jphys:0197600370100108700, https://doi.org/10.1051/jphys:0197600370100108700 — Gaudin 自旋 Hamiltonians 的对角化；课程“Gaudin 模型与自旋链”的起点。
- Bethe, Hans, *Zur Theorie der Metalle. I. Eigenwerte und Eigenfunktionen der linearen Atomkette*, Z. Phys. 71 (1931) 205–226; DOI:10.1007/BF01341708, https://doi.org/10.1007/BF01341708 — Bethe ansatz 原始论文；课程“Bethe/gauge”中 Bethe 方程的历史源头。
- Faddeev, L. D.; Takhtajan, L. A., *Spectrum and scattering of excitations in the one-dimensional isotropic Heisenberg model*, J. Sov. Math. 24 (1984) 241–267; DOI:10.1007/BF01087245, https://doi.org/10.1007/BF01087245 — 代数 Bethe ansatz 的经典综述（俄文原版 1981）；课程讲量子反散射方法时的标准参考。
- Krichever, Igor, *Elliptic solutions of the Kadomtsev-Petviashvili equation and integrable systems of particles*, Funct. Anal. Appl. 14 (1980) 282–290; DOI:10.1007/BF01078304, https://doi.org/10.1007/BF01078304 — 椭圆 Calogero–Moser 的 Lax 表述/谱曲线；本课程“椭圆 CM”与 Krichever 纪念主题的直接背景。

## 4. 可积性与规范理论对应（11 条）

- Seiberg, Nathan; Witten, Edward, *Electric–magnetic duality, monopole condensation, and confinement in N=2 supersymmetric Yang–Mills theory*, arXiv:hep-th/9407087; Nucl. Phys. B 426 (1994) 19–52; DOI:10.1016/0550-3213(94)90124-4, https://arxiv.org/abs/hep-th/9407087 — 课程全部“Seiberg–Witten”讨论的出发点；Nekrasov 的 prepotential 即对此理论的非微扰计算。
- Gorsky, Alexander; Nekrasov, Nikita, *Hamiltonian systems of Calogero type and two dimensional Yang-Mills theory*, arXiv:hep-th/9304047; Nucl. Phys. B 414 (1994) 213–238; DOI:10.1016/0550-3213(94)90429-4, https://arxiv.org/abs/hep-th/9304047 — 从 2d Yang–Mills 的哈密顿约化得到 Calogero/Sutherland；课程“经典对应”的第一篇。
- Gorsky, Alexander; Nekrasov, Nikita, *Relativistic Calogero-Moser model as gauged WZW theory*, arXiv:hep-th/9401017; Nucl. Phys. B 436 (1995) 582–608; DOI:10.1016/0550-3213(94)00499-5, https://arxiv.org/abs/hep-th/9401017 — 用 gauged WZW 的 Hamiltonian reduction 统一 Calogero–Moser、Sutherland 与 Ruijsenaars 版本；即订正后的“Gorsky–Nekrasov 1995”。
- Gorsky, Alexander; Nekrasov, Nikita, *Elliptic Calogero-Moser system from two dimensional current algebra*, arXiv:hep-th/9401021 (1994), https://arxiv.org/abs/hep-th/9401021 — 从 SL(N) 流代数给出椭圆 CM 与 Krichever Lax 算符；课程椭圆部分的归约构造。
- Gorsky, Alexander; Krichever, Igor; Marshakov, Andrei; Mironov, Andrei; Morozov, Alexei, *Integrability and Seiberg-Witten Exact Solution*, arXiv:hep-th/9505035; Phys. Lett. B 355 (1995) 466–474; DOI:10.1016/0370-2693(95)00723-X, https://arxiv.org/abs/hep-th/9505035 — 把 SW 精确解重新表述为可积系统/Whitham 层次；连接第 1 讲与第 5 讲。
- Gorsky, Alexander; Mironov, Andrei, *Integrable Many-Body Systems and Gauge Theories*, arXiv:hep-th/0011197 (2000), https://arxiv.org/abs/hep-th/0011197 — 与课程同名的 134 页系统综述（截至 2000 年），最适合作为第一/二讲的宏观背景。
- Donagi, Ron; Witten, Edward, *Supersymmetric Yang-Mills Systems and Integrable Systems*, arXiv:hep-th/9510101; Nucl. Phys. B 460 (1996) 299–334; DOI:10.1016/0550-3213(95)00609-5, https://arxiv.org/abs/hep-th/9510101 — 用 Hitchin 系统/谱曲线描述 N=2 SYM；课程“Hitchin 与规范理论”对应的主要文献。
- Hitchin, Nigel, *Stable bundles and integrable systems*, Duke Math. J. 54 (1987) 91–114; DOI:10.1215/S0012-7094-87-05408-1, https://doi.org/10.1215/S0012-7094-87-05408-1 — Hitchin 系统的奠基论文；课程中 CM/Gaudin 作为其退化的几何框架。
- Gaiotto, Davide; Moore, Gregory W.; Neitzke, Andrew, *Wall-Crossing in Coupled 2d-4d Systems*, arXiv:1103.2598; JHEP 12 (2012) 082; DOI:10.1007/JHEP12(2012)082, https://arxiv.org/abs/1103.2598 — 2d-4d 耦合系统的 BPS 壁穿越与 Hitchin 方程；课程“面缺陷/壁穿越”一支的现代基础。
- Alday, Luis F.; Gaiotto, Davide; Tachikawa, Yuji, *Liouville Correlation Functions from Four-dimensional Gauge Theories*, arXiv:0906.3219; Lett. Math. Phys. 91 (2010) 167–197; DOI:10.1007/s11005-010-0369-5, https://arxiv.org/abs/0906.3219 — AGT 对应；课程把 Ω-形变、Liouville 与可积系统连接起来的中心猜想。
- Aganagic, Mina; Cheng, Miranda C. N.; Dijkgraaf, Robbert; Krefl, Daniel; Vafa, Cumrun, *Quantum Geometry of Refined Topological Strings*, arXiv:1105.0630; JHEP 11 (2012) 019; DOI:10.1007/JHEP11(2012)019, https://arxiv.org/abs/1105.0630 — 用 refined topological strings 解释 Nekrasov–Shatashvili 的“可积系统与 N=2 规范理论”联系；注意这不是 Aganagic–Nekrasov 合著（见第 6 节）。

## 5. 最核心的 5 条

1. **Chaban–Nekrasov, arXiv:2512.23099** — 目前最直接据 2024 北京五讲整理的完整讲义，写导读的首选底本。
2. **Nekrasov, hep-th/0206161** — 瞬时子计数与 SW prepotential 的原始论文，第 3/4 讲的技术核心。
3. **Nekrasov–Okounkov, hep-th/0306238** — 随机分区/自由费米子严格化，支撑讲义第 6 节的测度与极限形状。
4. **Nekrasov–Shatashvili, 0908.4052** — Ω-形变 ↔ 量子化、Yang–Yang 泛函，课程“量子对应”的主文献。
5. **Gorsky–Nekrasov, hep-th/9401017** — 哈密顿约化统一 Calogero–Moser/Sutherland/Ruijsenaars，课程“经典对应”的主文献。

## 6. 未核实/存疑（3 条）

- **[未找到] Aganagic–Nekrasov 合著论文**：arXiv 作者检索（Aganagic + Nekrasov）在核查日无结果；“Quantum geometry…”实为 Nekrasov–Pestun–Shatashvili 的 `1312.6689`（https://arxiv.org/abs/1312.6689）。相近且相关的是 Aganagic–Cheng–Dijkgraaf–Krefl–Vafa 的 `1105.0630`（https://arxiv.org/abs/1105.0630，已列第 4 节）；若要引“Aganagic–Nekrasov”，目前应视为误记。
- **[未找到] 单独一篇 Donagi–Witten “Hitchin systems”**：核查到的相关论文是 Donagi–Witten 1996 的 *Supersymmetric Yang-Mills Systems and Integrable Systems*（`hep-th/9510101`，https://arxiv.org/abs/hep-th/9510101，已列第 4 节）；未检得另有一篇以“Hitchin systems”为题的 Donagi–Witten 文章。
- **[篇目待定] Gorsky–Mironov**：两人有多篇合作；本表取与课程同名的 2000 年综述 `hep-th/0011197`。若所指为 1996 年自旋链/QCD 论文，则应改引 Gorsky–Marshakov–Mironov–Morozov, *N=2 Supersymmetric QCD and Integrable Spin Chains: Rational Case N_f < 2N_c*, arXiv:hep-th/9603140; Phys. Lett. B 380 (1996) 75–80, https://arxiv.org/abs/hep-th/9603140。

## 7. 核查计数

- 核实文献条目：**39**（第 1 节 12 条 + 第 2 节 5 条 + 第 3 节 11 条 + 第 4 节 11 条）。
- 官方课程页面：**3**；官方五讲录像：**5**（第 0 节表格）。
- 未核实/存疑：**3**（第 6 节）。
- 事实订正：**4**（日期、`hep-th/9510014` 编号、2009 年三条记录及标题、`1211.2240` 标题）；另有 **1** 条官方页面限制说明（无分讲标题，见第 0 节）。
