@echo off
title Jar video - render helper
cd /d "%~dp0"
echo.
echo   Jar video - render helper
echo   Keep this window open. Close it any time to stop.
echo.
"%~dp0..\blender.exe" --background --quiet --factory-startup --python "%~dp0worker.py"
echo.
echo   Finished. You can close this window.
timeout /t 20 >nul
