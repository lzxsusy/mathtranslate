# 香蕉空间术语对齐：已应用变更

日期：2026-11-26
语料：`banana-space/banana`（GitHub，MIT）`content/wiki/*/index.md` 的 `terms.en` 块；本地解压于 `C:/Users/admin/Downloads/banana-space/banana-main`。香蕉空间站点本身被 Cloudflare 403，改用源码。

## 1. 术语表修订

`TERMINOLOGY.md` 已更新 29 个条目，并在表头加入「2026-11-26 按香蕉空间对齐修订」说明。核心变更：

| 英文 | 旧译 | 新译 | 依据（香蕉空间条目） |
|---|---|---|---|
| stack | 栈 | 叠 | `叠`（aliases: Stack） |
| prestack | 预栈 | 预叠 | 由 `叠` 类推 |
| proper morphism | 真态射 | 紧合态射 | `紧合态射` |
| ind-proper morphism | ind-真态射 | ind-紧合态射 | 同上 |
| operad | 操作子 | 算畴 | `算畴` |
| six-functor formalism | 六函子形式化 | 六函子理论 | `六函子理论` |
| Kan extension | Kan 延拓 | Kan 扩张 | `Kan 扩张` |
| twisted arrow category | 扭曲箭头范畴 | 扭箭头范畴 | `扭箭头范畴` |
| Čech nerve | Čech 神经 | Čech 脉 | `Čech 脉` |
| ind-completion | ind-完备化 | 归纳完备化 | `归纳完备化` |
| abelian variety | 阿贝尔簇 | Abel 簇 | `Abel 簇` |

同时把全书「开嵌入」统一为「开浸入」、「闭嵌入」统一为「闭浸入」（术语表原本即作「开/闭浸入」）。

## 2. 正文替换计数

以 `src/vol1/**/*.tex` 计（替换前）：

- 预栈→预叠：172
- 栈→叠：344（另保留「折叠」1 处，未误伤）
- 真态射→紧合态射：40
- 操作子→算畴：3
- 六函子形式化→六函子理论：9
- Kan 延拓→Kan 扩张：85（替换后全书 93 处「Kan 扩张」）
- 扭曲箭头→扭箭头：2
- Čech 神经→Čech 脉：17
- ind-完备化→归纳完备化：14
- 阿贝尔簇→Abel 簇：1
- 开嵌入→开浸入：29
- 闭嵌入→闭浸入：1

另把正文中未译的 `proper` 说明性用法译为「紧合」（`proper 映射`、`properness`、`is proper` 等），数学标签 `^{\mathrm{proper}}` 与英文索引条目保留原样。

## 3. 保留未改

- **Lie algebra**：香蕉空间作「Lie 代数」，但中文数学界「李代数」更通行，且与「李代数胚」成体系；保留「李代数」。
- **variety**：香蕉空间「代数簇」，本表沿用《Grassmannians》术语表的「簇」，不改。
- **t-structure**：香蕉空间「t 结构」，仅空格差异，保留「t-结构」。

## 4. 编译与检查

```text
build_vol1.py 3 passes:
pages=477  errors=0  missing=0  overfull=4 (<4pt)
term_check.py --strict: 0 可疑
check_all.py --strict: 86 个正文文件 0 问题
```

## 5. 遗留

- 术语替换是全局字符串替换，`叠` 与 `预叠` 的首次英文括注尚未逐章检查；下一轮可跑 `grep -c "叠（"` 核对首次括注。
- 香蕉空间对 `stack` 的条目同时收录「伴随求值」等歧义别名，未据此改动。
