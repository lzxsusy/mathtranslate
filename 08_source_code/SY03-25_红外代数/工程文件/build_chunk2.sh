#!/usr/bin/env bash
# 接缝试编译（GMW2）：同时编译「本块 + 下一块」，检查两块拼接处是否编译得通。
# 用法: bash 工程文件/build_chunk2.sh R7-21
# 退出码: 0=成功 2=用法错 3=编译失败
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
PROJ="$(dirname "$HERE")"
CH="${1:-}"
if [ -z "$CH" ]; then echo "用法: bash 工程文件/build_chunk2.sh <块号，如 R7-21>"; exit 2; fi
if [ ! -f "$PROJ/源码/chunks/$CH.tex" ]; then echo "找不到 $PROJ/源码/chunks/$CH.tex"; exit 2; fi

NEXT="$(PYTHONIOENCODING=utf-8 python -c '
import sys
rows = [l.split("\t")[0] for l in open(sys.argv[1], encoding="utf-8").read().splitlines()[1:] if l.strip()]
ch = sys.argv[2]
print(rows[rows.index(ch) + 1] if ch in rows and rows.index(ch) + 1 < len(rows) else "")
' "$HERE/chunk_manifest.tsv" "$CH")"

DEST="$HERE/work/build2_$CH"
rm -rf "$DEST"
mkdir -p "$HERE/work"
if [ -n "$NEXT" ]; then
  PYTHONIOENCODING=utf-8 python "$HERE/work/build_variant.py" "$DEST" "$CH" "$NEXT" || exit 2
else
  echo "（$CH 是最后一块，退化为单块编译）"
  PYTHONIOENCODING=utf-8 python "$HERE/work/build_variant.py" "$DEST" "$CH" || exit 2
fi
cd "$DEST" || exit 2

ok=0
for i in 1 2; do
  if xelatex -interaction=nonstopmode -halt-on-error main.tex > "pass$i.out" 2>&1; then
    ok=1
  else
    ok=0
    break
  fi
done
echo "== build2_$CH: ok=$ok (1=成功) =="
if [ -f main.log ]; then
  echo "-- errors --"; grep -n "^!" main.log | head -20 || echo "  (无)"
  echo "-- 出错位置（chunks/块.tex:行）--"
  grep -o "chunks/[A-Za-z0-9-]*\.tex:[0-9]*" main.log | sort -u | head -20 || echo "  (无)"
  echo "-- overfull >3pt --"
  grep -o "Overfull \\\\hbox ([0-9.]*pt" main.log | sed 's/[^0-9.]//g' | awk '$1>3' | head -20 || echo "  (无)"
  echo "-- undefined/multiply --"; grep -n "undefined\|multiply defined" main.log | head -20 || echo "  (无)"
  echo "-- pages --"; grep -o "Output written on main.pdf ([0-9]* pages" main.log | head -1
fi
[ "$ok" = "1" ] && exit 0 || exit 3
