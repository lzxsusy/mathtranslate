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
| 5.1.1 | `def:whittaker0` | 定义 |  | 1–4 | 00:01:29–00:06:20 | 16 |
| 5.1.3 | `ex:pgl2-whittaker` | 例 |  | 5 | 00:06:20–00:07:19 | 16 |
| 5.1.2 | `ex:gm-whittaker` | 例 |  | 6 | 00:07:19–00:08:43 | 16 |
| 5.1.4 | `thm:casselman-shalika` | 定理 | Frenkel--Gaitsgory--Vilonen | 8–13 | 00:09:46–00:17:10 | 16 |
| 5.1.5 | `def:normalized` | 定义 |  | 14–16 | 00:17:10–00:19:55 | 17 |
| 5.1.6 | `rem:q-expansion` | 注 |  | 17–19 | 00:19:55–00:21:21 | 17 |
| 5.1 | `eq:5.1` | 公式 | Whittaker 系数 | 20–30 | 00:21:22–00:29:58 | 17 |
| 5.1.7 | `thm:coeff-ff` | 定理 | Beraldo, Frenkel--Gaitsgory- | 31–35 | 00:30:03–00:34:50 | 17 |

节首的引子段落（讲义里没有 `\label`）挂在 `sec:5.1` 上，块：0。

## §5.2 逐条对应

| 编号 | 锚点 | 类型 | 标题 | 块 | 时间 | 页 |
| --- | --- | --- | --- | --- | --- | --- |
| 5.2.1 | `ex:ev-loc` | 练习 |  | 39–41 | 00:38:09–00:40:40 | 17 |
| 5.2.2 | `thm:loc-adjoint` | 定理 | Lurie, Gaitsgory--Rozenblyum | 42 | 00:40:47–00:42:13 | 17 |
| 5.2.4 | `cor:coeff-factors` | 推论 |  | 48 | 00:45:39–00:46:41 | 18 |
| 5.2.3 | `thm:action-factors` | 定理 | Drinfeld--Gaitsgory | 49 | 00:46:41–00:47:45 | 18 |
| 5.2.5 | `thm:categorical-1` | 定理 | 范畴化几何 Langlands，第一版 | 50–54 | 00:47:45–00:53:33 | 18 |
| 5.2.6 | `cor:coeff-ff-cusp` | 推论 |  | 53 | 00:51:43–00:52:16 | 18 |
| 5.2.7 | `rem:cohnilp` | 注 |  | 59–68 | 00:56:37–01:06:00 | 18 |
| 5.2.8 | `thm:LG` | 定理 |  | 71–75 | 01:07:29–01:12:46 | 18 |
| 5.2.9 | `thm:categorical-ultimate` | 定理 | 范畴化几何 Langlands，最终版 | 76 | 01:12:50–01:14:02 | 18 |
| 5.2.10 | `rem:proof` | 注 |  | 77–80 | 01:14:02–01:18:55 | 18 |
| 5.2.11 | `rem:concrete` | 注 |  | 81–87 | 01:18:55–01:23:50 | 18 |

节首的引子段落（讲义里没有 `\label`）挂在 `sec:5.2` 上，块：37, 38。

## 钉不上讲义的段（`kind=aside`，共 12 块）

这些段是听众提问、转场、临场发挥，讲义正文里没有对应条目，故 `anchor=null`：

| 块 | 时间 | 时长 | 内容 |
| --- | --- | --- | --- |
| 7 | 00:08:45–00:09:43 | 58s | and then we proved the existence. Questions ab… |
| 36 | 00:34:50–00:35:31 | 41s | so that's it I'm sure that's a correct stateme… |
| 43 | 00:42:13–00:43:29 | 76s | So now there's a theorem so yeah so like what … |
| 44 | 00:43:29–00:43:55 | 26s | kind of like the possible home for Fourier exp… |
| 45 | 00:43:55–00:44:24 | 30s | connect to these kind of Galois representation… |
| 46 | 00:44:31–00:45:05 | 34s | on a surface. Well, there's, yeah, there's no … |
| 47 | 00:45:06–00:45:37 | 32s | like I know very well these sorts of statement… |
| 55 | 00:53:33–00:54:22 | 49s | even for function fields. What was that? Yeah,… |
| 56 | 00:54:22–00:55:08 | 45s | It's not even defined. It's not defined in ter… |
| 69 | 01:06:12–01:06:50 | 38s | Okay, questions about that? Yeah. What are the… |
| 70 | 01:06:50–01:07:29 | 39s | This is another favorite example. It's true fo… |
| 88 | 01:23:50–01:24:02 | 12s | Thanks so much, everyone. And by the way, mayb… |
