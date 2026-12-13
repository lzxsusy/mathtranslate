#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""重建 sy02146 的 index.jsonl 与 verification.jsonl。

用法：
  python tools/gen_index.py            # 写 index.jsonl + verification.jsonl
  python tools/gen_index.py --check    # 只校验，不写；有 fail 时退出码 1

校验项：
  1. 每个 cards/**/*.json 可解析，id 与路径一致；
  2. sources[].quote 在底本源文件 main.tex 中（空白归一化后）存在；
  3. sources[].anchor 指向的源码文件存在，且行号区间落在文件内；
  4. related 指向的卡 id 存在。
"""
import io, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(ROOT))
PROJ = os.path.join(REPO, "08_source_code", "SY02-146_几何朗兰兹理论的近期进展（Gaitsgory）")
SRC = io.open(os.path.join(PROJ, "工程文件", "work", "source", "main.tex"), encoding="utf-8").read()
NORM = lambda s: " ".join(s.split())


def load_cards():
    cards = []
    for sub in ("concepts", "derivations", "corrections"):
        d = os.path.join(ROOT, "cards", sub)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".json"):
                cards.append(json.load(io.open(os.path.join(d, fn), encoding="utf-8")))
    return cards


def main(check=False):
    cards = load_cards()
    ids = {c["id"] for c in cards}
    issues = []
    for c in cards:
        slug = c["id"].split("/")[-1]
        typ = {"concept": "concepts", "derivation": "derivations", "correction": "corrections"}[c["type"]]
        if not os.path.exists(os.path.join(ROOT, "cards", typ, slug + ".json")):
            issues.append((c["id"], "id 与路径不一致"))
        for s in c.get("sources", []):
            q = s.get("quote", "")
            if q and NORM(q) not in NORM(SRC):
                issues.append((c["id"], "quote 不在底本: " + q[:50]))
            a = s.get("anchor", "")
            m = re.match(r"源码/(?:chunks/(c\d+)\.tex|main\.tex):L(\d+)-L(\d+)", a)
            if not m:
                issues.append((c["id"], "anchor 格式: " + a))
                continue
            rel = a[len("源码/"):].split(":")[0]
            path = os.path.join(PROJ, "源码", rel)
            if not os.path.exists(path):
                issues.append((c["id"], "anchor 文件不存在: " + path))
                continue
            n = len(io.open(path, encoding="utf-8").read().split("\n"))
            if int(m.group(3)) > n:
                issues.append((c["id"], "anchor 行号越界: " + a))
        for r in c.get("related", []):
            if r not in ids:
                issues.append((c["id"], "related 断链: " + r))

    if not check:
        with io.open(os.path.join(ROOT, "index.jsonl"), "w", encoding="utf-8", newline="\n") as f:
            for c in sorted(cards, key=lambda x: x["id"]):
                row = {
                    "id": c["id"], "type": c["type"], "track": c["track"],
                    "title": c["title"], "summary": c["summary"],
                    "pages": [p for s in c.get("sources", []) for p in s.get("pages", [])],
                    "aliases": c.get("aliases", []),
                }
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
        with io.open(os.path.join(ROOT, "verification.jsonl"), "w", encoding="utf-8", newline="\n") as f:
            for c in sorted(cards, key=lambda x: x["id"]):
                f.write(json.dumps({
                    "id": c["id"],
                    "checks": ["json", "id-path", "quote-exists", "anchor-exists", "related-exists"],
                    "status": "pass" if not any(i[0] == c["id"] for i in issues) else "fail",
                }, ensure_ascii=False) + "\n")

    print("cards=%d issues=%d" % (len(cards), len(issues)))
    for i in issues:
        print(" -", i[0], i[1])
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv))
