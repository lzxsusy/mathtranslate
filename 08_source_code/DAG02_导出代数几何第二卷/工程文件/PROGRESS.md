# DAG 两卷中译 — 进度台账

> 唯一进度真相。每次会话只改自己负责的那一行（状态/产出/备注），改完即提交。
> 状态枚举：`todo` 未开工 · `running` 本次在做 · `done` 完成且编译过 · `partial` 部分完成 · `blocked` 卡住 · `skip` 跳过（有理由写备注）。
> 台账由 `tools/make_progress.py` 生成骨架，**重跑不会覆盖已有状态**。

## 当前状态
- 第一卷：**77/77 done，整卷编译通过（build/vol1.pdf，477 页，0 error，0 缺字）**
- 第二卷：**69/69 正文单元 + 7 个卷首卷末行全部 done，整卷编译通过（build/vol2.pdf，405 页，0 error，0 缺字，Overfull 12 处均 ≤5.5pt）**
- 两卷合计：153 个单元全部 done。
- 2026-11-26：按香蕉空间对齐术语 29 条并重编（477 页，0 error）；五组校对 A 级问题已修。
- 2026-11-27/28：第二卷整卷（467 页 → 405 页）译完；审计 A 级问题全部返修（ch05/ch06/ch07/ch08）；术语 §9.1 登记 64 条（含 3 条冲突）；nLab 卡 81 张；缺口 42 条；errata 81 条。
- 下一篇：无（第二卷收卷；下一轮仅剩 §9.1 冲突裁定与 partial 缺口评估）。

## 第一卷（568 页，77 个单元，已完成 77）

