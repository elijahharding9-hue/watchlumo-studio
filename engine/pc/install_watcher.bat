@echo off
schtasks /create /tn "WatchLumo Render" /tr "wscript.exe \"%~dp0run_hidden.vbs\"" /sc minute /mo 1 /f
if %errorlevel%==0 (echo. & echo WatchLumo render helper is ON. Claude can now start renders in this folder by itself. & echo To turn it off, double-click uninstall_watcher.bat) else (echo Something went wrong - send Claude a screenshot)
pause
