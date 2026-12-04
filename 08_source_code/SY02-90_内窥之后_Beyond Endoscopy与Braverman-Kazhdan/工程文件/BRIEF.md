# BRIEF —— SY02-90《内窥之后：迹公式、Beyond Endoscopy 与 Braverman–Kazhdan 提案》

> 施工总图。开译前先读本文件、`STYLE_GUIDE.md`、`TRANSLATION_PROTOCOL.md` 与 `work/glossary.tsv`。

---

## 1. 原文元数据

| 项 | 内容 |
|---|---|
| 工程编号 | SY02-90 |
| 中文题名 | 内窥之后：迹公式、Beyond Endoscopy 与 Braverman–Kazhdan 提案 |
| 英文题名 | On the Langlands Program: Endoscopy and Beyond（选译第 5–7 讲） |
| 编者 | Wee Teck Gan, Dihua Jiang, Lei Zhang, Chen-Bo Zhu |
| 作者 | 第 5 讲 Julia Gordon；第 6 讲 S. Ali Altuğ；第 7 讲 Zhilin Luo |
| 出版 | World Scientific，IMS Lecture Notes Series，2024 |
| 底本 | `C:\Users\admin\xwechat_files\wxid_x0ix6rgox7aq22_4797\msg\file\2026-12\On The Langlands Program  Endoscopy and Beyond (Wee Teck Gan   Dihua Jiang   Lei Zhang etc.) (z-library.sk  1lib.sk  z-lib.sk)(1).pdf` |
| 底本页数 | 449 页（全七讲）；选译部分 190 页（PDF 260–449） |
| 页码偏移 | PDF 页 = 印刷页 + 13 |
| 语种 | 英语 |
| 选译篇幅 | 约 65,000 英文词；ch05 26,646 词、ch06 21,221 词、ch07 16,919 词 |
| 体裁 | 讲义（lecture notes），非形式化导引，例子多、证明少而略 |

---

## 2. 原文性质

**语言性质**：三位作者风格不同。Gordon 讲稿口语化、例子密集，常用 "we"、"here"、"in particular"，句子短、括号多；Altuğ 讲稿以综述为主，先讲 Langlands 函子性，再进 Beyond Endoscopy，符号密度最高；Luo 讲稿是标准的 Godement–Jacquet 式讲义，定义—定理—证明链条完整，交换图与长公式多。

**数学性质**：三讲都在 Langlands 纲领的「内窥之后」这一侧——(i) 轨道积分与测度正规化（p 进代数群、玉河数、Weyl 判别式、典范测度 vs 几何测度）；(ii) Beyond Endoscopy 的迹公式方法（迹公式的椭圆项、轨道积分奇点、环面体积、Poisson 求和、非温良谱的隔离）；(iii) Braverman–Kazhdan 提案（ρ-Schwartz 空间、ρ-Fourier 变换、基本函数、全局 zeta 积分与一般 L-函数）。

**翻译性质**：以「读得懂」为第一目标。原书很多证明只给梗概（"sketch"、"we will not aim at rigorous proofs"），译文照译其概略程度，**不补证明、不删例子**。公式与编号是硬约束：编号必须与原书逐字一致，公式必须逐符号核对页面图。

---

## 3. 一句话主旨

内窥（endoscopy）给出的是稳定化与 L-包；「内窥之后」要问的是：如何用迹公式直接分离自守表示的 L-函数极点（Altuğ），以及如何用 Schwartz 空间–Fourier 变换的类比统一构造一般 L-函数（Braverman–Kazhdan）——而这两件事的第一步，都是把轨道积分上的测度算对（Gordon）。

---

## 4. 三讲逻辑主线

1. **测度先算对**（第 5 讲）：Haar 测度有两种正规化——由微分形式诱导（几何测度），或由紧子群的体积指定（典范测度）；两者在轨道积分上差一个显式因子。Gordon 用仿射直线、环面、$\GL_2$、虚二次域的解析类数公式、Eichler–Selberg 迹公式一路算到底，说明「换测度」为什么是 Beyond Endoscopy 的技术前提。
2. **再用迹公式分离**（第 6 讲）：Langlands 的函子性猜想 ⇒ 要证明自守 L-函数的极点只来自函子性转移。Altuğ 的路线是：把「$L(s,\pi,\rho)$ 在 $s=1$ 有极点」翻译成迹公式椭圆项中 $m_\pi(\rho)$ 的计数，用近似函数方程与 Poisson 求和把椭圆项的主项分离出来；$\GL(2)$ 全纯尖形式是完整算例，$\GL(N)$ 是框架。
3. **最后用分布–Fourier 对偶统一**（第 7 讲）：Godement–Jacquet 用 $M_n$ 上的 Schwartz 函数与 Fourier 变换构造 $\GL_n$ 的标准 L-函数；Braverman–Kazhdan 猜想对一般约化群 $G$ 与 $L$-同态 $\rho$，存在 $\rho$-Schwartz 空间 $\mathcal{S}_\rho(G(F_p))$ 与 $\rho$-Fourier 变换，使 zeta 积分的有理理想由 $L(s,\pi,\rho)$ 生成。Luo 讲清局部理论（Weil 群、局部 Langlands、Godement–Jacquet 局部/整体）后进入提案本身。

