@echo off
chcp 65001 >nul
cd /d "%~dp0..\源码"
xelatex -interaction=nonstopmode -halt-on-error main.tex
if errorlevel 1 goto :err
xelatex -interaction=nonstopmode -halt-on-error main.tex
if errorlevel 1 goto :err
xelatex -interaction=nonstopmode -halt-on-error main.tex
if errorlevel 1 goto :err
copy /y main.pdf "..\deliverable\SY02-103_范畴的层与1-仿射性_译注本.pdf" >nul
echo 编译完成：deliverable\SY02-103_范畴的层与1-仿射性_译注本.pdf
goto :eof
:err
echo 编译失败，请看 源码\main.log
exit /b 1
