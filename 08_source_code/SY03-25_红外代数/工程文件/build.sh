#!/usr/bin/env bash
# 装配并编译 GMW2 译文（全稿）。默认在 工程文件/work/build_full/ 的副本里编译，
# 不污染 源码/（源码目录只放 .tex 与图片）。
#
# 用法: bash 工程文件/build.sh        # lualatex ×3（TOC 收敛），报告 error/overfull/undefined/页数
#       bash 工程文件/build.sh -v     # 额外打印 error 上下文
# 退出码: 0=成功 3=编译失败
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
PROJ="$(dirname "$HERE")"
DEST="$HERE/work/build_full"
rm -rf "$DEST"
mkdir -p "$HERE/work"
cp -r "$PROJ/源码/." "$DEST/" || exit 2
cd "$DEST" || exit 2

ok=0
for i in 1 2 3; do
  if lualatex -interaction=nonstopmode -halt-on-error main.tex > "pass$i.out" 2>&1; then
    ok=1
  else
    ok=0
    break
  fi
done
if [ "$ok" != "1" ] || [ ! -f main.pdf ]; then
  echo "BUILD FAILED — 最后 30 行日志："
  tail -30 pass1.out 2>/dev/null || tail -30 pass2.out 2>/dev/null
  echo "== error =="; grep -n "^!" main.log | head -20
  exit 3
fi

echo "== error =="
grep -n "^!" main.log | head -20 || echo "  (无)"
echo "== overfull > 3pt =="
grep -o "Overfull \\\\hbox ([0-9.]*pt" main.log | sed 's/[^0-9.]//g' | awk '$1>3' | head -10 || echo "  (无)"
echo "== undefined ref/cite =="
grep -c "undefined" main.log || true
echo "== pages =="
grep -o "Output written on main.pdf ([0-9]* pages" main.log | tail -1
echo "== 产物 =="; ls -l main.pdf
[ "${1:-}" = "-v" ] && grep -n -A2 "^!" main.log | head -40
exit 0
