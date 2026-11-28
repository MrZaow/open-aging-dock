@echo off
cd /d "%~dp0"
".venv\Scripts\python.exe" "src\status.py"
echo.
pause
