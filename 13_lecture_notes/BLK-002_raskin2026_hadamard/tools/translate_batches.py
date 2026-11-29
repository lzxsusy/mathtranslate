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

GLOSSARY = paths.GLOSSARY

PROTOCOL = '''# 翻译协议（英→中，黑板数学讲座口语）

你要把一段英文数学讲座的课堂口语译成中文。这不是文学翻译，目标是**中文读者能顺着读下来、并且能对上英文原文**。

## 硬规则

1. **逐块对应**：输入是 `[{"id":0,"en":"..."}, ...]`，输出必须是**同样条数**的 JSON 数组 `[{"id":0,"zh":"..."}, ...]`，`id` 原样照抄，不合并、不拆分、不增删。
2. **不总结、不省略、不美化**。口语有病句、重复、口误，照译；讲者自我纠正时中文也保留纠正痕迹（"……我是说……"）。
3. **数学不动**：原文本就是纠正后的 ASR 纯文本公式（`Rep(G∨)_Ran`、`Bun_G`、`coeff_D`、`LS_{G∨}`、`Coh_Nilp`、`Sym^d X`、`H^1(X,Ω)` 等），译文中**原样保留这些写法**，不要翻译、不要改成别的记号；需要时可用 `$...$` 包住。
4. **术语按下面的冻结表**（讲义工程已冻结，不允许改）。表里有的必须用表里的译名；表里没有的：按"香蕉空间 > nLab > 保留英文"的顺序，仍无把握就保留英文，首次出现可加括号中文。
5. **保留口语标记**：`OK`、`right?`、`so`、`yeah` 这类话语标记，译成自然中文（"好"、"对吧"、"那么"、"对"），不要全删——这是语料，不是论文。
6. **听不清/ASR 明显残缺**：写成 `〔?〕`（保留在句中原位置），不要臆造内容。
7. **人名、定理名不译**：Sam Raskin、Drinfeld、Gaitsgory、Arinkin、Beilinson、Drinfeld、Vilonen、Piatetski-Shapiro、Rozenblyum、Beraldo、Roman、Lin、Andre、Ngo、Langlands、Serre、Thomason–Trobaugh、Kac–Moody、Casselman–Shalika、Frenkel。
8. **中文里不许留英文口述整句**（专名与公式除外）。比如 "let me just say" 不能原样留着。
9. 输出**只有** JSON 数组，不要代码块围栏、不要解释。

## 自检

写文件前数一遍：输入 N 条 → 输出 N 条，`id` 集合完全一致。写完用 python `json.load` 校验，并确认每条 `zh` 非空。
'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--per', type=int, default=11)
    ap.add_argument('--out', default=paths.TRANS)
    ap.add_argument('--blocks', default=paths.BLOCKS)
    ap.add_argument('--until', type=float, default=None,
                    help='partial run: only blocks starting before this second')
    args = ap.parse_args()

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    blocks_path = args.blocks if os.path.isabs(args.blocks) else os.path.join(root, args.blocks)
    out = args.out or os.path.join(paths.WORK, 'trans')
    os.makedirs(out, exist_ok=True)

    # the frozen glossary, embedded once in the protocol file the subagents read
    rows = [l.rstrip('\n').split('\t') for l in open(GLOSSARY, encoding='utf-8') if l.strip()]
    tbl = '\n'.join('| %s | %s |' % (r[0], r[1]) for r in rows[1:] if len(r) > 1)
    with open(os.path.join(out, 'PROTOCOL.md'), 'w', encoding='utf-8') as f:
        f.write(PROTOCOL + '\n## 冻结术语表（%d 条，讲义工程 工程文件/work/glossary.tsv）\n\n'
                '| 英文 | 中文 |\n| --- | --- |\n%s\n' % (len(rows) - 1, tbl))

    # only ever remove this script's own batch inputs -- never a *.zh.json answer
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
