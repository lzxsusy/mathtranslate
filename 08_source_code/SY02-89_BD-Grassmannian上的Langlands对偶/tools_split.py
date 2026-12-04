# -*- coding: utf-8 -*-
"""按行号把 arXiv TeX 源切成 18 块。

用法：python tools_split.py
- 读 源码/源文/satake.tex（CRLF 归一）
- 写 源码/源文/chNN.tex（原文，只读参考）
- 写 源码/chunks/chNN.tex（工作副本，随后就地翻译）
- 统计每块行数、字符数、\\begin/\\end、\\label 数，并回填 chunks.json 的 chars/tokens
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "源码", "源文", "satake.tex")
SRC_DIR = os.path.join(ROOT, "源码", "源文")
CHUNK_DIR = os.path.join(ROOT, "源码", "chunks")
WORK = os.path.join(ROOT, "工程文件", "work")


def norm(text):
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    # arXiv 源偶有 latin-1 残字节；统一为 UTF-8 可读形式
    try:
        text = text.encode("latin-1").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        pass
    return text


def main():
    raw = open(SRC, "rb").read()
    text = norm(raw.decode("utf-8", errors="replace"))
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]
    plan = json.load(open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
    os.makedirs(CHUNK_DIR, exist_ok=True)
    os.makedirs(SRC_DIR, exist_ok=True)
    total = 0
    for ch in plan:
        a, b = ch["lines"]
        body = lines[a - 1:b]
        total += len(body)
        # 首行必须是 \section 或 \subsection，防切错
        first = body[0].strip() if body else ""
        if not re.match(r"\\(section|subsection)\{", first):
            print(f"!! {ch['id']} 首行不是 section: {first[:60]}")
        out = "\n".join(body) + "\n"
        open(os.path.join(SRC_DIR, ch["id"] + ".tex"), "w", encoding="utf-8", newline="\n").write(out)
        open(os.path.join(CHUNK_DIR, ch["id"] + ".tex"), "w", encoding="utf-8", newline="\n").write(out)
        nbeg = len(re.findall(r"\\begin\{", out))
        nend = len(re.findall(r"\\end\{", out))
        nlab = len(re.findall(r"\\label\{", out))
        ch["chars"] = len(out)
        ch["tokens"] = max(1, len(out) // 2)
        print(f"{ch['id']} L{a}-L{b} {len(body):4d}行 {len(out):6d}字符 begin={nbeg} end={nend} label={nlab}")
    json.dump(plan, open(os.path.join(WORK, "chunks.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"总行数 {total}（源 {len(lines)}）")


if __name__ == "__main__":
    sys.exit(main())
