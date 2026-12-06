# DOCMAP · Langlands 数据集板块与逻辑关联

```mermaid
graph TD
  M2 -->|prereq| M6
  M6 -->|prereq| M3
  M3 -->|feeds| M1
  M4 -->|feeds| M1
  M5 -->|companion| M3
  M7 -->|prereq| M6
  P3 -->|prereq| P1
  P1 -->|feeds| X1
  P2 -->|companion| M5
  P4 -->|companion| P1
  X1 -->|feeds| M3
  GMN -->|feeds| P2
  GMN -->|companion| M5
```

## 边表

| 起点 | 终点 | 关系 | 说明 |
|---|---|---|---|
| M2 | M6 | prereq | 导论只给结论；范畴工具在 M6 补齐 |
| M6 | M3 | prereq | D-模/可因子化层是几何 Satake 的语言 |
| M3 | M1 | feeds | Satake/Hecke 是 GLC 证明的第一段 |
| M4 | M1 | feeds | shtuka 与局部对应提供证明的算术侧 |
| M5 | M3 | companion | Hitchin 谱簇给 Satake 的几何图像 |
| M7 | M6 | prereq | 顶点代数进入可因子化层之前先读 M7 |
| P3 | P1 | prereq | S-对偶前史先于 KW 主线 |
| P1 | X1 | feeds | KW 主线是物理→数学翻译的主源 |
| P2 | M5 | companion | 镜像对称与 Hitchin 系统互为镜像 |
| P4 | P1 | companion | 量子 Langlands 是 KW 主线的量子化 |
| X1 | M3 | feeds | 物理翻译回数学，落到几何 Satake |
| GMN | P2 | feeds | 谱网络是 BPS 态的数学化，接镜像对称 |
| GMN | M5 | companion | 谱曲线与 Hitchin 谱簇同源 |

## 板块清单

| ID | 名称 | 侧 | 作品 | 陈述 | 单元 | 填空 |
|---|---|---|---:|---:|---:|---:|
| M1 | 证明与主源 | math | 7 | 286 | 0 | 0 |
| M2 | 导论、讲义与综述 | math | 19 | 1811 | 293 | 67 |
| M3 | 几何 Satake、Hecke 与量子 Langlands | math | 10 | 591 | 60 | 33 |
| M4 | shtuka、局部与函数域 | math | 13 | 378 | 0 | 0 |
| M5 | Hitchin、Higgs 与谱簇 | math | 7 | 338 | 0 | 0 |
| M6 | 范畴、叠与 D-模工具 | math | 12 | 2139 | 0 | 0 |
| M7 | 顶点代数与手征代数 | math | 2 | 0 | 0 | 0 |
| P1 | S-对偶与拓扑场论（KW 主线） | physics | 11 | 43 | 0 | 0 |
| P2 | 镜像对称、Hitchin 与几何内窥 | physics | 5 | 75 | 0 | 0 |
| P3 | 超对称规范理论前史 | physics | 4 | 24 | 0 | 0 |
| P4 | 量子 Langlands 的物理构造 | physics | 5 | 2 | 0 | 0 |
| X1 | 物理 ↔ 数学的翻译 | bridge | 4 | 30 | 0 | 0 |
| GMN | 谱网络与 BPS 态 | bridge | 5 | 0 | 0 | 0 |

## 阅读顺序建议

1. 入门：M2 → M6 → M3 → M1。
2. 算术侧：M4 → M1；物理侧：P3 → P1 → X1 → M3。
3. 谱网络专线：GMN → P2/M5；量子线：P4 → P1。
