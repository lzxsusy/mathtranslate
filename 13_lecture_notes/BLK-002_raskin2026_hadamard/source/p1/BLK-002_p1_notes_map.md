# notes_map：讲义《射影曲线上的几何 Langlands》与 2025-07-11 录像的对应

录像（B 站 BV1FrugzBEj2，84:08）是这组讲义的**第五讲**：
开头黑板写「Motto: Rep(Ĝ)_Ran lets us glue all the Whittaker coefficients」，
结尾在 rem:concrete 处致谢组织者，与 `源码/sections/s05-whittaker.tex` 逐条对得上。
§1、§2、§3、§4 不在本录像中（§4.3 的 thm:gl-general 被以「昨天讲过的具体定理」方式回顾），
下表逐节写明。

页码为讲义原文页码（BRIEF 表口径：讲 5 = p16–18；tex 里的 `\srcpage` 标 15/17，见 README）。

## 逐节总表

| 节 | 讲次 | 标题 | 录像情况 |
| --- | --- | --- | --- |
| §1.1 | 第一讲 | 层论 | 未讲 |
| §1.2 | 第一讲 | 几何类域论，亦称「交换几何 Langlands」 | 未讲 |
| §1.3 | 第一讲 | 非交换理论 | 未讲 |
| §2.1 | 第二讲 | 尖点性 | 未讲 |
| §2.2 | 第二讲 | 系数 | 未讲 |
| §3.1 | 第三讲 | 系数（续） | 未讲 |
| §3.2 | 第三讲 | Fourier 变换 | 未讲 |
| §3.3 | 第三讲 | 几何 Langlands 对应 | 未讲 |
| §4.1 | 第四讲 | Hecke 函子 | 未讲 |
| §4.2 | 第四讲 | Hecke 性质 | 未讲 |
| §4.3 | 第四讲 | 几何 Langlands 对应 | 部分：仅在 §5.2 中回顾 thm:gl-general |
| §5.1 | 第五讲 | Whittaker 系数 | 本次录像主体之一 |
| §5.2 | 第五讲 | 范畴化的几何 Langlands 等价 | 本次录像主体之一 |

## §5.1 逐条对应

| 编号 | 锚点 | 类型 | 标题 | 块 | 时间 | 页 |
| --- | --- | --- | --- | --- | --- | --- |
| 5.1.1 | `def:whittaker0` | 定义 |  | — | — | 18 |
| 5.1.2 | `ex:gm-whittaker` | 例 |  | — | — | 18 |
| 5.1.3 | `ex:pgl2-whittaker` | 例 |  | — | — | 18 |
| 5.1.4 | `thm:casselman-shalika` | 定理 | Frenkel--Gaitsgory--Vilonen | — | — | 19 |
| 5.1.5 | `def:normalized` | 定义 |  | — | — | 19 |
| 5.1 | `eq:5.1` | 公式 | Whittaker 系数 | — | — | 19 |
| 5.1.6 | `rem:q-expansion` | 注 |  | — | — | 19 |
| 5.1.7 | `thm:coeff-ff` | 定理 | Beraldo, Frenkel--Gaitsgory--Vilonon | — | — | 19 |

节首的引子段落（讲义里没有 `\label`）挂在 `sec:5.1` 上，块：—。

## §5.2 逐条对应

| 编号 | 锚点 | 类型 | 标题 | 块 | 时间 | 页 |
| --- | --- | --- | --- | --- | --- | --- |
| 5.2.8 | `thm:LG` | 定理 |  | 13–71 | 00:14:35–01:14:13 | 18 |
| 5.2.7 | `rem:cohnilp` | 注 |  | 51–69 | 00:53:40–01:12:11 | 18 |
| 5.2.1 | `ex:ev-loc` | 练习 |  | — | — | 20 |
| 5.2.2 | `thm:loc-adjoint` | 定理 | Lurie, Gaitsgory--Rozenblyum | — | — | 20 |
| 5.2.3 | `thm:action-factors` | 定理 | Drinfeld--Gaitsgory | — | — | 20 |
| 5.2.4 | `cor:coeff-factors` | 推论 |  | — | — | 20 |
| 5.2.5 | `thm:categorical-1` | 定理 | 范畴化几何 Langlands，第一版 | — | — | 20 |
| 5.2.6 | `cor:coeff-ff-cusp` | 推论 |  | — | — | 20 |
| 5.2.9 | `thm:categorical-ultimate` | 定理 | 范畴化几何 Langlands，最终版 | — | — | 21 |
| 5.2.10 | `rem:proof` | 注 |  | — | — | 21 |
| 5.2.11 | `rem:concrete` | 注 |  | — | — | 21 |

节首的引子段落（讲义里没有 `\label`）挂在 `sec:5.2` 上，块：—。

## 钉不上讲义的段（`kind=aside`，共 45 块）

