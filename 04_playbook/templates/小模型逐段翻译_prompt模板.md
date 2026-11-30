# 小模型逐段翻译 prompt 模板 v1

> 配套：`../35_本地小模型辅助翻译方法论_v1.md`、`../tools/smallmodel_qa.py`
>
> 用途：S2「逐段受限翻译」。**产物只作对照，不进正文。**

---

## 1. 输入：`segments.jsonl`

每行一个段落。分页、图表、公式位置在 S1 就标好。

```json
{"id":"p03-s02","page":3,"type":"text","src":"The moduli space $M_{Hod}$ parametrizes triples ...","math_expected":3,"prev":"... previous sentence ..."}
```

| 字段 | 必填 | 说明 |
|---|---|---|
| `id` | 是 | `p03-s02`（页-段） |
| `page` | 是 | 原书页，1 起 |
| `type` | 是 | `text` / `thm` / `def` / `proof` / `fig` / `table` |
| `src` | 是 | 英文原文段（一段一条，不跨段） |
| `math_expected` | 否 | 本段公式个数；原始 PDF 文字层无 `$` 时用它 |
| `prev` | 否 | 前一段最后一句，给上下文 |

**不要**把整页放进一条；**不要**把 `fig` 段送模型（直接输出 `[图]`）。

---

## 2. 提示词

### 2.1 system（固定，逐字使用）

```
你是数学文献的逐段直译器，不是作者。
规则：
1. 只翻译给定段落，不解释、不总结、不补充背景。
2. 公式原样保留在 $...$ 中，不改符号、不改上下标、不改指标位置。
3. 图表/交换图输出占位符 [图]，不要用文字描述图形。
4. 术语严格按给定术语表；术语表没有的词，保留英文并在后面加「?」。
5. 不确定的句子直译，不要意译；不要合并或拆分句子。
6. 只输出译文，不要输出“译文：”“以下是”等前缀。
```

### 2.2 user（模板）

```
【术语表（仅本段相关）】
{tglossary}

【前文一句】
{prev}

【本段原文】
{src}

【输出】只输出译文。
```

`{tglossary}` 只放本段出现的 10–30 条，不要整本术语表（会稀释注意力）。

### 2.3 术语表片段格式

```
character variety = 表示簇
nonabelian Hodge theory = 非阿贝尔霍奇理论
λ-connection = λ-联络
preferred section = 优选截面
wobbly locus = 摇摆轨迹
```

一行一条；**不要**在 prompt 里写解释，只写「英文 = 中文」。

---

## 3. 调用（Ollama，Python）

```python
import json, requests

def translate(seg, glossary):
    prompt = (
        "【术语表（仅本段相关）】\n" + "\n".join(glossary) +
        "\n\n【前文一句】\n" + seg.get("prev", "") +
        "\n\n【本段原文】\n" + seg["src"] +
        "\n\n【输出】只输出译文。"
    )
    r = requests.post("http://127.0.0.1:11434/api/generate", json={
        "model": "qwen25-7b:latest",
        "system": SYSTEM,            # 2.1 原文
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.15,
            "top_p": 0.9,
            "num_ctx": 8192,
            "num_predict": max(512, int(len(seg["src"]) * 0.9)),
            "stop": ["\n\n\n"],
        },
    }, timeout=300)
    r.raise_for_status()
    return r.json()["response"].strip()
```

**参数说明**

- `num_predict` 按英文字符数 × 0.9 估算中文字数，再留 1.5 倍余量；宁多勿少。
- `stop` 用三连空行，防模型续写下一段。
- 每段独立请求；失败重试 2 次，仍失败记 `"status":"human"`，不要拼残句。

---

## 4. 输出清洗（进 `drafts.jsonl` 前）

1. 去掉开头「译文：」「以下是」等前缀。
2. 去掉模型自加的「注：」「（此处原文……）」。
3. 检查 `$` 配对；奇数则整段标红，不修补。
4. 检查图表段是否被模型改写成文字；若是，丢弃，直接写 `[图]`。
5. 保留模型在术语后加的「?」，它是有用的不确定标记。

```json
{"id":"p03-s02","out":"……","model":"qwen25-7b","params":"t0.15","status":"ok"}
```

---

## 5. 验收

```bash
python 04_playbook/tools/smallmodel_qa.py \
  --pairs drafts/pairs.jsonl \
  --json reports/qa.json \
  --md reports/qa.md
```

`pairs.jsonl` 每行：

```json
{"id":"p03-s02","page":3,"src":"英文原文","out":"模型译文","math_expected":3}
```

**判读**

- `RED`：重跑或标 human；不得进入 S4 的「对照」环节（残句会误导）。
- `YELLOW`：人工逐条给结论，记进 `reports/qa.md` 的备注列。
- `GREEN`：只代表没有机械错误；S4 仍必须逐句对原文重写。

---

## 6. 禁止事项

- 整页/整节一次送。
- 让模型「润色上一版」或「把这段改通顺」。
- 让模型补背景、写译注、解释定理。
- 把模型输出直接写入 `源码/chunks/*.tex`。
- 用模型输出做 `evidence_quote`（引文必须来自原文）。
