@echo off
setlocal EnableExtensions DisableDelayedExpansion
title Style 1 - laptop speed test
cd /d "%~dp0"
echo.
echo   Style 1 - laptop speed test
echo.
if not exist "files\scene.blend" goto notextracted
if exist "result\result.html" del "result\result.html"
if exist "result\error.txt" del "result\error.txt"

rem --- find Blender 5.3 or newer: dropped on this file, installed, or next to it
set "BL="
set "OPT=%*"
if /i "%~nx1"=="blender.exe" set "BL=%~f1"
if defined BL set "OPT="
if defined BL goto run
if exist "%~dp0..\blender.exe" set "BL=%~dp0..\blender.exe"
if defined BL goto run
for %%V in (5.3 5.4 5.5) do if exist "%ProgramFiles%\Blender Foundation\Blender %%V\blender.exe" set "BL=%ProgramFiles%\Blender Foundation\Blender %%V\blender.exe"
if defined BL goto run
for %%D in (D E F) do for %%V in (5.3 5.4 5.5) do if exist "%%D:\Program Files\Blender Foundation\Blender %%V\blender.exe" set "BL=%%D:\Program Files\Blender Foundation\Blender %%V\blender.exe"
if defined BL goto run
for /d %%F in ("%~dp0blender-5.*" "%~dp0files\blender-5.*" "%USERPROFILE%\Downloads\blender-5.*") do if exist "%%~fF\blender.exe" set "BL=%%~fF\blender.exe"
if defined BL goto run
goto noblender

:run
echo   Blender: %BL%
"%BL%" --background --quiet --factory-startup "%~dp0files\scene.blend" --python-exit-code 3 --python "%~dp0files\bench.py" -- "%~dp0result" %OPT%
if exist "result\result.html" goto show
echo.
echo   The test did not finish. If there is a file  result\error.txt  send it to Claude,
echo   or send a picture of this window.
goto end
:show
start "" "%~dp0result\result.html"
goto end

:notextracted
echo   Please extract the ZIP first:
echo   right click on the ZIP file, then "Extract All", then run RUN.bat from the new folder.
goto end
:noblender
echo   Blender 5.3 was not found on this computer.
echo   Install it from the page that opens now, then run RUN.bat again.
echo   If it is installed in another folder, drag blender.exe and drop it on RUN.bat
start "" "https://www.blender.org/download/"
goto end
:end
echo.
if not defined NOPAUSE pause
