# 2026-12-03 每日核验 · 子代理作业说明

仓库根：`C:/Users/admin/Desktop/数译发布/gitee_shuyi`（相对路径都从这里算）
必读：`11_card_audit/DAILY_VERIFICATION_PLAYBOOK.md`（证据等级 §4、清单 §5、判定 §6、schema §7）

## 硬规则

1. **只读 `datasets/**`，绝不修改任何卡或 md**；唯一可写目录是 `11_card_audit/daily_verify/2026-12-03/notes/`。
2. 每卡至少 3 条 `checks`，必须覆盖 A（`definition`/`theorem`/`formula`/`example`）、B（`sources`）、C（`internal`）。
3. 每条 issue 必须有：`severity`(critical/major/minor)、`aspect`、`field`、`card_says`、`problem`、`should_be`、`evidence[{kind,ref,quote}]`。
   - `card_says` 必须是**卡 JSON 文件原文的逐字片段**（含 JSON 语法，如 `"pages": [49]` 或 `"section": "§3.3 ..."`）。校验器会去掉所有空白后做子串匹配，所以不要改写、不要加自己的话；不确定就复制整行。
   - `evidence[].quote` 必须是**源文件里的逐字句子**（可截断，不可改写、不可翻译、不可补字）。必须在源文件里 grep/find 得到。
   - `ref` 写清「文件（绝对或仓库相对路径）+ 页/行」，例如 `datasets/_audit/.../sources/glc.pdf p.50（PDF 页 = 印刷页）L3-L6`。
4. verdict 只有 `pass` / `issue` / `unverifiable`；`issues` 非空 ⇔ `verdict=="issue"`。
5. **不要为了凑 issue 而报**。风格、记号选择、等价改写、解释性补充都不算错。找不到源就 `unverifiable`，写清试过什么，不要猜。
6. 不确定就降 `confidence`（high/medium/low），不要写「疑似」当结论。
7. 页码口径必须先核：读 PDF 页脚/页眉数字，写进 notes，并在 check 的 detail 里说明「PDF p.N = 印刷 p.M」。
8. 每个 set 的卡可能有版本差异；以卡自身的 `sources[].pages` / `pdf_pages` 为线索，但**以源文件正文为准**。

## 输出

在 `11_card_audit/daily_verify/2026-12-03/notes/` 下写 **`gN.json`**（JSON 数组，按分配顺序），每项：

```json
{"n": 1, "date": "2026-12-03", "set": "mloc", "id": "mloc/concept/...", "path": "datasets/mloc/cards/...json",
 "verdict": "pass", "confidence": "high",
 "checks": [{"aspect":"definition","verdict":"ok","detail":"...源文件页/行/逐字对照..."},
            {"aspect":"sources","verdict":"ok","detail":"..."},
            {"aspect":"internal","verdict":"ok","detail":"..."}],
 "issues": [], "unverifiable_aspects": [], "notes": "页码口径...",
 "formalization_notes": ["..."]}
```

另写 `gN.md`：每卡的页码口径、所用源文件、grep 命令、以及你对每条 issue 的把握程度。

写完后自检：
- `python -c "import json;d=json.load(open('notes/gN.json',encoding='utf-8'));print(len(d))"`
- 对每条 issue 的 card_says 做一次子串自检（去掉空白后）：

```python
import json, re
raw = open(card_path, encoding='utf-8').read()
assert re.sub(r'\s+', '', cs) in re.sub(r'\s+', '', raw)
```

宁少勿错：一条假的 issue 比漏一条代价大得多——lead 会逐条复核 quote 与 card_says。
