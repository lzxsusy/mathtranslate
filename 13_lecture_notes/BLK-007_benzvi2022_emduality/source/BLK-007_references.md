# BLK-007 参考文献与核查笔记

> 课程：David Ben-Zvi, *The Langlands Program as Electric-Magnetic Duality*, I–IV（4 讲）。Isaac Newton Institute（Cambridge）工作坊 **NC2W01** *Making the bridge: Exploring new connections between number theory and physics*，2022-08-01 至 08-05。
> 核查日期：2026-12-16。官方摘要四讲相同（INI 页面逐讲重复）；B 站四个视频是同一批讲座的转载。下文把“官方页面/录像”与“相关论文”分开，避免把相关论文误当成本系列的讲义。

## 0. 官方页面与录像（逐讲）

- **工作坊主页**：Isaac Newton Institute, *NC2W01 — Making the bridge: Exploring new connections between number theory and physics*（2022-08-01 至 08-05），https://www.newton.ac.uk/event/nc2w01/
- 官方对系列的总摘要（四讲页面均重复此段）：

  > In these talks we will explore a perspective on the Langlands program inspired by electric-magnetic duality in supersymmetric gauge theory. This perspective combines the interpretation of the geometric Langlands program as a duality of 4d topological quantum field theories discovered by Kapustin and Witten, and the arithmetic topology dictionary between number fields and 3-manifolds associated with Mazur, Morishita, Kapranov, Reznikov and Kim. Our ultimate aim is to see how this perspective elucidates the classical relation between L-functions and period integrals, following joint work with Yiannis Sakellaridis and Akshay Venkatesh.

| 讲次 | 官方日期与时间（UK） | INI 讲页面 | YouTube（官方） | Bilibili（转载） | 时长 |
|---|---|---|---|---|---|
| I | 2022-08-01 16:00–17:00 | https://www.newton.ac.uk/seminar/36504/ | https://www.youtube.com/watch?v=hWjIGAiSmjU | BV1Ng411k7Ux | 01:03:29 |
| II | 2022-08-02 14:30–15:30 | https://www.newton.ac.uk/seminar/36509/ | https://www.youtube.com/watch?v=1-BPvyDx8lA | BV1Yg411y7mx | 01:03:17 |
| III | 2022-08-04 11:15–12:15 | https://www.newton.ac.uk/seminar/36517/ | https://www.youtube.com/watch?v=e1tOtjtcPZM | BV1DY4y1F7Zu | 01:10:08 |
| IV | 2022-08-05 11:15–12:15 | https://www.newton.ac.uk/seminar/36523/ | https://www.youtube.com/watch?v=z2wY5fl9QFE | BV18U4y1e78w | 01:15:40 |

> 日期口径：INI 官方日程与 talks.cam（第二讲页面 https://talks.cam.ac.uk/talk/index/176171/）一致。B 站上传日期为 2022-08-10（视频元数据 pubdate），不要与讲座日期混用。

## 1. 课程直接相关的论文与讲义

1. Kapustin, Anton; Witten, Edward, *Electric-Magnetic Duality And The Geometric Langlands Program*, arXiv:hep-th/0604151（2006；后刊于 Commun. Number Theory Phys. 1 (2007) 1–236），https://arxiv.org/abs/hep-th/0604151 — 课程的总纲：把几何 Langlands 看成四维 N=4 超对称 Yang–Mills 的电磁对偶（拓扑扭化后）。Ben-Zvi 第一讲开场即以此为出发点。
2. Ben-Zvi, David; Sakellaridis, Yiannis; Venkatesh, Akshay, *Relative Langlands Duality*, arXiv:2409.04677（2024），https://arxiv.org/abs/2409.04677 — 2022 年四讲所说的“与 Sakellaridis、Venkatesh 的合作工作”的正式成文版本（Hamiltonian space 对偶、周期与 L 函数）。**注意**：该文晚于讲座两年，只能作为后续成果与术语核对，**不能**冒充讲座当时的讲义。
3. Ben-Zvi, David, *Quantization and Duality for Hyperspherical Varieties*（IST Austria Algebraic Geometry and Number Theory Seminar，2022-01，slides），https://algebraic-geometry.pages.ist.ac.at/wp-content/uploads/sites/191/2022/01/ISTseminar-1.pdf — 同一时期的相关报告，可作为“Hamiltonian space / 量子化 / N=4 边界条件”的背景。
4. Ben-Zvi, David; Van Dyke, Jackson, *Between electric-magnetic duality and the Langlands program*（书稿/课程笔记，in preparation；Jackson Van Dyke 的 semester-length notes），https://web.ma.utexas.edu/users/vandyke/notes/langlands_sp21/langlands.pdf（GitHub：https://github.com/jacksontvd/langlands_sp21） — 讲者在第一讲 [t=00:03:00] 左右亲自提到“a one-semester version … notes by Jackson Van Dyke”，即此份。它是更长的课程笔记，**不是** 2022 年这四讲的逐字稿。

