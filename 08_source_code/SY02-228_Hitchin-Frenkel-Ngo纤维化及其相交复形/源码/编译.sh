#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for pass in 1 2 3; do
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
done
echo "已生成 main.pdf"
