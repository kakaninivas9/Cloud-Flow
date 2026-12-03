@echo off
cd /d "%~dp0"
where py >nul 2>nul
if not errorlevel 1 (
  py -3 start_cloudflow.py
) else (
  python start_cloudflow.py
)
if errorlevel 1 (
  echo Install Python 3 from python.org and try again.
  pause
)
