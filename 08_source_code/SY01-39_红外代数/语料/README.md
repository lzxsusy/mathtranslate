# 语料说明：INF_Moore_2013_zh-en.jsonl

Gregory Moore《Algebra of the Infrared》(SCGP 2013) 中英逐块对齐语料，随 v0.1 译本一并产出。

## 文件

- `INF_Moore_2013_zh-en.jsonl`：490 行，UTF-8，每行一个 JSON 对象。

## 字段

| 字段 | 说明 |
|---|---|
| `id` | `ait-<幻灯片号>-<块号>`，幻灯片号三位、块号两位 |
| `slide` | 幻灯片页码 1–86 |
| `part` | 所属部分（封面 / 三动机 / 引言 / 提纲 / I–V / 总结） |
| `en` | 英文原文块（公式保留 LaTeX） |
| `zh` | 中文译文块，与 `en` 一一对应 |

## 切分规则

- 以幻灯片的文本块为单位：标题一块，每个要点一块，独立公式各一块。
- 纯图页只保留标题（或图注式描述）与图上的标号块，不描述图形细节。
- 同一块内保留原文的 LaTeX 公式，不转写为自然语言。

## 用法

```python
import json
rows = [json.loads(l) for l in open("INF_Moore_2013_zh-en.jsonl", encoding="utf-8")]
print(rows[0]["en"], "→", rows[0]["zh"])
```

## 质量

- 86 页全覆盖，id 唯一，每条 `zh` 非空；块数/页 1–10。
- 与 `成品/红外代数_中英对照_v0.1.pdf` 同源同版。
