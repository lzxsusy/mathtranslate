"""把每块原文的首句在 work/pages/pNNN.txt 里定位，得到 PDF 页码区间。

用法: python tools_pagemap.py
输出: 工程文件/work/page_map.tsv（id, 起始页, 结束页），并把 pages/page_range 回写 chunks.json。
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
WORK = ROOT / "工程文件" / "work"


def norm(s: str) -> str:
    s = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", s)
    s = re.sub(r"[{}$\\^_~]", " ", s)
    s = s.replace("---", " ").replace("--", " ").replace("``", " ").replace("''", " ")
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()


def words(s: str, n: int = 7) -> str:
    return " ".join(norm(s).split()[:n])


def find_chunk_list(obj):
    if isinstance(obj, list):
        return obj
    if isinstance(obj, dict):
        for v in obj.values():
            r = find_chunk_list(v)
            if r is not None:
                return r
    return None


def main():
    pages = {}
    for p in sorted((WORK / "pages").glob("p*.txt")):
        num = int(p.stem[1:])
        pages[num] = norm(p.read_text(encoding="utf-8", errors="replace"))
    nums = sorted(pages)
    cj = WORK / "chunks.json"
    data = json.loads(cj.read_text(encoding="utf-8"))
    chunks = find_chunk_list(data)
    assert chunks, "chunks.json 里找不到块列表"

    for ch in chunks:
        path = ROOT / "source" / "slices" / f"{ch['id']}.tex"
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        probes = []
        for ln in lines:
            if not ln.strip() or ln.lstrip().startswith("%"):
                continue
            if ln.lstrip().startswith(("\\section", "\\subsection", "\\begin", "\\end")):
                continue
            probes.append(words(ln, 7))
            if len(probes) >= 3:
                break
        hit = None
        for probe in probes:
            for n in nums:
                if len(probe) > 15 and probe in pages[n]:
                    hit = n
                    break
            if hit:
                break
        if hit is None:
            for probe in probes:
                p4 = " ".join(probe.split()[:4])
                if len(p4) <= 8:
                    continue
                for n in nums:
                    if p4 in pages[n]:
                        hit = n
                        break
                if hit:
                    break
        ch["pages"] = hit

    for i, ch in enumerate(chunks):
        nxt = chunks[i + 1]["pages"] if i + 1 < len(chunks) else None
        ch["page_range"] = [ch["pages"], (nxt - 1) if nxt else None]
    cj.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")

    out = WORK / "page_map.tsv"
    with out.open("w", encoding="utf-8") as f:
        f.write("id\tstart_page\tend_page\n")
        for ch in chunks:
            a, b = ch["page_range"]
            f.write(f"{ch['id']}\t{a}\t{b}\n")
    for ch in chunks:
        print(ch["id"], ch["page_range"])


if __name__ == "__main__":
    main()
