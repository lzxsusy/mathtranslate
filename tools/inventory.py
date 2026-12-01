#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""清点仓库资产，生成 _meta/资产清点.md。

数字全部来自 git 索引与 make_stats.compute()，不手写。
    python tools/inventory.py --write     # 重写
    python tools/inventory.py --check     # 校验是否与当前仓库一致
    python tools/inventory.py --stdout    # 只打印
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
import make_stats  # noqa: E402

OUT = ROOT / "_meta" / "资产清点.md"


def git(*args: str) -> bytes:
    return subprocess.run(
        ["git", *args], cwd=ROOT, check=True, capture_output=True
    ).stdout


def tracked_sizes() -> tuple[dict[str, tuple[int, int]], int, int]:
    """返回 {顶层目录: (文件数, 字节数)}、总文件数、总字节数。"""
    raw = git("ls-files", "-s", "-z")
    entries: list[tuple[str, str]] = []
    for rec in raw.split(b"\0"):
        if not rec:
            continue
        meta, path = rec.split(b"\t", 1)
        blob = meta.split()[1].decode()
        entries.append((path.decode("utf-8", "replace"), blob))

    hashes = sorted({blob for _, blob in entries})
    query = ("\n".join(hashes) + "\n").encode()
    sizes: dict[str, int] = {}
    if hashes:
        out = subprocess.run(
            ["git", "cat-file", "--batch-check=%(objectname) %(objectsize)"],
            cwd=ROOT,
            input=query,
            check=True,
            capture_output=True,
        ).stdout
        for line in out.decode().splitlines():
            name, size = line.split()
            sizes[name] = int(size)

    per: dict[str, tuple[int, int]] = {}
    for path, blob in entries:
        top = path.split("/", 1)[0] if "/" in path else "（仓根文件）"
        count, total = per.get(top, (0, 0))
        per[top] = (count + 1, total + sizes.get(blob, 0))
    return per, len(entries), sum(sizes.get(b, 0) for _, b in entries)


def mb(n: int) -> str:
    return f"{n / 1048576:.1f}"


def pct(part: int, whole: int) -> str:
    return f"{100 * part / whole:.1f}%" if whole else "—"


