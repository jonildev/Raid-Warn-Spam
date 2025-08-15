@echo off
setlocal

:: Allow Ctrl+C to stop the batch script
break on

echo Running main.py...
python main.py

echo.
echo Script stopped or finished.
pause
