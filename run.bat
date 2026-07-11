@echo off
REM Launch Python Academy and open it in your browser.
cd /d "%~dp0"
echo Starting Python Academy on http://localhost:5001 ...
start "" http://localhost:5001
python app.py
