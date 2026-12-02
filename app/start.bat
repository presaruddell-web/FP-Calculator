@echo off
cd /d "%~dp0"

echo Starting Calculator...

start "" "http://127.0.0.1:8300"

python server.py

pause
