@echo off
chcp 65001 >nul
cd /d "%~dp0..\源码"
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
if not exist "..\deliverable" mkdir "..\deliverable"
copy /y main.pdf "..\deliverable\SY02-72_从几何到函数论朗兰兹_译注本.pdf" >nul
echo done.