def build() -> str:
    s = make_stats.compute()
    per, files, total_bytes = tracked_sizes()
    p = s["projects"]
    c = s["corpus"]
    t = s["termbase"]
    d = s["datasets"]
    n = s.get("norm", {})
    pdf = s["pdf"]
    src = s["sources"]

    lines: list[str] = []
    add = lines.append
    add("<!-- 自动生成，勿手改：python tools/inventory.py --write -->")
    add("# 资产清点")
    add("")
    add("> 本文件由 `tools/inventory.py` 从 git 索引与 `_meta/stats.json` 同源计算生成；")
    add("> 每次 `make_stats.py --write` 会顺带重算。口径定义见 [`口径.md`](口径.md)，")
    add("> 著作权分层见 [`../COPYRIGHT.md`](../COPYRIGHT.md)。")
    add("")
    add("## 0. 一句话")
    add("")
    add(
        f"仓库跟踪 **{files:,}** 个文件、**{mb(total_bytes)} MB**；"
        f"内容主体是 **{p['total']} 部译注工程**（{p['with_tex']} 部带 LaTeX 源码）、"
        f"**{c['paragraphs']:,} 段**中文语料、**{d['cards_total']:,} 张**资料卡"
        f"（{d['sets']} 个集）、**{t['total']:,} 条**术语，"
        f"以及 {pdf['rows']} 部成品 PDF（{pdf['pages']:,} 页）。"
    )
    add("")
    add("## 1. 内容资产")
    add("")
    add("| 资产 | 数量 | 说明 |")
    add("|---|---:|---|")
    add(f"| 译注工程 | {p['total']} 部 | 带源码 {p['with_tex']} · 有 `工程文件/` {p['with_gongcheng']} · 有元数据 {p['with_meta']} |")
    add(f"| LaTeX 源码 | {p['tex_files']:,} 个 | 图片 {p['figures']:,} 个 |")
    add(f"| 成品 PDF | {pdf['rows']} 部 | {pdf['pages']:,} 页 · {mb(pdf['bytes'])} MB，只登记、不随仓发布原件 |")
    add(f"| 中文语料 | {c['paragraphs']:,} 段 | 唯一 {c['unique']:,} · 含公式 {c['with_math']:,}（{c['math_pct']}%）· {c['zh_chars']:,} 汉字 |")
    add(f"| 语料工程 | {c['packages']} 个 | 近重复疑点 {c['near_dup']:,} 段 |")
    add(f"| 术语基 | {t['total']:,} 条 | 已确认 {t['by_status']['confirmed']:,} · 候选 {t['by_status']['candidate']:,} |")
    add(f"| 术语规范表 | {n.get('terms', 0):,} / {n.get('symbols', 0)} / {n.get('conflicts', 0)} / {n.get('macros', 0)} | 术语 / 符号 / 冲突 / 宏 |")
    add(f"| 资料卡 | {d['cards_total']:,} 张 | {d['sets']} 个集；状态 " + " / ".join(f"{k} {v}" for k, v in d["by_status"].items()) + " |")
    if d.get("cards_untracked"):
        add(f"| 未入库资料卡 | {d['cards_untracked']:,} 张 | 在 {d.get('sets_untracked', 0)} 个未跟踪的集目录里，git 提交后自动计入上一行 |")
    add(f"| Lean 陈述卡 | {d['leanstmt']['cards']} 张 | certified {d['leanstmt']['certified']} · gap {d['leanstmt']['gap']} · sorry {d['leanstmt']['sorry']} |")
    add(f"| 轨迹 | {s['trajectories']} 条 | 原始会话 {s['session_shards']} 个分片 · {mb(s['session_bytes'])} MB |")
    add(f"| 台账登记 | {src['rows']} 行 | 与工程数差 {src['rows'] - p['total']} 行，见 §5 |")
    add("")
    add("## 2. 按主题")
    add("")
    add("| 主题 | 工程 | 带源码 | 无源码 |")
    add("|---|---:|---:|---:|")
    for key, v in p["by_theme"].items():
        add(f"| {key} {v['name']} | {v['projects']} | {v['with_tex']} | {v['projects'] - v['with_tex']} |")
    other = p["total"] - sum(v["projects"] for v in p["by_theme"].values())
    add(f"| 跨主题/专题（DAG、GRASSMANN） | {other} | 0 | {other} |")
    add(f"| **合计** | **{p['total']}** | **{p['with_tex']}** | **{p['total'] - p['with_tex']}** |")
    add("")
    add("## 3. 按仓内目录（git 跟踪文件）")
    add("")
    add("| 目录 | 文件数 | MB | 占比 |")
    add("|---|---:|---:|---:|")
    for top, (count, size) in sorted(per.items(), key=lambda kv: -kv[1][1]):
        add(f"| `{top}` | {count:,} | {mb(size)} | {pct(size, total_bytes)} |")
    add(f"| **合计** | **{files:,}** | **{mb(total_bytes)}** | 100% |")
    add("")
    add("## 4. 资料卡最多的集")
    add("")
    by_ds = sorted(d["by_dataset"].items(), key=lambda kv: -kv[1])
    add("| 集 | 卡片 |")
    add("|---|---:|")
    for name, count in by_ds[:15]:
        add(f"| `{name}` | {count} |")
    rest = sum(v for _, v in by_ds[15:])
    add(f"| 其余 {len(by_ds) - 15} 个集 | {rest} |")
    add(f"| **合计** | **{d['cards_total']}** |")
    if d.get("cards_untracked"):
        add("")
        add(f"> 另有 **{d['cards_untracked']:,} 张**卡在 {d.get('sets_untracked', 0)} 个未跟踪的集目录里，未计入上表；"
            "`git add` 后重跑本脚本即自动并入（口径：只数 git 跟踪的文件）。")
    add("")
    add("## 5. 覆盖缺口与口径差")
    add("")
    add(f"- **无 LaTeX 源码 {len(p['without_tex'])} 部**：" + "、".join(f"`{x}`" for x in p["without_tex"]))
    add(f"- **无 `工程文件/` {len(p['without_gongcheng'])} 部**：" + "、".join(f"`{x}`" for x in p["without_gongcheng"]))
    add(f"- **无 `03_translations_meta/` {len(p['without_meta'])} 部**：" + "、".join(f"`{x}`" for x in p["without_meta"]))
    add(f"- 台账有 {src['rows']} 行、仓内 {p['total']} 部工程；差额来自 `SY02-25`（未入库）以及台账重复/待复核行，以 `RELEASE_REGISTER.csv` 为准逐行核对。")
    add(f"- `03_translations_meta/` 共 {p['meta_dirs']} 个目录，多出的 {len(p['meta_extra'])} 个是未跟踪工程：" + "、".join(f"`{x}`" for x in p["meta_extra"]) + "。")
    add(f"- `08_source_code/` 下的未跟踪工程目录与游离目录（如 `工程文件/`）不计入上面的 {p['total']} 部，清点只看 git 跟踪内容。")
    if d.get("cards_untracked"):
        add(f"- 资料卡只数 git 跟踪的 JSON；工作区另有 {d['cards_untracked']:,} 张未跟踪卡（集中在 `whittaker`、`pchar` 两个未入库集），"
            "已在上表单独标注，避免文档数与站点数分裂。")
    add("- 台账 `底本类型` 有一行填成了路径（`08_source_code/GRASSMANN-精读_...`），属登记错误，待修台账。")
    add("")
    add("## 6. 再生成与校验")
    add("")
    add("```bash")
    add("python make_stats.py --write      # 统计 + 文档数字区间 + 历史 + 本文件")
    add("python tools/inventory.py --check # 本文件是否与仓库一致")
    add("python tools/build_site.py        # 站点数字")
    add("python tools/check_numbers.py     # 退役数字扫描")
    add("```")
    return "\n".join(lines) + "\n"


def main() -> int:
    argv = sys.argv[1:]
    text = build()
    if "--stdout" in argv:
        sys.stdout.write(text)
        return 0
    if "--check" in argv:
        old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if old != text:
            print(f"[FAIL] {OUT.relative_to(ROOT)} 与仓库不一致，运行 python tools/inventory.py --write")
            return 1
        print(f"[ok] {OUT.relative_to(ROOT)} 与仓库一致")
        return 0
    if "--write" in argv:
        OUT.write_text(text, encoding="utf-8")
        print(f"[write] {OUT.relative_to(ROOT)}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
