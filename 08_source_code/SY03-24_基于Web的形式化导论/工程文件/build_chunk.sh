#!/usr/bin/env bash
# 单块试编译：把 源码/ 复制到 工程文件/work/build_<块>/ 后只在该副本里编译，
# 避免 8 个施工手同时写同一个 main.pdf / aux。用法: bash 工程文件/build_chunk.sh ch05
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
PROJ="$(dirname "$HERE")"
CH="${1:-}"
if [ -z "$CH" ]; then echo "用法: bash 工程文件/build_chunk.sh chNN"; exit 2; fi
SRC="$PROJ/源码"
DEST="$HERE/work/build_$CH"
rm -rf "$DEST"
mkdir -p "$DEST"
cp -r "$SRC/." "$DEST/"
cd "$DEST" || exit 2
ok=0
for i in 1 2 3; do
  xelatex -interaction=nonstopmode -halt-on-error main.tex > "pass$i.out" 2>&1 && ok=1 || { ok=0; break; }
done
echo "== build_$CH: ok=$ok (1=成功) =="
if [ -f main.log ]; then
  echo "-- errors --"; grep -n "^!" main.log | head -20
  echo "-- overfull >3pt --"; grep -o "Overfull \\\\hbox ([0-9.]*pt" main.log | sed 's/[^0-9.]//g' | awk '$1>3' | head -20
  echo "-- undefined/multiply --"; grep -n "undefined\|multiply defined" main.log | head -20
  echo "-- pages --"; grep -o "Output written on main.pdf ([0-9]* pages" main.log | head -1
fi
