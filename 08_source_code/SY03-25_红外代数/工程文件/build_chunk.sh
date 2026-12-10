#!/usr/bin/env bash
# 单块试编译（GMW2）。把 源码/ 复制到 工程文件/work/build_<块>/ 后只在该副本里
# 编译 main.tex（只 \input 本块），避免多人同时写同一个 main.pdf / aux。
#
# 用法: bash 工程文件/build_chunk.sh R7-21
# 退出码: 0=编译成功 2=用法错 3=编译失败
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
PROJ="$(dirname "$HERE")"
CH="${1:-}"
if [ -z "$CH" ]; then echo "用法: bash 工程文件/build_chunk.sh <块号，如 R7-21>"; exit 2; fi
if [ ! -f "$PROJ/源码/chunks/$CH.tex" ]; then echo "找不到 $PROJ/源码/chunks/$CH.tex"; exit 2; fi

DEST="$HERE/work/build_$CH"
rm -rf "$DEST"
mkdir -p "$HERE/work"
PYTHONIOENCODING=utf-8 python "$HERE/work/build_variant.py" "$DEST" "$CH" || exit 2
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
echo "== build_$CH: ok=$ok (1=成功) =="
if [ -f main.log ]; then
  echo "-- errors --"; grep -n "^!" main.log | head -20 || echo "  (无)"
  echo "-- overfull >3pt --"
  grep -o "Overfull \\\\hbox ([0-9.]*pt" main.log | sed 's/[^0-9.]//g' | awk '$1>3' | head -20 || echo "  (无)"
  echo "-- undefined/multiply --"; grep -n "undefined\|multiply defined" main.log | head -20 || echo "  (无)"
  echo "-- pages --"; grep -o "Output written on main.pdf ([0-9]* pages" main.log | head -1
fi
# 中间产物留在 work/build_<块>/，可供施工手看 PDF 排查；提交前由 build.sh 统一清理
[ "$ok" = "1" ] && exit 0 || exit 3
