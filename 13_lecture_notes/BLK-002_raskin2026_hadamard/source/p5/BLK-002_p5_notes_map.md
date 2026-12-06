# notes_map：讲义《射影曲线上的几何 Langlands》与 Hadamard 2026 第 5 讲录像的对应

录像（B 站 `BV1pKwNzrEKK` 分 P 5/6，02:14:04）对应这组讲义；本次覆盖 00:00:00–02:13:58，内容落在 §5.2。
表中的「讲次」是讲义自身的讲次编号，不是 Hadamard 系列的第几讲；本讲是系列第 5/6 讲，按录像内容覆盖 §5.2。

页码为讲义原文页码（tex 里 `\srcpage{N}` 的页码 +1，见 README「页码口径」）。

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
| §4.3 | 第四讲 | 几何 Langlands 对应 | 未讲 |
| §5.1 | 第五讲 | Whittaker 系数 | 未讲 |
| §5.2 | 第五讲 | 范畴化的几何 Langlands 等价 | 本次录像 128 块 |

## §5.2 逐条对应

| 编号 | 锚点 | 类型 | 标题 | 块 | 时间 | 页 |
| --- | --- | --- | --- | --- | --- | --- |
| 5.2.9 | `thm:categorical-ultimate` | 定理 | 范畴化几何 Langlands，最终版 | 1–88 | 00:01:25–01:38:16 | 18 |
| 5.2.10 | `rem:proof` | 注 |  | 5–107 | 00:05:11–01:59:11 | 18 |
| 5.2.11 | `rem:concrete` | 注 |  | 27–82 | 00:27:31–01:28:05 | 18 |
| 5.2.8 | `thm:LG` | 定理 |  | 45–121 | 00:45:18–02:10:04 | 18 |
| 5.2.3 | `thm:action-factors` | 定理 | Drinfeld--Gaitsgory | 79 | 01:23:09–01:24:50 | 18 |
| 5.2.1 | `ex:ev-loc` | 练习 |  | — | — | 20 |
| 5.2.2 | `thm:loc-adjoint` | 定理 | Lurie, Gaitsgory--Rozenblyum | — | — | 20 |
| 5.2.4 | `cor:coeff-factors` | 推论 |  | — | — | 20 |
| 5.2.5 | `thm:categorical-1` | 定理 | 范畴化几何 Langlands，第一版 | — | — | 20 |
| 5.2.6 | `cor:coeff-ff-cusp` | 推论 |  | — | — | 20 |
| 5.2.7 | `rem:cohnilp` | 注 |  | — | — | 21 |

## 钉不上讲义的段（`kind=aside`，共 41 块）

这些段是听众提问、转场、临场发挥，讲义正文里没有对应条目，故 `anchor=null`：

| 块 | 时间 | 时长 | 内容 |
| --- | --- | --- | --- |
| 0 | 00:00:00–00:01:19 | 79s | How's it going, everyone? Any questions before… |
| 4 | 00:04:29–00:05:09 | 41s | descent in general. For stacks, okay. Yeah. st… |
| 13 | 00:12:52–00:13:48 | 57s | extension of the algebraically closed field. T… |
| 20 | 00:20:33–00:21:07 | 34s | For some purposes, a not cost-effective descri… |
| 23 | 00:22:58–00:23:30 | 32s | actually yields a self-duality, which again is… |
| 24 | 00:23:30–00:24:31 | 61s | That's correct. Yeah, it's implemented by the … |
| 29 | 00:30:05–00:31:09 | 64s | What's the story with the, this is a stack, so… |
| 35 | 00:37:04–00:37:34 | 29s | Is it weights, or is it... It's not weights, i… |
| 38 | 00:39:16–00:40:19 | 63s | but it's not actually from first principles be… |
| 44 | 00:44:21–00:45:17 | 57s | They don't, yeah, they don't, well, so for exa… |
| 48 | 00:49:22–00:50:32 | 70s | Oh, because you don't buy condensed stuff? It'… |
| 58 | 01:01:49–01:02:20 | 30s | The corresponding, like, maybe function, if th… |
| 64 | 01:05:57–01:07:05 | 69s | No, the only local global compatibility you ca… |
| 72 | 01:16:39–01:17:15 | 36s | Dustin, how much detail would you like on the … |
| 89 | 01:38:16–01:38:45 | 28s | And the hard part is to show that that's non-z… |
| 90 | 01:38:49–01:39:42 | 53s | When you say the theory of singular support an… |
| 91 | 01:39:42–01:40:46 | 63s | Then in specialisation, you could try to show … |
| 92 | 01:40:46–01:41:41 | 54s | like Z_p, so this is p = 0, here's like p ≠ 0,… |
| 93 | 01:41:41–01:42:11 | 30s | In an unramified situation, if you have a shea… |
| 94 | 01:42:11–01:42:42 | 32s | So you've got essentially a local system which… |
| 95 | 01:42:43–01:43:27 | 44s | but that's not you're not dealing with a prope… |
| 96 | 01:43:27–01:43:53 | 25s | It then has nilpotent singular support in some… |
| 97 | 01:43:53–01:44:22 | 29s | The proof that this Hecke eigensheaf property … |
| 108 | 01:59:11–02:00:00 | 49s | as a duality of categories. Because the compac… |
| 109 | 02:00:00–02:01:30 | 90s | other questions. And I think we can call it a … |
| 110 | 02:01:30–02:02:00 | 30s | So it has finitely many connected components, … |
| 111 | 02:02:00–02:02:41 | 41s | It's just a completely... It's not an infinite… |
| 112 | 02:02:42–02:03:05 | 23s | Okay, what you should picture is the following… |
| 113 | 02:03:05–02:03:34 | 28s | And so there are certain points where you pick… |
| 114 | 02:03:34–02:04:47 | 73s | complex, which looks like... infinite Jordan b… |
| 115 | 02:04:47–02:05:14 | 27s | Yeah. Sorry, like disk meaning formal? Yeah, f… |
| 116 | 02:05:14–02:05:40 | 26s | to the left. Yeah, the cone is going to be kin… |
| 117 | 02:05:40–02:06:59 | 79s | from below, but unbounded to the right. So the… |
| 119 | 02:07:27–02:07:56 | 29s | In my talk, but yeah, so in some sense it give… |
| 120 | 02:07:56–02:09:09 | 73s | Yeah, so... For GL_N it's okay, yeah, for GL_N… |
| 122 | 02:10:05–02:10:43 | 38s | It's sort of bounding. So we bound, you could … |
| 123 | 02:10:43–02:11:23 | 39s | But, I mean, the answer is you could trace som… |
| 124 | 02:11:24–02:12:04 | 40s | Compatibility for Kac-Moody localizations? Do … |
| 125 | 02:12:07–02:12:56 | 49s | And it's not supposed to. But, you know, the s… |
| 126 | 02:12:56–02:13:25 | 29s | Tomorrow night, maybe I'll talk more about it.… |
| 127 | 02:13:25–02:13:58 | 33s | All right, let's let everyone go. It's been a … |
