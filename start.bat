@echo off
title Kouyu
cd /d "%~dp0"
echo Iniciando Kouyu em http://localhost:8766 ...
start "" http://localhost:8766
python server.py
pause

