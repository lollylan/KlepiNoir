@echo off
setlocal
title Klepi Noir
cd /d "%~dp0"
set "PORT=8431"
set "PY="
py -3 --version >nul 2>nul && set "PY=py -3"
if not defined PY python --version >nul 2>nul && set "PY=python"
if not defined PY (
  echo Python fehlt. Bitte von https://www.python.org/downloads/ installieren.
  pause
  exit /b 1
)
echo.
echo   Klepi Noir:  http://localhost:%PORT%/
echo   Direkt in einen Schauplatz:  http://localhost:%PORT%/?szene=empfang_nacht
echo.
echo   Dieses Fenster offen lassen, solange du spielst.
echo.
start "" /b cmd /c "ping -n 2 127.0.0.1 >nul & start "" "http://localhost:%PORT%/""
%PY% server.py %PORT%
pause