这些段是听众提问、转场、临场发挥，讲义正文里没有对应条目，故 `anchor=null`：

| 块 | 时间 | 时长 | 内容 |
| --- | --- | --- | --- |
| 7 | 00:07:12–00:08:28 | 76s | So then in this case, so what we form is bun G… |
| 8 | 00:08:28–00:09:37 | 69s | and then the next thing is that there are sort… |
| 9 | 00:09:38–00:11:05 | 87s | The package, and what I want to do is be unwin… |
| 10 | 00:11:05–00:12:14 | 69s | This sort of correction by, this refinement by… |
| 11 | 00:12:15–00:13:20 | 64s | There are many challenges in turning this into… |
| 12 | 00:13:20–00:14:34 | 74s | that sort of corrects maybe some kind of naive… |
| 16 | 00:18:31–00:19:27 | 56s | And as a technical comment, this stack, so it'… |
| 17 | 00:19:30–00:20:30 | 60s | And then there's this mouthful of IndCoh and N… |
| 18 | 00:20:32–00:21:51 | 80s | I think this example is kind of seamless. Very… |
| 19 | 00:21:51–00:23:11 | 79s | X of C analytic, maybe. And so, suitably under… |
| 20 | 00:23:11–00:23:44 | 33s | If you want, you could say, like, X-BETI equal… |
| 21 | 00:23:44–00:24:18 | 34s | If you treat this like the classifying space o… |
| 22 | 00:24:19–00:25:38 | 79s | and um uh well in theory you don't have to wor… |
| 23 | 00:25:38–00:26:59 | 81s | I'll say more about this category later in sor… |
| 26 | 00:27:57–00:29:05 | 67s | This is kind of like mirror symmetry statement… |
| 27 | 00:29:05–00:29:33 | 28s | Let me just say that that sort of misses some … |
| 28 | 00:29:34–00:30:29 | 54s | other questions comments could you talk later … |
| 29 | 00:30:29–00:31:36 | 67s | Not as, no, yeah, yeah, exactly. You're asking… |
| 30 | 00:31:36–00:32:37 | 62s | of other vector bundles, then you want each of… |
| 31 | 00:32:45–00:33:45 | 60s | Actually, this example again, very big categor… |
| 33 | 00:35:05–00:36:19 | 75s | I'm going to say more about what these works d… |
| 34 | 00:36:19–00:37:21 | 62s | like sheaves they include these infinite rank … |
| 35 | 00:37:22–00:38:37 | 76s | I mean, it makes sense for any group H. A spac… |
| 36 | 00:38:42–00:39:51 | 69s | more precisely so you're just sort of filling … |
| 37 | 00:39:51–00:41:09 | 78s | Okay, so this is the category of lisse sheaves… |
| 38 | 00:41:09–00:41:56 | 46s | I have some kind of big category here because … |
| 39 | 00:41:56–00:42:37 | 42s | before, and then the coefficient field is Qℓ-b… |
| 40 | 00:42:37–00:43:25 | 48s | yeah so okay so i i just sort of want to say i… |
| 41 | 00:43:26–00:44:30 | 63s | I guess in the papers we always write these fo… |
| 42 | 00:44:30–00:45:43 | 73s | an equivalence class under conjugacy of semi-s… |
| 43 | 00:45:45–00:46:14 | 29s | This is basically a stacky version of the defo… |
| 44 | 00:46:14–00:47:18 | 64s | the stack, or I could move within the space of… |
| 47 | 00:49:22–00:50:22 | 60s | So for instance, if G is GLM, is it possible t… |
| 48 | 00:50:22–00:51:17 | 55s | it's not like there's no like combinatorics or… |
| 49 | 00:51:17–00:51:48 | 31s | sigma two dual, tensor sigma one, and maybe th… |
| 50 | 00:51:49–00:53:39 | 110s | Yeah, and maybe I should say that all of these… |
| 70 | 01:12:11–01:12:51 | 40s | So, basically, there's a more geometric descri… |
| 75 | 01:17:03–01:18:14 | 71s | Okay, so then what I want to do is start kind … |
| 76 | 01:18:14–01:18:51 | 37s | Actually, your K is algebraically closed. My K… |
| 93 | 01:33:50–01:34:23 | 34s | Well, but, I mean, Satake, okay, so this space… |
| 94 | 01:34:24–01:35:25 | 61s | I'm also worried, like, from what I've seen, l… |
| 95 | 01:35:25–01:36:13 | 48s | Yeah, so at the level of abelian categories, t… |
| 96 | 01:36:13–01:37:40 | 87s | For what? For all the shift theories? Yes. Lik… |
| 113 | 01:59:49–02:00:30 | 41s | I mean, it looks like too much. There are a lo… |
| 114 | 02:00:31–02:01:35 | 64s | This is sort of something which, like, anyway,… |
