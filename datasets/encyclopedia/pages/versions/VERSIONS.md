# 综述版本索引：几何 Langlands 纲领

本目录保存 `datasets/encyclopedia/pages/geometric-langlands.md` 的历史快照。站点
`site/gl/` 会把每个版本渲染成独立页面，供直接浏览与对比。

| 版本 | 日期 | 状态 | 文件 | 说明 |
|---|---|---|---|---|
| 2.0.7 | 2026-11-29 | reviewed | `geometric-langlands-v2.0.7-2026-11-29.md` | 当前版：三幅 Ben-Zvi 插图的图注补入绘者 Elliot Kienzle 的官方图说（Mellin 谱分解 / Bun_G 分层 / Hitchin 纤维化与 Whittaker 层「白色麦田」），并加画廊锚点；附录 F.4 同步 |
| 2.0.6 | 2026-11-29 | reviewed | `geometric-langlands-v2.0.6-2026-11-29.md` | 上一版：盲审清单 B 逐条核验后的勘误版——按版本分开 de Rham/Betti 自守范畴、修正 GL₁ 维数与「单值/纤维求值」术语、Hitchin 放回 Higgs 侧、补粗函子伴随与 SU(2)↔SO(3)，新增附录 F 正负对照 |
| 2.0.5 | 2026-11-29 | reviewed | `geometric-langlands-v2.0.5-2026-11-29.md` | 上一版：嵌入 Ben-Zvi 2026 的三幅手绘插图（Mellin 变换、Bun_G 尖点分层、Hitchin 纤维化） |
| 2.0.4 | 2026-11-29 | reviewed | `geometric-langlands-v2.0.4-2026-11-29.md` | 上一版：嵌入 F09 三角 (5.3) 与 §6.1 对偶奇异纤维图，站点支持图片 |
| 2.0.3 | 2026-11-29 | reviewed | `geometric-langlands-v2.0.3-2026-11-29.md` | 上一版：在 2.0.2 上回填 Frenkel 2009 物理细节（§4.9 三角、§4.10 Nahm/Arthur/6d），新增 frenkel09 两张卡 |
| 2.0.2 | 2026-11-28 | reviewed | `geometric-langlands-v2.0.2-2026-11-28.md` | 上一版：两轮独立审稿后定稿（罗塞塔/历史 → 现代陈述 → 五部曲 → 物理侧 → 展望，附录 A–E） |
| 1.0.1 | 2026-11-28 | draft | `geometric-langlands-v1.0.1-2026-11-28.md` | 归档旧稿：8 节 + 附录 A–C，物理侧仅接口，已由 2.0.2 取代 |

## 版本发布规则

1. 修改 `pages/geometric-langlands.md`（canonical 页）并定稿后，把新文件完整复制为
   `versions/geometric-langlands-v<版本>-<日期>.md`；
2. 在本目录 `VERSIONS.json` 的 `versions` 数组**头部**插入新条目（version/date/status/file/label/summary）；
3. 重跑 `python tools/build_site.py`：站点会自动重建 `site/gl/` 下的版本页与版本表；
4. 旧版本文件不删除——保留全部历史，供引用与对照。

机器可读的版本清单在 `VERSIONS.json`；本文件供人直接阅读。