---

## 5. 选译范围与理由

全书七讲，只译第 5–7 讲（190 页）。理由见 `源码/chapters/00_preface.tex`「选译说明」，要点：

- 第 1、2 讲（Parab 的 $\SL(2)$ 不变迹公式、Kaletha 的稳定迹公式）与已入库 SY02-82 第 1 章、SY08-06 重叠；
- 第 3、4 讲（Atobe 的 Mœglin A-包与 p 进 ABV 包）是局部表示论专门化，离本仓几何 Langlands 主线较远；
- 第 5–7 讲构成「测度 → Beyond Endoscopy → Braverman–Kazhdan」闭环，补 LL-G01 §11 所指的 Beyond Endoscopy 缺口，并与 SY02-32（FLN 纲领文）衔接。

**未收的四讲不译、不做卡**，只在选译说明中列目并说明理由。

---

## 6. 结构表（选译部分）

| PDF 页 | 印刷页 | 部分 | 内容 |
|---|---|---|---|
| 260–261 | 247–248 | 第 5 讲扉页/目录 | 标题、作者、摘要、Contents |
| 262–314 | 249–301 | §1–§5 | 引言；体积形式与点计数；轨道积分（几何测度）；从微分形式到典范测度；整体体积 |
| 315–327 | 302–314 | §5.4 + 附录 A + 文献 | Eichler–Selberg 迹公式；Koster 的 Kirillov 形式附录；参考文献 |
| 328–329 | 315–316 | 第 6 讲扉页/目录 | 标题、作者、摘要、Contents |
| 330–391 | 317–378 | §1–§5 | 引言与记号；Beyond Endoscopy；$\GL(2)$ 全纯尖形式；$\GL(2)$ 一般情形；杂项与文献 |
| 392–394 | 379–381 | 第 7 讲扉页/目录 | 标题、作者、摘要、Contents |
| 395–449 | 382–436 | §1–§5 | 引言；局部 Langlands 对应；Godement–Jacquet 局部；Godement–Jacquet 整体；Braverman–Kazhdan 提案；文献 |

分块见 `work/chunks.json`：ch05 六块、ch06 六块、ch07 五块，共 17 块，每块 8–12 页。

---

## 7. 编号体系与排版约定（本工程最易出错处）

三讲的编号体系**各不相同**，故**放弃自动计数器，全部手工编号**：

- 第 5 讲：定理/例/注共用一个「节.序号」计数器（例 2.2、定理 2.6、定理 2.9 同属 §2 的连续编号）。
- 第 6 讲：混用——`Conjecture 1`（章级）、`Remark 1.1`、`Example 1.2`、`Lemma 3.16`、`Corollary 1.2`；以页面图为准照抄。
- 第 7 讲：`Definition 2.1.1`（节.小节.序号），无小节的节用 `Definition 3.8`、`Proposition 6.2` 一类；以页面图为准。

排版实现：`源码/main.tex` 定义手工编号环境 `thm/prop/lem/cor/defn/exmp/remk/conj/hypo/ques/nota/claim`，第一个必选参数就是原书编号；公式用 `\tag{}`。节号、小节号由模板自动生成（`\thesection = \arabic{section}`，三讲各自从 1 起）。

**所以：译文中不得出现自动编号的 `theorem`/`definition` 等 class 自带环境；不得写 `\label/\ref/\eqref`；交叉引用直接写编号。**

---

## 8. 术语

以 `work/glossary.tsv` 为准。已冻结的关键译名：内窥（endoscopy）、稳定化（stabilization）、L-包（L-packet）、L-参数（L-parameter）、拟分裂（quasi-split）、幂幺（unipotent）、函子性（functoriality）、玉河数（Tamagawa number）、温良（tempered）、轨道积分（orbital integral）、重正规化（re-normalization）。「Beyond Endoscopy」保留英文，首次出现加注「内窥之后」。

---

## 9. 分工与进度

| 阶段 | 内容 | 状态 |
|---|---|---|
| P0 | 底本清点、选译裁定、目录结构 | 已完成 |
| P1 | 工程骨架、main.tex、协议、术语表 | 已完成 |
| P2 | 17 块逐块翻译（子代理并行） | 进行中 |
| P3 | 合并编译、公式/编号校对、页面锚点核对 | 待做 |
| P4 | 资料卡（五件套 + `datasets/be19`） | 待做 |
| P5 | 登记（RELEASE_REGISTER、03_translations_meta、台账、GL-INDEX/README） | 待做 |
| P6 | 全量闸门（make_stats --check 等）与发布 | 待做 |

---

## 10. 验收清单

- [ ] `xelatex main.tex` 零错误；警告里无 undefined reference / overfull 超过 5pt 的公式行
- [ ] 17 块页锚齐全：`grep -c '<<PDF页'` 总数 = 190
- [ ] 定理/公式编号抽查 30 处与原书一致
- [ ] 中文术语与 glossary 一致；无整段英文残留
- [ ] 资料卡 JSON 通过 schema 校验；`kb_lint`/`ds_lint` 通过
- [ ] 台账、统计、发布渠道同步
