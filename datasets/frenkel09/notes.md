# 通读与核对笔记

## 文本状态

- 底本：`langlands_src/frenkel-gauge-theory-langlands-bourbaki-0906.2747.pdf`，32 页，arXiv:0906.2747v1。
- 文本层由 PyMuPDF 抽取；连字（`ﬁ`、`ﬂ`）与上下标会丢，页码仍可靠。
- 三角 (5.3) 的图在 PDF 文本层被拆成错位字符，不能按文本顺序复原；本卡按正文描述三边，不复刻图。
- 公式编号以原文为准：(4.1) S-对偶、(5.2) 镜像、(5.3) 三角、(5.4) 竖边函子。

## 卡片取舍

- 首卡做“总桥”，推导卡把 (5.2)+(5.4) 的复合拆成四步；两张卡同集互链，跨集只放 `see_also`，避免 `--set` 把跨集 id 判成 broken。
- 三角竖边在 F09 中仍是物理论证，故 `proof.status = "sketch"`，不写 `complete`。
- 六维起源在 F09 中明确是“elegant explanation”而非证明，故 `proof.status = "none"`，`gap_note` 保留原文的“mysterious”限定。
- 首卡 `status = "dev"`，不写 `reviewed`：逐条回源只证明“原文这么说”，不等于人类认证。

## 与综述的分工

- 综述 §4 已有 KW 的物理叙事；本卡补的是 F09 特有的三处：(5.3) 三角、Nahm/Arthur 边界条件、6d 起源。
- 若综述回填，优先在 §4.9 加三角图、在 §4.10 加 Nahm/Arthur 与 6d 两段；不要重写 §4.2–§4.5 已引用 F09 的部分。

## 待办

- 跑 `python tools/card_spec_check.py --set frenkel09 --strict`。
- 跑 `make_stats.py --write` 与 `tools/build_site.py`，让 2,015→2,016 的卡数进入站点。
- 综述回填后，在 `compiled_from` 加 `frenkel09/concept/gauge-theory-langlands-bridge`。
