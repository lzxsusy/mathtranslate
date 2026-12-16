"""Split one lecture's translation units into batches for subagents.

usage: python translate_batches.py [--per 11] [--out DIR]

Input : blocks.jsonl                      {id,t0,t1,segs,en}
Output: <out>/batch_NN.json               [{"id":0,"en":"..."}, ...]
        <out>/PROTOCOL.md                 rules + the frozen glossary table
"""
import argparse
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

GLOSSARY = os.path.join(paths.BLK, 'source', 'BLK-007_glossary.tsv')

PROTOCOL = '''# 翻译协议（英→中，黑板数学讲座口语：Langlands 纲领与电磁对偶）

你要把一段英文数学讲座的课堂口语译成中文。这不是文学翻译，目标是**中文读者能顺着读下来、并且能对上英文原文**。

## 硬规则

1. **逐块对应**：输入是 `[{"id":0,"en":"..."}, ...]`，输出必须是**同样条数**的 JSON 数组 `[{"id":0,"zh":"..."}, ...]`，`id` 原样照抄，不合并、不拆分、不增删。
2. **不总结、不省略、不美化**。口语有病句、重复、口误，照译；讲者自我纠正时中文也保留纠正痕迹（"……我是说……"）。
3. **数学不动**：原文本就是 ASR 纯文本公式（`CP4`、`A-infinity`、`H^1(X,Ω)`、`Fuk(X)` 等），译文中**原样保留这些写法**，不要翻译、不要改成别的记号；需要时可用 `$...$` 包住。
4. **术语按下面的冻结表**。表里有的必须用表里的译名；表里没有的：按"香蕉空间 > nLab > 保留英文"的顺序，仍无把握就保留英文，首次出现可加括号中文。
5. **保留口语标记**：`OK`、`right?`、`so`、`yeah` 这类话语标记，译成自然中文（"好"、"对吧"、"那么"、"对"），不要全删——这是语料，不是论文。
6. **听不清/ASR 明显残缺**：写成 `〔?〕`（保留在句中原位置），不要臆造内容。
7. **人名、定理名不译**：David Ben-Zvi、Yiannis Sakellaridis、Akshay Venkatesh、Kapustin、Witten、Gaitsgory、Beilinson、Drinfeld、Lafforgue、Scholze、Fargues、Mazur、Morishita、Kapranov、Reznikov、Kim、Ngô、Deligne、Grothendieck、Frenkel、Raskin、Hitchin、Langlands。
8. **中文里不许留英文口述整句**（专名与公式除外）。
9. 输出**只有** JSON 数组，不要代码块围栏、不要解释。

## 自检

写文件前数一遍：输入 N 条 → 输出 N 条，`id` 集合完全一致。写完用 python `json.load` 校验，并确认每条 `zh` 非空。
'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--per', type=int, default=11)
    ap.add_argument('--out', default=paths.TRANS)
    ap.add_argument('--blocks', default=paths.BLOCKS)
    ap.add_argument('--until', type=float, default=None)
    ap.add_argument('--glossary', default=GLOSSARY)
    args = ap.parse_args()

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    blocks_path = args.blocks if os.path.isabs(args.blocks) else os.path.join(root, args.blocks)
    out = args.out or paths.TRANS
    os.makedirs(out, exist_ok=True)

    rows = []
    if os.path.exists(args.glossary):
        rows = [l.rstrip('\n').split('\t') for l in open(args.glossary, encoding='utf-8') if l.strip()]
    tbl = '\n'.join('| %s | %s |' % (r[0], r[1]) for r in rows[1:] if len(r) > 1)
    with open(os.path.join(out, 'PROTOCOL.md'), 'w', encoding='utf-8') as f:
        f.write(PROTOCOL + '\n## 冻结术语表（%d 条，本课程 geometric Langlands / electric-magnetic duality 术语）\n\n'
                '| 英文 | 中文 |\n| --- | --- |\n%s\n' % (max(0, len(rows) - 1), tbl))

    for old in glob.glob(os.path.join(out, 'batch_[0-9][0-9].json')):
        os.remove(old)

    units = [json.loads(l) for l in open(blocks_path, encoding='utf-8') if l.strip()]
    if args.until is not None:
        units = [u for u in units if u['t0'] < args.until]
    k = 0
    for s in range(0, len(units), args.per):
        chunk = units[s:s + args.per]
        k += 1
        payload = [{'id': u['id'], 'en': u['en']} for u in chunk]
        p = os.path.join(out, 'batch_%02d.json' % k)
        with open(p, 'w', encoding='utf-8') as f:
            json.dump(payload, f, ensure_ascii=False, indent=1)
        print(p, len(chunk), 'units, %d chars' % sum(len(u['en']) for u in chunk))


if __name__ == '__main__':
    main()