## 2. 算术拓扑（讲座第二支）

5. Morishita, Masanori, *Knots and Primes: An Introduction to Arithmetic Topology*, Springer, 2012, DOI:10.1007/978-1-4471-2158-9，https://doi.org/10.1007/978-1-4471-2158-9 — 算术拓扑（结与素数、三维流形与数域）最系统的教科书。
6. Sikora, Adam S., *Analogies between group actions on 3-manifolds and number fields*, arXiv:math/0107210（2001），https://arxiv.org/abs/math/0107210 — 整理并推广 Mazur–Kapranov–Reznikov 的算术拓扑字典。
7. Kim, Minhyong, *Arithmetic Chern-Simons Theory I*, arXiv:1510.05818（2015），https://arxiv.org/abs/1510.05818 — 把 Chern–Simons 规范理论搬到数域的“算术 Chern–Simons”方案。
8. Kim, Minhyong, *Arithmetic Chern-Simons Theory II*, arXiv:1609.03012（2016），https://arxiv.org/abs/1609.03012 — 续篇，含算术环绕数与路径积分类比。
9. Chung, Hee-Joong; Kim, Dohyeong; Kim, Minhyong; Park, Jaehyun; Yoo, Hwajong, *Abelian arithmetic Chern-Simons theory and arithmetic linking numbers*, arXiv:1706.03336（2017），https://arxiv.org/abs/1706.03336 — 算术环绕数的显式公式。

## 3. 几何 Langlands 与自守表示（背景）

10. Beilinson, Alexander; Bernstein, Joseph; Deligne, Pierre, *Faisceaux pervers*, Astérisque 100 (1982) — 反常层（perverse sheaves）与几何 Langlands 的基础工具；课程第一、二讲讨论层论时反复出现。
11. Gaitsgory, Dennis, *Outline of the proof of the geometric Langlands conjecture for GL(2)*, arXiv:1503.01406（2015） — 课程第二/三讲把几何 Langlands 当作已证定理使用时的背景；**不是**本课程的讲义，也不代表 2022 年后的完整证明。

## 4. 核查计数与存疑

- 官方页面：工作坊主页 1 个 + 逐讲页面 4 个；官方录像 4 个（YouTube）；B 站转载 4 个。
- 论文条目：上列 1–11（其中第 10–11 条为背景，不冒充课程材料）。
- 存疑：
  1. 第一讲板书写有 “Notes by J. Van Dyke” 等字样；后确认为第 4 条 Ben-Zvi–Van Dyke 的学期课程笔记（2021），已列为参考文献，但不是 2022 这四讲的逐字稿，也不用作录像页面锚点。
  2. 转写中出现的 “Mazur, Morishita, Kapranov, Reznikov and Kim” 中，Kim 应为 Minhyong Kim（与 INI 摘要、算术 Chern–Simons 文献一致）；ASR 未给出全名，本条目按上下文补注，特此标明。
  3. 课程是 2022 年讲座，当时 Ben-Zvi–Sakellaridis–Venkatesh 的合作尚未成文；引用 arXiv:2409.04677 时须按“后续成果”而非“讲座讲义”处理。
