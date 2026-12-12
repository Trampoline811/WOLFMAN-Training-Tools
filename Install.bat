@echo off
title WOLFMAN Training Tools V1.0.1 Official Release - Install
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0installer\Install-WOLFMAN.ps1" %*
echo.
pause
