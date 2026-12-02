@echo off
cd /d "%~dp0"

set "PYTHONPATH=%~dp0modules;%PYTHONPATH%"

python -c "import numpy" >nul 2>&1
if errorlevel 1 (
  echo Install NumPy into app\modules...
  pip install --target="%~dp0modules" numpy
)

echo Starting Calculator...

start "" "http://127.0.0.1:8300"

python server.py

pause