| 单元 | 章 | 节 | 标题 | PDF 页 | 页数 | 状态 | 产出 / 备注 |
|---|---|---|---|---|---|---|---|
| V1-C01-INTRO | 1 | INTRO | 导言 | 44–52 | 9 | done | PDF 44–52（9 页）+ p53 首段（0.6.10 续、0.6.11）；导言 0.1–0.6 共 27 个编号段落，交 sec-01-intro.tex |
| V1-C01-S01 | 1 | S01 | (∞,1)-categories | 53–62 | 10 | done | PDF 53–62（10 页）+ p63 首（1.7.4/1.7.5）；§1.1–1.7 共 43 个编号段落，另含 1.3.2 笛卡尔方块图 |
| V1-C01-S02 | 1 | S02 | Basic operations with (∞,1)-categories | 63–70 | 8 | done | PDF 63–70（8 页）+ p71 首（2.6.2–2.6.4）；§2 共 23 个编号段落 + 7 个 lemma / 1 个 theorem / 1 个 proposition |
| V1-C01-S03 | 1 | S03 | Monoidal structures | 71–81 | 11 | done | PDF 71–81（11 页）；§3.1–3.7 共 43 个编号段落 + 2 lemma / 2 proposition / 1 definition / 1 remark，含 Proposition 3.7.7 全证明 |
| V1-C01-S04 | 1 | S04 | Duality | 82–86 | 5 | done | PDF 82–86（5 页）；§4.1–4.4 共 16 个编号段落 + Lemma 4.1.6（含证明），公式 (4.1)–(4.8)；编译 5 页 0 error 0 缺字 |
| V1-C01-S05 | 1 | S05 | Stable (∞,1)-categories | 87–92 | 6 | done | PDF 87–92（6 页）+ p.93 上沿（5.4.6、Prop 5.4.7 及其证明）；§5.1–5.4 共 21 个编号段落 + Lemma 5.1.9/5.3.2/5.4.3、Prop 5.4.5/5.4.7、Cor 5.3.4/5.3.8，公式 (5.1)–(5.2)，1 处 tikzcd |
| V1-C01-S06 | 1 | S06 | The symmetric monoidal structure on 1-CatSt,cocmplcont | 93–100 | 8 | done | PDF 93 下沿–101 上沿（8 页）；§6.1–6.4 共 22 个编号段落 + Theorem 6.1.2、Remark 6.1.5、Lemma 6.2.4/6.2.6/6.4.5、Prop 6.3.4/6.4.2/6.4.3，公式 (6.1)–(6.4) |
| V1-C01-S07 | 1 | S07 | Compactly generated stable categories | 101–106 | 6 | done | PDF 101–107 上沿（6 页，含 p.107 的 7.4.3–7.4.6；§8 起归 ch01c）；§7.1–7.4 共 14 个编号段落 + Def 7.1.3、Lemma 7.1.5/7.2.2/7.2.4/7.3.3、Prop 7.3.2/7.3.5/7.4.2，公式 (7.1)–(7.8) |
| V1-C01-S08 | 1 | S08 | Algebra in stable categories | 107–115 | 9 | done | 原书 p.107 中部–p.116 上沿（§8 起于 p.107 中部；8.8.5–8.8.6 在 p.116 上沿）：§8.1–8.8 共 45 个编号段落，含 Def 8.8.2、Lemma 8.2.6/8.8.4/8.8.6、Prop 8.5.4/8.7.2、Cor 8.4.3/8.5.7/8.5.9/8.6.3/8.6.4/8.7.4；公式 (8.1)–(8.5)；编译 7 页 0 error 0 缺字 |
| V1-C01-S09 | 1 | S09 | Rigid monoidal categories | 116–122 | 7 | done | 原书 p.116 中部–p.123 上部：§9.1–9.5 共 36 个编号段落，含 Def 9.1.2、Lemma 9.1.5/9.2.4/9.2.6/9.2.8/9.3.2/9.3.6、Remark 9.3.7、Cor 9.1.7/9.3.3/9.3.4/9.5.4、Prop 9.4.4/9.4.8/9.5.3/9.5.6；公式 (9.1)–(9.6)；2 处 tikzcd（Lemma 9.2.6）；编译并入后共 20 页 0 error 0 缺字 |
| V1-C01-S10 | 1 | S10 | DG categories | 123–131 | 9 | done | 原书 p.123 下部–p.130（p.131 空白）：§10.1–10.6 共 32 个编号段落，含 Remark 10.1.2、Cor 10.1.6、Lemma 10.3.4/10.5.6、Prop 10.5.8；公式 (10.1)–(10.5)；编译 20 页 0 error 0 缺字 |
| V1-C02-INTRO | 2 | INTRO | 导言 | 132–135 | 4 | done | 4页（132–135），编译通过 |
| V1-C02-S01 | 2 | S01 | Prestacks | 136–146 | 11 | done | 11页（136–146），编译通过 |
| V1-C02-S02 | 2 | S02 | Descent and stacks | 147–157 | 11 | done | 11页（147–157），编译通过 |
| V1-C02-S03 | 2 | S03 | (Derived) schemes | 158–165 | 8 | done | 8页（158–165），编译通过 |
| V1-C02-S04 | 2 | S04 | (Derived) Artin stacks | 166–177 | 12 | done | 12页（166–177），编译通过 |
| V1-C03-INTRO | 3 | INTRO | 导言 | 178–179 | 2 | done | 2页（178–179），编译通过 |
| V1-C03-S01 | 3 | S01 | The category of quasi-coherent sheaves | 180–187 | 8 | done | 8页（180–187），编译通过 |
| V1-C03-S02 | 3 | S02 | Direct image for QCoh | 188–193 | 6 | done | 6页（188–193），编译通过 |
| V1-C03-S03 | 3 | S03 | The symmetric monoidal structure | 194–203 | 10 | done | 10页（194–203），编译通过 |
| V1-C04-INTRO | 4 | INTRO | 导言 | 214–216 | 3 | done | 3页（214–216），编译通过 |
| V1-C04-S01 | 4 | S01 | Ind-coherent sheaves on a scheme | 217–219 | 3 | done | 3页（217–219），编译通过 |
| V1-C04-S02 | 4 | S02 | The direct image functor | 220–223 | 4 | done | 4页（220–223），编译通过 |
| V1-C04-S03 | 4 | S03 | The functor of `usual' inverse image | 224–229 | 6 | done | 6页（224–229），编译通过 |
| V1-C04-S04 | 4 | S04 | Open embeddings | 230–231 | 2 | done | 2页（230–231），编译通过 |
| V1-C04-S05 | 4 | S05 | Proper maps | 232–237 | 6 | done | 6页（232–237），编译通过 |
| V1-C04-S06 | 4 | S06 | Closed embeddings | 238–243 | 6 | done | 7页（238–244 首段「6.4.5」在原书 p.244 页首），编译通过 |
| V1-C04-S07 | 4 | S07 | Groupoids and descent | 244–247 | 4 | done | 4页（244–247），编译通过 |
| V1-C05-INTRO | 5 | INTRO | 导言 | 248–254 | 7 | done | 7页（原书 248–254），编译通过 |
| V1-C05-S01 | 5 | S01 | Factorizations of morphisms of DG schemes | 255–258 | 4 | done | 5页（255–259；p.259 页首闭包传递性证明末段并入本单元） |
| V1-C05-S02 | 5 | S02 | IndCoh as a functor from the category of correspondences | 259–264 | 6 | done | 6页（259–264），编译通过 |
| V1-C05-S03 | 5 | S03 | The functor of !-pullback | 265–269 | 5 | done | 6页（265–270；p.270 页首 3.4.5–3.4.6 属 §3，并入本单元） |
| V1-C05-S04 | 5 | S04 | Multiplicative structure and duality | 270–275 | 6 | done | 7页（270–276；p.276 页首 4.3.6 证明末段并入本单元） |
| V1-C05-S05 | 5 | S05 | Convolution monoidal categories and algebras | 276–279 | 4 | done | 4页（276–279），编译通过 |
| V1-C06-INTRO | 6 | INTRO | 导言 | 280–284 | 5 | done | 5页（280–284），编译通过 |
| V1-C06-S01 | 6 | S01 | The (∞,2)-category of pairs | 285–287 | 3 | done | 3页（285–287），编译通过 |
| V1-C06-S02 | 6 | S02 | The functor of IndCoh, equipped with the action of QCoh | 288–297 | 10 | done | 10页（288–297），编译通过 |
| V1-C06-S03 | 6 | S03 | The multiplicative structure | 298–301 | 4 | done | 4页（298–301），编译通过 |
| V1-C06-S04 | 6 | S04 | Duality | 302–307 | 6 | done | 6页（302–307，307 为空白页），编译通过 |
| V1-C07-INTRO | 7 | INTRO | 导言 | 324–334 | 11 | done | 11页（原书 324–335；p.335 页首 0.3.8 末句并入本单元），编译通过 |
| V1-C07-S01 | 7 | S01 | The 2-category of correspondences | 335–341 | 7 | done | 7页（335–342；p.342 页首 1.4.4–1.4.6 属 §1，并入本单元） |
| V1-C07-S02 | 7 | S02 | The category of correspondences via grids | 342–356 | 15 | done | 16页（342–357；p.357 页首引理 2.8.3 证明末段以 □ 结束，与 ch07b 重叠约 0.6 页） |
| V1-C07-S03 | 7 | S03 | The universal property of the category of correspondences | 357–362 | 6 | done | 6页（357–362），编译通过 |
| V1-C07-S04 | 7 | S04 | Enlarging the class of 2-morphisms at no cost | 363–372 | 10 | done | 10页（363–372），编译通过 |
| V1-C07-S05 | 7 | S05 | Functors constructed by factorization | 373–387 | 15 | done | 15页（373–387），编译通过 |
| V1-C08-INTRO | 8 | INTRO | 导言 | 388–390 | 3 | done | 3页（388–390），编译页 1–3，编译通过 |
| V1-C08-S01 | 8 | S01 | Functors obtained by bivariant extension | 391–396 | 6 | done | 6页（391–396），编译页 4–9，编译通过 |
| V1-C08-S02 | 8 | S02 | Limits and colimits of sequences | 397–404 | 8 | done | 8页（397–404）＋p405 上半 §2.3.7（避免切断小节），编译页 10–16，编译通过 |
| V1-C08-S03 | 8 | S03 | The core of the proof | 405–410 | 6 | done | 6页（405–410；§3 自 p405 中段起），编译页 17–21，编译通过 |
| V1-C08-S04 | 8 | S04 | Proof of Proposition 1.2.5: easy reduction steps | 411–413 | 3 | done | 3页（411–413），编译页 22–24，编译通过 |
| V1-C08-S05 | 8 | S05 | End of the proof of Proposition 1.2.5 | 414–417 | 4 | done | 4页（414–417；§5 自 p414 起），编译页 24–27，编译通过 |
| V1-C08-S06 | 8 | S06 | Functors obtained by horizontal extension | 418–423 | 6 | done | 5页（418–422，p423 为空白页），编译页 28–31，编译通过 |
| V1-C09-INTRO | 9 | INTRO | 导言 | 424–426 | 3 | done | 3页（424–426），编译通过 |
| V1-C09-S01 | 9 | S01 | (Symmetric) monoidal structures: recollections | 427–430 | 4 | done | 4页（427–430），编译通过 |
| V1-C09-S02 | 9 | S02 | (Symmetric) monoidal structures and correspondences | 431–436 | 6 | done | 6页（431–436），编译通过（§2 正文实际延至 p437 上半，按单元边界取全节） |
| V1-C09-S03 | 9 | S03 | Extension results in the symmetric monoidal context | 437–442 | 6 | done | 6页（437–442），编译通过 |
| V1-C09-S04 | 9 | S04 | Monads and associative algebras in the category of correspondences | 443–455 | 13 | done | 13页（443–455），编译通过 |
| V1-C10-INTRO | 10 | INTRO | 导言 | 464–467 | 4 | done | 4页（464–467），编译通过 |
| V1-C10-S01 | 10 | S01 | Recollections: (∞,1)-categories via complete Segal spaces | 468–472 | 5 | done | 4页（468–472），编译通过 |
| V1-C10-S02 | 10 | S02 | The notion of (∞,2)-category | 473–478 | 6 | done | 6页（473–478），编译通过 |
| V1-C10-S03 | 10 | S03 | Lax functors and the Gray product | 479–485 | 7 | done | 6页（479–485），编译通过 |
| V1-C10-S04 | 10 | S04 | (∞,2)-categories via squares | 486–491 | 6 | done | 6页（486–491），编译通过 |
| V1-C10-S05 | 10 | S05 | Essential image of the functor Sq, | 492–494 | 3 | done | 2页（492–494），编译通过 |
| V1-C10-S06 | 10 | S06 | The (∞,2)-category of (∞,2)-categories | 495–499 | 5 | done | 4页（495–498），编译通过（p499 为章末空白页，无正文） |
| V1-C11-INTRO | 11 | INTRO | 导言 | 500–501 | 2 | done | 2页（500–501），0.2.2–0.2.3 延至 p502 顶部，编译通过 |
| V1-C11-S01 | 11 | S01 | Straightening for (∞,2)-categories | 502–505 | 4 | done | 5页（502–506），§1 全部含 1.3（p506 顶部），编译通过 |
| V1-C11-S02 | 11 | S02 | Straightening over intervals | 506–509 | 4 | done | 5页（506–510），§2 全部（2.2.5–2.2.8 在 p510），编译通过 |
| V1-C11-S03 | 11 | S03 | Locally 2-Cartesian and 2-Cartesian fibrations over Gray products | 510–516 | 7 | done | 6页（510–516），§3 全部，编译通过 |
| V1-C11-S04 | 11 | S04 | Proof of Theorem 1.1.8 | 517–519 | 3 | done | 4页（517–520），§4 全部，编译通过 |
| V1-C11-S05 | 11 | S05 | The Yoneda embedding | 520–523 | 4 | done | 4页（520–523），§5 全部，编译通过 |
| V1-C11-A | 11 | A | The universal right-lax functor | 524–529 | 6 | done | 6页（524–529），附录 A 全部，编译通过 |
| V1-C11-B | 11 | B | Localizations on 1-morphisms | 530–531 | 2 | done | 2页（530–531），附录 B 全部，编译通过 |
| V1-C12-INTRO | 12 | INTRO | 导言 | 532–533 | 2 | done | 2页（原书 532–533），编译通过 |
| V1-C12-S01 | 12 | S01 | Adjunctions | 534–540 | 7 | done | 8页（534–541；p.541 页顶 1.4.8–1.4.9 与 (1.17) 属 §1，并入本单元） |
| V1-C12-S02 | 12 | S02 | Proof of Theorem 1.2.4 | 541–548 | 8 | done | 9页（541–549；§2 起于 p.541 下半，p.549 页顶 2.5.6–2.5.8 属 §2） |
| V1-C12-S03 | 12 | S03 | Adjunction with parameters | 549–553 | 5 | done | 6页（549–554；p.554 页顶 §3.2.9 收尾段并入本单元） |
| V1-C12-S04 | 12 | S04 | An alternative proof | 554–565 | 12 | done | 6页（554–559；p.559 为空白页，正文止于 p.558） |

## 卷首卷末（不计入 77 单元，均已完成）

| 部分 | 文件 | PDF 页 | 状态 | 备注 |
|---|---|---|---|---|
| Preface | preface.tex | 8–23 | done | 含俄文题词，按 PDF 渲图照录 |
| Acknowledgements | acknowledgements.tex | 24–25 | done | 编译通过 |
| Introduction | introduction.tex | 26–37 | done | 编译通过 |
| Part I 导言 | part1-intro.tex | 40–43 | done | 编译通过 |
| Part II 导言 | part2-intro.tex | 206–213 | done | 编译 20 页 0 error |
| Part III 导言 | part3-intro.tex | 310–323 | done | 编译 20 页 0 error |
| Appendix 导言 | appendix-intro.tex | 458–463 | done | 编译 20 页 0 error |
| 参考文献 / 记号索引 / 索引 | backmatter.tex | 560–568 | done | 词条保留英文，页码为原书页码 |

## 第二卷（467 页，76 个单元，已完成 76）

| 单元 | 章 | 节 | 标题 | PDF 页 | 页数 | 状态 | 产出 / 备注 |
|---|---|---|---|---|---|---|---|
| V2-FRONT-PREFACE | 卷首 | 前言 | 前言 | 8–23 | 16 | done | 与第一卷同一篇，跨卷引用按本卷改写（lead） |
| V2-FRONT-ACK | 卷首 | ACK | 致谢 | 24 | 1 | done | 与第一卷同一篇（lead 复用 vol1 译文） |
| V2-FRONT-INTRO | 卷首 | INTRO | 第二卷导言 | 26–35 | 10 | done | 7页（PDF 26–32；原书 xxix–xxxv），公式 (1.1)–(1.5)/(2.1)，编译通过 |
| V2-FRONT-PART1 | 卷首 | PART1 | Part I 导言 | 36–43 | 8 | done | 7页（PDF 36–42；原书 3–9），公式 (1.1)/(3.1)/(4.1)–(4.3)/(5.1)–(5.3)，编译通过 |
| V2-FRONT-PART2 | 卷首 | PART2 | Part II 导言 | 222–231 | 10 | done | 9页（PDF 222–230；原书 189–197），公式 (1.1)–(1.3)/(2.1)–(2.3)/(3.1)–(3.3)/(4.1)–(4.2)/(6.1)，编译通过 |
| V2-FRONT-BIB | 卷末 | BIB | 参考文献 | 460–465 | 6 | done | 44条（PDF 460–461；原书 427–428），英文原样，与 vol1 同键同序，编译通过 |
| V2-FRONT-INDEX | 卷末 | INDEX | 索引 | 466–467 | 2 | done | 记号索引 357 条（PDF 462–465）+ 术语索引 119 条（PDF 466–467），双栏，编译通过 |
| V2-C01-INTRO | 1 | INTRO | 导言 | 44–50 | 7 | done | 8页（p44–51，p51 顶部 0.2.11 续文并入本文件），编译通过 |
| V2-C01-S01 | 1 | S01 | Push-outs of schemes | 51–55 | 5 | done | 6页（p51–56），编译通过 |
| V2-C01-S02 | 1 | S02 | (pro)-cotangent and tangent spaces | 56–62 | 7 | done | 8页（p56–63），编译通过 |
| V2-C01-S03 | 1 | S03 | Properties of (pro)-cotangent spaces | 63–67 | 5 | done | 6页（p63–68），编译通过 |
| V2-C01-S04 | 1 | S04 | The (pro)-cotangent complex | 68–74 | 7 | done | 8页（p68–75），编译通过 |
| V2-C01-S05 | 1 | S05 | Digression: square-zero extensions | 75–82 | 8 | done | 9页（p75–83），编译通过 |
| V2-C01-S06 | 1 | S06 | Infinitesimal cohesiveness | 83–85 | 3 | done | 4页（p83–86），编译通过 |
| V2-C01-S07 | 1 | S07 | Deformation theory | 86–91 | 6 | done | 7页（p86–92），编译通过 |
| V2-C01-S08 | 1 | S08 | Consequences of admitting deformation theory | 92–95 | 4 | done | 5页（p92–96），编译通过 |
| V2-C01-S09 | 1 | S09 | A criterion for being locally almost of finite type | 96–101 | 6 | done | 7页（p96–102），编译通过 |
| V2-C01-S10 | 1 | S10 | Square-zero extensions of prestacks | 102–107 | 6 | done | 6页（p102–107），编译通过 |
| V2-C02-INTRO | 2 | INTRO | 导言 | 108–111 | 4 | done | 4页（108–111），编译通过 |
| V2-C02-S01 | 2 | S01 | Ind-schemes | 112–121 | 10 | done | 10页（112–121），编译通过 |
| V2-C02-S02 | 2 | S02 | Proofs of results concerning ind-schemes | 122–133 | 12 | done | 12页（122–133），编译通过 |
| V2-C02-S03 | 2 | S03 | (Ind)-inf-schemes | 134–136 | 3 | done | 3页（134–136），编译通过 |
| V2-C02-S04 | 2 | S04 | (Ind)-inf-schemes and nil-closed embeddings | 137–147 | 11 | done | 11页（137–147），编译通过 |
| V2-C03-INTRO | 3 | INTRO | 导言 | 148–152 | 5 | done | 6页（p148–153，§0 全部），编译通过 |
| V2-C03-S01 | 3 | S01 | Ind-coherent sheaves on ind-schemes | 153–158 | 6 | done | 7页（p153–159，§1 全部），编译通过 |
| V2-C03-S02 | 3 | S02 | Proper base change for ind-schemes | 159–163 | 5 | done | 6页（p159–164，§2 全部），编译通过 |
| V2-C03-S03 | 3 | S03 | IndCoh on (ind)-inf-schemes | 164–168 | 5 | done | 6页（p164–169，§3 全部），编译通过 |
| V2-C03-S04 | 3 | S04 | The direct image functor for ind-inf-schemes | 169–176 | 8 | done | 8页（p169–176，§4 全部），编译通过 |
| V2-C03-S05 | 3 | S05 | Extending the formalism of correspondences to inf-schemes | 177–183 | 7 | done | 8页（p177–184，§5 全部），编译通过 |
| V2-C03-S06 | 3 | S06 | Self-duality and multiplicative structure of IndCoh on ind-inf-schemes | 184–187 | 4 | done | 4页（p184–187，§6 全部至章末），编译通过 |
| V2-C04-INTRO | 4 | INTRO | 导言 | 188–192 | 5 | done | 5页（188–192），译本 4 页，编译通过 |
| V2-C04-S01 | 4 | S01 | Crystals on prestacks and inf-schemes | 193–198 | 6 | done | 7页（193–199），译本 6 页，编译通过 |
| V2-C04-S02 | 4 | S02 | Crystals as a functor out of the category of correspondences | 199–202 | 4 | done | 5页（199–203），译本 4 页，编译通过 |
| V2-C04-S03 | 4 | S03 | Inducing crystals | 203–206 | 4 | done | 5页（203–207），译本 4 页，编译通过 |
| V2-C04-S04 | 4 | S04 | Comparison with the classical theory of D-modules | 207–219 | 13 | done | 13页（207–219），译本 11 页，编译通过 |
| V2-C05-INTRO | 5 | INTRO | 导言 | 232–234 | 3 | done | 3页（p232–234），编译通过 |
| V2-C05-S01 | 5 | S01 | Formal moduli problems | 235–241 | 7 | done | 7页（p235–241），编译通过 |
| V2-C05-S02 | 5 | S02 | Groupoids | 242–251 | 10 | done | 10页（p242–251，§1.6.8 + §2 全部），编译通过 |
| V2-C06-INTRO | 6 | INTRO | 导言 | 252–254 | 3 | done | 4页（252–255 顶部），编译通过 |
| V2-C06-S01 | 6 | S01 | Algebras over operads | 255–267 | 13 | done | 13页（255–267），编译通过 |
| V2-C06-S02 | 6 | S02 | Koszul duality | 268–277 | 10 | done | 10页（268–277），编译通过 |
| V2-C06-S03 | 6 | S03 | Associative algebras | 278–282 | 5 | done | 5页（278–282），编译通过 |
| V2-C06-S04 | 6 | S04 | Lie algebras and co-commutative co-algebras | 283–288 | 6 | done | 6页（283–288），编译通过 |
| V2-C06-S05 | 6 | S05 | The universal enveloping algebra | 289–293 | 5 | done | 5页（289–293），编译通过 |
| V2-C06-S06 | 6 | S06 | The universal envelope via loops | 294–296 | 3 | done | 3页（294–296），编译通过 |
| V2-C06-S07 | 6 | S07 | Modules | 297–305 | 9 | done | 9页（297–305），编译通过 |
| V2-C06-A | 6 | A | Proof of Theorem 2.9.4 | 306–309 | 4 | done | 4页（306–309），编译通过 |
| V2-C06-B | 6 | B | Proof of the PBW theorem | 310–311 | 2 | done | 2页（310–311），编译通过 |
| V2-C06-C | 6 | C | Commutative co-algebras and bialgebras | 312–315 | 4 | done | 4页（312–315），编译通过 |
| V2-C07-INTRO | 7 | INTRO | 导言 | 316–320 | 5 | done | 5页（316–320），编译通过 |
| V2-C07-S01 | 7 | S01 | Formal moduli problems and co-algebras | 321–329 | 9 | done | 10页（321–330 顶部），编译通过 |
| V2-C07-S02 | 7 | S02 | Inf-affineness | 330–333 | 4 | done | 5页（330–334 顶部），编译通过 |
| V2-C07-S03 | 7 | S03 | From formal groups to Lie algebras | 334–344 | 11 | done | 12页（334–345），编译通过 |
| V2-C07-S04 | 7 | S04 | Proof of Theorem 3.1.4 | 345–348 | 4 | done | 5页（345–349），编译通过 |
| V2-C07-S05 | 7 | S05 | Modules over formal groups and Lie algebras | 349–352 | 4 | done | 5页（349–353），编译通过 |
| V2-C07-S06 | 7 | S06 | Actions of formal groups on prestacks | 353–357 | 5 | done | 5页（353–357，p357 为空白页），编译通过 |
| V2-C08-INTRO | 8 | INTRO | 导言 | 358–361 | 4 | done | 4页（358–361，含 362 顶部），编译通过 |
| V2-C08-S01 | 8 | S01 | The inertia group | 362–364 | 3 | done | 3页（362–364），编译通过 |
| V2-C08-S02 | 8 | S02 | Lie algebroids: definition and basic pieces of structure | 365–368 | 4 | done | 4页（365–368，含 369 顶部），编译通过 |
| V2-C08-S03 | 8 | S03 | Examples of Lie algebroids | 369–372 | 4 | done | 4页（369–372），编译通过 |
| V2-C08-S04 | 8 | S04 | Modules over Lie algebroids and the universal enveloping algebra | 373–375 | 3 | done | 3页（373–375），编译通过 |
| V2-C08-S05 | 8 | S05 | Square-zero extensions and Lie algebroids | 376–384 | 9 | done | 9页（376–384），编译通过 |
| V2-C08-S06 | 8 | S06 | IndCoh of a square-zero extension | 385–390 | 6 | done | 6页（385–390），编译通过 |
| V2-C08-S07 | 8 | S07 | Global sections of a Lie algebroid | 391–394 | 4 | done | 4页（391–394，含 395 顶部），编译通过 |
| V2-C08-S08 | 8 | S08 | Lie algebroids as modules over a monad | 395–400 | 6 | done | 6页（395–400），编译通过 |
| V2-C08-S09 | 8 | S09 | Relation to classical Lie algebroids | 401–406 | 6 | done | 6页（401–406，含 407 顶部），编译通过 |
| V2-C08-A | 8 | A | An application: ind-coherent sheaves on push-outs | 407–411 | 5 | done | 5页（407–411），编译通过 |
| V2-C09-INTRO | 9 | INTRO | 导言 | 412–417 | 6 | done | 412–417，6 页；0 error |
| V2-C09-S01 | 9 | S01 | Filtrations and the monoid A1 | 418–423 | 6 | done | 418–424（含 §1.6.2–1.6.5），7 页；0 error |
| V2-C09-S02 | 9 | S02 | Deformation to the normal bundle | 424–430 | 7 | done | 424–431（含 §2.5.2），8 页；0 error |
| V2-C09-S03 | 9 | S03 | The canonical filtration on a Lie algebroid | 431–434 | 4 | done | 431–434，4 页；0 error |
| V2-C09-S04 | 9 | S04 | The case of groups | 435–437 | 3 | done | 435–438（含 §4.3），4 页；0 error |
| V2-C09-S05 | 9 | S05 | Infinitesimal neighborhoods | 438–444 | 7 | done | 438–445（含 §5.6.2 尾），8 页；0 error |
| V2-C09-S06 | 9 | S06 | Filtration on the universal enveloping algebra of a Lie algebroid | 445–448 | 4 | done | 445–449（含 §6.5.4–6.5.7），5 页；0 error |
| V2-C09-S07 | 9 | S07 | The case of a regular embedding | 449–455 | 7 | done | 449–456（含 §7.6.3），8 页；0 error |
| V2-C09-A | 9 | A | Weil restriction of scalars | 456–458 | 3 | done | 456–458，3 页；(A.1)–(A.7)；p459 空白、p460 起为总书目；0 error |

> 合计 1035 页 / 153 个单元。

## 第二卷术语与查证登记（2026-11-27）

- TERMINOLOGY.md §9.1 已登记第二卷新词 58 条（含 3 条冲突待裁：ass-gr、scaled、tautological），另 5 条偏离待议；详见 `reports/term-vol2-appendix.md`。
- nLab 查证卡 81 张（`无穷范畴参考资料/cards/`），`nlab_card.py check --strict` 0 error 0 todo。
- 缺口登记 42 条（`无穷范畴参考资料/gaps.tsv`，G-001–G-042）。
