@echo off
cd /d "%~dp0"
set B=
for /d %%D in ("C:\Program Files\Blender Foundation\Blender*") do if exist "%%D\blender.exe" set "B=%%D\blender.exe"
if not defined B if exist "C:\Program Files (x86)\Steam\steamapps\common\Blender\blender.exe" set "B=C:\Program Files (x86)\Steam\steamapps\common\Blender\blender.exe"
if not defined B (echo BLENDER NOT FOUND> log.txt & exit /b 1)
echo Using "%B%"> log.txt
echo Rendering the WatchLumo moon test... leave this window open.
"%B%" -b -P "%~dp0moon_pc.py" >> log.txt 2>&1
echo finished>> log.txt
