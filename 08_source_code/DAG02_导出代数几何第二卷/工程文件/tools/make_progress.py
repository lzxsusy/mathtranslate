# -*- coding: utf-8 -*-
"""由 _toc.txt 生成 PROGRESS.md 台账骨架（幂等：已存在的状态列会被保留）。

用法： python tools/make_progress.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOC = ROOT / "_toc.txt"
OUT = ROOT / "PROGRESS.md"

vol_re = re.compile(r"^=====\s*VOL\s*(\d+)\s*\((\d+)\s*pages\)")
chap_re = re.compile(r"^\s{2}Chapter\s+(\d+)\.\s+(.*?)\s+\[p\.(\d+)\]")
part_re = re.compile(r"^\s*(Part\s+[IVX]+\.|Appendix\.)\s*(.*?)\s+\[p\.(\d+)\]")
sec_re = re.compile(r"^\s{4}(\d+)\.\s+(.*?)\s+\[p\.(\d+)\]")
app_re = re.compile(r"^\s{4}([A-Z])\.\s+(.*?)\s+\[p\.(\d+)\]")
tail_re = re.compile(r"^\s{2}(Bibliography|Index of Notations|Index)\s+\[p\.(\d+)\]")

SKIP_TITLES = {"Introduction"}


def parse():
    vols = {}
    cur_vol = None
    cur_ch = None
    part = ""
    for line in TOC.read_text(encoding="utf-8").splitlines():
        m = vol_re.match(line)
        if m:
            cur_vol = {"n": int(m.group(1)), "pages": int(m.group(2)), "chapters": [], "tail": None}
            vols[cur_vol["n"]] = cur_vol
            cur_ch, part = None, ""
            continue
        if cur_vol is None:
            continue
        m = part_re.match(line)
        if m:
            part = m.group(1).strip()
            cur_ch = None
            if m.group(3):
                cur_vol.setdefault("parts", []).append(int(m.group(3)))
            continue
        m = chap_re.match(line)
        if m:
            cur_ch = {"num": int(m.group(1)), "title": m.group(2).strip(),
                      "page": int(m.group(3)), "part": part, "secs": []}
            cur_vol["chapters"].append(cur_ch)
            continue
        m = tail_re.match(line)
        if m:
            cur_vol["tail"] = int(m.group(2))
            cur_ch = None
            continue
        m = sec_re.match(line)
        if m and cur_ch is not None:
            title = m.group(2).strip()
            if title in SKIP_TITLES:
                continue
            cur_ch["secs"].append({"label": "S%02d" % int(m.group(1)), "title": title,
                                   "page": int(m.group(3)), "kind": "sec"})
            continue
        m = app_re.match(line)
        if m and cur_ch is not None:
            cur_ch["secs"].append({"label": m.group(1), "title": m.group(2).strip(),
                                   "page": int(m.group(3)), "kind": "app"})
    return vols


def units(vol):
    """返回 [(uid, chap_no, chap_title, label, title, p0, p1, pages)]"""
    out = []
    chs = vol["chapters"]
    bounds = sorted(set([c["page"] for c in chs]
                        + list(vol.get("parts", []))
                        + ([vol["tail"]] if vol["tail"] else [])
                        + [vol["pages"] + 1]))
    for i, ch in enumerate(chs):
        nxt = min([p for p in bounds if p > ch["page"]] or [vol["pages"] + 1])
        ch_end = nxt - 1
        secs = ch["secs"]
        # 章导言
        if secs:
            p0, p1 = ch["page"], secs[0]["page"] - 1
        else:
            p0, p1 = ch["page"], ch_end
        if p1 >= p0:
            out.append((f'V{vol["n"]}-C{ch["num"]:02d}-INTRO', ch["num"], ch["title"],
                        "INTRO", "导言", p0, p1, p1 - p0 + 1))
        for j, s in enumerate(secs):
            p0 = s["page"]
            p1 = (secs[j + 1]["page"] - 1) if j + 1 < len(secs) else ch_end
            if p1 < p0:
                p1 = p0
            out.append((f'V{vol["n"]}-C{ch["num"]:02d}-{s["label"]}', ch["num"], ch["title"],
                        s["label"], s["title"], p0, p1, p1 - p0 + 1))
    return out


def existing_status():
    """读旧 PROGRESS.md 的 单元→(状态, 备注, 产出) 映射，保留人工进度。"""
    if not OUT.exists():
        return {}
    keep = {}
    for line in OUT.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 7 and re.match(r"^V\d-C\d{2}-", cells[0]):
            keep[cells[0]] = (cells[6:9] + ["", "", ""])[:3]
    return keep


def main():
    vols = parse()
    if not vols:
        print("解析失败：_toc.txt 为空或格式变化", file=sys.stderr)
        return 1
    old = existing_status()
    lines = []
    lines.append("# DAG 两卷中译 — 进度台账")
    lines.append("")
    lines.append("> 唯一进度真相。每次会话只改自己负责的那一行（状态/产出/备注），改完即提交。")
    lines.append("> 状态枚举：`todo` 未开工 · `running` 本次在做 · `done` 完成且编译过 · `partial` 部分完成 · `blocked` 卡住 · `skip` 跳过（有理由写备注）。")
    lines.append("> 台账由 `tools/make_progress.py` 生成骨架，**重跑不会覆盖已有状态**。")
    lines.append("")
    first = {}
    for n in sorted(vols):
        u = units(vols[n])
        todo = [x for x in u if old.get(x[0], ["todo"])[0] in ("todo", "", "running", "partial", "blocked")]
        if todo:
            x = todo[0]
            first[n] = f"{x[0]}　第 {x[1]} 章{'导言' if x[3] == 'INTRO' else ' §' + x[3].lstrip('S')}（PDF p.{x[5]}–{x[6]}，{x[7]} 页）"
    lines.append("## 下一个单元")
    for n in sorted(first):
        lines.append(f"- 第{'一' if n == 1 else '二'}卷：**{first[n]}**")
    lines.append("")
    total_pages = 0
    total_units = 0
    for n in sorted(vols):
        v = vols[n]
        u = units(v)
        total_pages += v["pages"]
        total_units += len(u)
        done = sum(1 for x in u if old.get(x[0], ["todo"])[0] == "done")
        lines.append(f"## 第{'一' if n == 1 else '二'}卷（{v['pages']} 页，{len(u)} 个单元，已完成 {done}）")
        lines.append("")
        lines.append("| 单元 | 章 | 节 | 标题 | PDF 页 | 页数 | 状态 | 产出 / 备注 |")
        lines.append("|---|---|---|---|---|---|---|---|")
        for (uid, cno, ctitle, label, title, p0, p1, npg) in u:
            st, note, art = (old.get(uid) or ["todo", "", ""])[:3]
            title = title.replace("|", "\\|")
            lines.append(f"| {uid} | {cno} | {label} | {title} | {p0}–{p1} | {npg} | {st or 'todo'} | {(art + ' ' + note).strip()} |")
        lines.append("")
    lines.append(f"> 合计 {total_pages} 页 / {total_units} 个单元。")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT} units={total_units} pages={total_pages}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
