@echo off
cd /d "%~dp0"
if not exist go.txt exit /b
if exist running.txt exit /b
set /p JOB=<go.txt
del go.txt
echo %JOB%| findstr /r /x "[A-Za-z0-9_-]*\.py" >nul || (echo BAD JOB NAME> log.txt & exit /b 1)
if not exist "%~dp0%JOB%" (echo JOB NOT FOUND> log.txt & exit /b 1)
echo %JOB%> running.txt
set B=
for /d %%D in ("C:\Program Files\Blender Foundation\Blender*") do if exist "%%D\blender.exe" set "B=%%D\blender.exe"
if not defined B if exist "C:\Program Files (x86)\Steam\steamapps\common\Blender\blender.exe" set "B=C:\Program Files (x86)\Steam\steamapps\common\Blender\blender.exe"
if not defined B (echo BLENDER NOT FOUND> log.txt & del running.txt & exit /b 1)
echo Using "%B%" for %JOB%> log.txt
"%B%" -b -P "%~dp0%JOB%" >> log.txt 2>&1
echo finished>> log.txt
del running.txt
