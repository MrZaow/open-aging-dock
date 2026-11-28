@echo off
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\start_dock_bg.ps1"
echo.
echo OpenAgingDock 24/7 lance en arriere-plan.
timeout /t 4 >nul
