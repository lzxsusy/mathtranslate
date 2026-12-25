#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the 51 pre-translation contracts for SY02-226 from the reviewed plan."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / '工程文件' / 'work'
plan = json.loads((WORK / 'chunks.json').read_text(encoding='utf-8'))
out = WORK / 'contracts'
out.mkdir(exist_ok=True)
for c in plan:
    cid = c['id']
    topic = c['section']
    n = c['tex_to'] - c['tex_from'] + 1
    txt = f'''# 译前契约 {cid}（SY02-226）

- 块范围: 作者源 `MRVframedP3v2.tex` 第 {c['tex_from']}–{c['tex_to']} 行（{n} 行，{c['chars']:,} 源字符）；摘录 `工程文件/work/excerpts/{cid}.tex`；产出 `源码/chunks/{cid}.tex`。
- 一句话主题: {topic}
- 本块断言清单（可独立检查的结论，一条一行）:
  - 本块自然语言（正文、标题、图注、脚注、致谢及表内说明）全译，无整段漏译、无增译；保留情态、否定、条件范围、限定语与作者语气。
  - 主题范围：{topic}。数学论证只随原文，不扩大结论、不把猜想写成定理、不补证。
  - 全部公式、编号、`\\label`、`\\ref`/`\\eqref`/`\\pageref`/`\\cite`、环境、列表、表格及图文件名照录；只把自然语言译为中文。
- 关键定义（本块涉及的核心概念；同步见 `work/definitions.tsv` 与 `glossary.tsv`）: 按主题查冻结表；新概念只写 own handoff，交 Lead 补录，译手不改共享表。
- 记号约定（易混、易漏）: 作者数学宏（如 `\\NN`、`\\Lsq`、`\\gm`、`\\pdbar`、`\\rG`、`\\fMM`）原样照录，不展开不改名；framed=带框（正文），vanilla=「原味」，wall crossing=穿墙，halo 保留拉丁，chamber=房间；详见 `work/术语冻结.md`。
- 前提与依赖: 跨块引用保留原 label/ref/eqref/cite，由 main.tex 统一解析；不自行补写前块缺失的公式或背景，块内先完整读取摘录。
- 公式与图清单: 源块内全部数学环境、上下标、矩阵、array、tikz/picture 与 longtable 逐字保留；图文件名 `includegraphics` 不改；自然语言图注可译，图内数学符号一般照录。
- 明确不做的: 不补证、不删作者猜想／预期／脚注、不擅改疑似笔误或重新编号、不新增解释性正文或全局宏、不改他人块、不写共享文件、不做 git、不运行全稿脚本。
- 下游接口: 交回 `源码/chunks/{cid}.tex`（完整 UTF-8 中文译文）与 `工程文件/work/handoff/{cid}.md`（范围、完成声明、术语/疑点/自检）；不在对话中抄译文。
- 状态: 已审
- 审阅: Lead 2026-12-24（译前通读、术语冻结、分块边界核对后签字）
'''
    (out / f'{cid}.md').write_text(txt, encoding='utf-8')
print('wrote', len(plan), 'contracts to', out)
